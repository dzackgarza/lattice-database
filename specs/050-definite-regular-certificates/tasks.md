<!-- GENERATED FROM plan.json — DO NOT EDIT -->

# Tasks: definite certificate repair (dzackgarza/lattice-database#50)

- **Feature:** `050-definite-regular-certificates`
- **Workflow:** `owner-sdd`

## Milestone v1.0: Tasks: definite certificate repair
- **Deliverable:** Tasks: definite certificate repair
- **Inspect:** `see plan.md`
- **Acceptance:** `just test`
- **Budget:** 3h

### U01 (T001) — 1h [standard]
- [ ] T001 (FR-001–002) Establish the historical cause and exact repair of run 44624851354 using its pinned card, ledger and verifier; start with 02U9. Compare historical and current values, conditional hypotheses and three-way card citation / expected digest / completed ledger digest using certificates.py, invariant_models.py and checks/records.py. Reproduce the historical discrepancy or prove the actual causal repair from revision history. If a current defect is demonstrated, commit its focused failing proof and correct it at its owner. **Acceptance:** exact historical cause/correction and current 02U9 integrity, with matching permanent evidence retained; no fictitious current red requirement.
  - Acceptance: see spec.md and plan.md

### U02 (T002) — 1h [standard]
- [ ] T002 (FR-002–003) Establish exact three-way integrity and correct mathematical values for 02XN, 03EP, 05VD, 06NV, 06O4, 3ICJ, 3ICK, 3ICR and 02U9. Preserve conditionality and source locators. Reuse the successful original shard 0/16 and 1/16 jobs of run 47646418014 when their verification inputs still match, or obtain affected public `latticedb verify --shard 0/16` and `--shard 1/16` results. Repair demonstrated defects at the responsible owner; do not recompute valid permanent certificates. **After:** T001. **Acceptance:** all nine named records verified, not an assumption that the entire gate passes.
  - Acceptance: see spec.md and plan.md

### U03 (T003) — 1h [standard]
- [ ] T003 (FR-003) Establish the original required whole-repository verification result. Read the actual problem lists of the six failing shards in run 47646418014 and any newer relevant verify run. For each distinct demonstrated cause, reproduce a focused real discrepancy, correct its actual owner and verify the unchanged regression. Obtain the required complete published verify result, reusing unchanged passing evidence. **After:** T002 for original issue closure. **Acceptance:** actual full gate green at the required published source/input tuple.
  - Acceptance: see spec.md and plan.md
