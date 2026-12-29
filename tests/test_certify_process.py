"""Real process interruption preserves the certification queue's restart contract."""

from __future__ import annotations

import examples
import os
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

import pytest

from latticedb import certificates, corpus, exceeded, genus

REPOSITORY = Path(__file__).resolve().parent.parent


def prepare_card(root: Path, tag: str) -> Path:
    (root / "lattices").mkdir()
    shutil.copy(REPOSITORY / corpus.FAMILIES_FILE, root / corpus.FAMILIES_FILE)
    target = root / "lattices" / f"{tag}.md"
    examples.copy_tag(tag)
    return target


def hold_certificates(root: Path, tag: str, withhold: tuple[str, ...] = ()) -> None:
    examples.withhold(withhold)


def hold_failures(root: Path, tags: tuple[str, ...]):
    return examples.copy_failures(tags)


def test_an_early_termination_does_not_blacklist_a_computation_for_a_whole_job(empty_database, tmp_path: Path) -> None:
    prepare_card(tmp_path, "0016")
    computation = genus.name("0016", "roots")
    hold_certificates(tmp_path, "0016", withhold=(computation, genus.name("0016", "norms")))
    command = [sys.executable, "-m", "latticedb", "certify", "--minutes", "330", "--tag", "0016", "--root", str(tmp_path)]
    with subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, start_new_session=True) as process:
        try:
            wait_until = time.monotonic() + 60
            while time.monotonic() < wait_until:
                if computation in examples.interruptions():
                    break
                if process.poll() is not None:
                    output, _ = process.communicate()
                    raise AssertionError(f"certification ended before the requested computation started:\n{output}")
                time.sleep(0.01)
            else:
                raise AssertionError("certification did not announce the root search")
            os.killpg(process.pid, signal.SIGTERM)
            output, _ = process.communicate(timeout=30)
            assert process.returncode != 0, output
        finally:
            if process.poll() is None:
                process.kill()
                process.communicate(timeout=30)

    loaded = corpus.load(tmp_path)
    lattice = loaded.entries[0].lattice
    interruptions = examples.interruptions()
    assert not exceeded.is_exceeded(interruptions, computation, lattice)
    assert not exceeded.was_lost(interruptions, computation, lattice)
    requested = genus.requests(loaded, certificates.load(tmp_path), interruptions, ("0016",))
    searches = next(request for request in requested if request.get("searches"))
    assert {"roots", "norms"} <= set(searches["fields"])


def test_finishing_a_previously_interrupted_computation_clears_its_log(empty_database, tmp_path: Path) -> None:
    """An interruption record is cleared by the run that finishes its computation.

    #42: the fixture is the state an interrupted run leaves — 0012 certified everywhere except the
    one computation whose record `exceeded.yaml` holds — and the budget covers a worker's start plus
    that computation, which is about 10 s here. With the card's other certificates absent the run
    recomputes its 24 fields at about 5.5 s each; the budget then ends it inside a later field
    (`integral.modular_scale` started at 89 s of a 60 s budget, measured), and that field's record
    correctly stays, because the run did start it and did not finish it.
    """
    prepare_card(tmp_path, "0012")
    loaded = corpus.load(tmp_path)
    lattice = loaded.entries[0].lattice
    computation = genus.name("0012", "genus_class_count")
    hold_certificates(tmp_path, "0012", withhold=(computation,))
    failed = hold_failures(tmp_path, ("0012",))
    examples.interrupt({computation: exceeded.Interruption(hash=exceeded.input_hash(computation, lattice), seconds=1)})
    assert [request["fields"] for request in genus.requests(loaded, certificates.load(tmp_path), examples.interruptions(), ("0012",), failed=failed)] == [["genus_class_count"]]
    examples.certify(tmp_path, loaded, certificates.load(tmp_path), ("0012",), time.time() + 300)
    assert examples.interruptions() == {}
    assert computation in certificates.load(tmp_path)


def test_a_search_that_never_ends_does_not_hold_back_other_cards(empty_database, tmp_path: Path) -> None:
    prepare_card(tmp_path, "0016")
    examples.copy_tag("0012")
    loaded = corpus.load(tmp_path)
    lattices = {entry.lattice.tag: entry.lattice for entry in loaded.entries}
    log = {genus.name("0016", field): exceeded.Interruption(hash=exceeded.input_hash(genus.name("0016", field), lattices["0016"]), seconds=60) for field in ("roots", "norms")}
    examples.interrupt(log)
    hold_failures(tmp_path, ("0012", "0016"))
    computation = genus.name("0012", "genus_symbol")
    hold_certificates(tmp_path, "0016", withhold=tuple(log))
    hold_certificates(tmp_path, "0012", withhold=(computation,))
    before = certificates.load(tmp_path)
    assert computation not in before
    examples.certify(tmp_path, loaded, before, (), time.time() + 150, workers=2)
    assert computation in certificates.load(tmp_path)
    assert genus.name("0016", "roots") in examples.interruptions()


