"""Indexed reads, allocation of permanent tags and triage on PostgreSQL."""

from __future__ import annotations

from collections.abc import Sequence
from datetime import UTC, datetime
from hashlib import sha256
from pathlib import Path

from psycopg import Connection

from latticedb import corpus
from latticedb.card_serialization import gram_tensor
from latticedb.model import GramTensor, Lattice
from latticedb.store import documents
from latticedb.store.documents import Card
from latticedb.sum_family import Sums, tag_at, tag_number


def owner(
    connection: Connection, families: Sequence[Sums], gram: GramTensor
) -> str | None:
    """The tag of this ordered tensor, including the sums without a stored row."""
    digest = sha256(corpus.gram_key(gram).encode()).digest()
    row = connection.execute(
        "SELECT tag FROM lattice WHERE gram_digest = %s", [digest]
    ).fetchone()
    if row:
        return row[0]
    for family in families:
        member = family.of_gram(gram)
        if member is not None and (tag := family.tag(member)) is not None:
            return tag
    return None


def read(connection: Connection, root: Path, tag: str) -> tuple[Card, str]:
    """Look up one record, with its note from the same checkout as the families."""
    card = documents.cards(connection, [tag]).get(tag)
    if card is None:
        for family in documents.sum_families(connection, root):
            if (member := family.of_tag(tag)) is not None:
                return family.document(tag, member)
        raise KeyError(tag)
    return card, prose(root, tag, documents.origins(connection, [tag]).get(tag, ""))


def prose(root: Path, tag: str, origin: str) -> str:
    note = root / "notes" / f"{tag}.md"
    authored = note.read_text().removesuffix("\n") if note.exists() else ""
    return "\n\n".join(part for part in (authored, origin) if part)


def next_tag(connection: Connection, families: Sequence[Sums]) -> str:
    """Return the next address while holding the allocation lock in this transaction."""
    connection.execute(
        "SELECT pg_advisory_xact_lock(hashtextextended('latticedb.allocate', 0))"
    )
    highest = connection.execute(
        """SELECT tag FROM (SELECT tag FROM lattice UNION ALL SELECT tag FROM retired) AS reserved
           ORDER BY length(tag) DESC, tag DESC LIMIT 1"""
    ).fetchone()
    reserved = (
        tag_number(first) + length - 1
        for family in families
        for first, length in family.record.tags or ()
    )
    return tag_at(
        max(max(reserved, default=0), tag_number(highest[0]) if highest else 0) + 1
    )


def allocate(
    connection: Connection, root: Path, fields: Card, origin: str | None = None
) -> str:
    """Serialize permanent tag allocation, including the reservations of retired tags and families."""
    with connection.transaction():
        connection.execute(
            "SELECT pg_advisory_xact_lock(hashtextextended('latticedb.allocate', 0))"
        )
        families = documents.sum_families(connection, root)
        if fields.get("gram_tensor") is not None:
            taken = owner(connection, families, gram_tensor(fields["gram_tensor"]))
            if taken is not None:
                raise ValueError(f"{taken} already states this ordered Gram tensor")
        tag = fields.get("tag")
        if tag is None:
            tag = next_tag(connection, families)
        if not isinstance(tag, str) or tag_at(tag_number(tag)) != tag:
            raise ValueError(f"invalid tag {tag}")
        if (
            any(family.of_tag(tag) is not None for family in families)
            or connection.execute(
                "SELECT 1 FROM retired WHERE tag = %s UNION ALL SELECT 1 FROM lattice WHERE tag = %s",
                [tag, tag],
            ).fetchone()
        ):
            raise ValueError(f"{tag} is reserved")
        card = {**fields, "tag": tag}
        Lattice.model_validate(card)
        if unexpected := documents.unknown(card):
            raise ValueError(", ".join(unexpected))
        documents.add(connection, card, origin)
        return tag


def retry(connection: Connection, tag: str, field: str, note: str) -> None:
    """Release one open computation while retaining every previous failed attempt."""
    if not note.strip():
        raise ValueError("Record the repair or reason for retrying this computation.")
    with connection.transaction():
        name = f"{tag} {field}"
        if not connection.execute(
            "SELECT pg_try_advisory_xact_lock(hashtextextended(%s, 0))", [name]
        ).fetchone()[0]:
            raise ValueError(f"{name} is running")
        row = connection.execute(
            """UPDATE computation c SET disposition = 'retry', notes = array_append(notes, %s)
               FROM field f WHERE c.field = f.id AND c.tag = %s AND f.name = %s AND disposition = 'open'
               RETURNING c.field""",
            [f"{datetime.now(UTC).isoformat()}: {note}", tag, field],
        ).fetchone()
        if not row:
            raise ValueError(f"{name} has no open failure")
        connection.execute(
            """DELETE FROM attempt WHERE tag = %s AND field = %s AND reason IS NULL AND input = (
                SELECT input FROM attempt WHERE tag = %s AND field = %s AND reason IS NOT NULL ORDER BY id DESC LIMIT 1
            )""",
            [tag, row[0], tag, row[0]],
        )


