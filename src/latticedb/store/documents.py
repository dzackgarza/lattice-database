"""Records of the store in the form of their documents: cards, certificates, triage and interruptions."""

from __future__ import annotations

from collections.abc import Sequence
from datetime import UTC
from pathlib import Path

from psycopg import Connection, Cursor
from psycopg.rows import dict_row

from latticedb import certificates, exceeded, failures
from latticedb.card_serialization import KEYS
from latticedb.model import Yaml
from latticedb.store import values

SCHEMA = Path(__file__).with_name("schema.sql")

GROUP = "arithmetic-group."
"""The start of the field name of a value that the record of an arithmetic subgroup states: `arithmetic-group.<slug>.<field>`."""


def create(connection: Connection) -> None:
    """Create the empty tables."""
    connection.execute(SCHEMA.read_bytes())


def _rows(connection: Connection, query: str, tags: Sequence[str]) -> Cursor[dict]:
    return connection.cursor(row_factory=dict_row).execute(query, [list(tags)])


def cards(connection: Connection, tags: Sequence[str]) -> dict[str, dict[str, Yaml]]:
    """The front matter of the cards of `tags`, in the order of `tags`; a tag without a record is left out.

    A list that a card may leave out is left out when it is empty.
    """
    held: dict[str, dict[str, Yaml]] = {}
    for row in _rows(
        connection,
        "SELECT tag, name, latex, aliases, families, rank, gram FROM lattice WHERE tag = ANY(%s)",
        tags,
    ):
        held[row["tag"]] = {
            "tag": row["tag"],
            "name": row["name"],
            "latex": row["latex"],
            "aliases": row["aliases"],
            "families": row["families"],
            "rank": row["rank"],
            "gram_tensor": None
            if row["gram"] is None
            else values.matrix_rows(row["gram"]),
        }
    found = _rows(
        connection,
        'SELECT tag, field.name AS field, content, matrices, digest FROM result JOIN field ON field.id = result.field WHERE tag = ANY(%s) ORDER BY tag, field.name COLLATE "C"',
        tags,
    )
    for row in found:
        card = held[row["tag"]]
        if row["digest"] is not None:
            card.setdefault("certifications", {})[row["field"]] = row["digest"].hex()
        if row["content"] is None or row["field"].startswith(GROUP):
            continue
        block, dot, name = row["field"].partition(".")
        value = values.unpack(row["content"], row["matrices"])
        if dot:
            card.setdefault(block, {})[name] = value
        else:
            card[block] = value
    for row in _rows(
        connection,
        "SELECT tag, related, sentence FROM relation WHERE tag = ANY(%s) ORDER BY tag, position",
        tags,
    ):
        held[row["tag"]].setdefault("related", []).append(
            {"tag": row["related"], "relation": row["sentence"]}
        )
    for row in _rows(
        connection,
        "SELECT tag, citation, url FROM reference WHERE tag = ANY(%s) ORDER BY tag, position",
        tags,
    ):
        entry = {"citation": row["citation"]}
        held[row["tag"]].setdefault("references", []).append(
            entry if row["url"] is None else {**entry, "url": row["url"]}
        )
    for row in _rows(
        connection,
        "SELECT * FROM morphism WHERE source = ANY(%s) ORDER BY source, position",
        tags,
    ):
        morphism = {
            "target": row["target"],
            "name": row["name"],
            "description": row["description"],
            "matrix": values.matrix_rows(row["matrix"]),
            "scale": None if row["scale"] is None else int(row["scale"]),
            "row_subdivisions": row["row_subdivisions"],
            "column_subdivisions": row["column_subdivisions"],
        }
        held[row["source"]].setdefault("morphisms", []).append(
            {key: value for key, value in morphism.items() if value not in (None, [])}
        )
    return {
        tag: {
            key: held[tag][key] for key in KEYS if held[tag].get(key) not in (None, [])
        }
        for tag in tags
        if tag in held
    }


def origins(connection: Connection, tags: Sequence[str]) -> dict[str, str]:
    """The sentences that a generator wrote on the source of each tensor, where there are any."""
    return {
        row["tag"]: row["origin"]
        for row in _rows(
            connection,
            "SELECT tag, origin FROM lattice WHERE tag = ANY(%s) AND origin IS NOT NULL",
            tags,
        )
    }


def group_values(connection: Connection) -> dict[str, dict[str, Yaml]]:
    """The computed values of each arithmetic subgroup, by the slug of its record."""
    held: dict[str, dict[str, Yaml]] = {}
    query = "SELECT field.name AS field, content, matrices FROM result JOIN field ON field.id = result.field WHERE starts_with(field.name, %s) AND content IS NOT NULL"
    for row in connection.cursor(row_factory=dict_row).execute(query, [GROUP]):
        slug, name = row["field"].removeprefix(GROUP).rsplit(".", 1)
        held.setdefault(slug, {})[name] = values.unpack(row["content"], row["matrices"])
    return held


def ledger(connection: Connection, tags: Sequence[str]) -> certificates.Certificates:
    """The certificates of the records `tags`."""
    query = "SELECT tag || ' ' || field.name AS computation, digest, statement FROM result JOIN field ON field.id = result.field JOIN provenance ON provenance.id = result.provenance WHERE tag = ANY(%s)"
    return {
        row["computation"]: certificates.Certificate(
            hash=row["digest"].hex(), by=row["statement"]
        )
        for row in _rows(connection, query, tags)
    }


def triage(connection: Connection) -> failures.Failures:
    """Every computation that failed, with its attempts in the order in which they were recorded."""
    cursor = connection.cursor(row_factory=dict_row)
    attempts: dict[str, list[failures.Attempt]] = {}
    query = """SELECT tag || ' ' || name AS computation, input, gram, reason, content, seconds, recorded_at, run_url, database_revision, research_revision
        FROM attempt JOIN field ON field.id = attempt.field JOIN trace ON trace.id = attempt.trace ORDER BY attempt.id"""
    for row in cursor.execute(query):
        attempt = failures.Attempt(
            hash=row["input"].hex(),
            gram_tensor=values.matrix_rows(row["gram"]),
            reason=row["reason"],
            stderr=row["content"],
            seconds=row["seconds"],
            recorded_at=row["recorded_at"].astimezone(UTC),
            run_url=row["run_url"],
            database_revision=row["database_revision"],
            research_revision=row["research_revision"],
        )
        attempts.setdefault(row["computation"], []).append(attempt)
    found = cursor.execute(
        "SELECT tag || ' ' || name AS computation, disposition, notes FROM computation JOIN field ON field.id = computation.field"
    )
    return {
        row["computation"]: failures.Failure(
            disposition=row["disposition"],
            attempts=attempts[row["computation"]],
            notes=row["notes"],
        )
        for row in found
    }


def interruptions(connection: Connection) -> exceeded.Interruptions:
    """Every attempt that a job ended before it finished and that is not yet triaged."""
    query = "SELECT tag || ' ' || name AS computation, input, seconds, lost, killed_by, peak_bytes, limit_bytes FROM attempt JOIN field ON field.id = attempt.field WHERE reason IS NULL"
    return {
        row["computation"]: exceeded.Interruption(
            hash=row["input"].hex(),
            seconds=int(row["seconds"]),
            lost=row["lost"],
            killed_by=row["killed_by"],
            peak_bytes=row["peak_bytes"],
            limit_bytes=row["limit_bytes"],
        )
        for row in connection.cursor(row_factory=dict_row).execute(query)
    }
