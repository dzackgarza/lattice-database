# Implementation Plan: Keep records, certificates and attempts in one transactional database

**Branch**: main | **Date**: 2026-12-24 | **Spec**: [spec.md](spec.md)

The order of this feature and #53 is in [the plan of 053](../053-recipe-families/plan.md#order-of-53-and-52).

## Engine

PostgreSQL, as #52 names it. Certification has up to six shards that write at once from GitHub runners, so the store needs a server with row locks and transactions. SQLite would need a service of our own in front of it, which #52 permits only as the single owner of the file; PostgreSQL already is that service. A hosted database costs money or has a small free limit, so it is not used.

`psycopg` 3 is the client. Queries are written in SQL. There is no object mapper: Pydantic models already own the shape of records, and #52 forbids a facade.

## Schema

| Table | Key | Content |
| --- | --- | --- |
| `lattice` | `tag` | Rank, digest of the canonical tensor (unique), tensor encoding, name, LaTeX, aliases, and the authored fields |
| `value` | `tag`, `block`, `field` | One stored value as `json`; matrices as encoded bytes |
| `certificate` | `name` | Digest as 32 bytes, provenance reference |
| `provenance` | `id` | The distinct provenance records, each stored once |
| `citation` | `tag`, field | The certificate that a value cites, with a foreign key |
| `computation` | `name` | Disposition (open, retry, resolved) and notes |
| `attempt` | `id` | Computation, input digest and tensor, reason, standard error, seconds, start and end, run URL, database and research revisions, lost, cause of the end, peak and limit of memory |
| `arithmetic_group_value` | slug, field | Computed values of `arithmetic-groups/`, with their citations |
| `relation` | `tag`, position | Related tag and the sentence of the relation |
| `retired` | `tag` | Reason and the tag that replaces it |
| `morphism` | `id` | Source and target tag, rectangular matrix, scale, name, witness fields |
| `reference` | `tag`, position | Citation and locator |

A morphism or a relation may name a member of a sum family that has no row. The import therefore checks its target against the rows and the families, and the schema has no foreign key there.

Hand-written prose (`notes/<TAG>.md`), the authored text of `arithmetic-groups/`, the families, the other catalogues and `sources/` stay in Git; only values that certification writes move.

`json` keeps the text of a value, so integers of arbitrary size and the order of keys survive; `jsonb` would sort the keys that the pages iterate. The digest of a value is defined on compact sorted JSON, so it can be checked from the stored value. The import detects duplicate keys before a value reaches the database.

The tables, columns and types are settled by the round trip of T004 and T005 against real records; a field of `model.py` without a place in the table above gets one there.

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
