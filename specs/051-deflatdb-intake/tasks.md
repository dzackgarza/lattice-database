<!-- GENERATED FROM plan.json — DO NOT EDIT -->

# Tasks: DefLatDB intake

- **Feature:** `051-deflatdb-intake`
- **Workflow:** `owner-sdd`

## Milestone v1.0: Tasks: DefLatDB intake
- **Deliverable:** Tasks: DefLatDB intake
- **Inspect:** `see plan.md`
- **Acceptance:** `just test`
- **Budget:** 4h

### U01 (T001) — 1h [standard]
Paths: src/latticedb/invariant_models.py, src/latticedb/genus.py, src/latticedb/sage_genus.py, README.md, tests/source_intake/test_deflatdb_mass.py
- [x] T001 [US4] Land the optional exact definite genus mass field and the normal certification dispatch to the preamble's mass formula; preserve the existing certificate contract. Acceptance: the existing Sage runtime computes 3/16 for the two-class rank-three genus, and the real request/record/certificate path preserves the exact rational result. Focused check: `just test-file tests/source_intake/test_deflatdb_mass.py`.
  - Acceptance: see spec.md and plan.md

### U02 (T002, T003) — 1h [standard]
Paths: src/latticedb/catalogues.py, src/latticedb/corpus.py, src/latticedb/checks/catalogues.py, src/latticedb/deflatdb.py, src/latticedb/cli.py, justfile, .gitignore, sources/deflatdb/**, README.md, tests/source_intake/test_deflatdb.py, tests/source_intake/fixtures/deflatdb/**, lattices/*.md, gram-index.json
- [x] T002 [US1] Implement direct pinned archive reading, exact source inventory/count/mass validation, deterministic manifest generation and ordinary source-backed genus catalogue loading, retaining the explicit-list rule. Land all 8,676 source records and upstream license, grouped CLI fetch/genera/member/members/verify-source and just access. Acceptance: actual pinned inventory and 16,017,165 rows account for the published source; read a real bounded window, reject a corrupt archive, and preserve explicit genus semantics.
  - Acceptance: see spec.md and plan.md
- [x] T003 [US2] Implement selective materialization and streaming exact-Gram joins without bulk expansion. Preserve existing cards, tags, bases, certificates and conflicting claims. Attach source provenance to every existing exact baseline match (806); use the complete current index and verify affected cards, with no index rebuild in the sparse delivery checkout. Acceptance: exact match, new card, repeated materialization, source conflict and complete exact-join counts. Focused check for T002–T003: `just test-file tests/source_intake/test_deflatdb.py`; complete verification: `just deflatdb verify-source` with the pinned archives. Persist actual source checks and joins; no substitute test of a synthetic manifest alone.
  - Acceptance: see spec.md and plan.md

### U03 (T004, T005) — 1h [standard]
Paths: src/latticedb/deflatdb.py, src/latticedb/cli.py, lookup.sage, tests/source_intake/test_deflatdb.py, README.md, lattices/*.md, gram-index.json, certificates/*.yaml
- [x] T004 [US3] Implement exact signed rational reduction and actual owned genus matching, return rescaled representatives, expose the Sage helper and CLI lookup. Implement exact isometry collation over selected tags; store cross-basis witnesses as standard morphisms. Acceptance: the determinant-10 rank-three genus at scale -3/2, actual positive/negative isometry decisions and a correct persisted cross-basis witness; no false negative on undecided cases.
  - Acceptance: see spec.md and plan.md
- [x] T005 [US4] Implement independent benchmark against source mass, class count, orders, genus and enumeration/isometry correspondence. Use ordinary card and certificate owners, distinguish source claims, reuse completed evidence, and report mismatches. Exercise the full determinant-10 genus, persist selected computed results and actual witnesses, and verify current site/corpus compatibility without expanding the source. Focused check for T004–T005: `just test-file tests/source_intake/test_deflatdb.py`. Run the real small-genus benchmark and retain its evidence. Deliver all original FR-001–010 and SC-001–005.
  - Acceptance: see spec.md and plan.md

### U04 (T006, T007, T008, T009, T010, T011) — 1h [standard]
Paths: justfile, src/latticedb/deflatdb.py, lattices/6JSE.md, tests/source_intake/test_deflatdb.py
- [x] T006 Mark the DefLatDB recipe private, retaining its direct invocation, per independent review F1 (justfile public/private discipline).
  - Acceptance: see spec.md and plan.md
- [x] T007 Remove exception-message matching in the source and scaled-lookup tests per F2 (POLICY.NO_EXACT_STRING_PROOF).
  - Acceptance: see spec.md and plan.md
- [x] T008 Exercise the public Sage-session helpers with exact source Gram tensors, signed rational scale and an absent genus per F3.
  - Acceptance: see spec.md and plan.md
- [x] T009 Exercise all metadata filters at the CLI and the valid, corrupt and missing supplied archive-directory branches of fetch per F4.
  - Acceptance: see spec.md and plan.md
- [x] T010 Author independently enumerated presentations with preamble provenance and explicit source-class isometry evidence; correct existing 6JSE attribution without changing its Gram or witness, per F5 and FR-005/009. Verify persistence and idempotence.
  - Acceptance: see spec.md and plan.md
- [x] T011 Remove the redundant ordinal assertion and unused representative in the scaled-lookup test per F6 (POLICY.NO_SMOKE_PROOF).
  - Acceptance: see spec.md and plan.md
