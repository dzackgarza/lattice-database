---
tag: 4QDL
name: Constructed lattice 4QDL
latex: L_{\mathrm{4QDL}}
certifications:
  derive: 6f3cfb70b81b84f6bda364796e9c6bb95fa8b3054f0857d0c51da6f34e990951
  form.integer_valued: 62b99adcc715634808f720f0a09508267eb167eef71fce0d7f76b698f76e80b0
  integral.elementary_primes: f8967aa7fcc437f65da7fb999afd1df3d5a20b6730a2fc1ead94c3934faf55e8
  integral.genus_symbol: 2e7fc2198e8ff7e1fbd34317d268d26bbbab8fad8812149cec07676be5c9a7a3
  integral.genus_class_count: da4ac4670ef9821341e7904676fe8be68d32be51da6e0449a9863ac36e5dfce1
  integral.overlattice_count: b52c7e6d4e5cc95e27bcf31a3994a240bd99f6ffea92364d69432416e95c7fdb
  integral.spinor_genus_count: c8221c2465bad7db7772b6fe0ddec0dc735378363b6344e3ac3b8ca3d034f627
  integral.spinor_genera: 70e73e9f57d398a6203f427a6423bd5aa25644f8e8d6c9f076f35b35b01b331d
  integral.hyperbolic_index: bc6689ea08e89d9414839235f39f7e834f470b7dcaedd794ff4fe0eef197fe7e
  automorphisms.automorphism_group_order: 8cffa321e310ff99e5be0df4baa6e9cb033a9a727fe16f4a9243706a025c0747
  automorphisms.automorphism_group_generator_morphisms: 7de4fd610a58381886b74e562a08b9eaae88d320fe922dfa3b06c47918f559c5
rank: 6
gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, -4, 2, 0, 0, 0]
- [0, 2, -4, 0, 0, 0]
- [0, 0, 0, -4, 2, 0]
- [0, 0, 0, 2, -4, 2]
- [0, 0, 0, 0, 2, -4]
signature: [1, 5]
determinant: -384
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, -1/3, -1/6, 0, 0, 0]
- [0, -1/6, -1/3, 0, 0, 0]
- [0, 0, 0, -3/8, -1/4, -1/8]
- [0, 0, 0, -1/4, -1/2, -1/4]
- [0, 0, 0, -1/8, -1/4, -3/8]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 48
  discriminant_group: [2, 2, 2, 2, 24]
  overlattice_count: 122
  bad_reduction_primes: [2, 3]
  quadratic_character: 24
  genus_symbol: 'I_{1,5} (2: [1^1]_1 2^4:[8^-1]_5; 3: 1^-5 3^-1)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 0
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10]
indefinite:
  isotropic: true
morphisms:
- target: 4QDL
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 4QDL
  name: O(L) generator 2
  matrix:
  - [5, 0, 0, 8, -8, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [-1, 0, 0, -1, 2, 0]
  - [2, 0, 0, 4, -3, 0]
  - [1, 0, 0, 2, -2, 1]
  scale: 1
- target: 4QDL
  name: O(L) generator 3
  matrix:
  - [7, -12, 0, 0, 0, 0]
  - [4, -7, 0, 0, 0, 0]
  - [2, -4, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4QDL
  name: O(L) generator 4
  matrix:
  - [3, -2, -2, 4, -2, 0]
  - [1, 0, -1, 2, -1, 0]
  - [1, -1, 0, 2, -1, 0]
  - [-1, 1, 1, -1, 1, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4QDL
  name: O(L) generator 5
  matrix:
  - [3, 0, 0, 4, 0, -4]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [-1, 0, 0, -1, 0, 2]
  - [0, 0, 0, 0, 1, 0]
  - [1, 0, 0, 2, 0, -1]
  scale: 1
- target: 4QDL
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 0, 0, -1]
  - [0, 0, 0, -1, 1, -1]
  - [0, 0, 0, -1, 0, 0]
  scale: 1
- target: 4QDL
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1, -1]
  scale: 1
- target: 4QDL
  name: O(L) generator 8
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, -1, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1, 1]
  scale: 1
- target: 4QDL
  name: O(L) generator 9
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 1, -1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4QDL
  name: O(L) generator 10
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 3ID1, 3ID8.
- tag: 3ID1
  relation: This presentation is obtained by orthogonal sum of 0001, 3ID1, 3ID8.
- tag: 3ID8
  relation: This presentation is obtained by orthogonal sum of 0001, 3ID1, 3ID8.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 3ID1, 3ID8.
