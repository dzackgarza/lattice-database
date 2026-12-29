"""Certification on the store by several processes at once (#52).

The processes run `certify` with a worker that answers from a table of certified values, so that a test decides
when a computation ends. `tests/test_certify_process.py` runs the worker of the research preamble.
"""

import json
import multiprocessing
import signal
import sys
import time
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import NamedTuple

import psycopg
import pytest
from psycopg import Connection
from psycopg.conninfo import make_conninfo
from pytest_postgresql import factories
from selected_corpus import MEMBER

from latticedb import exceeded, failures, genus
from latticedb.model import Yaml
from latticedb.store import documents, files
from latticedb.store.certify import certify

WORKER = """
import json, os, sys, time
from pathlib import Path
gates = Path(sys.argv[1])
answers = json.loads((gates / "answers.json").read_text())
for line in sys.stdin:
    request = json.loads(line)
    tag = request["tag"]
    for field in request["fields"]:
        with (gates / "log").open("a") as log:
            log.write(f"{tag} {field}\\n")
        print(json.dumps({"tag": tag, "started": [field]}), flush=True)
        while (gates / f"hold {field}").exists() and os.getppid() != 1:
            time.sleep(0.02)
        if (gates / f"fail {field}").exists():
            sys.exit(f"no answer for {field}")
        print(json.dumps({"tag": tag, "by": (gates / "by").read_text(), field: answers[tag][field]}), flush=True)
    print(json.dumps({"tag": tag, "done": True}), flush=True)
"""

SYMBOL, CLASSES = "integral.genus_symbol", "integral.genus_class_count"


def _run(
    server: str,
    root: Path,
    gates: Path,
    fields: tuple[str, ...],
    tag: str = "0012",
    reserve: float = 0.0,
) -> None:
    genus.WORKER = [sys.executable, str(gates / "worker.py"), str(gates)]
    genus.MEMORY_RESERVE = reserve
    certify(server, root, (tag,), time.time() + 60, fields=fields)


class Setting(NamedTuple):
    """A store with the selected corpus, and the gates of the worker."""

    store: Connection
    server: str
    root: Path
    gates: Path

    def run(self, *fields: str, **options: object) -> None:
        _run(self.server, self.root, self.gates, fields, **options)

    def process(self, *fields: str) -> multiprocessing.Process:
        process = multiprocessing.get_context("forkserver").Process(
            target=_run, args=(self.server, self.root, self.gates, fields)
        )
        process.start()
        return process

    def started(self) -> list[str]:
        """The computations that a worker started, in their order."""
        log = self.gates / "log"
        return log.read_text().splitlines() if log.exists() else []

    def held(self) -> tuple[dict, dict, failures.Failures, exceeded.Interruptions]:
        """The card, the certificates, the triage and the interruptions of 0012."""
        with psycopg.connect(self.server) as connection:
            return tuple(
                read(connection, ["0012"])
                for read in (
                    documents.cards,
                    documents.ledger,
                    documents.triage,
                    documents.interruptions,
                )
            )

    def withhold(self, *names: str) -> None:
        """Take values of 0012 out of the store."""
        self.store.execute(
            "DELETE FROM result USING field WHERE field.id = result.field AND tag = '0012' AND name = ANY(%s)",
            [list(names)],
        )
        self.store.commit()


def _wait(reached: Callable[[], bool]) -> None:
    until = time.monotonic() + 60
    while not reached():
        assert time.monotonic() < until
        time.sleep(0.02)


empty_server = factories.postgresql_noproc(depends_on="postgresql_noproc")
populated = factories.postgresql("selected_server")


@pytest.fixture(scope="session")
def selected_server(empty_server, selection: Path):
    """Import once into a template, then isolate every process test in a database copy."""
    multiprocessing.set_forkserver_preload(["latticedb.store.certify"])
    with psycopg.connect(
        host=empty_server.host, port=empty_server.port, user=empty_server.user,
        password=empty_server.password, dbname=empty_server.template_dbname,
    ) as connection:
        documents.create(connection)
        files.load(connection, selection)
    return empty_server


@pytest.fixture
def setting(populated: Connection, selection: Path, tmp_path: Path) -> Setting:
    store = populated
    (tmp_path / "worker.py").write_text(WORKER)
    card = documents.cards(store, ["0012"])["0012"]
    answers = {
        "0012": {
            "genus_symbol": card["integral"]["genus_symbol"],
            "genus_class_count": card["integral"]["genus_class_count"],
        }
    }
    (tmp_path / "answers.json").write_text(json.dumps(answers))
    (tmp_path / "by").write_text("the first program")
    server = make_conninfo(**store.info.get_parameters(), password=store.info.password)
    return Setting(store, server, selection, tmp_path)


