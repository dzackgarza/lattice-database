---
tag: 4NEE
name: Constructed lattice 4NEE
latex: L_{\mathrm{4NEE}}
certifications:
  derive: b5fa32bed703ae8002ec2c55aaa3a64cb6297845d090d962cc63fd0977134429
  form.integer_valued: 8199d80cad8ce98324720d55518eed208c80ab084c592e4501e779ed49684ad1
  integral.elementary_primes: 85cf7dcbea89c88c8df8a4fc72c8dce2067165b0b1e5abb6f6b7fe3e4ed54937
  integral.genus_symbol: d9e1290502feec926799a4a769efabb9c8f94585e0b15ff08eff387b90c785d6
  integral.genus_class_count: e5198fb184304421ec77b99ef76ec0e350c737d6d8c0d51295783445c54605a5
  integral.overlattice_count: 1920c1e600c919d2462c015c01072b7d3e95d5e8c88db4ef9a32344925a92758
  integral.spinor_genus_count: 0177b28878dfcfd04376f3f9a9e6ecd154e8141da5d03e2fc41f505a4bbf5558
  integral.spinor_genera: 6dc6aedc4851e3044545f92a57f52e7c14cdc064aacbf544ca9c55c9dfd2d394
  integral.hyperbolic_index: 8dc10ae408d96195e8e203da85e793e045b43d909c99791f3800dedc6349b29a
  automorphisms.automorphism_group_order: fbab976dcaf81e2d23e8118a8e48e3278dae63a8b50177e321dc8ddc1ed701e5
  automorphisms.automorphism_group_generator_morphisms: 0c4206329a1ec125f881b1f390c932e7cc04184748b3de06a2fabdbd1b057caa
  integral.primitive_orbits: 754c213b95a7e0f74c2a1b7cd53e953ed1b36ee5bfecff9800ce5d22c2efaa3f
  integral.modular_scale: 0b3b2ef1c21b1683ba9ef8082ae1dfa98b8a1d1365cb09c7bbf9a3134f8064c4
  integral.anisotropic_primes: fb665148df167a5616353bfa9c3bf32a339074a90a8db175d222b779698b12c2
  integral.local_representations: b9f685b9fc20893f103a7e923cb6d6a5ab415115c5a9410b3759341aebaabe1c
  integral.local_densities: 89cbb70cb9cc798c4b41e83385f7dcd195ba277c833b69e289b3c1da7618eeda
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 0, 1, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, 0, -4, 6]
- [0, 0, 0, 6, -12]
signature: [2, 3]
determinant: -12
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 0, 1, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, 0, -1, -1/2]
- [0, 0, 0, -1/2, -1/3]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 6
  modular_scale: false
  discriminant_group: [2, 6]
  overlattice_count: 4
  bad_reduction_primes: [2, 3]
  genus_symbol: 'I_{2,3} (2: [1^-3]_5 2^2; 3: 1^4 3^-1)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 1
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
      constant: 4
      z: []
      w: []
    Otilde+:
      constant: 4
      z: []
      w: []
    SOtilde:
      constant: 4
      z: []
      w: []
    SOtilde+:
      constant: 4
      z: []
      w: []
  anisotropic_primes: []
  local_representations: []
  local_densities:
  - prime: 2
    densities: [5/4, 1/2, 1/2, 49/32, 7/4, 1/2, 1/2, 23/16]
  - prime: 3
    densities: [8/9, 8/9, 32/27, 8/9, 8/9, 34/27, 8/9, 8/9]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10, O(L) generator 11, O(L) generator 12, O(L) generator 13, O(L) generator 14, O(L) generator 15, O(L) generator 16, O(L) generator 17, O(L) generator 18, O(L) generator 19, O(L) generator 20, O(L) generator 21, O(L) generator 22, O(L) generator 23]
indefinite:
  isotropic: true
