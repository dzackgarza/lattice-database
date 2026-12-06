---
tag: 3SJL
name: Constructed lattice 3SJL
latex: L_{\mathrm{3SJL}}
certifications:
  derive: c650822b3ca52e3f4c6c25919bf61f285fc9663b94e63336319ead7726bb0849
  form.integer_valued: c0b3b2910d89fc57fa25bfdac82bccd72501101e1f2356281e3ebd26a0c3d080
  integral.elementary_primes: 4271d7cec70274c382d9ca6fa4f2cd21c344541f249a1948e0d62da1303b1c57
  integral.genus_symbol: c86e71750c8f7c4eb5e74cee28b3c15b01fc688ec78030a69d3283e835bce76e
  integral.genus_class_count: c7204752e29f931d5f670ea5a292614b13b8d3e31c98a17800b982ef2ca9205d
  integral.overlattice_count: 20b6c2cee21c59f004bdef71a2473a868884655707f156494135fe43739bc9a4
  integral.spinor_genus_count: 05a2e48dc5a5f20c1ba9d87830b14d9caa3fba490f6161225011eb4e7c2a42e1
  integral.spinor_genera: c879cbc275028c311f7fd58b15886748345b1b5179102c839a85b0756891b503
  integral.hyperbolic_index: 1fbe2bf6789366d4d26e83b5a0b632013442b1424a3611eee2cbea9727b1cec4
  automorphisms.automorphism_group_order: 3f991b353cb5ff385e1f4d8caee0883398562ade495ddb810776de3a150f45a3
  automorphisms.automorphism_group_generator_morphisms: 084bbc405e9ae4e6da8fb872180ea38169fdce9200fcc3bee3fba2a22ab9ce2b
rank: 6
gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1, 0, 0, 0, 0]
- [0, 0, -1, 0, 0, 0]
- [0, 0, 0, -2, 0, 0]
- [0, 0, 0, 0, 2, -1]
- [0, 0, 0, 0, -1, 2]
signature: [4, 2]
determinant: 6
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1, 0, 0, 0, 0]
- [0, 0, -1, 0, 0, 0]
- [0, 0, 0, -1/2, 0, 0]
- [0, 0, 0, 0, 2/3, 1/3]
- [0, 0, 0, 0, 1/3, 2/3]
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
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10, O(L) generator 11, O(L) generator 12, O(L) generator 13, O(L) generator 14, O(L) generator 15, O(L) generator 16, O(L) generator 17, O(L) generator 18, O(L) generator 19, O(L) generator 20]
indefinite:
  isotropic: true
morphisms:
- target: 3SJL
  name: O(L) generator 1
  matrix:
  - [-1, -2, 2, 0, 0, 0]
  - [-2, -1, 2, 0, 0, 0]
  - [-2, -2, 3, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3SJL
  name: O(L) generator 2
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 3SJL
  name: O(L) generator 3
  matrix:
  - [0, -1, 0, 0, 0, 0]
  - [-1, 0, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3SJL
  name: O(L) generator 4
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3SJL
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, -2, -1, -1]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, -2, -1, -1]
  - [1, 0, -1, -1, 0, 0]
  - [0, 0, 0, 0, -1, 1]
  - [1, 0, -1, 0, 0, 1]
  scale: 1
- target: 3SJL
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, -1]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 3SJL
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 1, 1]
  - [0, -1, 2, 0, 1, 1]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, -1]
  - [0, -1, 1, 0, 1, 0]
  scale: 1
- target: 3SJL
  name: O(L) generator 8
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 7, 6, 0]
  - [0, 0, 0, -4, -3, -1]
  - [0, 0, 0, 4, 4, -1]
  scale: 1
- target: 3SJL
  name: O(L) generator 9
  matrix:
  - [0, 0, 1, 0, 1, 1]
  - [0, 1, 0, 0, 0, 0]
  - [-1, 0, 2, 0, 1, 1]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1, 1]
  - [-1, 0, 1, 0, 0, 1]
  scale: 1
- target: 3SJL
  name: O(L) generator 10
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 2, -1, -2, 0, 0]
  - [0, 1, 0, -2, 0, 0]
  - [0, -1, 1, 1, 0, 0]
  - [0, 0, 0, 0, 0, -1]
  - [0, 0, 0, 0, -1, 0]
  scale: 1
- target: 3SJL
  name: O(L) generator 11
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, -2, 3, 4, -4, -1]
  - [0, -3, 4, 4, -4, -1]
  - [0, 2, -2, 1, 0, 0]
  - [0, -2, 2, 0, 0, -1]
  - [0, 1, -1, 0, 1, -1]
  scale: 1
- target: 3SJL
  name: O(L) generator 12
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 0, 1]
  - [0, 0, 0, 0, 1, 0]
  scale: 1
- target: 3SJL
  name: O(L) generator 13
  matrix:
  - [-3, 0, 0, 4, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [-2, 0, 0, 3, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3SJL
  name: O(L) generator 14
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 1, 1]
  - [0, -1, 2, 0, 1, 1]
  - [0, 0, 0, 1, 0, 0]
  - [0, -1, 1, 0, 0, 1]
  - [0, 0, 0, 0, -1, 1]
  scale: 1
- target: 3SJL
  name: O(L) generator 15
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1, 1]
  scale: 1
- target: 3SJL
  name: O(L) generator 16
  matrix:
  - [0, 0, 1, 0, -1, 2]
  - [0, 1, 0, 0, 0, 0]
  - [-1, 0, 2, 0, -1, 2]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [1, 0, -1, 0, 0, -1]
  scale: 1
- target: 3SJL
  name: O(L) generator 17
  matrix:
  - [0, -1, 0, 2, -1, -1]
  - [-1, 0, 0, 2, -1, -1]
  - [0, 0, 1, 0, 0, 0]
  - [-1, -1, 0, 3, -1, -1]
  - [1, 1, 0, -2, 0, 1]
  - [0, 0, 0, 0, -1, 1]
  scale: 1
- target: 3SJL
  name: O(L) generator 18
  matrix:
  - [0, -1, 0, 0, 0, 0]
  - [-1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3SJL
  name: O(L) generator 19
  matrix:
  - [-2, 2, -3, 0, 1, -2]
  - [2, 1, 2, -4, -2, 4]
  - [3, -2, 4, 0, -1, 2]
  - [0, 2, 0, -5, -2, 4]
  - [0, 0, 0, 0, 1, 0]
  - [-1, 2, -1, -4, -1, 3]
  scale: 1
- target: 3SJL
  name: O(L) generator 20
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
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ICX, 0012.
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ICX, 0012.
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ICX, 0012.
- tag: '0012'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ICX, 0012.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ICX, 0012.