def test_two_processes_that_store_different_fields_of_one_record_at_once_keep_both(
    setting: Setting,
) -> None:
    card, ledger, triage, _ = setting.held()
    setting.withhold(SYMBOL, CLASSES)
    holds = [
        setting.gates / f"hold {field}"
        for field in ("genus_symbol", "genus_class_count")
    ]
    for hold in holds:
        hold.touch()
    processes = [setting.process("genus_symbol"), setting.process("genus_class_count")]
    _wait(lambda: len(setting.started()) == 2)
    assert setting.held()[3].keys() >= {f"0012 {SYMBOL}", f"0012 {CLASSES}"}
    for hold in holds:
        hold.unlink()
    for process in processes:
        process.join()
        assert process.exitcode == 0
    after, certified, still, interrupted = setting.held()
    assert (after, still) == (card, triage)
    assert {name: entry.hash for name, entry in certified.items()} == {
        name: entry.hash for name, entry in ledger.items()
    }
    assert not interrupted.keys() & {f"0012 {SYMBOL}", f"0012 {CLASSES}"}


def test_a_computation_runs_once_while_and_after_another_process_runs_it(
    setting: Setting,
) -> None:
    setting.withhold(SYMBOL)
    hold = setting.gates / "hold genus_symbol"
    hold.touch()
    process = setting.process("genus_symbol")
    _wait(lambda: setting.started() == ["0012 genus_symbol"])
    setting.run("genus_symbol")
    assert process.is_alive()
    assert SYMBOL not in setting.held()[1]
    hold.unlink()
    process.join()
    assert process.exitcode == 0
    setting.run("genus_symbol")
    assert setting.started() == ["0012 genus_symbol"]
    assert setting.held()[1][f"0012 {SYMBOL}"].by == "the first program"


def test_a_killed_process_leaves_no_value_and_a_lost_attempt_while_a_live_one_keeps_its_own(
    setting: Setting,
) -> None:
    setting.withhold(SYMBOL, CLASSES)
    holds = [
        setting.gates / f"hold {field}"
        for field in ("genus_symbol", "genus_class_count")
    ]
    for hold in holds:
        hold.touch()
    killed, live = setting.process("genus_symbol"), setting.process("genus_class_count")
    _wait(lambda: len(setting.started()) == 2)
    killed.kill()
    killed.join()
    assert killed.exitcode == -signal.SIGKILL
    sessions = "SELECT count(*) FROM pg_stat_activity WHERE datname = current_database() AND pid <> pg_backend_pid()"
    _wait(lambda: setting.store.execute(sessions).fetchone()[0] == 1)
    setting.run("genus_symbol", "genus_class_count")
    card, _, triage, interrupted = setting.held()
    assert "genus_symbol" not in card["0012"]["integral"]
    assert triage[f"0012 {SYMBOL}"].disposition == "open"
    assert (
        triage[f"0012 {SYMBOL}"]
        .attempts[-1]
        .reason.endswith("(recovered from the last checkpoint)")
    )
    assert f"0012 {SYMBOL}" not in interrupted
    assert f"0012 {CLASSES}" in interrupted
    assert f"0012 {CLASSES}" not in triage
    assert len(setting.started()) == 2
    for hold in holds:
        hold.unlink()
    live.join()
    assert live.exitcode == 0
    assert "genus_class_count" in setting.held()[0]["0012"]["integral"]


def _end_other_sessions(connection: Connection) -> None:
    ended = connection.execute(
        "SELECT pg_terminate_backend(pid, 5000) FROM pg_stat_activity WHERE datname = current_database() AND pid <> pg_backend_pid()"
    ).fetchall()
    connection.commit()
    assert ended == [(True,)]


def test_a_process_stores_its_value_in_a_new_session_after_the_server_ended_its_own(
    setting: Setting,
) -> None:
    setting.withhold(SYMBOL)
    hold = setting.gates / "hold genus_symbol"
    hold.touch()
    process = setting.process("genus_symbol")
    _wait(
        lambda: (
            setting.started() == ["0012 genus_symbol"]
            and f"0012 {SYMBOL}" in setting.held()[3]
        )
    )
    _end_other_sessions(setting.store)
    hold.unlink()
    process.join()
    assert process.exitcode == 0
    assert setting.held()[1][f"0012 {SYMBOL}"].by == "the first program"