morphisms:
- target: 4NEE
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 4NEE
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, -2, -1, 4, -6]
  - [0, -1, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4NEE
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4NEE
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 1, 2, -4, 6]
  - [0, 0, -1, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4NEE
  name: O(L) generator 5
  matrix:
  - [1, 0, 2, 0, 0]
  - [0, 0, -1, 0, 0]
  - [2, -1, 2, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4NEE
  name: O(L) generator 6
  matrix:
  - [7, 0, 0, 12, -24]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [6, 0, 0, 10, -21]
  - [4, 0, 0, 7, -14]
  scale: 1
- target: 4NEE
  name: O(L) generator 7
  matrix:
  - [7, 0, 0, -12, 12]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [-6, 0, 0, 10, -9]
  - [-2, 0, 0, 3, -2]
  scale: 1
- target: 4NEE
  name: O(L) generator 8
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4NEE
  name: O(L) generator 9
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 1, 2, 4, -6]
  - [0, 0, 2, 2, -3]
  - [0, 0, 1, 1, -2]
  scale: 1
- target: 4NEE
  name: O(L) generator 10
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 0, 2, -3]
  - [0, 0, 0, 1, -2]
  scale: 1
- target: 4NEE
  name: O(L) generator 11
  matrix:
  - [1, -2, 0, 0, 0]
  - [-2, 2, -1, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4NEE
  name: O(L) generator 12
  matrix:
  - [-1, 0, 4, 0, 0]
  - [-4, -1, 0, -8, 12]
  - [0, 0, -1, 0, 0]
  - [0, 0, 4, 2, -3]
  - [0, 0, 2, 1, -2]
  scale: 1
- target: 4NEE
  name: O(L) generator 13
  matrix:
  - [-1, 4, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [-4, 0, -1, -8, 12]
  - [0, 4, 0, 2, -3]
  - [0, 2, 0, 1, -2]
  scale: 1
- target: 4NEE
  name: O(L) generator 14
  matrix:
  - [-1, 0, -6, 0, 0]
  - [6, -1, 0, 12, -18]
  - [0, 0, -1, 0, 0]
  - [0, 0, -6, 2, -3]
  - [0, 0, -3, 1, -2]
  scale: 1
- target: 4NEE
  name: O(L) generator 15
  matrix:
  - [3, 2, -2, 0, 0]
  - [-2, -1, 2, 0, 0]
  - [2, 2, -1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4NEE
  name: O(L) generator 16
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 2, -4, 6]
  - [0, 0, 1, 0, 0]
  - [0, 0, -2, 2, -3]
  - [0, 0, -1, 1, -1]
  scale: 1
- target: 4NEE
  name: O(L) generator 17
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, -2, 3]
  - [0, 0, 0, -1, 2]
  scale: 1
- target: 4NEE
  name: O(L) generator 18
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 2, 1, -2, 6]
  - [0, -1, 0, -1, 0]
  - [0, -1, 0, 0, -1]
  scale: 1
- target: 4NEE
  name: O(L) generator 19
  matrix:
  - [-1, 0, -2, 0, 0]
  - [-2, 1, -2, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4NEE
  name: O(L) generator 20
  matrix:
  - [-5, -2, 2, -8, 12]
  - [2, 1, 0, 4, -6]
  - [-2, 0, 3, -2, 6]
  - [-4, -2, 1, -7, 9]
  - [-2, -1, 0, -4, 5]
  scale: 1
- target: 4NEE
  name: O(L) generator 21
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4NEE
  name: O(L) generator 22
  matrix:
  - [-1, 2, 4, -4, 12]
  - [0, -1, -2, 2, -6]
  - [-2, 2, 3, -4, 12]
  - [0, 0, -1, 2, -3]
  - [0, 0, 0, 1, -1]
  scale: 1
- target: 4NEE
  name: O(L) generator 23
  matrix:
  - [7, -6, -8, 12, -36]
  - [-4, 7, 6, -10, 30]
  - [-2, 2, 3, -4, 12]
  - [4, -4, -5, 9, -24]
  - [4, -4, -5, 8, -23]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 0016, 3ID5.
- tag: '0016'
  relation: This presentation is obtained by orthogonal sum of 0001, 0016, 3ID5.
- tag: 3ID5
  relation: This presentation is obtained by orthogonal sum of 0001, 0016, 3ID5.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0016, 3ID5.
