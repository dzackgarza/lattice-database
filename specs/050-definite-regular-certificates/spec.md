# Definite regular and spinor-regular certificate repair

Authority: [#50](https://github.com/dzackgarza/lattice-database/issues/50), source revision `7f4fe42fc42fac7628e7f76eb2281618fb50ea0a`, issue updated 2026-12-05T19:49:55Z. The original issue retains its complete acceptance.

Repair the actual failure from run 44624851354 at ff3a497 on definite.regular / definite.spinor_regular. The exact nine cards are 02XN, 03EP, 05VD, 06NV, 06O4, 3ICJ, 3ICR, 02U9, 3ICK. Preserve their mathematical identities and certificate meanings.

- FR-001: Reproduce on 02U9 and distinguish incorrect stored mathematical data from a defect in the certifying computation.
- FR-002: Correct the actual responsible owner under a focused failing regression, verifying mathematical correctness rather than forcing data to match a program.
- FR-003: All nine cards pass public verification and the required repository certification gate at the actual published revision.

The broader Coble-lattice question is the programme context, not a substitute target. #7 and #43 retain their own requirements.
