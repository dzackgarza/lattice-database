"""Records of the store in the form of their documents: cards, certificates, triage and interruptions."""

from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence
from datetime import UTC
from hashlib import sha256
from pathlib import Path
from typing import cast

from psycopg import Connection, Cursor
from psycopg.rows import dict_row

from latticedb import certificates, corpus, exceeded, failures
from latticedb.card_serialization import KEYS, MORPHISM_KEYS, gram_tensor
from latticedb.model import Yaml
from latticedb.store import values
from latticedb.sum_family import Sums

SCHEMA = Path(__file__).with_name("schema.sql")

GROUP = "arithmetic-group."
"""The start of the field name of a value that the record of an arithmetic subgroup states: `arithmetic-group.<slug>.<field>`."""


BLOCKS = (
    "form",
    "integral",
    "automorphisms",
    "definite",
    "indefinite",
    "root_span",
    "root_sublattice",
    "hyperbolic",
)
"""The keys of a card whose value is a map of stored fields."""

FIELDS = (
    "signature",
    "determinant",
    "definiteness",
    "dual_gram_tensor",
    "orthogonal_group",
    "arithmetic_groups",
)
"""The keys of a card that are one stored field each."""

type Card = Mapping[str, Yaml]
type Row = tuple[object, ...]

LATTICE = "tag, name, latex, aliases, families, rank, gram, gram_digest, origin"
RESULT = "tag, field, content, matrices, digest, provenance"
LISTS = {
    "relation": "tag, position, related, sentence",
    "reference": "tag, position, citation, url",
    "morphism": "source, position, target, name, description, matrix, scale, row_subdivisions, column_subdivisions",
}
"""The tables that hold the entries of a list of a card, with their columns."""


def lattice_row(card: Card, origin: str | None) -> Row:
    """The row of `lattice` that a card states."""
    gram = card.get("gram_tensor")
    return (
        card["tag"],
        card["name"],
        card["latex"],
        card.get("aliases", []),
        card.get("families", []),
        card.get("rank"),
        None if gram is None else values.matrix_bytes(gram),
        None
        if gram is None
        else sha256(corpus.gram_key(gram_tensor(gram)).encode()).digest(),
        origin,
    )


def _entries(card: Card, key: str) -> Iterable[tuple[int, dict[str, Yaml]]]:
    return enumerate(cast("list[dict[str, Yaml]]", card.get(key) or []))


def list_rows(card: Card) -> dict[str, list[Row]]:
    """The rows of each table of `LISTS` that a card states."""
    tag = card["tag"]
    return {
        "relation": [
            (tag, position, link["tag"], link["relation"])
            for position, link in _entries(card, "related")
        ],
        "reference": [
            (tag, position, source["citation"], source.get("url"))
            for position, source in _entries(card, "references")
        ],
        "morphism": [
            (
                tag,
                position,
                morphism["target"],
                morphism["name"],
                morphism.get("description"),
                values.matrix_bytes(morphism["matrix"]),
                morphism.get("scale"),
                morphism.get("row_subdivisions", []),
                morphism.get("column_subdivisions", []),
            )
            for position, morphism in _entries(card, "morphisms")
        ],
    }


def stored_fields(card: Card) -> dict[str, Yaml]:
    """The value of each stored field of a card, by the name of the field."""
    found: dict[str, Yaml] = {name: card[name] for name in FIELDS if name in card}
    for block in BLOCKS:
        held = cast("dict[str, Yaml]", card.get(block) or {})
        found.update({f"{block}.{name}": value for name, value in held.items()})
    return found


def unknown(card: Card) -> list[str]:
    """The parts of a card that no column holds."""
    return [
        *(key for key in card if key not in KEYS),
        *(
            f"{key} of morphism {position}"
            for position, morphism in _entries(card, "morphisms")
            for key in morphism
            if key not in MORPHISM_KEYS
        ),
    ]


