---
tag: 5YJM
name: Constructed lattice 5YJM
latex: L_{\mathrm{5YJM}}
certifications:
  derive: 5359935fb4c7a32600b25ab6149d0caf64111f939e926ee182f3bfaddd934ad9
  form.integer_valued: 7b8d41287bdf63b93950fdc85544ff7de8dd93e85dba8857e11d86313cbb5cd1
  integral.elementary_primes: 562b9a2be14f023742ce7445475ac95357cc392ed9ddf7dbaf7ae7ff159c3991
  integral.genus_symbol: a6d58112d5ec2420545b5db74c25d321fd87b362178a67bc6d7a2108346fc742
  integral.genus_class_count: 752e9920387e1de04eb4a253bf916cd5aaccbe0c589bae9d52b52cce1ed211ed
  integral.overlattice_count: a827ca61265295e310c710615132818bca49a19489779cbbab05f1f9e7f148ce
  integral.spinor_genus_count: 39bd4a31593236689b0fb88bcf00fa8c35fdc31db4d8c05a648980fa59bec9f7
  integral.spinor_genera: 34f97fbaaec3400e2112ead4caaff5502f29340d47bd811ad9de8f791041600f
  integral.hyperbolic_index: 79bb4d9174953ee35d473a87d84d57c29a70a3bff978b31b9896a0fdf05300a3
  automorphisms.automorphism_group_order: 86324624fd9da8acf28571a274734baae7da5ffd67ab205a023ba0db89de2058
  automorphisms.automorphism_group_generator_morphisms: d853a5bc53f0706d57d3311d12ac80bfe072b642e7bf23f33778949c7297a5b7
rank: 6
gram_tensor:
- [-2, 0, 0, 0, 0, 0]
- [0, -2, 0, 0, 0, 0]
- [0, 0, -2, 0, 0, 0]
- [0, 0, 0, -2, 0, 0]
- [0, 0, 0, 0, 0, -1]
- [0, 0, 0, 0, -1, 0]
signature: [1, 5]
determinant: -16
definiteness: indefinite
dual_gram_tensor:
- [-1/2, 0, 0, 0, 0, 0]
- [0, -1/2, 0, 0, 0, 0]
- [0, 0, -1/2, 0, 0, 0]
- [0, 0, 0, -1/2, 0, 0]
- [0, 0, 0, 0, 0, -1]
- [0, 0, 0, 0, -1, 0]
form:
  integer_valued: true
integral:
  elementary_primes: [2]
  parity: even
  level: 4
  discriminant_group: [2, 2, 2, 2]
  overlattice_count: 11
  delta: 1
  bad_reduction_primes: [2]
  quadratic_character: 1
  genus_symbol: 'II_{1,5} (2: 1^2 [2^4]_4)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 1
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7]
indefinite:
  isotropic: true
morphisms:
- target: 5YJM
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 5YJM
  name: O(L) generator 2
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5YJM
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 0, -1]
  - [0, 0, 0, 0, -1, 0]
  scale: 1
- target: 5YJM
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, -1, 0, -1]
  - [0, 0, 0, -2, 1, -1]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5YJM
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 1, -1, 0]
  - [0, 0, 1, 0, 1, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, -2, 2, -2, 1]
  scale: 1
- target: 5YJM
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5YJM
  name: O(L) generator 7
  matrix:
  - [0, 1, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
related:
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 3ICX, 3ICX, 3ICX, 3ICX, 3ICY.
- tag: 3ICY
  relation: This presentation is obtained by orthogonal sum of 3ICX, 3ICX, 3ICX, 3ICX, 3ICY.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICX, 3ICX, 3ICX, 3ICX, 3ICY.
