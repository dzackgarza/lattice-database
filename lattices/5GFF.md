---
tag: 5GFF
name: Constructed lattice 5GFF
latex: L_{\mathrm{5GFF}}
certifications:
  derive: 109a34a4ac197c8db8a5d569b8066df28e1d2ed4fe35728b2948a8af17c61079
  form.integer_valued: dc537a00ca68732fc63f72a11ffe7a240f1507ea0d2d03de59eff96d93e03049
  integral.elementary_primes: c28d7f4b2eefda8ce71e873ee05ee215ef618aa10214680188e5e164f42bb708
  integral.genus_symbol: 1da8581386544d759d856fa48ab423235ad07cbc6185dcf5850be4821ac17060
  integral.genus_class_count: d964a00eb72417fa04827dad6b8e9b5cb40569db1caf8a676be21e7412bfbf89
  integral.overlattice_count: 01862469be9c45197bf9b916eaefc197646423aaf4d82a42be6868a71cdb43fe
  integral.spinor_genus_count: 04312cb4f28a17a9810e795bdfc44b227313d7e1e0bc3c20edf4db4d576fd5fd
  integral.spinor_genera: 2b2b5809aa13ea365ab82ded79c6bbef9e8bbf3d62b0a74bf73287be9e2c9e7b
  automorphisms.automorphism_group_order: 192fe8ab7ddcd6575ce0110721dd0954d29ebad056f8e6c4d5fb18f5dd889cec
  automorphisms.automorphism_group_generator_morphisms: 2c560cd3e4c20fa06f7caac58af64b2666790608fab4882db1338a4fad9a920f
  integral.primitive_orbits: ac29e5da27480bc76271054880ddc51aa6b9fe996f1f6419b26ce46a6857541e
  integral.modular_scale: 00c8db6b93542080e215e220e11fcbd49acb00878f1a34daeaec5f1d5e03d839
  integral.anisotropic_primes: 4e41e1d5185662894b841759e0d337288e22c5c5e9d3ab5d3e2d009c3ac01aa3
  integral.local_representations: 4f8e62ccb818268200a155d6f9b83bef78eb55d795d76ea5cb18da88351b58a7
  integral.local_densities: 2608d7b946a2660acd2cf71ebafd657d606efae6207d599b0a33ea2fe9ff308c
rank: 5
gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, -2, 1, 0, 0]
- [0, 1, -2, 0, 0]
- [0, 0, 0, 2, -1]
- [0, 0, 0, -1, 2]
signature: [2, 3]
determinant: -9
definiteness: indefinite
dual_gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, -2/3, -1/3, 0, 0]
- [0, -1/3, -2/3, 0, 0]
- [0, 0, 0, 2/3, 1/3]
- [0, 0, 0, 1/3, 2/3]
form:
  integer_valued: true
integral:
  elementary_primes: [3]
  parity: odd
  level: 6
  modular_scale: false
  discriminant_group: [3, 3]
  overlattice_count: 3
  bad_reduction_primes: [2, 3]
  genus_symbol: 'I_{2,3} (2: [1^5]_7; 3: 1^3 3^-2)'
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
      constant: 3
      z: []
      w: []
    Otilde+:
      constant: 3
      z: []
      w: []
    SOtilde:
      constant: 3
      z: []
      w: []
    SOtilde+:
      constant: 3
      z: []
      w: []
  anisotropic_primes: []
  local_representations: []
  local_densities:
  - prime: 2
    densities: [3/4, 3/4, 9/8, 39/32, 3/4, 3/4, 11/8, 39/32]
  - prime: 3
    densities: [2/3, 4/3, 26/27, 2/3, 4/3, 26/27, 2/3, 4/3]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10, O(L) generator 11, O(L) generator 12, O(L) generator 13, O(L) generator 14, O(L) generator 15, O(L) generator 16, O(L) generator 17, O(L) generator 18, O(L) generator 19, O(L) generator 20, O(L) generator 21, O(L) generator 22, O(L) generator 23, O(L) generator 24, O(L) generator 25, O(L) generator 26, O(L) generator 27, O(L) generator 28, O(L) generator 29, O(L) generator 30, O(L) generator 31, O(L) generator 32, O(L) generator 33, O(L) generator 34, O(L) generator 35, O(L) generator 36, O(L) generator 37, O(L) generator 38, O(L) generator 39, O(L) generator 40]
