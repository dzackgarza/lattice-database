---
tag: 3NLV
name: Constructed lattice 3NLV
latex: L_{\mathrm{3NLV}}
certifications:
  derive: 1258d65b484abda633abfbc436c699b71ce2d5fa8d978e42950c15841b4efbbc
  form.integer_valued: 66d3bc5f9ed078888b1e0a91a9efad690963b21773f9d378b45daefdc2b9f266
  integral.elementary_primes: bf2ee08dc90ad9957b34f59caaf70948fb8d29e0e8f4e1a7faa7d701c614f63f
  integral.genus_symbol: 872bf4a4670162014768f181b6985a83ba459b9d2c7c31e51b7d224f12b71343
  integral.genus_class_count: d2b460217ca9f8a51ae55169f543d0d5de17e163081c345e5d0427cccd94913a
  integral.overlattice_count: 01a6b99b21838791c6d97a10a01641f757a7d0d0b1f6cfcd869011942c58bc74
  integral.spinor_genus_count: 38262ad161a35395afce5562b82d34111badfa325d669efe82e2efc39327437a
  integral.spinor_genera: 3d20a8b5ad601f8e0ba4a3c5ee9aa8388f5d65a8a7cc745b177bb895b818baa4
  integral.hyperbolic_index: e7ada729307d9ad97a3ee6fa2094000e7f8462e274e4f2ada89563fb4dd70ff8
  automorphisms.automorphism_group_order: 338546ae6eaf2ef4bebcf370b95172987b9b784e3eb2cecba9c5546d5f221364
  automorphisms.automorphism_group_generator_morphisms: 88f0fd2626176a380eb9222db7e629c7e7e42b9f1a0b5de5cf154f9af1c91927
rank: 6
gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1, 0, 0, 0, 0]
- [0, 0, 1, 0, 0, 0]
- [0, 0, 0, 2, 0, 0]
- [0, 0, 0, 0, -2, 3]
- [0, 0, 0, 0, 3, -6]
signature: [4, 2]
determinant: 6
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1, 0, 0, 0, 0]
- [0, 0, 1, 0, 0, 0]
- [0, 0, 0, 1/2, 0, 0]
- [0, 0, 0, 0, -2, -1]
- [0, 0, 0, 0, -1, -2/3]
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
  genus_symbol: 'I_{4,2} (2: [1^-5 2^1]_4; 3: 1^-5 3^1)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 2
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10, O(L) generator 11, O(L) generator 12, O(L) generator 13, O(L) generator 14, O(L) generator 15, O(L) generator 16, O(L) generator 17, O(L) generator 18, O(L) generator 19, O(L) generator 20, O(L) generator 21]
indefinite:
  isotropic: true
morphisms:
- target: 3NLV
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 3NLV
  name: O(L) generator 2
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, -3, 0, 0, -4, 6]
  - [0, 0, 0, 1, 0, 0]
  - [0, 2, 0, 0, 3, -6]
  - [0, 2, 0, 0, 3, -5]
  scale: 1
- target: 3NLV
  name: O(L) generator 3
  matrix:
  - [-1, 1, 1, 0, 1, 0]
  - [-1, 1, -1, 0, 2, -3]
  - [-1, -1, 1, 0, -1, 3]
  - [0, 0, 0, 1, 0, 0]
  - [2, -1, -1, 0, -2, 0]
  - [1, 0, -1, 0, 0, -2]
  scale: 1
- target: 3NLV
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1, 1]
  scale: 1
- target: 3NLV
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, -2, 2, -3]
  - [0, 0, 1, -2, 2, -3]
  - [0, -1, -1, 1, -2, 3]
  - [0, -1, -1, 2, -3, 3]
  - [0, -1, -1, 2, -3, 4]
  scale: 1
- target: 3NLV
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 2, 2, -3]
  - [0, 0, -1, 0, 0, 0]
  - [0, -1, 0, -2, -2, 3]
  - [-1, -1, 0, -1, -2, 3]
  - [1, 1, 0, 2, 3, -6]
  - [1, 1, 0, 2, 3, -5]
  scale: 1
