---
tag: 4PCU
name: Constructed lattice 4PCU
latex: L_{\mathrm{4PCU}}
certifications:
  derive: f46ddf9c105e812cbe65a6a365966038cc83bf0566412daeb1745f4aafbde66c
  form.integer_valued: 203c1f70f34de637103822792d37b32a88335cdc1bbc759372eb960b5c5813a4
  integral.elementary_primes: cbd15f9c66c2ad396b38762d34f14a7683fc484e6387127101b1c4cb2d512a2d
  integral.genus_symbol: fe98f0cd9d8ecaabf500ee5b0362b9018d0f1f04a79604734765ee48a07aeac9
  integral.genus_class_count: 0744ebd9560446c0f3b7efcfcead0ef23ad3b9b73229c9bdeb2533afad331b48
  integral.overlattice_count: 435ecfb8dda6611561d10b3ef3ce212b875f561ca161b262758f10536c6d45e4
  integral.spinor_genus_count: 5b0705e98b136ea6156eb1548906c31ed09038e62e974fe183e7471debfb8745
  integral.spinor_genera: 2a0e260286be568bb9f2450e0feb29a6455d45ff716e96ee84590194588d5d3a
  integral.hyperbolic_index: 9f604b4f4d45cf536bad7247c5cebc55b23b45c627abcd61b07486977df0ea03
  automorphisms.automorphism_group_order: 462a4aaccc4328159db2f7809ca7e6f115f4e301d5e82882bc9cd6b13a469726
  automorphisms.automorphism_group_generator_morphisms: 4d583eb9f23b6c71897cdca074b97ed14126290a0064cb5ddd28be096f67c629
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, -2, 1, 0, 0]
- [0, 1, -2, 0, 0]
- [0, 0, 0, -2, 1]
- [0, 0, 0, 1, -2]
signature: [1, 4]
determinant: 9
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, -2/3, -1/3, 0, 0]
- [0, -1/3, -2/3, 0, 0]
- [0, 0, 0, -2/3, -1/3]
- [0, 0, 0, -1/3, -2/3]
form:
  integer_valued: true
integral:
  elementary_primes: [3]
  parity: odd
  level: 6
  discriminant_group: [3, 3]
  overlattice_count: 1
  bad_reduction_primes: [2, 3]
  genus_symbol: 'I_{1,4} (2: [1^5]_1; 3: 1^3 3^2)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 1
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9]
indefinite:
  isotropic: true
morphisms:
- target: 4PCU
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 4PCU
  name: O(L) generator 2
  matrix:
  - [7, 6, 0, -6, 0]
  - [-4, -3, 0, 4, 0]
  - [-2, -2, 1, 2, 0]
  - [4, 4, 0, -3, 0]
  - [2, 2, 0, -2, 1]
  scale: 1
- target: 4PCU
  name: O(L) generator 3
  matrix:
  - [3, 4, -2, 0, 0]
  - [-2, -3, 2, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4PCU
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 1, -1]
  scale: 1
- target: 4PCU
  name: O(L) generator 5
  matrix:
  - [5, 6, 0, 0, 0]
  - [-4, -5, 0, 0, 0]
  - [-2, -3, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4PCU
  name: O(L) generator 6
  matrix:
  - [19, 24, -12, -12, 6]
  - [-12, -15, 8, 8, -4]
  - [0, 0, 1, 0, 0]
  - [6, 8, -4, -3, 2]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4PCU
  name: O(L) generator 7
  matrix:
  - [13, 12, 0, -12, 6]
  - [-8, -7, 0, 8, -4]
  - [-4, -4, 1, 4, -2]
  - [6, 6, 0, -5, 3]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4PCU
  name: O(L) generator 8
  matrix:
  - [13, 12, -6, -12, 0]
  - [-6, -5, 3, 6, 0]
  - [0, 0, 1, 0, 0]
  - [8, 8, -4, -7, 0]
  - [4, 4, -2, -4, 1]
  scale: 1
- target: 4PCU
  name: O(L) generator 9
  matrix:
  - [9, 12, -6, -4, 2]
  - [-6, -8, 4, 3, -2]
  - [0, 0, 0, 0, -1]
  - [2, 3, -2, 0, 0]
  - [0, 0, -1, 0, 0]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 3ID0, 3ID0.
- tag: 3ID0
  relation: This presentation is obtained by orthogonal sum of 0001, 3ID0, 3ID0.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 3ID0, 3ID0.
