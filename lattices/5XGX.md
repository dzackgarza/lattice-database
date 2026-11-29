---
tag: 5XGX
name: Constructed lattice 5XGX
latex: L_{\mathrm{5XGX}}
certifications:
  derive: d69cccf5efcf9475bc9e6a6eb6302d785596ce391d37f19b89f5ffc3d50cf3ae
  form.integer_valued: 584937962a3f182b1250e097ea2035964d77daee012c3813c3e22abea8bae231
  integral.elementary_primes: 8701de0c6e4d46f6901417b835eedf2d4b259ef1615589719772dcfed5444855
  integral.genus_symbol: 9681d95bbfb8233036711fc2cbc2fb30c0ec6d170178689bba54a0e3383d504e
  integral.genus_class_count: 4e536c150b694a0e7853249e251d8f5d26fbd5d7303cab875fa11492087b411e
  integral.overlattice_count: e9312d78d73461361df208d9577a5c78678343464ab7ceb01daca33ec66e41ae
  integral.spinor_genus_count: bcfa2a1af3af56eafe7aa55ff2bf66a23610c81887a1efd2af3233d00af501f0
  integral.spinor_genera: 92ee3fd7470341fff11b3e0c5b427d2888980c74c601e02e3d151f5a4e96824b
  integral.hyperbolic_index: fa6ef693b670fc7453e53fa88c0f9604e2027b405d8304043e07ec3067e8f849
  automorphisms.automorphism_group_order: 562c78a91fbcc47b77d6683d0ad15a2b08af9eae6ba3a533a6ac0582258fd89d
  automorphisms.automorphism_group_generator_morphisms: 2fb68d9bbf824ad4c22ea4cd976b6967ba2dc61def2559451aa5866e1f3d2cf8
rank: 5
gram_tensor:
- [2, 0, 0, 0, 0]
- [0, -2, 3, 0, 0]
- [0, 3, -6, 0, 0]
- [0, 0, 0, -2, 3]
- [0, 0, 0, 3, -6]
signature: [1, 4]
determinant: 18
definiteness: indefinite
dual_gram_tensor:
- [1/2, 0, 0, 0, 0]
- [0, -2, -1, 0, 0]
- [0, -1, -2/3, 0, 0]
- [0, 0, 0, -2, -1]
- [0, 0, 0, -1, -2/3]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: even
  level: 12
  discriminant_group: [3, 6]
  overlattice_count: 1
  bad_reduction_primes: [2, 3]
  genus_symbol: 'II_{1,4} (2: 1^4 [2^1]_1; 3: 1^-3 3^2)'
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
- target: 5XGX
  name: O(L) generator 1
  matrix:
  - [7, -6, 12, 0, 0]
  - [0, 1, 0, 0, 0]
  - [-4, 4, -7, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5XGX
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, -1, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5XGX
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 1, -1]
  scale: 1
- target: 5XGX
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, -1, 3]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5XGX
  name: O(L) generator 5
  matrix:
  - [3, -2, 3, 1, 0]
  - [2, -1, 3, 1, 0]
  - [0, 0, 1, 0, 0]
  - [-4, 4, -6, -1, 0]
  - [-2, 2, -3, -1, 1]
  scale: 1
- target: 5XGX
  name: O(L) generator 6
  matrix:
  - [25, -24, 42, 0, 0]
  - [12, -11, 21, 0, 0]
  - [-8, 8, -13, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5XGX
  name: O(L) generator 7
  matrix:
  - [295, -252, 504, 0, 42]
  - [0, 1, 0, 0, 0]
  - [-168, 144, -287, 0, -24]
  - [-84, 72, -144, 1, -12]
  - [-56, 48, -96, 0, -7]
  scale: 1
- target: 5XGX
  name: O(L) generator 8
  matrix:
  - [49, -42, 84, 0, 6]
  - [0, 0, 0, -2, 3]
  - [-28, 24, -48, -1, -2]
  - [-12, 10, -21, 0, 0]
  - [-8, 7, -14, 0, 0]
  scale: 1
related:
- tag: '0002'
  relation: This presentation is obtained by orthogonal sum of 0002, 3ID3, 3ID3.
- tag: 3ID3
  relation: This presentation is obtained by orthogonal sum of 0002, 3ID3, 3ID3.
---

The selected Gram tensor is obtained by orthogonal sum of 0002, 3ID3, 3ID3.