def test_no_two_shards_write_the_same_certificate_group() -> None:
    tags = [f"{number:04d}" for number in range(1, 4000)]
    owners: dict[str, set[int]] = {}
    for tag in tags:
        shard = next(index for index in range(16) if genus.in_shard(tag, (index, 16)))
        owners.setdefault(certificates.group(tag), set()).add(shard)
    assert all(len(shards) == 1 for shards in owners.values())


KILLED_WORKER = """
import json, sys, time
request = json.loads(sys.stdin.readline())
print(json.dumps({"tag": request["tag"], "started": [request["fields"][0]]}), flush=True)
time.sleep(60)
"""


def test_a_computation_killed_for_memory_records_its_cost_instead_of_raising(empty_database, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """#46: a worker the run kills is a recorded cost, not the exception that ended the run.

    The kill is driven at the boundary the driver sees: a worker that announces its stage
    and does not return, under a memory reserve the machine can never meet (#2 of #46 asks
    for this). The real worker cannot be made to exhaust a runner's memory in a fast test,
    and the driver is not given a smaller limit for one run here.
    """
    prepare_card(tmp_path, "0012")
    worker = tmp_path / "worker.py"
    worker.write_text(KILLED_WORKER)
    monkeypatch.setattr(genus, "WORKER", [sys.executable, str(worker)])
    monkeypatch.setattr(genus, "MEMORY_RESERVE", 2.0)
    loaded = corpus.load(tmp_path)
    examples.withhold(certificates.load(tmp_path))
    first = genus.requests(loaded, {}, {}, ())[0]["fields"][0]
    computation = genus.name("0012", first)
    before = corpus.read_card(tmp_path / "lattices/0012.md").metadata
    examples.certify(tmp_path, loaded, {}, (), time.time() + 60)
    cost = empty_database.execute(
        "SELECT killed_by,limit_bytes,peak_bytes,reason FROM attempt JOIN field ON field.id=attempt.field WHERE tag=%s AND name=%s",
        computation.split(" ", 1),
    ).fetchone()
    assert cost[0] == "memory"
    assert cost[1] == int(2.0 * genus._meminfo("MemTotal"))
    assert cost[2] > 0 and cost[3] == "memory exhausted"
    assert computation not in examples.interruptions()
    assert corpus.read_card(tmp_path / "lattices/0012.md").metadata == before, "a killed computation writes no field"
    examples.certify(tmp_path, loaded, {}, (), time.time() + 60)
    assert examples.failures()[computation].disposition == "open"
    assert examples.failures()[computation].attempts[-1].reason.startswith("memory exhausted")


def test_the_certify_command_exits_zero_when_a_worker_is_killed(empty_database, tmp_path: Path) -> None:
    """#46: the command reports a killed worker and exits 0; only a worker that failed raises.

    The kill is simulated at the boundary the driver sees, as in the test above: the child
    process sets the worker to a program that announces its stage and never returns, and
    the memory reserve to twice the machine, so the driver kills it. No knob is added to the
    driver for a test; the real worker cannot be limited to a runner's memory here.
    """
    prepare_card(tmp_path, "0012")
    worker = tmp_path / "worker.py"
    worker.write_text(KILLED_WORKER)
    bootstrap = tmp_path / "bootstrap.py"
    bootstrap.write_text(
        "import sys\n"
        "from latticedb import cli, genus\n"
        "genus.MEMORY_RESERVE = 2.0\n"
        f"genus.WORKER = [sys.executable, {str(worker)!r}]\n"
        "cli.main()\n"
    )
    loaded = corpus.load(tmp_path)
    examples.withhold(certificates.load(tmp_path))
    computation = genus.name("0012", genus.requests(loaded, {}, {}, ())[0]["fields"][0])
    before = corpus.read_card(tmp_path / "lattices/0012.md").metadata
    completed = subprocess.run(
        [sys.executable, str(bootstrap), "certify", "--tag", "0012", "--minutes", "1", "--root", str(tmp_path)],
        capture_output=True,
        text=True,
        timeout=300,
    )
    assert completed.returncode == 0, completed.stdout + completed.stderr
    assert "ChildProcessError" not in completed.stdout + completed.stderr
    assert computation not in examples.interruptions()
    assert corpus.read_card(tmp_path / "lattices/0012.md").metadata == before
    assert examples.failures()[computation].attempts[-1].reason == "memory exhausted"
