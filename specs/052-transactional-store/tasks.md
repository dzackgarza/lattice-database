# Tasks for [Keep records, certificates and attempts in one transactional database](https://github.com/dzackgarza/lattice-database/issues/52)

Specification: [spec.md](spec.md). Plan: [plan.md](plan.md). Order with #53: [053](../053-recipe-families/plan.md#order-of-53-and-52).

<!-- itree-task-document:v1:start -->

## Milestone v1.1: a slice of the corpus round trips through PostgreSQL

Deliverable: A schema, an import and an export that keep every field of a real slice.
Inspect: Start PostgreSQL, import the cards that spec.md names, and compare their export.
Acceptance: `just test-file tests/store/test_round_trip.py`

### Unit 1: T001

Paths: specs/052-transactional-store/plan.md
Budget: 1h

- [ ] T001 id = "T001"
    order = 0
    prerequisites = []
    requirements = ["FR-008"]
    evidence = {"pending": "Free disk, memory and operating system of the host, and one connection from a runner"}
    goals = []
    description = "Measure the free disk, free memory and running services of the rack host, and write them into plan.md. Open one connection from a GitHub runner to the host by the way that plan.md names, after the owner's yes to the key on the host. If the host is too small or a runner cannot reach it, name the other machine of the owner that can hold the database."
    acceptance = "plan.md states the measured capacity and whether the host holds a database of the size of the present files with its backups, and a runner reached the host."

### Unit 2: T002

Paths: src/latticedb/corpus.py, src/latticedb/cli.py, src/latticedb/seed.py, src/latticedb/site.py, src/latticedb/publish.py, src/latticedb/templates/, tests/, lattices/, certificates/, retired-tags.yaml, gram-index.json
Budget: 4h

- [ ] T002 id = "T002"
    order = 1
    prerequisites = []
    requirements = ["FR-002", "FR-005"]
    evidence = {"pending": "Focused test output, a report for each pair, and one verification run"}
    goals = []
    description = "With the certification workflows disabled, correct `deduplicate` so that it moves each value that the kept card lacks with its certificate, citation and provenance, treats an empty list as absent, and keeps the retired names as aliases. Give the site a page at the address of each retired tag whose entry names the card that states the same tensor, with a link to that card, so that no published address is lost. Join `6JRX` to `0289` and `6JRY` to `028A` with it. Restore the 127 certificates that twelve cards cite and the ledger lacks from the commits that held them; where no commit holds one, remove the citation so that the value is certified again."
    acceptance = "For each pair the report lists values, digests, provenance, citations, morphisms, names and prose before and after, and nothing is lost. No two records state the same ordered tensor, every citation of a card names a ledger entry whose digest matches its value, both retired tags resolve to the kept ones, `tag/6JRX.html` and `tag/6JRY.html` exist and link to them, and verification reports no contradiction for these cards."

### Unit 3: T003, T004

Paths: src/latticedb/store/, tests/store/, pyproject.toml, .github/workflows/tests.yml
Budget: 4h

- [ ] T003 id = "T003"
    order = 2
    prerequisites = []
    requirements = ["FR-001", "FR-002", "FR-003"]
    evidence = {"pending": "Focused test output"}
    goals = []
    description = "Write the schema with its constraints and the start of a real PostgreSQL server for tests, in GitHub Actions and in an agent container."
    acceptance = "The server refuses a second record with the same ordered tensor, a second digest for one certificate name, and a value of a tag that has no record."

- [ ] T004 id = "T004"
    order = 3
    prerequisites = ["T003", "T002", "dzackgarza/lattice-database#53:T009"]
    requirements = ["FR-004", "FR-006"]
    evidence = {"pending": "Focused test output"}
    goals = []
    description = "Write the import of cards, certificates, failure attempts, exceeded entries, computed values of arithmetic groups and retired tags, which reads the raw YAML and refuses duplicate keys, duplicate tensors, a certificate name in two files and citations without a matching certificate, and the export back to the same documents."
    acceptance = "The cards of spec.md with their certificates and attempts are equal after a round trip. They include a relation and a morphism whose target is a member without a card. Hand-written prose goes to `notes/`. A file with a duplicate key is refused by name and nothing is stored. An interrupted import that runs again gives the same database."