def _identifier(connection: Connection, table: str, column: str, text: str) -> int:
    """The identifier of a text that `table` holds once; the text is added where it is new."""
    query = f"SELECT id FROM {table} WHERE {column} = %s"
    held = connection.execute(query, [text]).fetchone()
    if held is None:
        connection.execute(
            f"INSERT INTO {table} ({column}) VALUES (%s) ON CONFLICT DO NOTHING", [text]
        )
        held = connection.execute(query, [text]).fetchone()
    assert held is not None
    return held[0]


def field_id(connection: Connection, name: str) -> int:
    """The identifier of the name of a computation without its tag."""
    return _identifier(connection, "field", "name", name)


def trace_id(connection: Connection, content: str) -> int:
    """The identifier of the standard error of a failed attempt."""
    return _identifier(connection, "trace", "content", content)


def _insert(
    connection: Connection, table: str, columns: str, rows: Sequence[Row]
) -> None:
    marks = ", ".join(["%s"] * len(columns.split(", ")))
    connection.cursor().executemany(
        f"INSERT INTO {table} ({columns}) VALUES ({marks})", rows
    )


def add(connection: Connection, card: Card, origin: str | None) -> None:
    """Add the record that `card` states, without certificates, unless the store holds a record of its tag."""
    row = lattice_row(card, origin)
    marks = ", ".join(["%s"] * len(row))
    added = connection.execute(
        f"INSERT INTO lattice ({LATTICE}) VALUES ({marks}) ON CONFLICT (tag) DO NOTHING",
        row,
    )
    if added.rowcount:
        apart = {*BLOCKS, *FIELDS, "related", "references", "morphisms"}
        change(connection, {key: card[key] for key in card if key not in apart}, card)


def change(
    connection: Connection,
    before: Card,
    after: Card,
    digests: Mapping[str, str] | None = None,
    by: str = "",
    groups: Card | None = None,
) -> None:
    """Store what `after` states otherwise than `before`, and the certificates `digests` that the program `by` gives.

    `groups` holds computed values of arithmetic subgroups by the names of their fields.

    `before` is the state that the author of `after` read. A field on which the two agree is left as the store
    holds it, so a value that another transaction stored in between stays. A changed value keeps an older
    certificate, whose digest it no longer matches, until a computation certifies the value again.
    """
    tag = after["tag"]
    was, now = lattice_row(before, None), lattice_row(after, None)
    if was != now:
        columns = LATTICE.split(", ")[:-1]
        connection.execute(
            f"UPDATE lattice SET ({', '.join(columns)}) = ({', '.join(['%s'] * len(columns))}) WHERE tag = %s",
            [*now[:-1], tag],
        )
    held, stated = list_rows(before), list_rows(after)
    for table, columns in LISTS.items():
        if held[table] != stated[table]:
            key = columns.split(", ")[0]
            connection.execute(f"DELETE FROM {table} WHERE {key} = %s", [tag])
            _insert(connection, table, columns, stated[table])
    old, new = stored_fields(before), {**stored_fields(after), **(groups or {})}
    certified = digests or {}
    connection.execute(
        "DELETE FROM result USING field WHERE field.id = result.field AND tag = %s AND name = ANY(%s)",
        [tag, list(old.keys() - new.keys())],
    )
    for name in new.keys() | certified.keys():
        if name not in certified and name in old and old[name] == new[name]:
            continue
        content, matrices = values.pack(new[name]) if name in new else (None, None)
        digest = certified.get(name)
        connection.execute(
            f"""INSERT INTO result ({RESULT}) VALUES (%s, %s, %s, %s, %s, %s) ON CONFLICT (tag, field) DO UPDATE SET
                content = excluded.content, matrices = excluded.matrices,
                digest = coalesce(excluded.digest, result.digest), provenance = coalesce(excluded.provenance, result.provenance)""",
            [
                tag,
                field_id(connection, name),
                content,
                matrices,
                None if digest is None else bytes.fromhex(digest),
                None
                if digest is None
                else _identifier(connection, "provenance", "statement", by),
            ],
        )


