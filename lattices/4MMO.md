---
tag: 4MMO
name: Constructed lattice 4MMO
latex: L_{\mathrm{4MMO}}
certifications:
  derive: bca9a9f9fabd8981e7dea408b43414c7149a2dd91a77695015451dcb71fca143
  form.integer_valued: 67cbd64b7da964c11b4f88d075cc152906001b20a63ed6bdb76414cb98fda743
  integral.elementary_primes: 33569ef43c6aa99636507aae4330cfb0d282f7ab262076a2f599952c077b933c
  integral.genus_symbol: d16aa30424b7ca3ce7deb25e48951fd83b814301cfdc7579854575187c5a4a00
  integral.genus_class_count: 2e21fea36dcb44f488cc294e274cccada70866936feed5a5189e066549ce08c9
  integral.overlattice_count: 159c5016f6d2ac095d9f026bc22e24bae4b1300fbc010044ad027a268f4153dd
  integral.spinor_genus_count: 39a0ad2cafd70c6051612ea49a06b1d18cdfbbc896c77b3a437a14a5f1617dae
  integral.spinor_genera: f2198ceb9923453761280aea2b0e5d4fabadd63813fb90e12b99de01f3eb2260
  integral.hyperbolic_index: 94e2eb3b028d22097d8362688283dd325b7e6021559409956eb9e43a88631903
  automorphisms.automorphism_group_order: 31d2fce348489de499dd719dcbe7f3c2a88b5f05d55090c7180981ddf7cc9545
  automorphisms.automorphism_group_generator_morphisms: afa546125af9f63d73e4de32a395b5b16250b698eeb7226f191e4ae8b3787026
rank: 6
gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, -2, 0, 0, 0, 0]
- [0, 0, 2, -1, 0, 0]
- [0, 0, -1, 2, -1, -1]
- [0, 0, 0, -1, 2, 0]
- [0, 0, 0, -1, 0, 2]
signature: [5, 1]
determinant: -8
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, -1/2, 0, 0, 0, 0]
- [0, 0, 1, 1, 1/2, 1/2]
- [0, 0, 1, 2, 1, 1]
- [0, 0, 1/2, 1, 1, 1/2]
- [0, 0, 1/2, 1, 1/2, 1]
form:
  integer_valued: true
integral:
  elementary_primes: [2]
  parity: odd
  level: 4
  discriminant_group: [2, 2, 2]
  overlattice_count: 4
  bad_reduction_primes: [2]
  quadratic_character: 8
  genus_symbol: 'I_{5,1} (2: [1^3 2^3]_4)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 1
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9]
indefinite:
  isotropic: true
morphisms:
- target: 4MMO
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 4MMO
  name: O(L) generator 2
  matrix:
  - [-3, 20, -16, 8, 8, 0]
  - [-10, 51, -40, 20, 20, 0]
  - [-4, 20, -15, 8, 8, 0]
  - [8, -40, 32, -15, -16, 0]
  - [8, -40, 32, -16, -15, 0]
  - [4, -20, 16, -8, -8, 1]
  scale: 1
- target: 4MMO
  name: O(L) generator 3
  matrix:
  - [-1, 4, -4, 2, 0, 0]
  - [-2, 5, -4, 2, 0, 0]
  - [-2, 4, -3, 2, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4MMO
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 5, -4, 2, 2, -2]
  - [0, 4, -3, 2, 2, -2]
  - [0, 0, 0, 1, 0, 0]
  - [0, -2, 2, -1, 0, 1]
  - [0, 2, -2, 1, 1, 0]
  scale: 1
- target: 4MMO
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 1, 0, -1]
  scale: 1
- target: 4MMO
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 0, -1, 1]
  - [0, 0, -1, 1, -1, 1]
  - [0, 0, -1, 0, 0, 1]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4MMO
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, -1, 1, 0]
  - [0, 0, 0, -1, 2, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, -1, 1, 1]
  scale: 1
- target: 4MMO
  name: O(L) generator 8
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 3, -2, 2, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, -4, 4, -3, 0, 0]
  - [0, -2, 2, -2, 1, 0]
  - [0, -2, 2, -2, 0, 1]
  scale: 1
- target: 4MMO
  name: O(L) generator 9
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 3ICX, 0035.
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 0001, 3ICX, 0035.
- tag: '0035'
  relation: This presentation is obtained by orthogonal sum of 0001, 3ICX, 0035.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 3ICX, 0035.
