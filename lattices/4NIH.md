---
tag: 4NIH
name: Constructed lattice 4NIH
latex: L_{\mathrm{4NIH}}
certifications:
  derive: 90d0c69aa84ec13591e671c987915deabe5c68a1b569b46e3319256ec9fc67d9
  form.integer_valued: afa1d6f1b031bab0b3f9c9c5a250f5408b7ad20a0ffefd3c981c8dfba45b7084
  integral.elementary_primes: d299e613cf2e19bacfe97ace5a0669920e7618d577c66811471de91aa98ad85b
  integral.genus_symbol: 5b9c96f621214bb932dfe442b2049a2ddc8a70d2f25a92be45f213f0699fe430
  integral.genus_class_count: 674779b06bbabc6a63a48609fee992ce44d0a98e8249aa3e18c51a35ae22336a
  integral.overlattice_count: a5652d36d7cf5de2ba2103fcca902f2014b8dce79f6ee0840209d604881b5e22
  integral.spinor_genus_count: 47cb03553b9ab9b31898124dbc591b5a5abf036792792c25ac06920f7c964b97
  integral.spinor_genera: b0eb883e299aa0cf534d7deed353b86c092a3b40949f91ca68894aff2b5f13ce
  integral.hyperbolic_index: 3fd00d5ec48e72e63c214310aa6a72f506a71060fbf3271c45bdceb218fa7170
  automorphisms.automorphism_group_order: 9bc09ac68299405c14a644cd9a49034e4fea1c7504724946ee78d127f64a5b54
  automorphisms.automorphism_group_generator_morphisms: 443de4d010f31efacfeabde162e9a3223446d4e1da1ebce054bbabedcb9b9ca5
  integral.primitive_orbits: 0dae66536325fbfab810ea09dce17be40fa4b2797a51feef3eeb6a2483b02623
  integral.modular_scale: 4b5209c3413f64238c49a84499ea88fb4d5d0cc42aeb4d43061156701f1cf610
  integral.anisotropic_primes: 3c5d7c335c9318b176e1b49f267c07d02df21ea1103d418d3879bd802bf3c183
  integral.local_representations: 95d68dd15757112710cef609cb31d80cb17778882ad2c1f4450e3b8581ecba7d
  integral.local_densities: 3692456a31860ce0b895bb71e1a0c2bbca705a60547209e82c3e24e67f120f04
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 0, -1, 0, 0]
- [0, -1, 0, 0, 0]
- [0, 0, 0, 0, -1]
- [0, 0, 0, -1, 0]
signature: [3, 2]
determinant: 1
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 0, -1, 0, 0]
- [0, -1, 0, 0, 0]
- [0, 0, 0, 0, -1]
- [0, 0, 0, -1, 0]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 2
  modular_scale: 1
  discriminant_group: []
  overlattice_count: 1
  bad_reduction_primes: [2]
  genus_symbol: I_{3,2}
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 2
  primitive_orbits:
    O:
      constant: 1
      z: []
      w: []
    O+:
      constant: 1
      z: []
      w: []
    SO:
      constant: 1
      z: []
      w: []
    SO+:
      constant: 1
      z: []
      w: []
    Otilde:
      constant: 1
      z: []
      w: []
    Otilde+:
      constant: 1
      z: []
      w: []
    SOtilde:
      constant: 1
      z: []
      w: []
    SOtilde+:
      constant: 1
      z: []
      w: []
  anisotropic_primes: []
  local_representations: []
  local_densities:
  - prime: 2
    densities: [11/8, 3/4, 3/4, 83/64, 9/8, 3/4, 3/4, 39/32]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10, O(L) generator 11, O(L) generator 12, O(L) generator 13, O(L) generator 14, O(L) generator 15, O(L) generator 16, O(L) generator 17, O(L) generator 18]
indefinite:
  isotropic: true
morphisms:
- target: 4NIH
  name: O(L) generator 1
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 4NIH
  name: O(L) generator 2
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4NIH
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 0, 0, 1]
  - [0, 0, 0, 1, 0]
  - [0, 0, -1, 0, 0]
  - [0, -1, 0, 0, 0]
  scale: 1
- target: 4NIH
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 1, 0]
  - [0, 0, 0, 1, 0]
  - [0, -1, 0, 0, 1]
  scale: 1
- target: 4NIH
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1]
  - [0, 0, 0, 1, 0]
  scale: 1
- target: 4NIH
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 0, -1]
  - [0, 0, 0, -1, 0]
  scale: 1
- target: 4NIH
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 1]
  - [0, -1, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4NIH
  name: O(L) generator 8
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  scale: 1
- target: 4NIH
  name: O(L) generator 9
  matrix:
  - [1, 0, 0, -2, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [-2, 0, 0, 2, 1]
  scale: 1
- target: 4NIH
  name: O(L) generator 10
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 1]
  - [0, 0, 1, 0, 0]
  - [0, 0, -1, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4NIH
  name: O(L) generator 11
  matrix:
  - [1, 0, 0, 0, -2]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [-2, 0, 0, 1, 2]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4NIH
  name: O(L) generator 12
  matrix:
  - [1, -2, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [-2, 2, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4NIH
  name: O(L) generator 13
  matrix:
  - [1, 0, -2, 0, 0]
  - [-2, 1, 2, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4NIH
  name: O(L) generator 14
  matrix:
  - [-1, 0, 0, -2, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [2, 0, 0, 2, 1]
  scale: 1
- target: 4NIH
  name: O(L) generator 15
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 1, 1, -1, 1]
  - [0, 1, 0, 0, 1]
  - [0, -1, 0, 1, 0]
  scale: 1
- target: 4NIH
  name: O(L) generator 16
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 2]
  - [0, 1, 0, 0, -2]
  - [0, -2, 2, 1, 4]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4NIH
  name: O(L) generator 17
  matrix:
  - [-1, 4, 0, 0, -2]
  - [0, -1, 0, 0, 0]
  - [-4, 8, -1, -4, -4]
  - [2, -4, 0, 1, 2]
  - [0, -4, 0, 0, 1]
  scale: 1
- target: 4NIH
  name: O(L) generator 18
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 3ICY, 3ICY.
- tag: 3ICY
  relation: This presentation is obtained by orthogonal sum of 0001, 3ICY, 3ICY.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 3ICY, 3ICY.