## Milestone v1.2: the whole corpus round trips and its size is known

Deliverable: An imported copy of the corpus that equals the files, with its size.
Inspect: Read the comparison report and the size table in plan.md.
Acceptance: `just test-file tests/store/test_round_trip.py`

### Unit 4: T005, T006

Paths: src/latticedb/store/, specs/052-transactional-store/plan.md
Budget: 4h

- [ ] T005 id = "T005"
    order = 4
    prerequisites = ["T004"]
    requirements = ["FR-001", "FR-005"]
    evidence = {"pending": "Comparison report"}
    goals = []
    description = "Import all records, certificates, attempts and exceeded entries of the current main, export them and compare every field and digest."
    acceptance = "The comparison reports no difference, and each stored value still gives the digest of its certificate."

- [ ] T006 id = "T006"
    order = 5
    prerequisites = ["T005"]
    requirements = ["FR-007"]
    evidence = {"pending": "Size table"}
    goals = []
    description = "Measure the database, its indexes, the compressed export and the time to read one tag and one tensor, and add them to plan.md."
    acceptance = "plan.md states the sizes beside those of the files that they replace."

## Milestone v1.3: every workflow runs on the database

Deliverable: Certification, verification, triage, the command line, the Sage lookup and the site work against a PostgreSQL server.
Inspect: Certify `0012` against a local server, kill a second run, and list the lost attempt.
Acceptance: `just test-file tests/store/test_certify.py`

### Unit 5: T007, T008

Paths: src/latticedb/genus.py, src/latticedb/certificates.py, src/latticedb/store/, src/latticedb/cli.py, tests/store/
Budget: 4h

- [ ] T007 id = "T007"
    order = 6
    prerequisites = ["T004"]
    requirements = ["FR-005"]
    evidence = {"pending": "Focused test output"}
    goals = []
    description = "Store a value, its certificate and the resolution of its attempt in one transaction; claim attempts with session locks; refuse a completion whose attempt is no longer open; charge a killed worker's time; keep quarantine, retry and exceeded computations."
    acceptance = "Two processes store different fields of `0012` at once and both are kept. A process killed before its commit leaves no value, and its attempt is reported as lost while a live one is not. A worker whose session the server ended cannot store its result after another worker took over. A certified value is not computed again."

- [ ] T008 id = "T008"
    order = 7
    prerequisites = ["T007"]
    requirements = ["FR-005", "FR-012"]
    evidence = {"pending": "Focused test output"}
    goals = []
    description = "Select work by shard in SQL, so that an empty shard selects nothing, and move `certification-failures`, `retry-computation`, reads by tag and tensor, authoring with the allocation of tags, `deduplicate`, seeding and the generators to entry points on the store."
    acceptance = "Shard `2/4` of the tags `0012`, `0016`, `0026` certifies nothing and exits with success, and shard `0/1` selects all three without loading an unrelated record. Two concurrent allocations give two tags, and the allocation of a retired tag or of the tensor of a family member is refused. `deduplicate` on a record without a tensor that turns out to have a stored one joins the two in one transaction and leaves unrelated evidence unchanged. Each command gives the output and exit code that it gives on the files."

### Unit 6: T009

Paths: src/latticedb/site.py, src/latticedb/publish.py, src/latticedb/checks/, lookup.sage, tests/store/
Budget: 4h

- [ ] T009 id = "T009"
    order = 8
    prerequisites = ["T007"]
    requirements = ["FR-005", "FR-007"]
    evidence = {"pending": "Pages compared"}
    goals = []
    description = "Add the entry points that read verification, the site and the Sage lookup from the database, and add the export of one readable card and the `pg_dump` snapshot with its restore into a local server and the workflow that publishes it."
    acceptance = "The pages and `lattices.json` of the imported corpus equal those built from the files, and verification reports the same problems."

