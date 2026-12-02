---
tag: 3TGN
name: Constructed lattice 3TGN
latex: L_{\mathrm{3TGN}}
certifications:
  derive: fb8eec3f5fb99f579254f5df8885c687c05bd984376b06eb97d42f61303b08b3
  form.integer_valued: bae95f9a00d72481252438689962b98cb457b347eab0115a3faab329f7472008
  integral.elementary_primes: 3c1c5f9f88e60ddc542af69465173079476f16c3638c444597e4676203e059a3
  integral.genus_symbol: 6f30e976b2392aebb077998bff72fc24e8555acac1c26556a2ada8a31176a8b5
  integral.genus_class_count: d25729a922dd2acc585226f2d190b3138b296c03b812f7aad4cc81e91a07ea49
  integral.overlattice_count: 75cf2ff51797c2d9eed90c624fd53568ce5be07f6384c41733cd9dc30fe31a89
  integral.spinor_genus_count: 8f76c8d1f04ccfd6cb400e97680c999fdb5bb9b90c38595c6b3a0cf95b2e9420
  integral.spinor_genera: e4830c7317c325bbcae0d3844d08fb493260d774c16e7138b7368c982d2a5f10
  integral.hyperbolic_index: b7ed3e351349a55cf95bbd202acb5241152e48b7891cac77a468881d92a56a6b
  automorphisms.automorphism_group_order: 6e76613dcc9c6c9db0e539338cff1a649aa3ad8cef9c809c2b931fe1789a6b63
  automorphisms.automorphism_group_generator_morphisms: db6ee3dac4def389400189bf797f4b97a16c7635be82a0f651833d8825499fbb
  integral.primitive_orbits: 7bccb1ada898e29c660d00c8c527e03d40e30edaca88a3ce68c909267213cb5b
  integral.modular_scale: c94fa62b2cd9bba47347be82d5205d55336cdb8dda41f11221b1def5d86ef7c4
  integral.anisotropic_primes: 416705c8dbf065d59e5721eb217e57c8ae98ec65e7f20bb4cfb6aefb5d396b91
  integral.local_representations: 26feeede63335b60fb2a6d9c11ffe897cca3aafef2bc91032a9ddaab1d29b899
  integral.local_densities: 4601b8a04e58d301ee259d3f077d7fc98d785f7eafa36e51b1fbe88ebd7e928e
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, -1, 0, 0]
- [0, 0, 0, -4, 6]
- [0, 0, 0, 6, -12]
signature: [2, 3]
determinant: -12
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, -1, 0, 0]
- [0, 0, 0, -1, -1/2]
- [0, 0, 0, -1/2, -1/3]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 6
  modular_scale: false
  discriminant_group: [2, 6]
  overlattice_count: 4
  bad_reduction_primes: [2, 3]
  genus_symbol: 'I_{2,3} (2: [1^-3]_5 2^2; 3: 1^4 3^-1)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 1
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
    densities: [5/4, 1/2, 1/2, 49/32, 7/4, 1/2, 1/2, 23/16]
  - prime: 3
    densities: [8/9, 8/9, 32/27, 8/9, 8/9, 34/27, 8/9, 8/9]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10, O(L) generator 11, O(L) generator 12, O(L) generator 13, O(L) generator 14, O(L) generator 15, O(L) generator 16, O(L) generator 17, O(L) generator 18, O(L) generator 19, O(L) generator 20, O(L) generator 21, O(L) generator 22, O(L) generator 23, O(L) generator 24, O(L) generator 25, O(L) generator 26, O(L) generator 27]
indefinite:
  isotropic: true
