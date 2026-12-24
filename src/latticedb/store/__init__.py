"""The transactional store of records, certificates and attempts in PostgreSQL.

`schema.sql` states the tables. `values` writes one stored value as JSON with its matrices in the encoding
of `latticedb.presentation`, `documents` gives records back in the form of their cards, and `files` imports
a corpus of files and exports one.
"""