def sum_families(connection: Connection, root: Path) -> tuple[Sums, ...]:
    """The families of orthogonal sums that the files under `root` state, with the tensors of their blocks from the store."""
    records = [
        entry.value
        for entry in corpus.sum_records(
            sorted((root / corpus.LATTICE_FAMILIES).glob("*.md"))
        )
    ]
    blocks = sorted({tag for record in records for tag in record.blocks})
    grams = {
        row["tag"]: gram_tensor(values.matrix_rows(row["gram"]))
        for row in _rows(
            connection,
            "SELECT tag, gram FROM lattice WHERE tag = ANY(%s) AND gram IS NOT NULL",
            blocks,
        )
    }
    return tuple(
        Sums(record, tuple(grams[tag] for tag in record.blocks)) for record in records
    )


def create(connection: Connection) -> None:
    """Create the empty tables."""
    connection.execute(SCHEMA.read_bytes())


def _rows(connection: Connection, query: str, tags: Sequence[str]) -> Cursor[dict]:
    return connection.cursor(row_factory=dict_row).execute(query, [list(tags)])


def selected_tags(
    connection: Connection, tags: Sequence[str] | None, shard: tuple[int, int]
) -> list[str]:
    """Select physical records. Only None denotes every tag. tag_hash uses an unsigned 64-bit prefix."""
    index, count = shard
    if not 0 <= index < count:
        raise ValueError(f"invalid shard {index}/{count}")
    return [
        tag
        for (tag,) in connection.execute(
            """WITH candidates AS (
                SELECT tag, ('x' || left(encode(sha256(convert_to(tag, 'UTF8')), 'hex'), 16))::bit(64)::bigint AS prefix
                FROM lattice WHERE %(tags)s::text[] IS NULL OR tag = ANY(%(tags)s)
            )
            SELECT tag FROM candidates
            WHERE %(count)s = 1 OR mod(
                CASE WHEN prefix < 0 THEN prefix + 18446744073709551616 ELSE prefix END,
                %(count)s
            ) = %(index)s ORDER BY tag""",
            {
                "tags": None if tags is None else list(tags),
                "count": count,
                "index": index,
            },
        )
    ]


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


def group_values(
    connection: Connection, tags: Sequence[str]
) -> dict[str, dict[str, Yaml]]:
    """The computed values of each arithmetic subgroup of the lattices `tags`, by the slug of its record."""
    held: dict[str, dict[str, Yaml]] = {}
    query = f"SELECT field.name AS field, content, matrices FROM result JOIN field ON field.id = result.field WHERE tag = ANY(%s) AND starts_with(field.name, '{GROUP}') AND content IS NOT NULL"
    for row in _rows(connection, query, tags):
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


def triage(connection: Connection, tags: Sequence[str]) -> failures.Failures:
    """Every computation on `tags` that failed, with its attempts in the order in which they were recorded."""
    attempts: dict[str, list[failures.Attempt]] = {}
    query = """SELECT tag || ' ' || name AS computation, input, gram, reason, content, seconds, recorded_at, run_url, database_revision, research_revision
        FROM attempt JOIN field ON field.id = attempt.field JOIN trace ON trace.id = attempt.trace WHERE tag = ANY(%s) ORDER BY attempt.id"""
    for row in _rows(connection, query, tags):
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
    found = _rows(
        connection,
        "SELECT tag || ' ' || name AS computation, disposition, notes FROM computation JOIN field ON field.id = computation.field WHERE tag = ANY(%s)",
        tags,
    )
    return {
        row["computation"]: failures.Failure(
            disposition=row["disposition"],
            attempts=attempts[row["computation"]],
            notes=row["notes"],
        )
        for row in found
    }


def interruptions(
    connection: Connection, tags: Sequence[str]
) -> exceeded.Interruptions:
    """Every attempt on `tags` that a job ended before it finished and that is not yet triaged."""
    query = "SELECT tag || ' ' || name AS computation, input, seconds, lost, killed_by, peak_bytes, limit_bytes FROM attempt JOIN field ON field.id = attempt.field WHERE tag = ANY(%s) AND reason IS NULL"
    return {
        row["computation"]: exceeded.Interruption(
            hash=row["input"].hex(),
            seconds=int(row["seconds"]),
            lost=row["lost"],
            killed_by=row["killed_by"],
            peak_bytes=row["peak_bytes"],
            limit_bytes=row["limit_bytes"],
        )
        for row in _rows(connection, query, tags)
    }
