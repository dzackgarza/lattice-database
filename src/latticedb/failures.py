"""Durable manual triage of failed certification computations and their retries."""

from __future__ import annotations

import os
from collections.abc import Iterator, Mapping
from datetime import UTC, datetime
from typing import Literal

from pydantic import Field

from latticedb import certificates, exceeded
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