morphisms:
- target: 3TGN
  name: O(L) generator 1
  matrix:
  - [2, 1, -2, 0, 0]
  - [1, 2, -2, 0, 0]
  - [2, 2, -3, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3TGN
  name: O(L) generator 2
  matrix:
  - [0, 1, 0, 0, 0]
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3TGN
  name: O(L) generator 3
  matrix:
  - [0, -1, 0, 0, 0]
  - [-1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 3TGN
  name: O(L) generator 4
  matrix:
  - [0, -1, 0, 0, 0]
  - [-1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, -1, 1]
  scale: 1
- target: 3TGN
  name: O(L) generator 5
  matrix:
  - [0, 3, -2, 4, -6]
  - [-1, 0, 0, 0, 0]
  - [0, 2, -1, 4, -6]
  - [0, -1, 1, -1, 0]
  - [0, -1, 1, -1, 1]
  scale: 1
- target: 3TGN
  name: O(L) generator 6
  matrix:
  - [-7, 0, 0, -12, 12]
  - [0, 1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [-6, 0, 0, -11, 12]
  - [-4, 0, 0, -7, 7]
  scale: 1
- target: 3TGN
  name: O(L) generator 7
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3TGN
  name: O(L) generator 8
  matrix:
  - [0, -1, 0, 0, 0]
  - [-3, 0, 2, 4, -6]
  - [-2, 0, 1, 4, -6]
  - [1, 0, -1, -1, 0]
  - [1, 0, -1, -1, 1]
  scale: 1
- target: 3TGN
  name: O(L) generator 9
  matrix:
  - [2, -3, 0, 6, -6]
  - [3, 6, -4, -10, 18]
  - [0, -4, 1, 8, -12]
  - [3, 1, -2, -1, 6]
  - [2, 2, -2, -3, 7]
  scale: 1
- target: 3TGN
  name: O(L) generator 10
  matrix:
  - [1, 6, 0, -12, 18]
  - [-6, 1, -6, 0, 0]
  - [0, 6, -1, -12, 18]
  - [3, 0, 3, -1, 0]
  - [3, 0, 3, -1, 1]
  scale: 1
- target: 3TGN
  name: O(L) generator 11
  matrix:
  - [0, -1, 0, 0, 0]
  - [-3, 0, 2, -4, 6]
  - [-2, 0, 1, -4, 6]
  - [-1, 0, 1, -1, 0]
  - [-1, 0, 1, -1, 1]
  scale: 1
- target: 3TGN
  name: O(L) generator 12
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3TGN
  name: O(L) generator 13
  matrix:
  - [-1, -6, -6, 0, 0]
  - [-6, 1, 0, 6, 0]
  - [-6, 0, -1, 6, 0]
  - [0, 6, 6, 1, 0]
  - [0, 3, 3, 0, 1]
  scale: 1
- target: 3TGN
  name: O(L) generator 14
  matrix:
  - [-1, 4, -4, 0, 0]
  - [4, 1, 0, 8, -12]
  - [4, 0, 1, 8, -12]
  - [0, -2, 2, -1, 0]
  - [0, -2, 2, -1, 1]
  scale: 1
- target: 3TGN
  name: O(L) generator 15
  matrix:
  - [1, 6, 0, 6, 0]
  - [-6, 7, 6, 12, -12]
  - [0, 6, 1, 6, 0]
  - [6, -6, -6, -11, 12]
  - [3, -4, -3, -7, 7]
  scale: 1
- target: 3TGN
  name: O(L) generator 16
  matrix:
  - [1, -6, 6, 0, 0]
  - [-6, -1, 0, -6, 0]
  - [-6, 0, -1, -6, 0]
  - [0, 6, -6, 1, 0]
  - [0, 3, -3, 0, 1]
  scale: 1
- target: 3TGN
  name: O(L) generator 17
  matrix:
  - [-1, -2, 0, -4, 6]
  - [-2, -1, 0, -4, 6]
  - [0, 0, -1, 0, 0]
  - [1, 1, 0, 3, -6]
  - [1, 1, 0, 3, -5]
  scale: 1
- target: 3TGN
  name: O(L) generator 18
  matrix:
  - [-1, -2, 0, -2, 0]
  - [-2, -1, 0, -2, 0]
  - [0, 0, -1, 0, 0]
  - [2, 2, 0, 3, 0]
  - [1, 1, 0, 1, 1]
  scale: 1
- target: 3TGN
  name: O(L) generator 19
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 7, -6, -6, 12]
  - [0, 6, -5, -6, 12]
  - [0, 0, 0, 1, 0]
  - [0, -1, 1, 1, -1]
  scale: 1
- target: 3TGN
  name: O(L) generator 20
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, -1, 3]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3TGN
  name: O(L) generator 21
  matrix:
  - [-1, 2, 0, -2, 6]
  - [2, 7, -4, -6, 18]
  - [0, 4, -1, -4, 12]
  - [-1, -3, 2, 4, -9]
  - [-1, -3, 2, 3, -8]
  scale: 1
- target: 3TGN
  name: O(L) generator 22
  matrix:
  - [-1, 2, 0, -2, 6]
  - [2, -1, 0, 2, -6]
  - [0, 0, 1, 0, 0]
  - [-1, 1, 0, 0, 3]
  - [-1, 1, 0, -1, 4]
  scale: 1
- target: 3TGN
  name: O(L) generator 23
  matrix:
  - [7, 0, 0, 12, -12]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [-6, 0, 0, -11, 12]
  - [-2, 0, 0, -4, 5]
  scale: 1
- target: 3TGN
  name: O(L) generator 24
  matrix:
  - [1, 8, -4, 0, 12]
  - [8, 17, -12, 8, 12]
  - [4, 12, -7, 4, 12]
  - [-6, -14, 10, -5, -12]
  - [-4, -8, 6, -4, -5]
  scale: 1
- target: 3TGN
  name: O(L) generator 25
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3TGN
  name: O(L) generator 26
  matrix:
  - [1, 8, -6, -2, 12]
  - [4, -1, 0, 8, -12]
  - [2, -4, 3, 6, -12]
  - [0, 6, -4, -3, 12]
  - [-1, 2, -1, -3, 7]
  scale: 1
- target: 3TGN
  name: O(L) generator 27
  matrix:
  - [1, -8, 6, -2, -6]
  - [10, 41, -32, -18, 72]
  - [4, 6, -5, -8, 18]
  - [-9, -41, 32, 16, -69]
  - [-5, -22, 17, 9, -38]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ID5.
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ID5.
- tag: 3ID5
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ID5.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ID5.
