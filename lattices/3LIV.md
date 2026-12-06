---
tag: 3LIV
name: Constructed lattice 3LIV
latex: L_{\mathrm{3LIV}}
certifications:
  derive: 59b87ad25a683cefabf048bf9dace7d5586211ece81056a6c7e40126e300a58a
  form.integer_valued: b4a7e517c70b34cbc2f0d3f7d2661db6670f65d45a3dea2df15c283df51bd34e
  integral.elementary_primes: 316273e2da79076f308f6be3eaa2acbcb37a8c66a5c7b2ec2bd3d1136f1fed4d
  integral.genus_symbol: 1f9cea88bd09d3ca235bce99b9a11b125f99bc59eedcb77a7280affe2f343d5a
  integral.genus_class_count: b66813c4737716daed520c9eef7ba95d167ecc85b261884bd7a7c86191a1bc39
  integral.overlattice_count: c45c088cd31c7aae5b9e4bc59ff0e7f16059ebf9cb8fa82957152675241df6ec
  integral.spinor_genus_count: e8fe612ff0b272c823678537793ad0db7725ce08151e4b112616f44b44ab0dbc
  integral.spinor_genera: 28c40bbeb0d2a1a7e81f3f147fd3378d13ae4ebf1661aa5f96e2508c3d1651d3
  integral.hyperbolic_index: 04beb18e0f65a9bdbe71d232c70b4f221551a01facc1039d684f7d24017a76a9
  automorphisms.automorphism_group_order: 66a6ef53fcae5b8ba9a3c06cc0ea9c295d795fa339f1d0173b373edb7402841c
  automorphisms.automorphism_group_generator_morphisms: d8470d6060211ec8e7fcb8ef0c374a889f9df449583fadd8474fa870849f93ea
rank: 6
gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1, 0, 0, 0, 0]
- [0, 0, 1, 0, 0, 0]
- [0, 0, 0, -1, 0, 0]
- [0, 0, 0, 0, 2, 0]
- [0, 0, 0, 0, 0, 2]
signature: [5, 1]
determinant: -4
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1, 0, 0, 0, 0]
- [0, 0, 1, 0, 0, 0]
- [0, 0, 0, -1, 0, 0]
- [0, 0, 0, 0, 1/2, 0]
- [0, 0, 0, 0, 0, 1/2]
form:
  integer_valued: true
integral:
  elementary_primes: [2]
  parity: odd
  level: 4
  discriminant_group: [2, 2]
  overlattice_count: 2
  bad_reduction_primes: [2]
  quadratic_character: 1
  genus_symbol: 'I_{5,1} (2: [1^4 2^2]_4)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 1
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8]
indefinite:
  isotropic: true
morphisms:
- target: 3LIV
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 3LIV
  name: O(L) generator 2
  matrix:
  - [0, -1, -1, -1, 0, 0]
  - [-1, 0, -1, -1, 0, 0]
  - [-1, -1, 0, -1, 0, 0]
  - [1, 1, 1, 2, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3LIV
  name: O(L) generator 3
  matrix:
  - [0, 0, 0, -1, -2, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [1, 0, 0, 2, 2, 0]
  - [-1, 0, 0, -1, -1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3LIV
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 3LIV
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 0, 1]
  - [0, 0, 0, 0, 1, 0]
  scale: 1
- target: 3LIV
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3LIV
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3LIV
  name: O(L) generator 8
  matrix:
  - [0, 1, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 3ICW, 0002, 0002.
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 3ICW, 0002, 0002.
- tag: '0002'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 3ICW, 0002, 0002.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0001, 0001, 3ICW, 0002, 0002.
