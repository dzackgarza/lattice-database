---
tag: 3SNP
name: Constructed lattice 3SNP
latex: L_{\mathrm{3SNP}}
certifications:
  derive: a3ed9c027e18b455544af8199656e651b871e96a063ea21b5ca3ed486a67a237
  form.integer_valued: 5b1d9078e8cb533a129b6b11fb5540ceb125f2c15a58343e1613340d01aa517f
  integral.elementary_primes: c6832ba8c2d434eef7a4574046a68c7731088105361d2bc1e8b49699479a63b7
  integral.genus_symbol: f1c879497d46e48b9d837bb1a7f32d6a5182e8331fc62b0a0843274042f02448
  integral.genus_class_count: 33a3f03ff1f62187a17e2cf035d750f778481f6ba3f458e1e51b7e7398d7c9fc
  integral.overlattice_count: bc6e6f68b439e3cc31997d09d3b29b3145f080e573ea806b1674c028fce53f8e
  integral.spinor_genus_count: fbbe40323a0fb39310f33ec4ea995441cbfbc0d7b12075dfdf22d69381c1316a
  integral.spinor_genera: ce2716264e2dfeedcea3943fd026557919dd42d60faf4525273bb18c19931cdc
  integral.hyperbolic_index: 5181191c9d138d8589cd50ac0c7af8cec2f8845c08f6e4fd9354b1af0e8fc4e6
  automorphisms.automorphism_group_order: 8474be4eb5ba2fa6385ef4c214e81eefb68e35e408ac44a59c9aeb22ba8923b8
  automorphisms.automorphism_group_generator_morphisms: ac4d12fe48f881125ecea9d066d3cd9c9207ead945a2aebe280872111072caa6
rank: 6
gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1, 0, 0, 0, 0]
- [0, 0, -1, 0, 0, 0]
- [0, 0, 0, -2, 0, 0]
- [0, 0, 0, 0, 2, -3]
- [0, 0, 0, 0, -3, 6]
signature: [4, 2]
determinant: 6
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1, 0, 0, 0, 0]
- [0, 0, -1, 0, 0, 0]
- [0, 0, 0, -1/2, 0, 0]
- [0, 0, 0, 0, 2, 1]
- [0, 0, 0, 0, 1, 2/3]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 12
  discriminant_group: [6]
  overlattice_count: 1
  bad_reduction_primes: [2, 3]
  quadratic_character: -24
  genus_symbol: 'I_{4,2} (2: [1^-5 2^1]_0; 3: 1^5 3^-1)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 2
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10, O(L) generator 11, O(L) generator 12, O(L) generator 13, O(L) generator 14, O(L) generator 15, O(L) generator 16, O(L) generator 17, O(L) generator 18, O(L) generator 19, O(L) generator 20, O(L) generator 21, O(L) generator 22, O(L) generator 23]
indefinite:
  isotropic: true
morphisms:
- target: 3SNP
  name: O(L) generator 1
  matrix:
  - [-1, -2, 2, 0, 0, 0]
  - [-2, -1, 2, 0, 0, 0]
  - [-2, -2, 3, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3SNP
  name: O(L) generator 2
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 3SNP
  name: O(L) generator 3
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, -1, 3]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3SNP
  name: O(L) generator 4
  matrix:
  - [0, -1, 0, 0, 0, 0]
  - [-1, 0, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3SNP
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3SNP
  name: O(L) generator 6
  matrix:
  - [-1, 0, 0, 2, 2, -3]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 2, 2, -3]
  - [-1, 0, 1, 1, 0, 0]
  - [1, 0, -1, 0, 1, 0]
  - [1, 0, -1, 0, 1, -1]
  scale: 1
- target: 3SNP
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1, -1]
  scale: 1
- target: 3SNP
  name: O(L) generator 8
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 2, -3]
  - [0, -1, 2, 0, 2, -3]
  - [0, 0, 0, 1, 0, 0]
  - [0, 1, -1, 0, -1, 3]
  - [0, 1, -1, 0, -1, 2]
  scale: 1
- target: 3SNP
  name: O(L) generator 9
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 7, 6, -6]
  - [0, 0, 0, -12, -11, 12]
  - [0, 0, 0, -8, -7, 7]
  scale: 1
- target: 3SNP
  name: O(L) generator 10
  matrix:
  - [0, 0, -1, 0, -2, 3]
  - [0, -1, 0, 0, 0, 0]
  - [1, 0, -2, 0, -2, 3]
  - [0, 0, 0, 1, 0, 0]
  - [-1, 0, 1, 0, 1, 0]
  - [-1, 0, 1, 0, 1, -1]
  scale: 1
- target: 3SNP
  name: O(L) generator 11
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 2, -1, -2, 0, 0]
  - [0, 1, 0, -2, 0, 0]
  - [0, -1, 1, 1, 0, 0]
  - [0, 0, 0, 0, -1, 3]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3SNP
  name: O(L) generator 12
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, -1, 3]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3SNP
  name: O(L) generator 13
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3SNP
  name: O(L) generator 14
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, -2, 3, 4, -5, 6]
  - [0, -3, 4, 4, -5, 6]
  - [0, 2, -2, 1, 0, 0]
  - [0, -5, 5, 0, -2, 3]
  - [0, -3, 3, 0, -1, 1]
  scale: 1
- target: 3SNP
  name: O(L) generator 15
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, -3]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 3SNP
  name: O(L) generator 16
  matrix:
  - [-3, 0, 0, 4, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [-2, 0, 0, 3, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3SNP
  name: O(L) generator 17
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 2, -3]
  - [0, -1, 2, 0, 2, -3]
  - [0, 0, 0, 1, 0, 0]
  - [0, -2, 2, 0, 2, -3]
  - [0, -1, 1, 0, 1, -1]
  scale: 1
- target: 3SNP
  name: O(L) generator 18
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, -2, 3]
  - [0, 0, 0, 0, -1, 2]
  scale: 1
- target: 3SNP
  name: O(L) generator 19
  matrix:
  - [0, 0, 1, 0, 1, -3]
  - [0, 1, 0, 0, 0, 0]
  - [-1, 0, 2, 0, 1, -3]
  - [0, 0, 0, 1, 0, 0]
  - [-1, 0, 1, 0, -1, 0]
  - [-1, 0, 1, 0, 0, -1]
  scale: 1
- target: 3SNP
  name: O(L) generator 20
  matrix:
  - [0, -1, 0, 2, -2, 3]
  - [-1, 0, 0, 2, -2, 3]
  - [0, 0, 1, 0, 0, 0]
  - [-1, -1, 0, 3, -2, 3]
  - [2, 2, 0, -4, 2, -3]
  - [1, 1, 0, -2, 1, -1]
  scale: 1
- target: 3SNP
  name: O(L) generator 21
  matrix:
  - [0, -1, 0, 0, 0, 0]
  - [-1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3SNP
  name: O(L) generator 22
  matrix:
  - [-2, 2, -3, 0, -1, 3]
  - [2, 1, 2, -4, 2, -6]
  - [3, -2, 4, 0, 1, -3]
  - [0, 2, 0, -5, 2, -6]
  - [1, -2, 1, 4, 0, 3]
  - [1, -2, 1, 4, -1, 4]
  scale: 1
- target: 3SNP
  name: O(L) generator 23
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ICX, 3ID4.
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ICX, 3ID4.
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ICX, 3ID4.
- tag: 3ID4
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ICX, 3ID4.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ICX, 3ID4.
