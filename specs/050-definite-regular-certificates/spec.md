# Definite regular and spinor-regular certificate repair

Authority: [#50](https://github.com/dzackgarza/lattice-database/issues/50), source revision `4d2e127af032aaf01fc320079e8da2ec08183dd1`, including independent specification finding LDB-050-REPRO-01. The original issue retains its complete acceptance.

Repair the actual discrepancy in run 44624851354 at ff3a497 on definite.regular / definite.spinor_regular for 02XN, 03EP, 05VD, 06NV, 06O4, 3ICJ, 3ICR, 02U9 and 3ICK. Preserve the mathematical identities and certificate meanings.

- FR-001: Establish the historical cause and exact correction of the original discrepancy, by reproducing the historical inputs and verifier or establishing its causal repair from revision history. Do not assert a failing current reproduction without evidence.
- FR-002: Establish the exact stored mathematical values and three-way certificate integrity for the nine named cards. Correct any demonstrated defect at its owner under a focused red regression. Preserve matching permanent certificates.
- FR-003: Obtain the actual public verification results for the nine cards and the required whole-repository verification gate at the relevant published revision.

The source revision of run [47646418014](https://github.com/dzackgarza/lattice-database/actions/runs/47646418014) is 7f4fe42fc42fac7628e7f76eb2281618fb50ea0a. Its original shards 0/16 and 1/16 passed; shards 7, 10, 11, 13, 14, 15 failed. The old discrepancy is not a demonstrated current failure. The full gate remains required; its remaining failures have not been attributed to the original nine cards. The operational dependencies #7 and #43 retain their separate mathematical obligations.
