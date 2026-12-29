"""The tests of the store run against the PostgreSQL server that the environment names.

`pytest-postgresql` reads the server from the options `--postgresql-host`, `--postgresql-port`,
`--postgresql-user` and `--postgresql-password`, and gives each test a database of its own.
"""

import os
from pathlib import Path

import pytest
from psycopg import Connection
from pytest_postgresql import factories
from selected_corpus import write

from latticedb.store import documents

postgresql_noproc = factories.postgresql_noproc()
postgresql = factories.postgresql("postgresql_noproc")


@pytest.fixture(scope="session")
def selection(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """The corpus that `selected_corpus` writes."""
    if prepared := os.environ.get("LATTICE_TEST_CORPUS"):
        return Path(prepared)
    root = tmp_path_factory.mktemp("selection")
    write(root)
    return root


@pytest.fixture
def store(postgresql: Connection) -> Connection:
    documents.create(postgresql)
    postgresql.commit()
    return postgresql
