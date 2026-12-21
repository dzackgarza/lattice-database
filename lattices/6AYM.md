---
tag: 6AYM
name: Constructed lattice 6AYM
latex: L_{\mathrm{6AYM}}
certifications:
  derive: 053ecfc40ef71cc867cfba400bbf4b0b1b1e04d1cfb414890c3664a532b78210
  form.integer_valued: 61767306d2740491f746b2bfc57bff0924ad3f41792a0954551065bf91504df8
  integral.elementary_primes: e4ebf371699e432d2c889d7b642e460ee1262bac78adb97b5ee4129a731b6ec7
  integral.genus_symbol: df30f37f9401a73f9b02927dd74d554db9f65d8ff9a10efe5474e351f3a8f50f
  integral.genus_class_count: 863d323f57c0526d8c10649d8db154e739c3b53bb6d838fa96e63808c8146123
  integral.overlattice_count: 47bd9d50f4f1c6c473d01eeaf319b682ecbb1f5d1e986f13dff4e8af4f65e99e
  integral.spinor_genus_count: be79d45c2f6cec3704e5e879c6a55b2f7f79e5ca4fb956235623a9838496b7f3
  integral.spinor_genera: 6faf9d51a690b31828211f17c36c5a06d82667eafd8fc1e756756347623dd9c3
  integral.hyperbolic_index: de80f21c578ea3d966fe18c7570221593e61842ecf6981df09e074d7eefb7266
  automorphisms.automorphism_group_order: 285b94eafdfda1b1678e3733dbf18676d82328d23ac52d4d9904b8191cd8a140
  automorphisms.automorphism_group_generator_morphisms: c96ca4d55bc11307ffba533502c6a1714bc24b6fd87a420189ca2113bff37bd6
rank: 6
gram_tensor:
- [0, -1, 0, 0, 0, 0]
- [-1, 0, 0, 0, 0, 0]
- [0, 0, -2, 1, 0, 0]
- [0, 0, 1, -2, 0, 0]
- [0, 0, 0, 0, -4, 2]
- [0, 0, 0, 0, 2, -4]
signature: [1, 5]
determinant: -36
definiteness: indefinite
dual_gram_tensor:
- [0, -1, 0, 0, 0, 0]
- [-1, 0, 0, 0, 0, 0]
- [0, 0, -2/3, -1/3, 0, 0]
- [0, 0, -1/3, -2/3, 0, 0]
- [0, 0, 0, 0, -1/3, -1/6]
- [0, 0, 0, 0, -1/6, -1/3]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: even
  level: 6
  discriminant_group: [6, 6]
  overlattice_count: 12
  bad_reduction_primes: [2, 3]
  quadratic_character: 1
  genus_symbol: 'II_{1,5} (2: 1^-4:2^-2; 3: 1^4 3^-2)'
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
- target: 6AYM
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 6AYM
  name: O(L) generator 2
  matrix:
  - [1, -2, 0, 0, -2, -2]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, -1, 0, 0, 0, -1]
  - [0, -1, 0, 0, -1, 0]
  scale: 1
- target: 6AYM
  name: O(L) generator 3
  matrix:
  - [1, -1, -1, -1, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, -1, 0, -1, 0, 0]
  - [0, -1, -1, 0, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 6AYM
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1, -1]
  scale: 1
- target: 6AYM
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 0, 1]
  - [0, 0, 0, 0, 1, 0]
  scale: 1
- target: 6AYM
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 1, -1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 6AYM
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 6AYM
  name: O(L) generator 8
  matrix:
  - [0, -1, 0, 0, 0, 0]
  - [-1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
related:
- tag: 3ICY
  relation: This presentation is obtained by orthogonal sum of 3ICY, 3ID0, 3ID1.
- tag: 3ID0
  relation: This presentation is obtained by orthogonal sum of 3ICY, 3ID0, 3ID1.
- tag: 3ID1
  relation: This presentation is obtained by orthogonal sum of 3ICY, 3ID0, 3ID1.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICY, 3ID0, 3ID1.
