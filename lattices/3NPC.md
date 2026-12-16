---
tag: 3NPC
name: Constructed lattice 3NPC
latex: L_{\mathrm{3NPC}}
certifications:
  derive: 482a099cb6303fd579ee3a3afbb20ae7001c92655a3a4acabdd18f996a47abb1
  form.integer_valued: 24a35e60930fa95b1f73f8ce5673bf8500a2719b40f67278eac27ee56ef1cb75
  integral.elementary_primes: dbb1d96de9cf701e3cd41812ce7ebb58d09ad0968bb2ceda3e65f107b8b0e9b9
  integral.genus_symbol: ed99f7cf8e17445cbb7f766be085bd734d0ee7b397c18bbc67fc4c8703b0bbe8
  integral.genus_class_count: cfe48bff52551e2c92d023aae48057a3c3aec4f00e1fe46674541fb3db31e4f1
  integral.overlattice_count: 311ff4f4635660c545d3394794897a83bb71d0ba4308cfb931fb748127b7467a
  integral.spinor_genus_count: 717fab5efd87192f5910c209bb7e34cb54c39d54f16d4611840210c2d4885734
  integral.spinor_genera: 2a38570fe69c97f071531c35aad19cf3a379ffaeff81716077706b557f3ab206
  automorphisms.automorphism_group_order: 02b0a2af86b518b1d3802409ff2b447062852396bb0b05e1cbdba7aab4d67f59
  automorphisms.automorphism_group_generator_morphisms: b1c8d7521c1af3e57ed97e1875cfff666ee4b5b5baadccfe963080554866f803
  integral.primitive_orbits: 025ee26e27017beddce638bba82a64e1e4cebf6c995e70bcde5b91355d359243
  integral.modular_scale: f9213e3086c4bd05a56e10303f21bd59d217b4727eec333505881fd6040439d4
  integral.anisotropic_primes: b69dd9969b041c1fe058522bd616ea963c8a7689f1f677d674f523e7acb017ee
  integral.local_representations: 77377605c8c26127bdb2358a323d67e0efcd147158d45e1d13b986df54e4bf80
  integral.local_densities: ed45083622f3e906af29a062ca3ea84917af5d3e49c012a35f9acac77404e637
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, 1, 0, 0]
- [0, 0, 0, -2, 0]
- [0, 0, 0, 0, -2]
signature: [3, 2]
determinant: 4
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, 1, 0, 0]
- [0, 0, 0, -1/2, 0]
- [0, 0, 0, 0, -1/2]
form:
  integer_valued: true
integral:
  elementary_primes: [2]
  parity: odd
  level: 4
  modular_scale: false
  discriminant_group: [2, 2]
  overlattice_count: 2
  bad_reduction_primes: [2]
  genus_symbol: 'I_{3,2} (2: [1^3 2^2]_1)'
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
      constant: 2
      z: []
      w: []
    Otilde+:
      constant: 2
      z: []
      w: []
    SOtilde:
      constant: 2
      z: []
      w: []
    SOtilde+:
      constant: 2
      z: []
      w: []
  anisotropic_primes: []
  local_representations: []
  local_densities:
  - prime: 2
    densities: [5/4, 1, 1, 35/32, 3/4, 1, 1, 15/16]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10, O(L) generator 11, O(L) generator 12, O(L) generator 13, O(L) generator 14, O(L) generator 15, O(L) generator 16, O(L) generator 17, O(L) generator 18, O(L) generator 19, O(L) generator 20, O(L) generator 21, O(L) generator 22, O(L) generator 23, O(L) generator 24, O(L) generator 25, O(L) generator 26, O(L) generator 27, O(L) generator 28, O(L) generator 29, O(L) generator 30, O(L) generator 31, O(L) generator 32, O(L) generator 33, O(L) generator 34, O(L) generator 35, O(L) generator 36, O(L) generator 37, O(L) generator 38]
indefinite:
  isotropic: true
