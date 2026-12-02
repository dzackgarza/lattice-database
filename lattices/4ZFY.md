---
tag: 4ZFY
name: Constructed lattice 4ZFY
latex: L_{\mathrm{4ZFY}}
certifications:
  derive: 7dc86152b886c09bf04e884caf9ad6310815ebd494ab93f57b6f2ca9f1b33bf7
  form.integer_valued: d390e5abfb9c3ad68fb0a6667a805c2338ab7a914c3e80e5344867c075cbeaa6
  integral.elementary_primes: 9c7dfc7a1d2ddff85e2273ab0516df6ae6e34b449cb7a19316bd31c40ca3db44
  integral.genus_symbol: 08efc6981846c4cbb9586614e93d2453b9959186ac45338f3f5f95b8ccdd9b16
  integral.genus_class_count: 4c3197e2479dc73d8603de9bf54aa9cfe37a639de16add34adc79a215fdc5b41
  integral.overlattice_count: d74f150c173dfc7257a2abf884cc35386b6bb5a57d799e671168bbb1bd10de36
  integral.spinor_genus_count: b2d025c845be51968893366a77b05a932c61cf2b12cd18262b64ff435fdc648e
  integral.spinor_genera: 78e1c50057bc9c2aebb4341a7f02ac22913ab500a101e41ce50a4ee83ea7f459
  automorphisms.automorphism_group_order: 7db2740bf7dc582aa61365b64cf42beb2edcc0b74a9ae7e12c0831f2ab8588b0
  automorphisms.automorphism_group_generator_morphisms: b96b8aac69c1f25fc0dced771602fccf8049fa4a9463a70c6374887ec7b32b17
  integral.primitive_orbits: 551f99d25f7217af6f018e84c149effe0b1904757db1b4d929430e9f1b56ad53
  integral.modular_scale: c86ab7313b41e80ad7d21eb197c23572c3bf1e15b2d03fec43702e81f30b598e
  integral.anisotropic_primes: d697ecd9e503bc40814a3fc51d22344e95a8743a1a946f34c6a8043bc5295e77
  integral.local_representations: 4da46991b2da0893acee91f9997bdbcebac2c2aae7697bf9827d010072d0c753
  integral.local_densities: 8ee019b72f7682064d5aa4874a094ff840b85a43b90a9dc958d332be2310ebf8
rank: 5
gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, -1, 0, 0, 0]
- [0, 0, -2, 0, 0]
- [0, 0, 0, 0, -2]
- [0, 0, 0, -2, 0]
signature: [1, 4]
determinant: 8
definiteness: indefinite
dual_gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, -1, 0, 0, 0]
- [0, 0, -1/2, 0, 0]
- [0, 0, 0, 0, -1/2]
- [0, 0, 0, -1/2, 0]
form:
  integer_valued: true
integral:
  elementary_primes: [2]
  parity: odd
  level: 4
  modular_scale: false
  discriminant_group: [2, 2, 2]
  overlattice_count: 4
  bad_reduction_primes: [2]
  genus_symbol: 'I_{1,4} (2: [1^2 2^3]_5)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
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
    Otilde:
      constant: 4
      z: []
      w: []
    SOtilde:
      constant: 4
      z: []
      w: []
  anisotropic_primes: []
  local_representations: []
  local_densities:
  - prime: 2
    densities: [1, 5/8, 1, 5/4, 1, 5/4, 1, 45/64]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6]
indefinite:
  isotropic: true
morphisms:
- target: 4ZFY
  name: O(L) generator 1
  matrix:
  - [-1, -2, 0, 2, -2]
  - [-2, -1, 0, 2, -2]
  - [0, 0, 1, 0, 0]
  - [-1, -1, 0, 2, -1]
  - [1, 1, 0, -1, 2]
  scale: 1
- target: 4ZFY
  name: O(L) generator 2
  matrix:
  - [-3, 0, -4, 4, -4]
  - [0, 1, 0, 0, 0]
  - [-2, 0, -1, 2, -2]
  - [-2, 0, -2, 3, -2]
  - [2, 0, 2, -2, 3]
  scale: 1
- target: 4ZFY
  name: O(L) generator 3
  matrix:
  - [0, 1, 0, 2, 0]
  - [1, 0, 0, -2, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [1, -1, 0, -2, 1]
  scale: 1
- target: 4ZFY
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4ZFY
  name: O(L) generator 5
  matrix:
  - [-1, 0, 0, 4, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [2, 0, 0, -4, 1]
  scale: 1
- target: 4ZFY
  name: O(L) generator 6
  matrix:
  - [-1, 0, 0, 0, -2]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [-1, 0, 0, 1, -1]
  - [0, 0, 0, 0, 1]
  scale: 1
related:
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICW, 3ICX, 3ICZ.
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICW, 3ICX, 3ICZ.
- tag: 3ICZ
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICW, 3ICX, 3ICZ.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 3ICW, 3ICX, 3ICZ.
