---
tag: 3KYE
name: Constructed lattice 3KYE
latex: L_{\mathrm{3KYE}}
certifications:
  derive: 70df3fb42a4ec403b4143800edf0ef1677a1ed694d0f34207b16c4a87305ac1c
  form.integer_valued: a3445c7c04876464cd6c57ac336166e03bd69cb3dd1aaa90032ed70939eab70c
  integral.elementary_primes: 4f76a41098dd0fdd4d2aaf4c26da278322a9098a472cef948fcd65f7c360306d
  integral.genus_symbol: 9120809fda3b49e91041db74dbee3135fc1900a3544dccf1ba05106f6d843cd1
  integral.genus_class_count: 4ddc8bdbd6089de92b424b61fd7448d263c6df10945c82f87e592c699935aab1
  integral.overlattice_count: 68670f77c57d87d71978fb482bb50e9ee628bb1939ef777c26cca2faed73c9cf
  integral.spinor_genus_count: 86544eaab15b9f507e8696fcd3500796f98f09441218abf27e96184a8d631072
  integral.spinor_genera: 6e6015b8f71bddc38543831d7bf3a01d53d45c6a8d8f545ab9271346b0b680b8
  integral.hyperbolic_index: 9660271ef4ad8815132ad2f9ef8707f741b81343dfa536ec3c4f9d4078ce61d7
  automorphisms.automorphism_group_order: d97bed7d0db348b23adf7a20d59ca6dd028faa2162f55c4e08e6af9253682272
  automorphisms.automorphism_group_generator_morphisms: 1c8a966a600673cf09b5001f18a09aa3c15e6e2b4a1c15adcbb4c322cdbc4be9
  integral.primitive_orbits: fa3245d7caa2b19a71a13a363af1486e17c82cb12d0ba8f5f74c5a3a3e9b9cdd
  integral.modular_scale: 5379f988e5e2b52e5397ba6875a61e094b362101975e86e6a9f0d12d72c265c3
  integral.anisotropic_primes: 964e199016af596ff139e627c259868ade3d31a6d6619f3dbb3817d615c646c0
  integral.local_representations: 55cf1bab4fd8454da918bc913d12d691e3d003a284d6e7e960e6bf1a8baed66c
  integral.local_densities: bbadd432db1144a3885a9cf4937db2daeedaf9965278bd44b37685c21ead2a35
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, 1, 0, 0]
- [0, 0, 0, -1, 0]
- [0, 0, 0, 0, -1]
signature: [3, 2]
determinant: 1
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, 1, 0, 0]
- [0, 0, 0, -1, 0]
- [0, 0, 0, 0, -1]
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
- target: 3KYE
  name: O(L) generator 1
  matrix:
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3KYE
  name: O(L) generator 2
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 3KYE
  name: O(L) generator 3
  matrix:
  - [-1, 1, 0, 1, 0]
  - [1, 1, 0, 0, -1]
  - [0, 0, 1, 0, 0]
  - [-1, 0, 0, 1, 1]
  - [0, 1, 0, 1, -1]
  scale: 1
- target: 3KYE
  name: O(L) generator 4
  matrix:
  - [1, 0, 1, -1, 0]
  - [0, 1, 0, 0, 0]
  - [-1, 0, 1, 0, 1]
  - [-1, 0, 0, 1, 1]
  - [0, 0, 1, -1, 1]
  scale: 1
- target: 3KYE
  name: O(L) generator 5
  matrix:
  - [0, 1, 1, -1, 0]
  - [1, 0, 0, 0, 0]
  - [0, 1, -1, 0, 1]
  - [0, 1, 0, -1, 1]
  - [0, 0, -1, 1, 1]
  scale: 1
- target: 3KYE
  name: O(L) generator 6
  matrix:
  - [0, 1, 0, 0, 0]
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3KYE
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 1, -1, 0]
  - [0, -1, 1, 0, 1]
  - [0, -1, 0, 1, 1]
  - [0, 0, 1, -1, 1]
  scale: 1
- target: 3KYE
  name: O(L) generator 8
  matrix:
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [1, 0, 0, 0, 0]
  - [0, 0, 0, 0, 1]
  - [0, 0, 0, 1, 0]
  scale: 1
- target: 3KYE
  name: O(L) generator 9
  matrix:
  - [-1, 2, -2, 2, 2]
  - [-2, 1, -2, 2, 2]
  - [-2, 2, -1, 2, 2]
  - [-2, 2, -2, 3, 2]
  - [-2, 2, -2, 2, 3]
  scale: 1
- target: 3KYE
  name: O(L) generator 10
  matrix:
  - [0, 0, 1, 0, 0]
  - [0, -1, 0, 0, 0]
  - [1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 3KYE
  name: O(L) generator 11
  matrix:
  - [0, 1, 0, 0, 0]
  - [1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3KYE
  name: O(L) generator 12
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3KYE
  name: O(L) generator 13
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3KYE
  name: O(L) generator 14
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3KYE
  name: O(L) generator 15
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3KYE
  name: O(L) generator 16
  matrix:
  - [1, 1, 0, 1, 0]
  - [0, 1, -1, 1, 0]
  - [1, 0, -1, 1, 0]
  - [1, 1, -1, 2, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3KYE
  name: O(L) generator 17
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3KYE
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
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 3ICW, 3ICW.
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 3ICW, 3ICW.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0001, 0001, 3ICW, 3ICW.
