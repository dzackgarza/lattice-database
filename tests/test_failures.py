"""Failed computations remain reproducible and quarantined until explicitly released."""

from __future__ import annotations

import examples
import shutil
import sys
import time
from pathlib import Path
from typing import Any

import pytest

from latticedb import certificates, corpus, genus
from latticedb import failures

REPOSITORY = Path(__file__).resolve().parent.parent


def specimen_certificates() -> certificates.Certificates:
    return examples.evidence("0012")


def specimen(root: Path) -> corpus.Corpus:
    (root / "lattices").mkdir()
    examples.copy_tag("0012")
    shutil.copy(REPOSITORY / corpus.FAMILIES_FILE, root / corpus.FAMILIES_FILE)
    return corpus.load(root)


def test_worker_startup_failure_is_persisted_and_requires_explicit_retry(empty_database, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    loaded = specimen(tmp_path)
    monkeypatch.setattr(genus, "WORKER", [sys.executable, "-m", "latticedb.unavailable_worker"])
    monkeypatch.setenv("LATTICEDB_RUN_URL", "https://github.com/dzackgarza/lattice-database/actions/runs/39753434335")
    with pytest.raises(ChildProcessError):
        examples.certify(tmp_path, loaded, {}, (), time.time() + 30)
    assert examples.failures()


    queued = examples.failures()["0012 worker"]
    assert queued.disposition == "open"
    assert "latticedb.unavailable_worker" in queued.attempts[-1].stderr
    assert queued.attempts[-1].run_url.endswith("/39753434335")
    assert queued.attempts[-1].gram_tensor == [[2, -1], [-1, 2]]
    examples.certify(tmp_path, loaded, {}, (), time.time() + 30)
    assert len(examples.failures()["0012 worker"].attempts) == 1
    examples.retry("0012 worker", "Reproduce the startup error after repairing the worker environment.")
    with pytest.raises(ChildProcessError):
        examples.certify(tmp_path, loaded, {}, (), time.time() + 30)
    repeated = examples.failures()["0012 worker"]
    assert repeated.disposition == "open"
    assert len(repeated.attempts) == 2
    assert "repairing the worker environment" in repeated.notes[-1]


def test_the_certify_command_takes_one_named_card_and_queues_its_worker_failure(
    empty_database, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """`latticedb certify --tag <TAG>` is the consumer command: one card, its failure queued, non-zero exit."""
    from latticedb import cli

    (tmp_path / "lattices").mkdir()
    for tag in ("0012", "0016"):
        examples.copy_tag(tag)
    shutil.copy(REPOSITORY / corpus.FAMILIES_FILE, tmp_path / corpus.FAMILIES_FILE)
    monkeypatch.setattr(genus, "WORKER", [sys.executable, "-m", "latticedb.unavailable_worker"])
    with pytest.raises(ChildProcessError, match="0012"):
        cli.app(["certify", "--tag", "0012", "--minutes", "1", "--root", str(tmp_path)])
    queued = examples.failures()
    assert set(queued) == {"0012 worker"}, "the run must ask only for the card it was named"
    assert queued["0012 worker"].disposition == "open"
    assert "latticedb.unavailable_worker" in queued["0012 worker"].attempts[-1].stderr
    assert queued["0012 worker"].attempts[-1].gram_tensor == [[2, -1], [-1, 2]]


def test_a_worker_that_ended_before_reading_its_request_is_queued_not_raised(
    empty_database, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Run 42282409094: a worker that ends before its request is written must be triaged, not raised."""
    loaded = specimen(tmp_path)
    started = genus.subprocess.Popen

    def started_and_ended(*arguments: object, **keywords: object) -> Any:
        process = started(*arguments, **keywords)
        process.wait(timeout=60)
        return process


    monkeypatch.setattr(genus, "WORKER", [sys.executable, "-m", "latticedb.unavailable_worker"])
    monkeypatch.setattr(genus.subprocess, "Popen", started_and_ended)
    with pytest.raises(ChildProcessError):
        examples.certify(tmp_path, loaded, {}, (), time.time() + 30)
    assert examples.failures()
    queued = examples.failures()["0012 worker"]
    assert queued.disposition == "open"
    assert "latticedb.unavailable_worker" in queued.attempts[-1].stderr
    assert queued.attempts[-1].gram_tensor == [[2, -1], [-1, 2]]


def test_failed_operation_is_quarantined_by_input_without_blocking_other_work(empty_database, tmp_path: Path) -> None:
    from latticedb import exceeded

    loaded = specimen(tmp_path)
    lattice = loaded.entries[0].lattice
    held = {key: value for key, value in specimen_certificates().items() if key.endswith(" derive")}
    computation = genus.name("0012", "discriminant_sequence")
    examples.record_failure(computation, lattice, "memory exhausted", "Unable to allocate 21.7 GiB", 42)
    requested = genus.requests(loaded, held, {}, (), failed=examples.failures())
    fields = {field for request in requested for field in request["fields"]}
    assert "discriminant_sequence" not in fields
    assert "genus_class_count" in fields
    changed = lattice.model_copy(update={"gram_tensor": ((4, -2), (-2, 4))})
    assert not failures.blocked(examples.failures(), computation, changed)

    examples.interrupt({computation: exceeded.Interruption(hash=exceeded.input_hash(computation, lattice), seconds=18001)})
    examples.retry(computation, "Preamble implementation now uses less memory.")
    assert computation not in examples.interruptions()
    fields = {field for request in genus.requests(loaded, held, examples.interruptions(), (), failed=examples.failures()) for field in request["fields"]}
    assert "discriminant_sequence" in fields
    examples.resolve(computation, lattice)
    resolved = examples.failures()[computation]
    assert resolved.disposition == "resolved"
    assert resolved.attempts[-1].reason == "memory exhausted"


def test_successful_retry_computes_and_resolves_its_failure(empty_database, tmp_path: Path) -> None:
    """Retry the named computation independently of other newly applicable fields (#8)."""

    loaded = specimen(tmp_path)
    lattice = loaded.entries[0].lattice
    held = specimen_certificates()
    computation = genus.name("0012", "integer_valued")
    held.pop(computation)
    examples.withhold([computation])
    examples.record_failure(computation, lattice, "exit status 1", "Previous worker environment failed.", 1)
    examples.retry(computation, "Run the real preamble operation in the repaired environment.")
    examples.certify(tmp_path, loaded, held, ("0012",), time.time() + 60, fields=("integer_valued",))
    entry = examples.failures()[computation]
    assert entry.disposition == "resolved"
    assert len(entry.attempts) == 1
    assert entry.notes
    stored = corpus.front_matter(corpus.read_card(tmp_path / "lattices/0012.md"))
    assert stored["form"]["integer_valued"] is True
    assert stored["certifications"]["form.integer_valued"] == certificates.load(tmp_path)[computation].hash


def test_previous_timeouts_and_lost_workers_enter_manual_triage(empty_database, tmp_path: Path) -> None:
    from latticedb import exceeded

    loaded = specimen(tmp_path)
    lattice = loaded.entries[0].lattice
    timeout = genus.name("0012", "discriminant_sequence")
    lost = genus.name("0012", "genus_class_count")
    examples.interrupt({
        timeout: exceeded.Interruption(hash=exceeded.input_hash(timeout, lattice), seconds=18241),
        lost: exceeded.Interruption(hash=exceeded.input_hash(lost, lattice), seconds=30, lost=True),
    })
    examples.certify(tmp_path, loaded, {}, (), time.time())
    queued = examples.failures()
    assert set(queued) == {timeout, lost}
    assert all(entry.disposition == "open" for entry in queued.values())
    assert queued[timeout].attempts[-1].seconds == 18241
    assert "recovered from the last checkpoint" in queued[lost].attempts[-1].reason


def test_a_later_completed_certificate_resolves_recovered_failure(empty_database, tmp_path: Path) -> None:

    loaded = specimen(tmp_path)
    lattice = loaded.entries[0].lattice
    computation = genus.name("0012", "integer_valued")
    examples.record_failure(computation, lattice, "worker or runner lost", "", 60)
    examples.certify(tmp_path, loaded, specimen_certificates(), ("0012",), time.time())
    assert examples.failures()[computation].disposition == "resolved"
