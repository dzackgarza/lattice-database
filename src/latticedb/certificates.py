"""The digest and provenance of a completed lattice computation."""

from __future__ import annotations

import hashlib
import json
from collections.abc import Iterable
from pathlib import Path

from pydantic import Field

from latticedb.model import Lattice, Record

CERTIFICATES_DIR = "certificates"


class Certificate(Record):
    hash: str = Field(
        description="SHA-256 digest of the computation name, Gram tensor, and certified card value.",
    )
    by: str = Field(description="The program that carried out the computation, with its version, or the citation of the source that proves the value.")


Certificates = dict[str, Certificate]


GROUPS = 256
"""The number of certificate files; a multiple of every certification shard count."""


def tag_hash(tag: str) -> int:
    """The hash of a card tag that places it in a certificate group and a certification shard."""
    return int.from_bytes(hashlib.sha256(tag.encode()).digest()[:8], "big")


def group(tag: str) -> str:
    """The certificate file of the card `tag`."""
    return f"{tag_hash(tag) % GROUPS:02x}"


def load(root: Path, tags: Iterable[str] | None = None) -> Certificates:
    import psycopg
    from latticedb.store import documents

    with psycopg.connect() as connection:
        connection.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY")
        selected = list(tags) if tags is not None else documents.selected_tags(connection, None, (0, 1))
        return documents.ledger(connection, selected)


def digest(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def certification_hash(name: str, lattice: Lattice, value: object) -> str:
    """Commit to one computation name, Gram tensor, and stored result."""
    if lattice.gram_tensor is None:
        raise ValueError("a certification hash requires a stored Gram tensor")
    return digest(
        json.dumps(
            {
                "computation": name,
                "gram_tensor": [[str(entry) for entry in row] for row in lattice.gram_tensor],
                "result": value,
            },
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            default=str,
        )
    )


def is_certified(
    certificates: Certificates,
    name: str,
    cited_hash: str | None,
    expected_hash: str,
) -> bool:
    """Whether the card cites the exact completed certificate for its stored result."""
    certificate = certificates.get(name)
    return cited_hash == expected_hash and certificate is not None and certificate.hash == cited_hash


def is_pending(
    certificates: Certificates,
    name: str,
    cited_hash: str | None,
    expected_hash: str,
) -> bool:
    """Whether the card lacks a completed certificate for its stored result."""
    return not is_certified(certificates, name, cited_hash, expected_hash)
