# Feature Specification: Keep records, certificates and attempts in one transactional database

**Feature Branch**: main | **Created**: 2026-12-24 | **Status**: Ready for implementation after [053](../053-recipe-families/spec.md) milestone v1.2

**Authority**: [#52](https://github.com/dzackgarza/lattice-database/issues/52), source revision `89582335`.

**Input**: [#52](https://github.com/dzackgarza/lattice-database/issues/52), which owns the complete requirement, and the storage part of [#53](https://github.com/dzackgarza/lattice-database/issues/53).

## The measured problem

Measured on commit `89582335` (2026-12-24); the method is in [the plan of 053](../053-recipe-families/plan.md#measurements).

- `lattices/`, `certificates/`, `failures/`, `exceeded.yaml` and `gram-index.json` are 1.93 GB of the 1.95 GB of tracked bytes. They are generated state that sixteen shards rewrite and push every half hour.
- Within the cards, the block `integral` takes 548 MB, mostly matrices with one integer on each line. The block `certifications` takes 275 MB and repeats the digests that `certificates/` already holds.
- The repository with its history is 1,448,507 KB, and each push of certified values adds to it permanently.

## User Scenarios & Testing

### User Story 1 - The database holds exactly what the files held (Priority: P1)

**Independent Test**: import cards `0001`, `0002`, `0012`, `0016`, `0026`, `0110` and a sum card with stored evidence, with their certificates and failure entries into an empty database, export them, and compare every field.

**Acceptance Scenarios**:

1. **Given** the corpus at one commit, **When** it is imported, **Then** every tag, ordered Gram tensor, stored value, citation, relation, morphism, prose text, certificate name and digest with its provenance, failure attempt (input hash, tensor, reason, standard error, seconds, time, run URL, database and research revisions), the disposition and notes of its computation, exceeded entry (hash, seconds, lost, cause of the end, peak and limit of memory), computed values of `arithmetic-groups/`, and retired tag is in the database, and an export of it equals the input.
2. **Given** a YAML file with a duplicate key, **When** it is imported, **Then** the import names the file and the key and stores nothing. The parser used today keeps the last of the two without a report.
3. **Given** a card that cites a certificate which no ledger entry holds, or two cards with the same ordered tensor, **When** the corpus is imported, **Then** the import names them and stores nothing.
4. **Given** an import that was interrupted, **When** it runs again, **Then** the result equals that of one uninterrupted import.

### User Story 2 - A result, its certificate and its attempt land together (Priority: P1)

**Acceptance Scenarios**:

1. **Given** a certification of `0012`, **When** the value is stored, **Then** the value, its certificate and the resolution of any open attempt are one transaction. A process killed before the commit leaves none of them, and a killed worker's elapsed time is still charged to its attempt.
2. **Given** two workers that store different fields of `0012` at once, **When** both commit, **Then** both fields are stored and nothing is merged through Git.
3. **Given** a certified value, **When** a worker requests it again, **Then** it is not computed. A different value for the same certificate name is refused.
4. **Given** a worker whose runner was lost, **When** another worker looks for work, **Then** it can tell that attempt from a live one, as [#14](https://github.com/dzackgarza/lattice-database/issues/14) requires.
5. **Given** a worker that lost its connection and whose attempt another worker took over, **When** the first one finishes, **Then** its transaction is refused and the later attempt and its result stay.

### User Story 3 - A shard can be empty (Priority: P1)

**Acceptance Scenarios**:

1. **Given** the tags `0012`, `0016` and `0026`, whose residues modulo 4 are 3, 1 and 0, **When** shard `2/4` is certified, **Then** it selects no tag and exits with success. Today an empty selection reads as a request for the whole corpus.

### User Story 4 - The repository holds code and sources (Priority: P1)

**Acceptance Scenarios**:

1. **Given** the cutover, **When** the repository is cloned with depth 1, **Then** it has code, documents, families, catalogues, hand-written notes and `sources/`, and no card, certificate, failure shard, exceeded file, list of retired tags, computed value of an arithmetic group or Gram index.
2. **Given** the database, **When** the site is built, **Then** every page has the URL and the content of the page built from the files.
3. **Given** a person without access to the database server, **When** they need the data, **Then** they download one compressed export and read it with the same command line.

### Edge Cases

- `latticedb deduplicate` fails today with an unbound name on every corpus that has a duplicate, and the corpus has two: `0289` with `6JRX` and `028A` with `6JRY` state the same ordered tensor. The retired cards hold two certified values each, with a source citation, that the kept cards lack. The command is corrected, moves those values to the kept record, and runs before the import. Its work, which joins two records, moves references and retires a tag, stays as a command on the database, because an authored tensor can still turn out to be a stored one.
- Twelve cards (`3YIH`, `4EX5`, `4EXN`, `4GG2`, `4PCU`, `4RD8`, `5AVN`, `5JIG`, `5UYJ`, `4B1A`, `4P7L`, `4PZO`) cite 127 certificates that the ledger does not hold at `89582335`. They are restored from the Git history, or, where no commit holds one, the citation is removed and the value is certified again.
- A stored map of orbits has an order of keys that the site shows. The store keeps that order.
- A member of a sum family has a row for its tag from its first evidence on, as it has a card today.
- An export runs while certification writes. It reads one snapshot of the database.

## Requirements

- **FR-001**: PostgreSQL MUST be the only store of records, certificates, failure attempts and exceeded entries. There is no period with two authoritative stores, no fallback to files, and no abstraction over several engines.
- **FR-002**: The ordered Gram tensor MUST be unique among records that state one. The key is the SHA-256 digest of the canonical text that `corpus.gram_key` gives today, not of the storage encoding, so a change of the encoding cannot change identity.
- **FR-003**: A certificate digest MUST be stored once, as 32 bytes. It is a part of the row of the value that it certifies, so no citation is stored. No digest is computed again.
- **FR-004**: Tensors, matrices of values and rectangular morphism matrices MUST be stored in the encoding of 053, FR-010.
- **FR-005**: The commands `certify`, `verify`, `certification-failures`, `retry-computation`, `deduplicate`, the certification of source citations, the release of a quarantine, the selected reads by tag and by tensor, and their exit codes MUST keep their meaning.
- **FR-006**: The import MUST be repeatable and MUST detect duplicate YAML keys in the raw text.
- **FR-012**: The allocation of a permanent tag, the check of the tensor's key, the check against the tags and members of the families, and the check against retired tags MUST be one transaction.
- **FR-007**: The site, a readable card for one tag, and a complete compressed snapshot MUST be exports of the database.
- **FR-008**: Backups MUST exist before the files leave the repository, and one restore MUST have been carried out and compared.
- **FR-009**: The constitution (L4, L6), AGENTS.md, README.md, CONTRIBUTING.md and HANDOFF.md MUST be amended in the change that cuts over. The constitution's version rises by a major number.
- **FR-013**: Prose that a person wrote MUST stay in Git, as `notes/<TAG>.md`, and the database MUST NOT hold a copy. #53 asks for this, and Git then keeps its edit history. Sentences that a generator writes on the source of a tensor are data of the record and move to the database.
- **FR-010**: `persist.sh`, the merge drivers, `gram-index.json`, `exceeded.yaml`, `retired-tags.yaml` and the YAML ledger code MUST be deleted at the cutover.
- **FR-011**: The rewrite of history is in neither issue. It is an option beyond them, listed because the measurements show that history is the largest part of a full clone. Published history MUST NOT be rewritten without the owner's explicit yes. The rewrite is prepared, tested on a copy and measured before that question is put.

## Success Criteria

- **SC-001**: An export of the imported corpus equals the corpus at the commit of the import, for all records, certificates, attempts and exceeded entries.
- **SC-002**: The tracked bytes fall to those of the code, documents, catalogues and sources. The size of the database and of its compressed export are reported beside the sizes of the files that they replace.
- **SC-003**: A certification run adds no commit.
- **SC-004**: The tests for concurrent writes and for a killed worker run against a real PostgreSQL server.

## Assumptions

- The server runs on hardware that the owner already pays for. The rack host is the candidate, because it is always on. T001 of [tasks.md](tasks.md) measures its free disk and memory and proves that a GitHub runner can reach it.
