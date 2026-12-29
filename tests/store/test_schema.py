"""The server itself refuses rows that contradict the identity of a record or of a certificate (#52)."""

from collections.abc import Callable
from hashlib import sha256

import psycopg
import pytest
from psycopg import Connection, errors

from latticedb.store import documents, values

A2 = [[2, 1], [1, 2]]
DIGEST = sha256(b"certificate").digest()


@pytest.fixture
def store(postgresql: Connection) -> Connection:
    """The empty tables with the record of A2, the field `integral.scale` and one provenance."""
    documents.create(postgresql)
    add_lattice(postgresql, "0003", A2)
    postgresql.execute("INSERT INTO field (name) VALUES ('integral.scale')")
    postgresql.execute("INSERT INTO provenance (statement) VALUES ('Sage')")
    postgresql.commit()
    return postgresql


def add_lattice(connection: Connection, tag: str, gram: list[list[int]] | None) -> None:
    key = None if gram is None else sha256(str(gram).encode()).digest()
    row = (
        tag,
        "A2",
        "A_2",
        [],
        ["ADE"],
        2,
        None if gram is None else values.matrix_bytes(gram),
        key,
    )
    connection.execute(
        "INSERT INTO lattice (tag, name, latex, aliases, families, rank, gram, gram_digest) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
        row,
    )


def add_result(
    connection: Connection,
    tag: str = "0003",
    content: str | None = "1",
    digest: bytes | None = DIGEST,
    provenance: int | None = 1,
) -> None:
    connection.execute(
        "INSERT INTO result (tag, field, content, digest, provenance) VALUES (%s, 1, %s, %s, %s)",
        (tag, content, digest, provenance),
    )


def add_attempt(connection: Connection, reason: str | None = None) -> None:
    connection.execute(
        "INSERT INTO attempt (tag, field, input, seconds, reason) VALUES ('0003', 1, %s, 0, %s)",
        (DIGEST, reason),
    )


@pytest.mark.parametrize(
    ("add", "refusal"),
    [
        (lambda store: add_lattice(store, "0004", A2), errors.UniqueViolation),
        (lambda store: add_lattice(store, "0003", [[1]]), errors.UniqueViolation),
        (lambda store: add_lattice(store, "a2", [[1]]), errors.CheckViolation),
        (
            lambda store: (
                add_result(store),
                add_result(store, digest=sha256(b"another").digest()),
            ),
            errors.UniqueViolation,
        ),
        (lambda store: add_result(store, tag="0004"), errors.ForeignKeyViolation),
        (lambda store: add_result(store, provenance=None), errors.CheckViolation),
        (
            lambda store: add_result(store, content=None, digest=None, provenance=None),
            errors.CheckViolation,
        ),
        (lambda store: add_result(store, digest=b"short"), errors.CheckViolation),
        (
            lambda store: (add_attempt(store), add_attempt(store)),
            errors.UniqueViolation,
        ),
        (lambda store: add_attempt(store, reason="error"), errors.CheckViolation),
    ],
    ids=[
        "a second record with the same ordered tensor",
        "a second record with the same tag",
        "a tag that is no tag",
        "a second digest for one computation",
        "a value of a tag without a record",
        "a certificate without a provenance",
        "a result with neither a value nor a certificate",
        "a digest that is no SHA-256",
        "a second open interruption of one computation",
        "a triaged attempt without its tensor, error text and time",
    ],
)
def test_the_server_refuses(
    store: Connection, add: Callable[[Connection], object], refusal: type[psycopg.Error]
) -> None:
    with pytest.raises(refusal):
        add(store)


def test_the_server_admits_records_without_a_tensor_and_values_without_a_certificate(
    store: Connection,
) -> None:
    add_lattice(store, "0004", None)
    add_lattice(store, "0005", None)
    add_result(store, tag="0004", digest=None, provenance=None)
    add_result(store, tag="0005", content=None)
    assert store.execute(
        "SELECT count(*) FROM lattice JOIN result USING (tag)"
    ).fetchone() == (2,)


def test_selection_respects_empty_shards_and_unsigned_hashes(store: Connection) -> None:
    from latticedb import certificates

    tags = ["0012", "0016", "0026"]
    for tag in tags:
        add_lattice(store, tag, None)
    assert documents.selected_tags(store, tags, (2, 4)) == []
    assert documents.selected_tags(store, tags, (0, 1)) == tags
    assert documents.selected_tags(store, [], (0, 1)) == []
    for index in range(7):
        assert documents.selected_tags(store, None, (index, 7)) == [
            tag for tag in ["0003", *tags] if certificates.tag_hash(tag) % 7 == index
        ]
