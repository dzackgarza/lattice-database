"""Each command test gets its own database. Shipped examples come from a read-only snapshot."""

import pytest
from pytest_postgresql import factories

from latticedb.store import documents

postgresql_noproc = factories.postgresql_noproc()
postgresql = factories.postgresql("postgresql_noproc")


@pytest.fixture
def empty_database(postgresql, monkeypatch):
    documents.create(postgresql)
    postgresql.commit()
    info = postgresql.info
    for key, value in {
        "PGHOST": info.host, "PGPORT": info.port, "PGUSER": info.user,
        "PGPASSWORD": info.password, "PGDATABASE": info.dbname,
    }.items():
        monkeypatch.setenv(key, str(value or ""))
    return postgresql