def identify(connection: Connection, root: Path, tag: str, rows: list) -> str:
    """Attach a newly established tensor or join an unidentified record to its permanent owner."""
    from latticedb.seed import merge_fields

    with connection.transaction():
        connection.execute(
            "SELECT pg_advisory_xact_lock(hashtextextended('latticedb.allocate', 0))"
        )
        row = connection.execute(
            "SELECT gram FROM lattice WHERE tag = %s FOR UPDATE", [tag]
        ).fetchone()
        if row is None:
            raise KeyError(tag)
        if row[0] is not None:
            raise ValueError(f"{tag} already has a tensor")
        gram = gram_tensor(rows)
        families = documents.sum_families(connection, root)
        kept = owner(connection, families, gram)
        fields = documents.cards(connection, [tag])[tag]
        stated = {**fields, "gram_tensor": rows}
        Lattice.model_validate(stated)
        if kept is None:
            documents.change(connection, fields, stated)
            return tag
        if fields.get("certifications"):
            raise ValueError(f"{tag} has certificates without a tensor")
        if connection.execute(
            "SELECT 1 FROM attempt WHERE tag = %s UNION ALL SELECT 1 FROM computation WHERE tag = %s",
            [tag, tag],
        ).fetchone():
            raise ValueError(f"{tag} has attempts without a tensor")
        before = locked(connection, root, kept)
        joined = dict(before)
        merge_fields(joined, stated, tag)
        aliases = [
            *before.get("aliases", []),
            fields["name"],
            *fields.get("aliases", []),
        ]
        joined["aliases"] = list(
            dict.fromkeys(value for value in aliases if value != before["name"])
        )
        Lattice.model_validate(joined)
        documents.change(connection, before, joined)
        connection.execute(
            "UPDATE relation SET related = %s WHERE related = %s", [kept, tag]
        )
        connection.execute(
            "UPDATE morphism SET target = %s WHERE target = %s", [kept, tag]
        )
        connection.execute("DELETE FROM relation WHERE tag = %s", [tag])
        connection.execute("DELETE FROM morphism WHERE source = %s", [tag])
        connection.execute("DELETE FROM reference WHERE tag = %s", [tag])
        connection.execute("DELETE FROM result WHERE tag = %s", [tag])
        connection.execute(
            """UPDATE lattice AS kept SET origin = concat_ws(E'\\n\\n', nullif(kept.origin, ''), other.origin)
                          FROM lattice AS other WHERE kept.tag = %s AND other.tag = %s AND other.origin IS NOT NULL""",
            [kept, tag],
        )
        connection.execute(
            "UPDATE retired SET replaced_by = %s WHERE replaced_by = %s", [kept, tag]
        )
        connection.execute("DELETE FROM lattice WHERE tag = %s", [tag])
        connection.execute(
            "INSERT INTO retired(tag, reason, replaced_by) VALUES (%s, %s, %s)",
            [tag, fields["name"], kept],
        )
        return kept


def cite(
    connection: Connection,
    root: Path,
    tag: str,
    field: str,
    value,
    reference: dict[str, str],
) -> None:
    """Record a published field, its citation and its provenance together."""
    from latticedb import certificates, genus

    with connection.transaction():
        card = locked(connection, root, tag)
        block, _ = genus.stored_in(field, card.get("definiteness"))
        key = f"{block}.{field}"
        held = dict(card.get(block) or {})
        if held.get(field) not in (None, value):
            raise ValueError(
                f"{tag}: {key} is {held[field]}, the source proves {value}"
            )
        references = list(card.get("references") or [])
        if reference not in references:
            references.append(reference)
        after = {**card, block: {**held, field: value}, "references": references}
        lattice = Lattice.model_validate(after)
        computation = genus.name(tag, field, lattice.definiteness)
        digest = certificates.certification_hash(
            computation, lattice, genus.certified_value(field, value, lattice)
        )
        if lattice.certifications.get(key, digest) != digest:
            raise ValueError(f"{tag}: {key} contradicts the certificate")
        documents.change(connection, card, after, {key: digest}, reference["citation"])


def attach(
    connection: Connection, root: Path, fields: dict, origin: str
) -> tuple[str, bool]:
    """Seed a source row or add its statements to the existing presentation."""
    from latticedb import seed

    with connection.transaction():
        connection.execute(
            "SELECT pg_advisory_xact_lock(hashtextextended('latticedb.allocate', 0))"
        )
        gram = fields.get("gram_tensor")
        tag = (
            owner(
                connection, documents.sum_families(connection, root), gram_tensor(gram)
            )
            if gram is not None
            else None
        )
        if tag is None:
            return allocate(connection, root, fields, origin), True
        before = locked(connection, root, tag)
        after = dict(before)
        seed.merge_fields(after, fields, tag)
        Lattice.model_validate(after)
        documents.change(connection, before, after)
        if origin:
            connection.execute(
                """UPDATE lattice SET origin = concat_ws(E'\\n\\n', nullif(origin, ''), %s::text)
                   WHERE tag = %s AND strpos(coalesce(origin,''), %s) = 0""",
                [origin, tag, origin],
            )
        return tag, False


def locked(connection: Connection, root: Path, tag: str) -> Card:
    """Materialize a generated presentation on its first write, then read the locked row."""
    if not connection.execute(
        "SELECT tag FROM lattice WHERE tag = %s FOR UPDATE", [tag]
    ).fetchone():
        generated, prose = read(connection, root, tag)
        documents.add(connection, generated, prose)
        connection.execute("SELECT tag FROM lattice WHERE tag = %s FOR UPDATE", [tag])
    return documents.cards(connection, [tag])[tag]


def author(connection: Connection, root: Path, fields: Card, prose: str) -> str:
    """Allocate a record and keep the authored prose in the checkout."""
    with connection.transaction():
        tag = allocate(connection, root, fields)
        if prose:
            notes = root / "notes"
            notes.mkdir(exist_ok=True)
            with (notes / f"{tag}.md").open("x") as note:
                note.write(prose.rstrip() + "\n")
        return tag
