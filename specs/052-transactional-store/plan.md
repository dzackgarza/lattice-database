# Implementation Plan: Keep records, certificates and attempts in one transactional database

**Branch**: main | **Date**: 2026-12-24 | **Spec**: [spec.md](spec.md)

The order of this feature and #53 is in [the plan of 053](../053-recipe-families/plan.md#order-of-53-and-52).

## Engine

PostgreSQL, as #52 names it. Certification has up to six shards that write at once from GitHub runners, so the store needs a server with row locks and transactions. SQLite would need a service of our own in front of it, which #52 permits only as the single owner of the file; PostgreSQL already is that service. A hosted database costs money or has a small free limit, so it is not used.

`psycopg` 3 is the client. Queries are written in SQL. There is no object mapper: Pydantic models already own the shape of records, and #52 forbids a facade.

## Schema

[`schema.sql`](../../src/latticedb/store/schema.sql) is the schema. The round trip of T004 settled its tables:

| Table | Key | Content |
| --- | --- | --- |
| `lattice` | `tag` | Name, LaTeX, aliases, families, rank, the encoded Gram tensor, the digest of its canonical string (unique), and the generated sentences on its origin |
| `result` | `tag`, field | One stored value with its certificate: the value as `json`, its matrices as encoded bytes, the digest as 32 bytes, and a reference to the provenance |
| `field` | `id` | The distinct names of values and steps, such as `integral.genus_symbol` or `derive` |
| `provenance` | `id` | The distinct statements of the program or the citation behind a certificate |
| `relation`, `reference`, `morphism` | `tag`, position | The links and sources of a record, in the order of its card |
| `computation` | `tag`, field | Disposition (open, retry, resolved) and notes of a computation that failed |
| `attempt` | `id` | One run without a stored result: input digest, tensor, reason, standard error, seconds, time, run URL, database and research revisions, lost, cause of the end, peak and limit of memory |
| `trace` | `id` | The distinct texts of standard error |
| `retired` | `tag` | Reason and the tag that replaces it |

A certificate is a part of the row of its value, because the ledger and the citations of the cards correspond one to one: 2,850,806 of each. The database therefore cannot hold a value with a digest and without a provenance, or two digests for one name. A step without a value of its own, such as `derive`, has a row with a certificate only.

The computed values of `arithmetic-groups/<slug>.md` that have a certificate are rows of `result` with the field `arithmetic-group.<slug>.<name>`. The authored text of these files and their values without a certificate stay in Git.

A matrix in a value is replaced in the `json` text by `{"matrix": i}` and stored as entry `i` of an array of encoded matrices (053, FR-010). `json` keeps the text of a value, so integers of arbitrary size and the order of keys survive; `jsonb` would sort the keys that the pages iterate. The digest of a value is defined on compact sorted JSON, so it can be checked from the stored value. The names of the fields of a block are columns of rows, so the order in which one card lists them is not kept; the export writes the order of `card_serialization`. An absent list and an empty list are one value, as they are for the readers of the cards.

An exceeded entry is an `attempt` without a reason. A partial unique index permits one for each computation. Its triage adds the reason, the tensor, the standard error and the time to the same row.

A morphism or a relation may name a member of a sum family that has no row. The import therefore checks its target against the rows and the families, and the schema has no foreign key there.

Hand-written prose (`notes/<TAG>.md`), the authored text of `arithmetic-groups/`, the families, the other catalogues and `sources/` stay in Git; only values that certification writes move. The import recognizes the sentences that `seed.py` and the generators write, stores them as `lattice.origin`, and writes every other prose text whole to `notes/`.

The import reads the 256 certificate groups in parallel, collects every problem of the corpus, and commits one transaction only when there is none. The YAML loader refuses a duplicate key before a value reaches the database.

A worker claims a computation by inserting an attempt and holding an advisory lock of its session on the computation. PostgreSQL releases that lock when it ends the session, so an open attempt whose lock is free is a lost runner. The worker that takes the lock over marks the older attempt as lost and inserts its own. A completion updates its own attempt under the condition that it is still open, in the transaction that stores the result; if no row changes, the transaction is rolled back, so a stale owner cannot replace a later completion. A worker that reconnects takes the lock again and continues its attempt only while that attempt is still open. TCP keepalives, a setting of the server, end the session of a vanished runner.

New code lives in `latticedb/store` with its own entry points and tests until T011. The commands keep reading files until that commit changes the callers, so no command has two stores.

## Access from GitHub runners

The server listens on the loopback interface of the host. A runner opens an SSH tunnel with a key that permits only the forwarding of that port, and authenticates with a database role that can write results and cannot change the schema. Verification and the site use a role that only reads. Pull requests from forks get no secret; their tests use a server in the job.

On 2026-12-24 the rack host has 14 GB free of 144 GB, 5 GB of available memory of 7 GB, 10 processors and a load of about 5; SSH and Valkey run on it, and no PostgreSQL server and no Docker. The records are about 1.7 GB of text after #53, and one checkout of the present files packs into 0.49 GB, which bounds the size of a compressed backup from above roughly. The host therefore holds the database, its indexes and several backups; the free space is small enough that the backup job keeps a fixed number of files and fails visibly when the disk is short. Whether a runner reaches the host is measured with the key that the owner admits.

## Exports and backups

`pg_dump` in its custom format is the backup and the compressed snapshot; `pg_restore` into a local server gives the same command line to a person without access to the host. Only the export of one readable card is our code. A scheduled workflow publishes the snapshot as an asset of one release of the repository, which it replaces each time.

## Tests

Tests start a real PostgreSQL server: a service container in GitHub Actions, and the Debian package in an agent container. The focused cases use tags `0012`, `0016` and `0026`. Two connections prove concurrent writes, a killed process proves the crash case, and a session that the server ends during a computation proves the refusal of a stale completion.

## Cutover

1. The entry points of `latticedb/store` for certification, verification, the site and the lookup are complete and tested against an import of the current corpus. No command and no workflow uses them yet.
2. Every workflow that writes to the repository is disabled. The last run ends. The corpus is imported, exported and compared.
3. One commit, whose parent is the imported commit, deletes the files, `persist.sh`, the merge drivers and the YAML ledger code, changes the workflows and amends the governing documents.
4. The workflows are enabled. One certification run, one verification and one site build are read to their end.

A failure before step 3 leaves the files authoritative. After step 3 the commit before it and the export are the way back.

## History

`git filter-repo` on a mirror removes the generated paths from every commit. The saving is measured on the copy. GitHub keeps unreachable objects for a time and keeps those that pull requests refer to, so the plan names what its reported size does afterwards as a measurement and not as a promise. The commits that failure attempts name as database revisions change their hashes. A table from old to new hashes is therefore published with the rewrite, and the original history is kept as one bundle outside the repository. This step is in neither issue. It waits for the owner's explicit yes.

## Constitution Check

L4 and L6 (as amended by 053) name the card and the YAML ledgers as the store. They are redefined with the cutover, in the same commit. Permanent certificates, permanent tags, exact tensors, L2, L3, L5 and L7 are unchanged.
