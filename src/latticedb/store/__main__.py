"""Import, compare and use a PostgreSQL lattice database identified by the libpq environment."""

from __future__ import annotations

import json
import os
import time
from functools import partial
from pathlib import Path

import psycopg
from cyclopts import App

from latticedb.card_serialization import gram_tensor, record_text
from latticedb.store import documents, files, records
from latticedb.store.snapshot import Snapshot

app = App(name="latticedb-store")


@app.command
def initialize() -> None:
    """Create the tables in an empty database."""
    with psycopg.connect() as connection:
        documents.create(connection)


@app.command
def ingest(source: Path, destination: Path) -> None:
    """Import an immutable source checkout and write its notes to a separate directory."""
    destination.mkdir(parents=True, exist_ok=True)
    if (destination / files.NOTES).exists():
        raise FileExistsError(destination / files.NOTES)
    with psycopg.connect() as connection:
        notes = files.load(connection, source)
        files.write_notes(destination, notes)
    print(f"Imported records and wrote {len(notes)} notes")


@app.command
def compare(source: Path, destination: Path, *, root: Path = Path()) -> None:
    """Export one snapshot and compare it with the immutable checkout used for the import."""
    files.export(partial(psycopg.connect, ""), root / files.NOTES, destination)
    discrepancies = files.differences(source, destination)
    if discrepancies:
        raise SystemExit("\n".join(discrepancies))
    print("Every record and ledger entry agrees")


@app.command
def card(tag: str, *, root: Path = Path()) -> None:
    """Export one readable lattice, including its citations and prose."""
    with psycopg.connect() as connection:
        connection.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY")
        data, prose = records.read(connection, root, tag)
        print(record_text(dict(data), prose), end="")


@app.command
def tensor(gram: str, *, root: Path = Path()) -> None:
    """Return the permanent tag of the ordered tensor given by JSON rows."""
    with psycopg.connect() as connection:
        snapshot = Snapshot(connection, root)
        tag = records.owner(connection, snapshot.sums, gram_tensor(json.loads(gram)))
        if tag is None:
            raise SystemExit("No record states this ordered tensor")
        print(tag)


@app.command
def certification_failures() -> None:
    """Show the triage ledger and every previous attempt."""
    with psycopg.connect() as connection:
        connection.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY")
        tags = [
            tag
            for (tag,) in connection.execute(
                "SELECT DISTINCT tag FROM computation ORDER BY tag"
            )
        ]
        failed = documents.triage(connection, tags)
        print(
            json.dumps(
                {key: entry.model_dump(mode="json") for key, entry in failed.items()},
                indent=2,
            )
        )


@app.command
def retry_computation(tag: str, computation: str, *, note: str) -> None:
    """Record the reason for releasing an open computation."""
    with psycopg.connect() as connection:
        records.retry(connection, tag, computation, note)


def partition(shard: str) -> tuple[int, int]:
    index, count = map(int, shard.split("/"))
    if not 0 <= index < count:
        raise ValueError(f"shard {shard} names no shard of {count}")
    return index, count


@app.command
def certify(
    *,
    minutes: int,
    tag: tuple[str, ...] = (),
    workers: int = os.cpu_count() or 1,
    shard: str = "0/1",
    phase: str = "all",
    field: tuple[str, ...] = (),
    root: Path = Path(),
) -> None:
    """Compute and commit certified results to the database."""
    from latticedb.store.certify import certify as compute

    searches = {"all": None, "searches": True, "fields": False}
    if phase not in searches:
        raise ValueError(f"unknown certification phase {phase}")
    compute(
        "",
        root,
        tag,
        time.time() + 60 * minutes,
        workers,
        partition(shard),
        searches[phase],
        field,
    )


@app.command
def verify(*, shard: str, root: Path = Path()) -> None:
    """Run the structural checks on one shard and its closure."""
    with psycopg.connect() as connection:
        count, problems = Snapshot(connection, root).verify(partition(shard))
    if problems:
        raise SystemExit("\n".join(problems))
    print(f"{count} lattice cards structurally verified")


@app.command
def build(target: Path, *, root: Path = Path()) -> None:
    """Publish one consistent snapshot into a new directory."""
    from latticedb.store import pages

    with psycopg.connect() as connection:
        count = pages.build(Snapshot(connection, root), target)
    print(f"{count} lattices -> {target}")


@app.command
def new(
    *,
    gram: str,
    name: str,
    latex: str,
    alias: tuple[str, ...] = (),
    family: tuple[str, ...] = (),
    reference: tuple[str, ...] = (),
    prose: str = "",
    root: Path = Path(),
) -> None:
    """Allocate an address and write its authored note."""
    fields = {
        "name": name,
        "latex": latex,
        "gram_tensor": json.loads(gram),
        "aliases": list(alias),
        "families": list(family),
        "references": [{"citation": citation} for citation in reference],
    }
    with psycopg.connect() as connection:
        print(records.author(connection, root, fields, prose))


@app.command
def next_tag(*, root: Path = Path()) -> None:
    """Show the next unreserved address."""
    with psycopg.connect() as connection:
        print(records.next_tag(connection, documents.sum_families(connection, root)))


@app.command
def deduplicate(tag: str, *, gram: str, root: Path = Path()) -> None:
    """Set a previously unknown Gram tensor, joining its permanent record if one exists."""
    with psycopg.connect() as connection:
        kept = records.identify(connection, root, tag, json.loads(gram))
    if kept != tag:
        print(f"{tag} joins {kept}")
    print(f"{int(kept != tag)} records joined the earliest record of their Gram tensor")


@app.command
def seed(*, limit: int | None = None, root: Path = Path()) -> None:
    """Import the source intake in tag order."""
    from latticedb import corpus
    from latticedb.seed import card as source_card

    seeded = attached = missing = 0
    with psycopg.connect() as connection:
        for path in sorted((root / "lattices" / "source").glob("*.md"))[:limit]:
            fields, prose = source_card(corpus.front_matter(corpus.read_card(path)))
            _, created = records.attach(connection, root, fields, prose)
            seeded += created
            attached += not created
            missing += "gram_tensor" not in fields
    print(
        f"{seeded} lattice cards written; {attached} source rows joined the card that states their Gram tensor; {missing} source rows need a defining Gram tensor"
    )


@app.command
def regular_ternaries(*, root: Path = Path()) -> None:
    """Store each source assertion with the citation that establishes it."""
    from latticedb import regular_ternaries as tables

    written = 0
    entries = tables.entries()
    with psycopg.connect() as connection:
        for entry in entries:
            with connection.transaction():
                tag, created = records.attach(connection, root, *tables.record(entry))
                written += created
                for field, reference in entry.certified.items():
                    records.cite(connection, root, tag, field, entry.proved, reference)
    print(
        f"{written} lattice cards written; {len(entries)} table rows certified by citation"
    )


if __name__ == "__main__":
    app()
