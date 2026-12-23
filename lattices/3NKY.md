---
tag: 3NKY
name: Constructed lattice 3NKY
latex: L_{\mathrm{3NKY}}
certifications:
  derive: 0702fbf51e63bf2fb653b9e8013bd2dfee1352e746a18a1544f30491a99d9584
  form.integer_valued: 0c7653110e4fc515b8bae3e4b6c6db1dd300b31a5b2051a6ff5efe1fe58063ac
  integral.elementary_primes: 0c106eac7b8695de6d9582c1680e8154baa255faf42699e33387ad6506f668a7
  integral.genus_symbol: 087d3b80aaa2a3b10a41616185b2ec61706fe22a644297aacb494ca8aff2823d
  integral.genus_class_count: 12aa8fc48c62874355d0c68b90320e1ddd1d4ba51d6c4ba557596967aa468e86
  definite.genus_mass: 105e093f57a8dfe5ecd0fb39e9c8b86c80eb7907352cb6312abe0d6372300e22
  integral.overlattice_count: 1dab7f96ddd8e39f1431ed3ab382573aed34b8b2cbef860d522db9a074cd53a0
  integral.spinor_genus_count: eb7ea7738f801d838fa1205f040bf888b0a3e0a0060ccf10c33c6f709d541ced
  integral.spinor_genera: 0b2ff9c732488d5196c4bf4fa301fb44fb0c0a47224fca146e3302460f48f961
  integral.hyperbolic_index: d4a07a209acaa06effe101d5cb3256a13553335fac2b652b18aa085d97a96828
  definite.automorphism_group_order: 5c5aba2c86591de6abc3d0a9b0d86e34707120916b20524e0cb6a8c71c138d74
  definite.automorphism_group_generator_morphisms: 58df42181dc2261eaae91944ee604b6ebb5a3f729f11ecefa76f01901f40be5d
  integral.discriminant_sequence: 818f88ee6936c4401cb1bd51c5085dfaf3523c972dd03d8d06fd15331262c1ef
rank: 6
gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1, 0, 0, 0, 0]
- [0, 0, 1, 0, 0, 0]
- [0, 0, 0, 2, 0, 0]
- [0, 0, 0, 0, 4, -2]
- [0, 0, 0, 0, -2, 4]
signature: [6, 0]
determinant: 24
definiteness: positive_definite
dual_gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1, 0, 0, 0, 0]
- [0, 0, 1, 0, 0, 0]
- [0, 0, 0, 1/2, 0, 0]
- [0, 0, 0, 0, 1/3, 1/6]
- [0, 0, 0, 0, 1/6, 1/3]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 12
  discriminant_group: [2, 2, 6]
  discriminant_sequence:
    discriminant_factors: [2, 2, 6]
    discriminant_basis_lifts:
    - ['0', '0', '0', 1/2, '0', '0']
    - ['0', '0', '0', '0', 1/2, '0']
    - ['0', '0', '0', '0', -1/6, 1/6]
    discriminant_quadratic_gram:
    - [1/2, '0', '0']
    - ['0', '0', 1/2]
    - ['0', 1/2, 1/3]
    discriminant_group_order: 12
    discriminant_generators:
    - - [1, 0, 0]
      - [0, 1, 3]
      - [0, 1, 4]
    - - [1, 0, 0]
      - [0, 1, 3]
      - [0, 0, 1]
    - - [1, 0, 0]
      - [0, 1, 3]
      - [0, 0, 5]
    image_generators:
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 1]
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 1]
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 1]
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 1]
    - - [1, 0, 0]
      - [0, 0, 3]
      - [0, 1, 5]
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 1, 5]
    image_order: 12
    kernel_order: 96
    coset_representatives:
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 1]
    mm_trivial: true
    image_normal: true
    quotient_generator_cosets: [0, 0, 0]
    quotient_multiplication:
    - [0]
  overlattice_count: 4
  bad_reduction_primes: [2, 3]
  quadratic_character: -24
  genus_symbol: 'I_{6,0} (2: [1^-3 2^3]_0; 3: 1^-5 3^1)'
  genus_class_count: 4
  spinor_genus_count: 1
  spinor_genera: [4]
  hyperbolic_index: 0
definite:
  genus_mass: 23/4608
  minimum: 1
  kissing_number: 6
  automorphism_group_order: 1152
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6]
  minimal_vectors:
  - [-1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  perfect: false
  theta_series: [1, 6, 14, 20, 36, 76, 120, 168, 242]
  root_system: [A3, A1]
  roots:
  - type: B3
    scale: 1/2
    simple_roots:
    - [1, -1, 0, 0, 0, 0]
    - [0, 1, -1, 0, 0, 0]
    - [0, 0, 1, 0, 0, 0]
  - type: G2
    scale: 2
    simple_roots:
    - [0, 0, 0, 0, 0, 1]
    - [0, 0, 0, 0, 1, -1]
  - type: A1
    scale: 1
    simple_roots:
    - [0, 0, 0, 1, 0, 0]
root_sublattice:
  invariant_factors: [1, 1, 1, 1, 1, 1]
  norms: [1, 2, 4]
morphisms:
- target: 3NKY
  name: O(L) generator 1
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3NKY
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3NKY
  name: O(L) generator 3
  matrix:
  - [0, 0, 1, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3NKY
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3NKY
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, -1]
  - [0, 0, 0, 0, 1, 0]
  scale: 1
- target: 3NKY
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, -1]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 0002, 3ID2.
- tag: '0002'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 0002, 3ID2.
- tag: 3ID2
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 0002, 3ID2.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0001, 0001, 0002, 3ID2.
