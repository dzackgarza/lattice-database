---
tag: 6BUP
name: Constructed lattice 6BUP
latex: L_{\mathrm{6BUP}}
certifications:
  derive: adcbec495a9a91df734470e8dfa816eed88ccec9837e7e886019643e0a31f1ec
  form.integer_valued: 8910ffde0da54567ef226b31ff7cde5f5a42f99ac6f49eb7c3b726e01d7f3a89
  integral.elementary_primes: b1e3c5c3e3a48345cb172a51a1e2b4be38392aca24b6afb076a6a1db8a120748
  integral.genus_symbol: acabcff76a4138ed29347f5f8f29859b895d0347daf9c87125b3e5f164c39868
  integral.genus_class_count: 6e30e8a494d8dae37fcc6d9a46a0eb2d3dce9014e46891ff086b4f1e68299562
  integral.overlattice_count: cd181450404d9a413b48b226f48eaf4767c93072dd9eafc7df902635e8672825
  integral.spinor_genus_count: 071a27612dae7ce8d5898890185649a2d54788c8777c2c993b82d3d04aced266
  integral.spinor_genera: 3dcac896833ad6bb7c96211122f59a140285a0f70daeee5005264595553bc4f4
  integral.hyperbolic_index: 5ac51c2a90c0d31314904cbe149348e800e28d12f0f506d432613fd710fa6719
  automorphisms.automorphism_group_order: 6bc9a5a56a47039870ff403df4bb992e4a5029440d3ad848e9994bd1cb8eb2df
  automorphisms.automorphism_group_generator_morphisms: 3775f878df264570186fa8b673789628dddb7cd41a343a37111ac13fd593e291
rank: 5
gram_tensor:
- [0, -1, 0, 0, 0]
- [-1, 0, 0, 0, 0]
- [0, 0, -2, 1, 0]
- [0, 0, 1, -2, 1]
- [0, 0, 0, 1, -2]
signature: [1, 4]
determinant: 4
definiteness: indefinite
dual_gram_tensor:
- [0, -1, 0, 0, 0]
- [-1, 0, 0, 0, 0]
- [0, 0, -3/4, -1/2, -1/4]
- [0, 0, -1/2, -1, -1/2]
- [0, 0, -1/4, -1/2, -3/4]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: even
  level: 8
  discriminant_group: [4]
  overlattice_count: 2
  bad_reduction_primes: [2]
  genus_symbol: 'II_{1,4} (2: 1^-4:[4^-1]_5)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 1
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5]
indefinite:
  isotropic: true
morphisms:
- target: 6BUP
  name: O(L) generator 1
  matrix:
  - [1, -1, -1, 1, 1]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 1, 1, 0, -1]
  - [0, 1, 1, -1, 0]
  scale: 1
- target: 6BUP
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0]
  - [-1, 1, 1, -1, -1]
  - [0, 0, 1, 0, 0]
  - [-1, 0, 1, 0, -1]
  - [-1, 0, 1, -1, 0]
  scale: 1
- target: 6BUP
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [-1, 1, 2, -1, 0]
  - [1, 0, -1, 1, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 6BUP
  name: O(L) generator 4
  matrix:
  - [1, -1, -1, 2, -1]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 1, 1, -1, 1]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 6BUP
  name: O(L) generator 5
  matrix:
  - [1, -2, -2, 0, 2]
  - [0, 1, 0, 0, 0]
  - [0, -1, 0, 0, 1]
  - [0, 0, 0, 1, 0]
  - [0, 1, 1, 0, 0]
  scale: 1
related:
- tag: 3ICY
  relation: This presentation is obtained by orthogonal sum of 3ICY, 3ID7.
- tag: 3ID7
  relation: This presentation is obtained by orthogonal sum of 3ICY, 3ID7.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICY, 3ID7.