morphisms:
- target: 3NPC
  name: O(L) generator 1
  matrix:
  - [2, 0, 1, -2, 2]
  - [0, 1, 0, 0, 0]
  - [1, 0, 2, -2, 2]
  - [1, 0, 1, -1, 2]
  - [-1, 0, -1, 2, -1]
  scale: 1
- target: 3NPC
  name: O(L) generator 2
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 3NPC
  name: O(L) generator 3
  matrix:
  - [1, 2, 0, -2, -2]
  - [-2, 1, 0, 2, -2]
  - [0, 0, 1, 0, 0]
  - [-1, 1, 0, 1, -2]
  - [-1, -1, 0, 2, 1]
  scale: 1
- target: 3NPC
  name: O(L) generator 4
  matrix:
  - [0, 0, 1, 0, 0]
  - [0, -3, 0, 4, 0]
  - [1, 0, 0, 0, 0]
  - [0, -2, 0, 3, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 3NPC
  name: O(L) generator 5
  matrix:
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3NPC
  name: O(L) generator 6
  matrix:
  - [0, 0, 1, 0, 0]
  - [0, 3, 0, 0, -4]
  - [-1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 2, 0, 0, -3]
  scale: 1
- target: 3NPC
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 2, -2, 2]
  - [0, -2, 1, 2, 2]
  - [0, -1, 1, 1, 2]
  - [0, 1, 1, -2, 1]
  scale: 1
- target: 3NPC
  name: O(L) generator 8
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 3NPC
  name: O(L) generator 9
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 2, -2, -2]
  - [0, -2, 1, 2, -2]
  - [0, -1, 1, 1, -2]
  - [0, -1, -1, 2, 1]
  scale: 1
- target: 3NPC
  name: O(L) generator 10
  matrix:
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [-3, 0, 0, 4, 0]
  - [-2, 0, 0, 3, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 3NPC
  name: O(L) generator 11
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1]
  - [0, 0, 0, 1, 0]
  scale: 1
- target: 3NPC
  name: O(L) generator 12
  matrix:
  - [0, 0, -1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [-1, 0, 0, 0, 0]
  - [0, 0, 0, 0, -1]
  - [0, 0, 0, -1, 0]
  scale: 1
- target: 3NPC
  name: O(L) generator 13
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 3NPC
  name: O(L) generator 14
  matrix:
  - [-1, 0, 2, -2, -2]
  - [0, 1, 0, 0, 0]
  - [2, 0, -1, 2, 2]
  - [1, 0, -1, 2, 1]
  - [1, 0, -1, 1, 2]
  scale: 1
- target: 3NPC
  name: O(L) generator 15
  matrix:
  - [1, 2, 0, 2, -2]
  - [-2, 1, 0, -2, -2]
  - [0, 0, 1, 0, 0]
  - [1, -1, 0, 1, 2]
  - [-1, -1, 0, -2, 1]
  scale: 1
- target: 3NPC
  name: O(L) generator 16
  matrix:
  - [0, 0, 3, 0, 4]
  - [0, -1, 0, 0, 0]
  - [1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, -2, 0, -3]
  scale: 1
- target: 3NPC
  name: O(L) generator 17
  matrix:
  - [0, 2, -1, 2, -2]
  - [0, 1, 2, -2, -2]
  - [-1, 0, 0, 0, 0]
  - [0, 1, -1, 2, -1]
  - [0, 1, 1, -1, -2]
  scale: 1
- target: 3NPC
  name: O(L) generator 18
  matrix:
  - [1, 2, 0, -2, 2]
  - [-2, 1, 0, 2, 2]
  - [0, 0, 1, 0, 0]
  - [-1, 1, 0, 1, 2]
  - [1, 1, 0, -2, 1]
  scale: 1
- target: 3NPC
  name: O(L) generator 19
  matrix:
  - [-2, 0, 1, 2, 2]
  - [0, -1, 0, 0, 0]
  - [-1, 0, 2, 2, 2]
  - [-1, 0, 1, 1, 2]
  - [-1, 0, 1, 2, 1]
  scale: 1
- target: 3NPC
  name: O(L) generator 20
  matrix:
  - [-2, 0, 1, -2, 2]
  - [0, 1, 0, 0, 0]
  - [1, 0, -2, 2, -2]
  - [-1, 0, 1, -1, 2]
  - [1, 0, -1, 2, -1]
  scale: 1
- target: 3NPC
  name: O(L) generator 21
  matrix:
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [-1, 0, 0, 0, 0]
  - [0, 0, 0, 0, -1]
  - [0, 0, 0, -1, 0]
  scale: 1
- target: 3NPC
  name: O(L) generator 22
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 2, 2, -2]
  - [0, -2, -1, 2, 2]
  - [0, 1, 1, -1, -2]
  - [0, -1, 1, 2, -1]
  scale: 1
