"""A small corpus of cards with all their evidence, for the tests of the store."""

from functools import partial

import psycopg
from psycopg import Connection

from latticedb.store import files



CHOSEN = ("0001", "0002", "0012", "0016", "0026", "0110", "0125", "6JRW", "0029")
"""The cards of spec.md; 0125, whose arithmetic subgroups have certified values; 6JRW, whose attempt has a triage note; and 0029, a sum with evidence."""

MEMBER = "3IDL"
"""The orthogonal sum of `0001` and `0012`, a member of `standard-sums` without a card."""


def sessions(connection: Connection) -> files.Connect:
    """Opens further sessions on the database of `connection`."""
    parameters = connection.info.get_parameters()
    return partial(psycopg.connect, **parameters, password=connection.info.password)
