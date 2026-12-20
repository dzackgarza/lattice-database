---
tag: 5SRF
name: Constructed lattice 5SRF
latex: L_{\mathrm{5SRF}}
certifications:
  derive: 23a0b48d0e1704d00dfa28f75ed8305ffa3a645842907fc116436be6622ad39d
  form.integer_valued: c66f387c6294fbacdcfa634de80cc479ea58ab7c39803a4da35f024fbddd2d4d
  integral.elementary_primes: 5ab4b60997a7d3fc1e72ea587c25b7469c4cec9dc43a858cd80d712a1449c546
  integral.genus_symbol: 3960f82a6cdf03b30b33aa92f8ee2cfd9885e67bd7c0de98d6d8c727b424f6a8
  integral.genus_class_count: feb92650140cfc455cb71c09102f9e17c2aebfc6d4bc69214336f962ae3ccecf
  integral.overlattice_count: 0ec98ac313cf1256357690a203f16d579ec11b6d6f1db0cd136a3c7bacf6ce56
  integral.spinor_genus_count: 1aa34758933a0481cff1b3501d4f522dca5ed9e05f7903f6dfef869df383814c
  integral.spinor_genera: 2761bb22790d4951a1c53902edb91dfb43e0e45e766e50117798edabe02284f4
  integral.hyperbolic_index: 3e5a5658f9f511fdbc3929bbeb6b0bcba2d6b47e10265ea07c415b47b4fbbdda
  automorphisms.automorphism_group_order: ae13f4de073f4de9002fdd17bf3a886aa4999d0eb34fbf7a7a315a53a8666341
  automorphisms.automorphism_group_generator_morphisms: b38ca8a70e7dcd00b0210b84f24e9047d4d16025d0a85d7748f27bcf724fd995
rank: 6
gram_tensor:
- [2, 0, 0, 0, 0, 0]
- [0, -2, 0, 0, 0, 0]
- [0, 0, 2, -1, 0, 0]
- [0, 0, -1, 2, 0, 0]
- [0, 0, 0, 0, 4, -6]
- [0, 0, 0, 0, -6, 12]
signature: [5, 1]
determinant: -144
definiteness: indefinite
dual_gram_tensor:
- [1/2, 0, 0, 0, 0, 0]
- [0, -1/2, 0, 0, 0, 0]
- [0, 0, 2/3, 1/3, 0, 0]
- [0, 0, 1/3, 2/3, 0, 0]
- [0, 0, 0, 0, 1, 1/2]
- [0, 0, 0, 0, 1/2, 1/3]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: even
  level: 12
  discriminant_group: [2, 2, 6, 6]
  overlattice_count: 33
  bad_reduction_primes: [2, 3]
  quadratic_character: 1
  genus_symbol: 'II_{5,1} (2: 1^2 [2^4]_4; 3: 1^4 3^-2)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 1
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10]
indefinite:
  isotropic: true
morphisms:
- target: 5SRF
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 5SRF
  name: O(L) generator 2
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5SRF
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1, -1]
  scale: 1
- target: 5SRF
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, -1, 3]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5SRF
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 1, -1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5SRF
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5SRF
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 5, 2, 2, 2, 0]
  - [0, -4, -1, -2, -2, 0]
  - [0, -4, -2, -1, -2, 0]
  - [0, -4, -2, -2, -1, 0]
  - [0, -2, -1, -1, -1, 1]
  scale: 1
- target: 5SRF
  name: O(L) generator 8
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 7, 6, 0, 0, 0]
  - [0, -8, -7, 0, 0, 0]
  - [0, -4, -4, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5SRF
  name: O(L) generator 9
  matrix:
  - [-1, 2, 1, 1, 0, 0]
  - [-2, 3, 1, 1, 0, 0]
  - [2, -2, 0, -1, 0, 0]
  - [2, -2, -1, 0, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5SRF
  name: O(L) generator 10
  matrix:
  - [0, 1, 0, 0, 1, 0]
  - [-1, 2, 0, 0, 1, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [2, -2, 0, 0, -1, 0]
  - [1, -1, 0, 0, -1, 1]
  scale: 1
related:
- tag: '0002'
  relation: This presentation is obtained by orthogonal sum of 0002, 3ICX, 0012, 3ID6.
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 0002, 3ICX, 0012, 3ID6.
- tag: '0012'
  relation: This presentation is obtained by orthogonal sum of 0002, 3ICX, 0012, 3ID6.
- tag: 3ID6
  relation: This presentation is obtained by orthogonal sum of 0002, 3ICX, 0012, 3ID6.
---

The selected Gram tensor is obtained by orthogonal sum of 0002, 3ICX, 0012, 3ID6.
