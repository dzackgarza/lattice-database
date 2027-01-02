# Implementation Plan: Keep records, certificates and attempts in one transactional database

**Branch**: main | **Date**: 2026-12-24 | **Spec**: [spec.md](spec.md)

The order of this feature and #53 is in [the plan of 053](../053-recipe-families/plan.md#order-of-53-and-52).

## T002. Record joins and certificates

[Commit 79f0acd900](https://github.com/dzackgarza/lattice-database/commit/79f0acd9003ca2ef38267e5667ba41c12e9cfad1) restored 127 certificates on twelve cards and joined two pairs with identical ordered tensors. Compare each pair with `584148a4ba`. The values in each row stayed the same. The computation name includes the tag, so the digest changed. The table gives prefixes of the full digests in the linked diff. Recomputing each digest from its value and tag matched both the citation on the card and the ledger entry. The ledger kept the same provenance in all four cases.

| Retired → kept | Field | Values before and after | Provenance | Digest before → after |
| --- | --- | --- | --- | --- |
| `6JRX` → `0289` | `integral.primitive_orbits` | 4, 4, 1, 1 | Scattone | `10326525e21e` → `8bec3fae738a` |
| `6JRX` → `0289` | `integral.discriminant_form` | 1, 1, 1 | research preamble | `549a728770a5` → `6cc13614500e` |
| `6JRY` → `028A` | `integral.primitive_orbits` | 9, 9, 1, 1 | Scattone | `eba45974e533` → `4d623dabc13f` |
| `6JRY` → `028A` | `integral.discriminant_form` | 2, 1, 1 | research preamble | `f369b5efb6c2` → `c9073cd4f592` |

The orbit columns give `O.planes`, `O+.planes`, `O+.constant` and `Otilde+.constant` in order. The discriminant columns give `orthogonal_group_order`, `isotropic_classes` and `isotropic_orbits`.

- `0289` kept the name `U^2 + E8(-1)^2 + <-2>` and its diagonal morphism to `027Z`. It gained the aliases `Lambda_2` and `U + U + E8(-1) + E8(-1) + <-2>` and the degree two discussion from `6JRX`.
- `028A` kept the name `U^2 + E8(-1)^2 + <-4>` and its diagonal morphism to `0280`. It gained the aliases `Lambda_4` and `U + U + E8(-1) + E8(-1) + <-4>` and the degree four discussion from `6JRY`.

Each retired card had an empty list of morphisms. Each joined card contains both original prose bodies and all four references from the retired card, including the citations attached to the orbit counts. All eight tests in `just test-file tests/test_joins.py` passed. The [published pages and measurements](../053-recipe-families/plan.md#measurements) confirm both retired addresses. Certification remained enabled during the migration. The [migration checks](../053-recipe-families/plan.md#result-of-the-migration) cover the old shards, tensor lookups and ledger reconciliation.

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

A certificate is a part of the row of its value, because the ledger and the citations of the cards correspond one to one: 2,921,938 of each at `f8ab5a08a1`. The database therefore cannot hold a value with a digest and without a provenance, or two digests for one name. A step without a value of its own, such as `derive`, has a row with a certificate only.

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

On 2026-12-29 the rack had 19 GiB free on its 144 GiB disk and about 5 GiB of available memory. PostgreSQL 18 runs in its own cluster on loopback. [The runner probe](https://github.com/dzackgarza/lattice-database/actions/runs/52520572641) reached it through a forwarding-only account, checked both roles and rolled back a test insert. Neither role could create schema objects. The server restricts the SSH account to local forwarding to the PostgreSQL port. It accepts no shell sessions.

### Full import

At `f8ab5a08a1` one transaction loaded 162,310 physical records, 5,127,484 result rows including 2,921,938 certificates, 332,112 morphisms, 60,085 attempts and 529 retired tags. It separated 636 notes for Git. The import took 1,063 seconds with three Python workers on the shared rack.

| Measurement | Bytes |
| --- | ---: |
| Database including system catalogues, `pg_database_size` | 1,147,532,991 |
| Tables including TOAST, sum of `pg_table_size` | 895,877,120 |
| Indexes, sum of `pg_indexes_size` | 243,474,432 |
| Custom archive, `pg_dump --no-owner --no-acl --format=custom` | 239,112,736 |

The last certification checkpoints on `880cb4d5cb` changed seven interruptions. After applying those changes the store reproduced all 4,338 interruptions. A restore of the production backup (239,198,875 bytes) into a fresh PostgreSQL 18 database reproduced the SHA-256 of the primary-key ordered binary COPY of each of the eleven tables. The restored production database used 1,060,533,951 bytes, including 156,024,832 bytes of indexes. A read of `0012` took 43 ms and a lookup by ordered tensor took 6 ms with the family blocks loaded.

## Exports and backups

The [daily publication](../../.github/workflows/snapshot-release.yml) replaces one compressed PostgreSQL archive on the database release. Use the [streaming restore](../../README.md#open-a-local-copy) for recovery and for local work. The only rack user unit in this project exposes the database socket. Retire `latticedb-backup.timer` and `latticedb-backup.service` on existing installations. Keep no local dump or second archive.

## Tests

Tests start a real PostgreSQL server: a service container in GitHub Actions, and the Debian package in an agent container. The focused cases use tags `0012`, `0016` and `0026`. Two connections prove concurrent writes, a killed process proves the crash case, and a session that the server ends during a computation proves the refusal of a stale completion.

The schema tests use a separate server. The frozen migration selection in `tests/store/selection.tar.gz` supplies identical source documents to the PostgreSQL tests in shallow checkouts. The page test compares the SHA-256 of the four rendered pages and their complete listing with those of the file renderer at `f91d13675c`. To prepare the sample once, run `PYTHONPATH=src python tests/store/selected_corpus.py DIR` from the import revision and point `LATTICE_TEST_CORPUS` at the resulting directory. The two exports, repeated loads, rejected transactions, process termination and recovery in `test_round_trip.py` reached the 60-second single-file limit on a shared host. The full file passed all nine cases in 58.61 seconds after preparing the sample separately and keeping small batches in one process. All eight concurrent certification cases passed in 58.89 seconds. Cloning a populated template for each process test and preloading the worker imports reduced the eight certification cases to 33.57 seconds on the shared host.

## Cutover

The export of the import from `f8ab5a08a1` matched all 162,310 records, 2,921,938 certificate entries across 256 groups, failure and interruption ledgers, retired tags and ten arithmetic group values. An empty morphism list and an omitted list both denote zero morphisms. Git retains the 636 authored notes.

The last six writers saved their checkpoints before the switch. The only change in the input through `75e06c4ad7` was seven interruptions. After applying those changes, all 4,338 interruption entries matched. A fresh restore of the production archive matched all eleven tables by SHA-256 of binary COPY in primary key order. The parent `75e06c4ad7` preserves the last file representation.

Immediately before the switch the tree contained 163,734 files (1,739,496,503 bytes). The generated records, ledgers and index accounted for 162,825 files (1,714,942,783 bytes).

At [the cutover](https://github.com/dzackgarza/lattice-database/commit/d880cbdd26b0fd2d6b18bc30be8aa9a384eadbef), `git ls-tree -rl HEAD` listed 1,539 files totaling 24,704,849 bytes. A fresh `git clone --depth 1` from GitHub occupied 29,634,560 bytes for the working files and 10,063,872 bytes for `.git`, measured with `du -sB1` as in [the family measurements](../053-recipe-families/plan.md#measurements). The combined size fell from 3,179,925,504 bytes before both migrations to 39,698,432 bytes. GitHub reported 1,815,881 KB for the repository with history.

The [production connection check](https://github.com/dzackgarza/lattice-database/actions/runs/52534859002) passed with both roles. The rack resolved all 302,504 tags, returned `0002` for `[[2]]` and A2 for `0012`, and constructed the rank-eight positive definite lattice E8 from `0094` in Sage.

The [first public archive](https://github.com/dzackgarza/lattice-database/actions/runs/52534868437) contained 239,198,872 bytes. Downloading the asset from the release and restoring it to an empty PostgreSQL 18 database reproduced the production hashes of all eleven tables. The [site check](https://github.com/dzackgarza/lattice-database/actions/runs/52534873410) passed. The pages of `0012`, `0029`, `0125`, `0289`, `028A` and `4COM` rendered from the production database matched the bytes of the [last publication from files](https://github.com/dzackgarza/lattice-database/actions/runs/52451509842).

The [first production certification](https://github.com/dzackgarza/lattice-database/actions/runs/52534863205) ran on `0012` through the worker tunnel. It passed and added no commit. From a fresh checkout with the restored release, `just card 0012` returned A2, `just tensor '[[2]]'` returned `0002` and `just card 4COM` returned the rank-ten family member. Use `just verify --shard 0/65536` for a small verification of the cutover data.

The full [verification](https://github.com/dzackgarza/lattice-database/actions/runs/52534878432), [test suite](https://github.com/dzackgarza/lattice-database/actions/runs/52534884010) and [Pages publication](https://github.com/dzackgarza/lattice-database/actions/runs/52536175570) passed. Both site artifacts held the same 303,227 paths. Only 19 files changed, all pages of records updated since the previous publication.

## History

On 2026-12-30 `git filter-repo` rewrote 10,084 commits across 13 branches and the `database` tag. The original and rewritten tips of main (`98c87a85f0` and `e9c62e9393`) have tree `8c0b775e437799a14909c6b3de23465ef908620f`. Comparing every commit against the original after filtering its root entries verified the trees, parent links, authors, dates and messages. Use `just check-history-copy PATH` to check a full clone against main.

The original Git pack from GitHub occupied 1,771,646,155 bytes. The rewritten mirror's pack occupied 12,692,221 bytes. A fresh full clone from GitHub used 13,844,480 bytes in `.git` and 29,675,520 bytes in working files. GitHub reported 1,826,471 KB both before and immediately after publication. The hosting service can retain objects referenced by pull requests and delay garbage collection.

All 312 distinct database revisions in the failure history resolved through the [commit map](https://github.com/dzackgarza/lattice-database/releases/download/database/commit-map.txt) to commits in that clone. The original bundle is archived separately. Its SHA-256 is `29454108a901c458117801cdf7201381709d111bfa087841055b9388269b911b`.

## Constitution Check

L4 and L6 (as amended by 053) name the card and the YAML ledgers as the store. They are redefined with the cutover, in the same commit. Permanent certificates, permanent tags, exact tensors, L2, L3, L5 and L7 are unchanged.
