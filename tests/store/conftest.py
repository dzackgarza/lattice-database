"""The tests of the store run against the PostgreSQL server that the environment names.

`pytest-postgresql` reads the server from the options `--postgresql-host`, `--postgresql-port`,
`--postgresql-user` and `--postgresql-password`, and gives each test a database of its own.
"""

import tarfile
from pathlib import Path

import pytest
from psycopg import Connection
from pytest_postgresql import factories


from latticedb.store import documents

postgresql_noproc = factories.postgresql_noproc()
postgresql = factories.postgresql("postgresql_noproc")


@pytest.fixture(scope="session")
def selection(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """The corpus that `selected_corpus` writes."""
    root = tmp_path_factory.mktemp("selection")
    with tarfile.open(Path(__file__).with_name("selection.tar.gz")) as archive:
        archive.extractall(root, filter="data")
    return root


@pytest.fixture
def store(postgresql: Connection) -> Connection:
    documents.create(postgresql)
    postgresql.commit()
    return postgresql
