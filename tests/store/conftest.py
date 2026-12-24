"""The tests of the store run against the PostgreSQL server that the environment names.

`pytest-postgresql` reads the server from the options `--postgresql-host`, `--postgresql-port`,
`--postgresql-user` and `--postgresql-password`, and gives each test a database of its own.
"""

from pytest_postgresql import factories

postgresql_noproc = factories.postgresql_noproc()
postgresql = factories.postgresql("postgresql_noproc")
