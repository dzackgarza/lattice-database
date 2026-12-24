"""Durable manual triage of failed certification computations and their retries."""

from __future__ import annotations

import os
from collections.abc import Iterator, Mapping
from datetime import UTC, datetime
from pathlib import Path
from typing import Literal

import yaml
from pydantic import Field, TypeAdapter

from latticedb import certificates, exceeded, storage
from latticedb.model import Lattice, Record

DIRECTORY = "failures"
"""The directory of failure shards: one YAML file per group of card tags, as `certificates/` has."""

def group(computation: str) -> str:
    """The shard of the card a computation belongs to, by the same hash that groups certificates."""
    return certificates.group(computation.split(" ", 1)[0])


class Attempt(Record):
    hash: str
    gram_tensor: list[list[int | str]]
    reason: str
    stderr: str
    seconds: float
    recorded_at: datetime
    run_url: str | None
    database_revision: str | None
    research_revision: str | None


class Failure(Record):
    disposition: Literal["open", "retry", "resolved"]
    attempts: list[Attempt] = Field(min_length=1)
    notes: list[str] = Field(default_factory=list)


Failures = dict[str, Failure]


def load(root: Path) -> Failures:
    """Every shard: each entry is in the shard of its own card's tag, and no entry is in two shards.

    A file holds the computations whose tag groups to its name; an entry found in another shard, or in
    two shards, is an error and not a value to merge, because the shard a reader writes to must be the
    shard that holds it.
    """
    entries: Failures = {}
    directory = root / DIRECTORY
    if not directory.is_dir():
        return entries
    for path in sorted(directory.glob("*.yaml")):
        shard = TypeAdapter(Failures).validate_python(yaml.load(path.read_text(), Loader=yaml.CSafeLoader) or {})
        for computation in shard:
            owner = certificates.group(computation.split(" ", 1)[0])
            if owner != path.stem:
                raise ValueError(f"{path}: {computation} belongs to the shard {owner}, not {path.stem}")
            if computation in entries:
                raise ValueError(f"{path}: {computation} is also in another shard")
        entries.update(shard)
    return entries


def save(root: Path, entries: Failures) -> None:
    """Write each shard, and remove a shard that no longer holds an entry.

    A shard holds the computations whose card tag hashes to its name, so the largest file is one
    group's share of the ledger rather than the ledger: the whole publishes where a single file reached
    the size a Git host refuses. Two runs of different cards usually rewrite different shards, but the
    hash groups tags rather than partitioning them by hand, so two cards can share one shard; the
    keyed-map merge driver (`.gitattributes`) merges that one file key by key.
    """
    directory = root / DIRECTORY
    directory.mkdir(parents=True, exist_ok=True)
    shards: dict[str, Failures] = {}
    for computation, failure in entries.items():
        shards.setdefault(group(computation), {})[computation] = failure
    for name, shard in shards.items():
        storage.write_text(
            directory / f"{name}.yaml",
            yaml.dump(
                {key: value.model_dump() for key, value in sorted(shard.items())},
                Dumper=yaml.CSafeDumper,
                sort_keys=False,
                allow_unicode=True,
            ),
        )
    for path in directory.glob("*.yaml"):
        if path.stem not in shards:
            path.unlink()


def blocked(entries: Failures, computation: str, lattice: Lattice) -> bool:
    entry = entries.get(computation)
    return entry is not None and entry.disposition == "open" and entry.attempts[-1].hash == exceeded.input_hash(computation, lattice)


def attempt(computation: str, lattice: Lattice, reason: str, stderr: str, seconds: float) -> Attempt:
    """The evidence of one failed run of a computation, with the run and the revisions that the environment names."""
    assert lattice.gram_tensor is not None, (computation, lattice)
    return Attempt(
        hash=exceeded.input_hash(computation, lattice),
        gram_tensor=[[int(value) if value.denominator == 1 else str(value) for value in row] for row in lattice.gram_tensor],
        reason=reason,
        stderr=stderr,
        seconds=seconds,
        recorded_at=datetime.now(UTC),
        run_url=os.environ.get("LATTICEDB_RUN_URL"),
        database_revision=os.environ.get("LATTICEDB_REVISION"),
        research_revision=os.environ.get("LATTICEDB_RESEARCH_REVISION"),
    )


def record(root: Path, computation: str, lattice: Lattice, reason: str, stderr: str, seconds: float) -> Failure:
    """Append evidence and quarantine this input immediately, before continuing the queue."""
    entries = load(root)
    failed = attempt(computation, lattice, reason, stderr, seconds)
    entry = entries.get(computation)
    if entry is None:
        entry = Failure(disposition="open", attempts=[failed])
    else:
        entry = Failure(disposition="open", attempts=[*entry.attempts, failed], notes=entry.notes)
    entries[computation] = entry
    save(root, entries)
    return entry


def retry(root: Path, computation: str, note: str) -> None:
    """Release one computation after recording the triage decision; retain its history."""
    assert note.strip(), "Record the repair or reason for retrying this computation."
    entries = load(root)
    entry = entries[computation]
    assert entry.disposition == "open", (computation, entry.disposition)
    interruptions = exceeded.load(root)
    interruption = interruptions.get(computation)
    if interruption is not None and interruption.hash == entry.attempts[-1].hash:
        del interruptions[computation]
    exceeded.save(root, interruptions)
    entries[computation] = Failure(disposition="retry", attempts=entry.attempts, notes=[*entry.notes, f"{datetime.now(UTC).isoformat()}: {note}"])
    save(root, entries)


def resolve(root: Path, computation: str, lattice: Lattice) -> None:
    """A completed retry resolves its matching failure while preserving the evidence."""
    entries = load(root)
    entry = entries[computation]
    if entry.attempts[-1].hash == exceeded.input_hash(computation, lattice):
        entries[computation] = Failure(disposition="resolved", attempts=entry.attempts, notes=entry.notes)
        save(root, entries)


def unrecorded(entries: Failures, lattices: Mapping[str, Lattice], interruptions: exceeded.Interruptions) -> Iterator[tuple[str, Lattice, exceeded.Interruption]]:
    """The interruptions on the present input of `lattices` that need triage and have no recorded attempt."""
    for computation, interruption in interruptions.items():
        lattice = lattices.get(computation.split(" ", 1)[0])
        if lattice is None or lattice.gram_tensor is None or interruption.hash != exceeded.input_hash(computation, lattice):
            continue
        if interruption.seconds < exceeded.WINDOW_SECONDS and not interruption.lost:
            continue
        entry = entries.get(computation)
        if entry is None or entry.attempts[-1].hash != interruption.hash:
            yield computation, lattice, interruption


def recover(root: Path, lattices: dict[str, Lattice], interruptions: exceeded.Interruptions) -> Failures:
    """Promote prior full-window timeouts and lost workers into the manual queue."""
    entries = load(root)
    for computation, lattice, interruption in unrecorded(dict(entries), lattices, interruptions):
        entries[computation] = record(root, computation, lattice, f"{exceeded.reason(interruption)} (recovered from exceeded.yaml)", "", interruption.seconds)
    return entries