def test_a_process_that_lost_its_session_cannot_store_its_value_after_another_took_over(
    setting: Setting,
) -> None:
    setting.withhold(SYMBOL)
    hold = setting.gates / "hold genus_symbol"
    hold.touch()
    first = setting.process("genus_symbol")
    _wait(
        lambda: (
            setting.started() == ["0012 genus_symbol"]
            and f"0012 {SYMBOL}" in setting.held()[3]
        )
    )
    _end_other_sessions(setting.store)
    setting.run("genus_symbol")
    assert setting.held()[2][f"0012 {SYMBOL}"].disposition == "open"
    setting.store.execute(
        "UPDATE computation SET disposition = 'retry' FROM field WHERE field.id = computation.field AND tag = '0012' AND name = %s",
        [SYMBOL],
    )
    setting.store.commit()
    elsewhere = setting.gates / "second"
    elsewhere.mkdir()
    for name in ("worker.py", "answers.json"):
        (elsewhere / name).write_text((setting.gates / name).read_text())
    (elsewhere / "by").write_text("the second program")
    setting._replace(gates=elsewhere).run("genus_symbol")
    held = setting.held()
    assert held[1][f"0012 {SYMBOL}"].by == "the second program"
    assert held[2][f"0012 {SYMBOL}"].disposition == "resolved"
    hold.unlink()
    first.join()
    assert first.exitcode == 0
    assert setting.held() == held


def test_a_failed_computation_is_in_the_triage_and_a_retry_resolves_it(
    setting: Setting,
) -> None:
    setting.withhold(SYMBOL, CLASSES)
    fail = setting.gates / "fail genus_symbol"
    fail.touch()
    with pytest.raises(ChildProcessError, match=r"0012 \(exit status 1\)"):
        setting.run("genus_symbol", "genus_class_count")
    card, _, triage, interrupted = setting.held()
    assert "genus_class_count" in card["0012"]["integral"]
    attempt = triage[f"0012 {SYMBOL}"].attempts[-1]
    assert attempt.reason == "exit status 1"
    assert "no answer for genus_symbol" in attempt.stderr
    assert f"0012 {SYMBOL}" not in interrupted
    fail.unlink()
    setting.run("genus_symbol")
    assert setting.started().count("0012 genus_symbol") == 1
    setting.store.execute(
        "UPDATE computation SET disposition = 'retry' WHERE tag = '0012' AND disposition = 'open' AND field = (SELECT id FROM field WHERE name = %s)",
        [SYMBOL],
    )
    setting.store.commit()
    setting.run("genus_symbol")
    assert setting.held()[2][f"0012 {SYMBOL}"].disposition == "resolved"
    assert f"0012 {SYMBOL}" in setting.held()[1]


def test_a_computation_killed_for_memory_is_in_the_triage_with_its_cost(
    setting: Setting,
) -> None:
    setting.withhold(SYMBOL)
    (setting.gates / "hold genus_symbol").touch()
    setting.run("genus_symbol", reserve=2.0)
    assert setting.held()[2][f"0012 {SYMBOL}"].attempts[-1].reason == "memory exhausted"
    cost = setting.store.execute(
        "SELECT killed_by, peak_bytes > 0, limit_bytes FROM attempt WHERE killed_by IS NOT NULL ORDER BY id DESC LIMIT 1"
    ).fetchone()
    assert cost == ("memory", True, int(2.0 * genus._meminfo("MemTotal")))


def test_the_first_certified_value_of_a_member_of_a_family_gives_it_a_row(
    setting: Setting,
) -> None:
    """The orthogonal sum of <1> and A2 has determinant 3 and is positive definite."""
    assert documents.cards(setting.store, [MEMBER]) == {}
    derived: dict[str, Yaml] = {
        "tag": MEMBER,
        "name": f"Constructed lattice {MEMBER}",
        "latex": rf"L_{{\mathrm{{{MEMBER}}}}}",
        "rank": 3,
        "gram_tensor": [[1, 0, 0], [0, 2, -1], [0, -1, 2]],
        "signature": [3, 0],
        "determinant": 3,
        "definiteness": "positive_definite",
    }
    (setting.gates / "answers.json").write_text(
        json.dumps({MEMBER: {"derive": derived}})
    )
    worker = setting.gates / "worker.py"
    worker.write_text(
        worker.read_text().replace(
            "field: answers[tag][field]", '"derived": answers[tag][field]'
        )
    )
    with ThreadPoolExecutor(2) as both:
        for run in [both.submit(setting.run, "derive", tag=MEMBER) for _ in range(2)]:
            run.result()
    assert setting.started() == [f"{MEMBER} derive"]
    card = documents.cards(setting.store, [MEMBER])[MEMBER]
    certificate = documents.ledger(setting.store, [MEMBER])[f"{MEMBER} derive"]
    assert card.pop("certifications") == {"derive": certificate.hash}
    assert card == derived
    assert setting.store.execute(
        "SELECT origin FROM lattice WHERE tag = %s", [MEMBER]
    ).fetchone() == (
        "The selected Gram tensor is obtained by orthogonal sum of 0001, 0012.",
    )
