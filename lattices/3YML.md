---
tag: 3YML
name: Constructed lattice 3YML
latex: L_{\mathrm{3YML}}
certifications:
  derive: 5226835276afe1ec9050469cd29e7d02202b73af5cbec2b45857438aafd99886
  form.integer_valued: b1e4eb2dc47ce482edc54735f33ae687db18b2deaf572593e125b6aad7fe7b26
  integral.elementary_primes: bd9615865aab7219e2d492efd3d9794ef2b018a222f42d7ae437f95ab480ea85
  integral.genus_symbol: f885dbc31251ccb68c7afe57479884a7e392a3854c8b326be4d42afbd45964fe
  integral.genus_class_count: 3098a174ff92b9ddf6a81dc109f3ca8ece160432e7ea1c6e4d17694762c267d8
  integral.overlattice_count: 5e5beec854188a2480cc7b5a18762c7e8449975eaca27bb5540e6b591a1ba0dc
  integral.spinor_genus_count: 808f67d6786c1b0f5d38a396ad0aa7ec84c6b7279941330d7f76e40580873df5
  integral.spinor_genera: be75c518564fac1dea645abb7ca322cc613ac58c772724fff827b9ddc16733e4
  integral.hyperbolic_index: 19e370663bb855d1fc7c096c3239c2141d665463b20d58ad184e1fd8e099128f
  automorphisms.automorphism_group_order: d7c81f0934859f1c5655d14d673c68cf207756aa241303b5930c3604415fe363
  automorphisms.automorphism_group_generator_morphisms: fc3d1b74d421994caf58dfb3df100b3baa7f26587041f94da212babbe861d760
rank: 6
gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1, 0, 0, 0, 0]
- [0, 0, 0, -1, 0, 0]
- [0, 0, -1, 0, 0, 0]
- [0, 0, 0, 0, 2, -3]
- [0, 0, 0, 0, -3, 6]
signature: [5, 1]
determinant: -3
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1, 0, 0, 0, 0]
- [0, 0, 0, -1, 0, 0]
- [0, 0, -1, 0, 0, 0]
- [0, 0, 0, 0, 2, 1]
- [0, 0, 0, 0, 1, 2/3]
form:
  integer_valued: true
integral:
  elementary_primes: [3]
  parity: odd
  level: 6
  discriminant_group: [3]
  overlattice_count: 1
  bad_reduction_primes: [2, 3]
  quadratic_character: 12
  genus_symbol: 'I_{5,1} (2: [1^-6]_2; 3: 1^5 3^-1)'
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
- target: 3YML
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 3YML
  name: O(L) generator 2
  matrix:
  - [0, -1, 0, 1, 0, 0]
  - [-1, 0, 0, 1, 0, 0]
  - [-1, -1, 1, 1, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3YML
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 1, -1, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 2, -1, 0]
  - [0, 0, 0, 1, -1, 1]
  scale: 1
- target: 3YML
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1, -1]
  scale: 1
- target: 3YML
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, -1, 3]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3YML
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3YML
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3YML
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
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICY, 3ID4.
- tag: 3ICY
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICY, 3ID4.
- tag: 3ID4
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICY, 3ID4.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0001, 3ICY, 3ID4.
