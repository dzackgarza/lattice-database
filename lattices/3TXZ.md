---
tag: 3TXZ
name: Constructed lattice 3TXZ
latex: L_{\mathrm{3TXZ}}
certifications:
  derive: a4686ece8d25b7809e1042638861ab6592cb10319c713db7cff28582b95ac0e4
  form.integer_valued: 4c677d741b5f6f322843937cc8cddc13bd0c3adc526355651b0038940f67ff9f
  integral.elementary_primes: 574fd7d7a99b8bf49f7a7742c5a8334f072de1d2ea417c3ed52a6afe9660cb1a
  integral.genus_symbol: 8d5e44080536d3aa26a30fcd45db7ad4d7607ce163a60ce8820f93690246d3cc
  integral.genus_class_count: 5709d35fd8f786b3b20d56c67e03da5070cc61579402cdfdde3cf3fdb2c222d3
  integral.overlattice_count: 7ebc2ba3d801846ec90b5390e396473195af7a83a9b6767834d5455947dc0365
  integral.spinor_genus_count: 238cc8b29db1d800f2fa5ed4146fe432cca4d8752c9794ab9bd5c454dd6e7e22
  integral.spinor_genera: 3e748394e7749a2413172ce7e32e0e384d42cf62a198b346790df3f08c72b108
  automorphisms.automorphism_group_order: 294245a60d8ae73b00826888de43745fb9f8b816e4444efcfaf3ec56e8ac4501
  automorphisms.automorphism_group_generator_morphisms: bbc7ea1baedba8e0c73d948662387c353e14f62c6386e5ef060fdb889bdc845b
  integral.primitive_orbits: 348944918247b14fa416184c59fa1c4623a2b85a147bdcdd89adb88e7ed089df
  integral.modular_scale: 52bc2f1e4c184de7a450e925a30599f4ec65215bdfdf1482a7cb1c4a892dfce0
  integral.anisotropic_primes: 778b2280f7d6e1bd87677aace246cab5c221ab4fcc5fcaff2a38f1b50c21c286
  integral.local_representations: 928b7c666ffaa4e6901bd374a26fe57ec284be9ebc6c6fac02839a3f43347fdd
  integral.local_densities: 229cbc1ed139949fad94ac19e1afa41472c7a65431bccfb24f2fa08b368812de
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, 2, 0, 0]
- [0, 0, 0, 2, 0]
- [0, 0, 0, 0, -2]
signature: [4, 1]
determinant: -8
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, 1/2, 0, 0]
- [0, 0, 0, 1/2, 0]
- [0, 0, 0, 0, -1/2]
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
  genus_symbol: 'I_{4,1} (2: [1^2 2^3]_3)'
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
    densities: [1, 5/4, 1, 5/4, 1, 7/8, 1, 25/32]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7]
indefinite:
  isotropic: true
morphisms:
- target: 3TXZ
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 3TXZ
  name: O(L) generator 2
  matrix:
  - [-1, 0, 0, -2, -2]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [-1, 0, 0, 0, -1]
  - [1, 0, 0, 1, 2]
  scale: 1
- target: 3TXZ
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, -1, -2, -2]
  - [0, 0, -2, -1, -2]
  - [0, 0, 2, 2, 3]
  scale: 1
- target: 3TXZ
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3TXZ
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3TXZ
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3TXZ
  name: O(L) generator 7
  matrix:
  - [0, 1, 0, 0, 0]
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0002, 0002, 3ICX.
- tag: '0002'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0002, 0002, 3ICX.
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0002, 0002, 3ICX.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0001, 0002, 0002, 3ICX.