- target: 3NLV
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3NLV
  name: O(L) generator 8
  matrix:
  - [0, 0, 1, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [3, 0, 0, 0, 4, -6]
  - [0, 0, 0, -1, 0, 0]
  - [-4, 0, 0, 0, -6, 9]
  - [-2, 0, 0, 0, -3, 4]
  scale: 1
- target: 3NLV
  name: O(L) generator 9
  matrix:
  - [0, -1, 0, 0, 0, 0]
  - [-1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, -1, 3]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3NLV
  name: O(L) generator 10
  matrix:
  - [0, -1, 0, 0, 0, 0]
  - [-1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1, 3]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3NLV
  name: O(L) generator 11
  matrix:
  - [0, 0, 1, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 2, -3]
  - [0, 0, 0, 0, 1, -2]
  scale: 1
- target: 3NLV
  name: O(L) generator 12
  matrix:
  - [12, 4, 1, 4, -18, 24]
  - [-21, -8, 0, -8, 32, -42]
  - [-12, -9, -4, -4, 22, -36]
  - [0, 2, 2, 1, -2, 6]
  - [32, 18, 6, 12, -54, 81]
  - [22, 10, 2, 8, -35, 49]
  scale: 1
- target: 3NLV
  name: O(L) generator 13
  matrix:
  - [-1, 0, 0, -2, 1, -3]
  - [0, 0, -1, 2, -1, 3]
  - [0, 1, 0, 0, 0, 0]
  - [-1, 0, 1, 5, -5, 9]
  - [2, 0, -2, -8, 9, -15]
  - [1, 0, -1, -6, 6, -11]
  scale: 1
- target: 3NLV
  name: O(L) generator 14
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, -2, 2, -3]
  - [0, 1, 0, 2, -2, 3]
  - [0, -1, 1, -1, 2, -3]
  - [0, -1, 1, -2, 3, -3]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3NLV
  name: O(L) generator 15
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, -1, -4, 2, -6]
  - [0, 0, -2, -3, 2, -6]
  - [0, 0, 2, 4, -1, 6]
  - [0, 0, 2, 4, -2, 7]
  scale: 1
- target: 3NLV
  name: O(L) generator 16
  matrix:
  - [0, 4, 9, 2, 2, 9]
  - [3, -12, -4, 14, -22, 27]
  - [2, -15, -6, 16, -26, 30]
  - [-1, 2, -5, -5, 6, -15]
  - [-5, 28, 11, -30, 49, -57]
  - [-2, 14, 10, -12, 22, -19]
  scale: 1
- target: 3NLV
  name: O(L) generator 17
  matrix:
  - [3, -10, -6, 4, -14, 12]
  - [-2, 15, 6, -8, 22, -24]
  - [-6, 30, 17, -16, 44, -42]
  - [-2, 8, 4, -5, 12, -12]
  - [8, -44, -22, 24, -65, 66]
  - [6, -30, -16, 16, -44, 43]
  scale: 1
- target: 3NLV
  name: O(L) generator 18
  matrix:
  - [0, 2, -3, -2, 4, -9]
  - [2, -3, 6, 4, -8, 18]
  - [-3, 6, -8, -6, 12, -27]
  - [-1, 2, -3, -1, 4, -9]
  - [1, -2, 3, 2, -3, 9]
  - [2, -4, 6, 4, -8, 19]
  scale: 1
- target: 3NLV
  name: O(L) generator 19
  matrix:
  - [5, 36, 28, 16, -24, 90]
  - [40, 72, 5, 16, -102, 204]
  - [60, 55, -48, 0, -132, 180]
  - [-4, -24, -16, -9, 18, -60]
  - [-102, -120, 54, -12, 235, -369]
  - [-48, -36, 46, 4, 102, -125]
  scale: 1
- target: 3NLV
  name: O(L) generator 20
  matrix:
  - [-10, 9, 22, 4, 12, 12]
  - [14, -10, -27, -2, -18, -9]
  - [41, 6, -54, 10, -74, 57]
  - [3, 10, 5, 5, -10, 27]
  - [-59, 8, 91, -6, 97, -42]
  - [-36, -4, 48, -8, 64, -47]
  scale: 1
- target: 3NLV
  name: O(L) generator 21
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
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 0002, 3ID3.
- tag: '0002'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 0002, 3ID3.
- tag: 3ID3
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 0002, 3ID3.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0001, 0001, 0002, 3ID3.
