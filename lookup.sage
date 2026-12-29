r"""
Sage session access to the lattice database by tag.

Load it into a Sage session started with ``~/research/src`` and ``src`` on ``PYTHONPATH``::

    sage: load("lookup.sage")
    sage: card("0094").name
    'E8'
    sage: lattice("0094").discriminant_module()

``card`` returns the validated record of a tag, which PostgreSQL or a family of
orthogonal sums states; ``lattice`` builds the
preamble lattice of that record's Gram tensor.
"""
from pathlib import Path

import latticedb
from sage_extensions.categories.lattices import Lattices
import psycopg
from latticedb.store import records
from latticedb.model import Lattice

ROOT = Path(latticedb.__file__).resolve().parents[2r]


def card(tag: str) -> Lattice:
    r"""The validated record whose permanent identifier is ``tag``."""
    with psycopg.connect() as connection:
        connection.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY")
        fields, _ = records.read(connection, ROOT, tag)
        return Lattice.model_validate(fields)


def lattice(tag: str) -> Lattices.ParentMethods:
    r"""The preamble lattice over ``ZZ`` of the Gram tensor stored on card ``tag``."""
    record = card(tag)
    assert record.gram_tensor is not None, f"card {tag} stores no Gram tensor"
    return Lattices(ZZ)(record.gram_tensor)



def deflatdb_member(label, ordinal, source=None):
    """Return the owned integral lattice of a pinned source row."""
    from latticedb import deflatdb
    return deflatdb._owned_member(deflatdb.members(ROOT, label, None if source is None else Path(source), start=int(ordinal), limit=1)[0])


def deflatdb_lookup(L, source=None, start=1, limit=20):
    """Return the source genus, signed scale, and owned scaled representatives."""
    from latticedb import deflatdb
    result = deflatdb.lookup(ROOT, deflatdb.owned_gram(L), None if source is None else Path(source), start=int(start), limit=int(limit))
    if result is None:
        return None
    entry, scale, selected = result
    return entry, scale, tuple(lattice for member, lattice in selected)