indefinite:
  isotropic: true
morphisms:
- target: 5GFF
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 5GFF
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, -2, 2, -1]
  - [0, -2, 0, 1, -2]
  - [0, -2, 1, 0, -2]
  - [0, -1, 2, -2, 0]
  scale: 1
- target: 5GFF
  name: O(L) generator 3
  matrix:
  - [1, -2, -2, 2, 2]
  - [0, 0, -2, 1, 1]
  - [-2, 0, 2, -3, 0]
  - [-2, 0, 3, -4, 0]
  - [0, -1, -1, 0, 2]
  scale: 1
- target: 5GFF
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 5GFF
  name: O(L) generator 5
  matrix:
  - [1, 2, 2, -2, -2]
  - [-2, -2, 0, 0, 3]
  - [0, 2, 0, -1, -1]
  - [0, 1, 1, -2, 0]
  - [-2, -3, 0, 0, 4]
  scale: 1
- target: 5GFF
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, -2, -1, -1]
  - [0, -2, 0, -2, 1]
  - [0, 1, -2, 0, -2]
  - [0, -1, -1, -2, 0]
  scale: 1
- target: 5GFF
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, -1, 1]
  scale: 1
- target: 5GFF
  name: O(L) generator 8
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 1, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5GFF
  name: O(L) generator 9
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 2, -1, -1]
  - [0, 2, 0, -2, 1]
  - [0, 1, -2, 0, 2]
  - [0, -1, -1, 2, 0]
  scale: 1
- target: 5GFF
  name: O(L) generator 10
  matrix:
  - [3, 0, 0, 2, 2]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [-2, 0, 0, -2, -1]
  - [0, 0, 0, -1, 1]
  scale: 1
- target: 5GFF
  name: O(L) generator 11
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5GFF
  name: O(L) generator 12
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 1, -1, 0, 0]
  - [0, 0, 0, 0, -1]
  - [0, 0, 0, -1, 0]
  scale: 1
- target: 5GFF
  name: O(L) generator 13
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 0, -1]
  - [0, 0, 0, -1, 0]
  scale: 1
- target: 5GFF
  name: O(L) generator 14
  matrix:
  - [-1, -2, -2, 2, 2]
  - [0, 0, 2, -1, -1]
  - [-2, 0, -2, 0, 3]
  - [0, 1, 1, -2, 0]
  - [-2, 0, -3, 0, 4]
  scale: 1
- target: 5GFF
  name: O(L) generator 15
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 0, 2, -1, -1]
  - [0, 2, 0, 1, -2]
  - [0, -1, -1, 0, 2]
  - [0, 1, -2, 2, 0]
  scale: 1
- target: 5GFF
  name: O(L) generator 16
  matrix:
  - [-1, 2, 2, -2, -2]
  - [-2, 0, 2, 0, -3]
  - [0, 0, -2, 1, 1]
  - [0, 1, 1, -2, 0]
  - [2, 0, -3, 0, 4]
  scale: 1
- target: 5GFF
  name: O(L) generator 17
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 0, -1]
  - [0, 0, 0, -1, 0]
  scale: 1
- target: 5GFF
  name: O(L) generator 18
  matrix:
  - [-3, 0, 0, 2, 2]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 1, -1]
  - [2, 0, 0, -1, -2]
  scale: 1
- target: 5GFF
  name: O(L) generator 19
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 0, 0, 1]
  - [0, 0, 0, 1, 0]
  scale: 1
- target: 5GFF
  name: O(L) generator 20
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 1, -1]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 5GFF
  name: O(L) generator 21
  matrix:
  - [1, 2, 2, -2, -2]
  - [2, 0, 2, -3, 0]
  - [0, 0, -2, 1, 1]
  - [0, -1, -1, 0, 2]
  - [2, 0, 3, -4, 0]
  scale: 1
- target: 5GFF
  name: O(L) generator 22
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5GFF
  name: O(L) generator 23
  matrix:
  - [-1, 2, 2, 2, 2]
  - [-2, 2, 0, 0, 3]
  - [0, -2, 0, -1, -1]
  - [-2, 3, 0, 0, 4]
  - [0, -1, -1, -2, 0]
  scale: 1