- target: 3NPC
  name: O(L) generator 23
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, -3, -4, 0]
  - [0, 0, 0, 0, 1]
  - [0, 0, -2, -3, 0]
  scale: 1
- target: 3NPC
  name: O(L) generator 24
  matrix:
  - [0, 0, 1, 0, 0]
  - [-2, 1, 0, -2, 2]
  - [1, 2, 0, 2, 2]
  - [1, -1, 0, 1, -2]
  - [1, 1, 0, 2, 1]
  scale: 1
- target: 3NPC
  name: O(L) generator 25
  matrix:
  - [-3, 0, 0, -4, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1]
  - [-2, 0, 0, -3, 0]
  scale: 1
- target: 3NPC
  name: O(L) generator 26
  matrix:
  - [0, 2, 1, -2, 2]
  - [0, -1, 2, 2, 2]
  - [1, 0, 0, 0, 0]
  - [0, -1, 1, 2, 1]
  - [0, -1, -1, 1, -2]
  scale: 1
- target: 3NPC
  name: O(L) generator 27
  matrix:
  - [0, 0, -1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [-1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3NPC
  name: O(L) generator 28
  matrix:
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [-1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3NPC
  name: O(L) generator 29
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 0, 1]
  - [0, 0, 0, 1, 0]
  scale: 1
- target: 3NPC
  name: O(L) generator 30
  matrix:
  - [0, 2, -1, 2, 2]
  - [0, 1, 2, -2, 2]
  - [1, 0, 0, 0, 0]
  - [0, -1, 1, -2, -1]
  - [0, 1, 1, -1, 2]
  scale: 1
- target: 3NPC
  name: O(L) generator 31
  matrix:
  - [-6, 0, 1, 6, 6]
  - [-2, 1, 0, 2, 2]
  - [1, -2, -6, 4, -8]
  - [-2, -1, -3, 5, -2]
  - [4, -1, -3, -2, -7]
  scale: 1
- target: 3NPC
  name: O(L) generator 32
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 3NPC
  name: O(L) generator 33
  matrix:
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [1, 0, 0, 0, 0]
  - [0, 0, 0, 0, -1]
  - [0, 0, 0, -1, 0]
  scale: 1
- target: 3NPC
  name: O(L) generator 34
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 2, -2, 2]
  - [0, 2, -1, 2, -2]
  - [0, 1, -1, 2, -1]
  - [0, -1, 1, -1, 2]
  scale: 1
- target: 3NPC
  name: O(L) generator 35
  matrix:
  - [0, 1, 2, -2, -2]
  - [0, 2, -1, -2, 2]
  - [-1, 0, 0, 0, 0]
  - [0, -1, -1, 2, 1]
  - [0, 1, -1, -1, 2]
  scale: 1
- target: 3NPC
  name: O(L) generator 36
  matrix:
  - [0, 0, 3, -4, 0]
  - [0, 1, 0, 0, 0]
  - [-1, 0, 0, 0, 0]
  - [0, 0, -2, 3, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3NPC
  name: O(L) generator 37
  matrix:
  - [1, 2, 2, 0, -4]
  - [-2, -4, -1, -2, 6]
  - [-2, -1, 0, -2, 2]
  - [-2, -3, -1, -2, 5]
  - [0, -1, -1, 1, 2]
  scale: 1
- target: 3NPC
  name: O(L) generator 38
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 3ICX, 3ICX.
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 3ICX, 3ICX.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0001, 0001, 3ICX, 3ICX.