## Milestone v1.4: the database is the only store

Deliverable: The repository on main has no generated state, and certification writes to the database.
Inspect: Clone main with depth 1 and compare its size with plan.md; read the last certification run.
Acceptance: `just test-file tests/store/test_certify.py`

### Unit 7: T010

Paths: deploy/postgresql/, README.md
Budget: 4h

- [ ] T010 id = "T010"
    order = 9
    prerequisites = ["T001", "T006"]
    requirements = ["FR-008"]
    evidence = {"pending": "Configuration, one backup and one restore"}
    goals = []
    description = "After the owner's yes to an installation on the host, install PostgreSQL there with loopback access, the roles of plan.md, the restricted SSH key for the runners, scheduled backups and one restore test."
    acceptance = "A runner reads and writes through the tunnel with its role, cannot change the schema, and a restored backup equals the database."

### Unit 8: T011

Paths: lattices/, notes/, certificates/, failures/, exceeded.yaml, retired-tags.yaml, arithmetic-groups/, gram-index.json, .gitattributes, justfile, lookup.sage, .github/, src/latticedb/, tests/, AGENTS.md, README.md, CONTRIBUTING.md, HANDOFF.md, .specify/memory/constitution.md, specs/052-transactional-store/plan.md
Budget: 4h

- [ ] T011 id = "T011"
    order = 10
    prerequisites = ["T008", "T009", "T010"]
    requirements = ["FR-001", "FR-009", "FR-010"]
    evidence = {"pending": "Final comparison and the cutover commit"}
    goals = []
    description = "Disable every workflow that writes to main, import the last main, compare it, and land one commit that deletes the files, `persist.sh`, the merge drivers and the YAML ledger code, changes the callers and the workflows and amends the governing documents."
    acceptance = "The parent of the commit is the imported one, the export of the database equals its files, and main holds no generated state and no code that writes it."

### Unit 9: T012

Paths: specs/052-transactional-store/plan.md, src/latticedb/, tests/, .github/workflows/
Budget: 2h

- [ ] T012 id = "T012"
    order = 11
    prerequisites = ["T011"]
    requirements = ["FR-005", "FR-007"]
    evidence = {"pending": "Runs of certification, verification, tests and site on main"}
    goals = []
    description = "Enable the schedules, read one run of each workflow to its end, correct what they show, and add the sizes after the cutover to plan.md."
    acceptance = "All runs pass, the certification run adds no commit, the site equals its last state from files apart from new results, and plan.md states each size before and after."

## Milestone v1.5: the published history is small

Deliverable: A rewritten history that is measured on a copy, and published after the owner's yes.
Inspect: Read the measured saving in plan.md.
Acceptance: `just check-history-copy`

### Unit 10: T013, T014

Paths: justfile, specs/052-transactional-store/plan.md
Budget: 3h

- [ ] T013 id = "T013"
    order = 12
    prerequisites = ["T012"]
    requirements = ["FR-011"]
    evidence = {"pending": "Measured copy, hash table and bundle"}
    goals = []
    description = "Remove the generated paths from every commit of a mirror with `git filter-repo`, compare the tree of its last commit with main by a private recipe `check-history-copy` that also runs `git fsck --full`, and write the size before and after into plan.md. Keep the original history as a bundle and prepare the table from old to new commit hashes."
    acceptance = "The tree of the last commit is equal to that of main, the copy passes `git fsck --full`, and plan.md states the saving."

- [ ] T014 id = "T014"
    order = 13
    prerequisites = ["T013"]
    requirements = ["FR-011"]
    evidence = {"pending": "The owner's yes and the size that GitHub reports"}
    goals = []
    description = "After the owner's explicit yes, publish the rewritten history with the hash table and measure a new clone."
    acceptance = "A new clone has the measured size, and every database revision that a failure attempt names resolves through the table."

<!-- itree-task-document:v1:end -->