- target: 5GFF
  name: O(L) generator 24
  matrix:
  - [-1, -2, -2, -2, -2]
  - [2, 2, 0, 3, 0]
  - [0, -2, 0, -1, -1]
  - [-2, -3, 0, -4, 0]
  - [0, 1, 1, 0, 2]
  scale: 1
- target: 5GFF
  name: O(L) generator 25
  matrix:
  - [-1, -2, -2, -2, -2]
  - [0, 1, -1, 0, 0]
  - [2, -1, -2, -4, 2]
  - [0, 2, 2, 3, 1]
  - [2, 0, 0, -2, 3]
  scale: 1
- target: 5GFF
  name: O(L) generator 26
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, -2, -1, -1]
  - [0, -2, 0, 1, -2]
  - [0, -1, -1, 0, -2]
  - [0, 1, -2, -2, 0]
  scale: 1
- target: 5GFF
  name: O(L) generator 27
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 0, 0, 1]
  - [0, 0, 0, 1, 0]
  scale: 1
- target: 5GFF
  name: O(L) generator 28
  matrix:
  - [1, 2, 2, 2, 2]
  - [0, 0, -2, -1, -1]
  - [2, 0, 2, 3, 0]
  - [-2, 0, -3, -4, 0]
  - [0, 1, 1, 0, 2]
  scale: 1
- target: 5GFF
  name: O(L) generator 29
  matrix:
  - [1, 2, 2, 2, -4]
  - [0, 1, -1, 0, 0]
  - [-2, 2, 1, -2, -2]
  - [-2, 0, 0, -3, 1]
  - [0, -2, -2, -1, 4]
  scale: 1
- target: 5GFF
  name: O(L) generator 30
  matrix:
  - [-1, 2, 2, 2, 2]
  - [0, -1, 1, 0, 0]
  - [-2, -2, -1, 2, -4]
  - [0, 2, 2, 1, 3]
  - [-2, 0, 0, 3, -2]
  scale: 1
- target: 5GFF
  name: O(L) generator 31
  matrix:
  - [1, -2, -2, 2, -4]
  - [0, 1, -1, 0, 0]
  - [-2, -1, -2, -2, -2]
  - [0, -2, -2, 1, -4]
  - [2, 0, 0, 3, -1]
  scale: 1
- target: 5GFF
  name: O(L) generator 32
  matrix:
  - [5, 0, 0, 0, -6]
  - [0, 3, 1, 4, -2]
  - [0, -4, 1, -4, 2]
  - [-2, 6, 0, 7, -1]
  - [-4, 0, 0, 0, 5]
  scale: 1
- target: 5GFF
  name: O(L) generator 33
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 1, -1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5GFF
  name: O(L) generator 34
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5GFF
  name: O(L) generator 35
  matrix:
  - [-3, 0, 0, 2, -4]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [2, 0, 0, -1, 3]
  scale: 1
- target: 5GFF
  name: O(L) generator 36
  matrix:
  - [3, 0, 0, 2, 2]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [2, 0, 0, 1, 2]
  - [0, 0, 0, -1, 1]
  scale: 1
- target: 5GFF
  name: O(L) generator 37
  matrix:
  - [-1, 2, 2, -2, -2]
  - [-2, 1, 2, -2, -2]
  - [0, -1, 1, 0, 0]
  - [-2, 2, 2, -3, -2]
  - [0, 0, 0, -1, 1]
  scale: 1
- target: 5GFF
  name: O(L) generator 38
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5GFF
  name: O(L) generator 39
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 2, 1, 1]
  - [0, 2, 0, 2, -1]
  - [0, 2, -1, 2, -2]
  - [0, 1, 1, 2, 0]
  scale: 1
- target: 5GFF
  name: O(L) generator 40
  matrix:
  - [-1, 4, -8, 8, -4]
  - [0, 1, 0, 0, 0]
  - [-4, 8, -15, 16, -8]
  - [-4, 8, -16, 17, -8]
  - [0, 0, 0, 0, 1]
  scale: 1
related:
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ID0, 0012.
- tag: 3ID0
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ID0, 0012.
- tag: '0012'
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ID0, 0012.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 3ID0, 0012.
