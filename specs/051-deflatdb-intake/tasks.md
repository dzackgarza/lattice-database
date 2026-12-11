# Tasks: DefLatDB intake

Prerequisites: [specification](spec.md), [implementation plan](plan.md), [source and owner interfaces](research.md), [CLI contract](contracts/cli.md).

### Unit 1: T001
Paths: src/latticedb/invariant_models.py, src/latticedb/genus.py, src/latticedb/sage_genus.py, README.md, tests/source_intake/test_deflatdb_mass.py

- [ ] T001 [US4] Land the optional exact definite genus mass field and the normal certification dispatch to the preamble's mass formula; preserve the existing certificate contract. Acceptance: the existing Sage runtime computes 3/16 for the two-class rank-three genus, and the real request/record/certificate path preserves the exact rational result. Focused check: `just test-file tests/source_intake/test_deflatdb_mass.py`.

### Unit 2: T002, T003
Paths: src/latticedb/catalogues.py, src/latticedb/corpus.py, src/latticedb/checks/catalogues.py, src/latticedb/deflatdb.py, src/latticedb/cli.py, justfile, .gitignore, sources/deflatdb/**, README.md, tests/source_intake/test_deflatdb.py, tests/source_intake/fixtures/deflatdb/**, lattices/*.md, gram-index.json

- [ ] T002 [US1] Implement direct pinned archive reading, exact source inventory/count/mass validation, deterministic manifest generation and ordinary source-backed genus catalogue loading, retaining the explicit-list rule. Land all 8,676 source records and upstream license, grouped CLI fetch/genera/member/members/verify-source and just access. Acceptance: actual pinned inventory and 16,017,165 rows account for the published source; read a real bounded window, reject a corrupt archive, and preserve explicit genus semantics.
- [ ] T003 [US2] Implement selective materialization and streaming exact-Gram joins without bulk expansion. Preserve existing cards, tags, bases, certificates and conflicting claims. Attach source provenance to every existing exact baseline match (806); use the complete current index and verify affected cards, with no index rebuild in the sparse delivery checkout. Acceptance: exact match, new card, repeated materialization, source conflict and complete exact-join counts. Focused check for T002–T003: `just test-file tests/source_intake/test_deflatdb.py`; complete verification: `just deflatdb verify-source` with the pinned archives. Persist actual source checks and joins; no substitute test of a synthetic manifest alone.

### Unit 3: T004, T005
Paths: src/latticedb/deflatdb.py, src/latticedb/cli.py, lookup.sage, tests/source_intake/test_deflatdb.py, README.md, lattices/*.md, gram-index.json, certificates/*.yaml

- [ ] T004 [US3] Implement exact signed rational reduction and actual owned genus matching, return rescaled representatives, expose the Sage helper and CLI lookup. Implement exact isometry collation over selected tags; store cross-basis witnesses as standard morphisms. Acceptance: the determinant-10 rank-three genus at scale -3/2, actual positive/negative isometry decisions and a correct persisted cross-basis witness; no false negative on undecided cases.
- [ ] T005 [US4] Implement independent benchmark against source mass, class count, orders, genus and enumeration/isometry correspondence. Use ordinary card and certificate owners, distinguish source claims, reuse completed evidence, and report mismatches. Exercise the full determinant-10 genus, persist selected computed results and actual witnesses, and verify current site/corpus compatibility without expanding the source. Focused check for T004–T005: `just test-file tests/source_intake/test_deflatdb.py`. Run the real small-genus benchmark and retain its evidence. Deliver all original FR-001–010 and SC-001–005.

Dependencies: T001 before T005; T002 before T003 and T004; T003 and T004 before T005. Units are ordered as written; no extra process or independent cache.
