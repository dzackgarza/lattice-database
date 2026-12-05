---
tag: 4JUC
name: Constructed lattice 4JUC
latex: L_{\mathrm{4JUC}}
certifications:
  derive: 8072ffbfcec30d146fb3b5f38234850d7793056cf0862be700a4989bc10cabbe
  form.integer_valued: 52de94c6679d662cc74e53db78508ac1157840fefc28721b70aadfbb2da7c1e9
  integral.elementary_primes: 20374ac4d47aee76e5c1e3a120c1ee2683dc67984e057564c1174b7b9e41ac7a
  integral.genus_symbol: cbd211844ce8b6e4123b7c5d086c5a889980c406404a0310068fac27c93bb779
  integral.genus_class_count: fbbb0e508d1ff8dd6ff77ccf6141680663c3247086527f977cd1eec728e50788
  integral.overlattice_count: 5359ef76ddc22d8541905f426db6d63b4310fbc987a940b8e4bdd6b773049dfa
  integral.spinor_genus_count: ff03adb4ec3b9116a207517a3a11f0de7a87892fe0675278ca605000c6bcaabf
  integral.spinor_genera: 6025e41625f413496b703222b16648a087f0e7e6b7106174fd2bedc96425e9a3
  automorphisms.automorphism_group_order: c82a101b49d225b625cbaa9b6d2bbfeb43a2ffa449f323e9dbf25e688703ac0d
  automorphisms.automorphism_group_generator_morphisms: c624a8da02b0f3add99f19dedf3c32e8375ca97eb7e87461a634d634ee7f839f
  integral.primitive_orbits: 3a0f4b3abe684c768dc1722da66cdb8e1d13fe745a93b674dbb1682f6afc1aa8
  integral.modular_scale: f4c92bdb7080dee03cacc88faee80b377d4f86a8930e94d809ba54ecc1ca8d99
  integral.anisotropic_primes: f2a903ea48e821a18f9f7d4fabfaf0450715825c41125528b1037c3e61450772
  integral.local_representations: 90c7e188594ec9d8eddf1f0fce632ecd843b78e2b2c1ea283f4c43fbc2226b36
  integral.local_densities: f8e8017199b71a9d401b8f50ced6d91acedadf066e44eece466519700a3dda48
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, -2, 0, 0, 0]
- [0, 0, -2, 0, 0]
- [0, 0, 0, -2, 3]
- [0, 0, 0, 3, -6]
signature: [1, 4]
determinant: 12
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, -1/2, 0, 0, 0]
- [0, 0, -1/2, 0, 0]
- [0, 0, 0, -2, -1]
- [0, 0, 0, -1, -2/3]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 12
  modular_scale: false
  discriminant_group: [2, 6]
  overlattice_count: 2
  bad_reduction_primes: [2, 3]
  genus_symbol: 'I_{1,4} (2: [1^-3 2^2]_7; 3: 1^4 3^1)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  primitive_orbits:
    O:
      constant: 2
      z: []
      w: []
    O+:
      constant: 2
      z: []
      w: []
    SO:
      constant: 2
      z: []
      w: []
    SO+:
      constant: 2
      z: []
      w: []
    Otilde:
      constant: 3
      z: []
      w: []
    Otilde+:
      constant: 3
      z: []
      w: []
    SOtilde:
      constant: 3
      z: []
      w: []
    SOtilde+:
      constant: 3
      z: []
      w: []
  anisotropic_primes: []
  local_representations: []
  local_densities:
  - prime: 2
    densities: [1, 1, 3/4, 17/16, 1, 1, 5/4, 17/16]
  - prime: 3
    densities: [8/9, 8/9, 34/27, 8/9, 8/9, 32/27, 8/9, 8/9]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9]
indefinite:
  isotropic: true
morphisms:
- target: 4JUC
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 4JUC
  name: O(L) generator 2
  matrix:
  - [3, 0, -4, 0, 0]
  - [0, 1, 0, 0, 0]
  - [2, 0, -3, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4JUC
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 1, -1]
  scale: 1
- target: 4JUC
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, -1, 3]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4JUC
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4JUC
  name: O(L) generator 6
  matrix:
  - [5, 4, -4, 2, 0]
  - [-2, -1, 2, -1, 0]
  - [2, 2, -1, 1, 0]
  - [-4, -4, 4, -1, 0]
  - [-2, -2, 2, -1, 1]
  scale: 1
- target: 4JUC
  name: O(L) generator 7
  matrix:
  - [19, 0, -24, 6, 0]
  - [0, 1, 0, 0, 0]
  - [12, 0, -15, 4, 0]
  - [-12, 0, 16, -3, 0]
  - [-6, 0, 8, -2, 1]
  scale: 1
- target: 4JUC
  name: O(L) generator 8
  matrix:
  - [9, 4, -12, 0, 0]
  - [-2, 0, 3, 0, 0]
  - [6, 3, -8, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4JUC
  name: O(L) generator 9
  matrix:
  - [13, 0, -12, 0, 12]
  - [0, 1, 0, 0, 0]
  - [6, 0, -5, 0, 6]
  - [-12, 0, 12, 1, -12]
  - [-8, 0, 8, 0, -7]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 3ICX, 3ICX, 3ID3.
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 0001, 3ICX, 3ICX, 3ID3.
- tag: 3ID3
  relation: This presentation is obtained by orthogonal sum of 0001, 3ICX, 3ICX, 3ID3.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 3ICX, 3ICX, 3ID3.
