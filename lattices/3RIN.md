---
tag: 3RIN
name: Constructed lattice 3RIN
latex: L_{\mathrm{3RIN}}
certifications:
  derive: 2cc057054bd44787f9e75bec86ee6db8583abd71dd0e28d556bb011422a48a26
  form.integer_valued: 8a31ee6b0fea077f6fabc3ab3f292000e5df5cdb7766e2d0ca026b98dab9a093
  integral.elementary_primes: de1ab986b42f5db70b8952880fdfd11fe35efd33a778ad313517586aaae15f03
  integral.genus_symbol: 08bbc7e75a990e6c1b444ae0e4c6a4ac461f32537c95702218c2bb6076ae287a
  integral.genus_class_count: a9410c2148b7678d5cbbabb7836774e372742639977db6ee4dddb55fbadb8829
  integral.overlattice_count: a3703ae12c91fc6618cec326a1801a0d311eed1135af24786fd21a4daf27aae2
  integral.spinor_genus_count: eec1212bfb19309c93798f2cc01dd5de9c5d104b25475f2eb51f3dba6711f6c6
  integral.spinor_genera: fcb5a420b5d6f9db889d50fa8c2e5e75dd4ac2868eecdd8ca2f9ae2a0d0e59a2
  integral.hyperbolic_index: 09add438a04beb9c1091e2d65c9fb94853bd685c12e925db0740df43df6a00ef
  automorphisms.automorphism_group_order: 7e6868564abe794ac576a9ed6e5628d1a20b8ca8e201d2285b247862aef54664
  automorphisms.automorphism_group_generator_morphisms: 85220540ca6c6b0a93012f8e0151b26c0c5f0963b82ae286ee75f2a5c5c72c41
  integral.primitive_orbits: 156db3a4e20da7683d68c700bab3525ce40fde308cdd923323002a90fa635dca
  integral.modular_scale: afd54e251395b96cfa0ad7bd11dd3d8bd883ac60eeb5c70e645e1878525c406f
  integral.anisotropic_primes: 7dacf6d20e6afbd67a26225e65cb5dd78122ae28d2e2308b1c5f736c61c4d581
  integral.local_representations: f0a6008c81ce4cf2bd4cae6186b7d22c2a5e2c73e2947c12128755397c1e79d8
  integral.local_densities: cc8baa32242be0e2e05071a0d3660dcc8fca4fde5b92fb9168044d9ff51d566c
rank: 6
gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1, 0, 0, 0, 0]
- [0, 0, -1, 0, 0, 0]
- [0, 0, 0, 2, 0, 0]
- [0, 0, 0, 0, 0, 1]
- [0, 0, 0, 0, 1, 0]
signature: [4, 2]
determinant: 2
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1, 0, 0, 0, 0]
- [0, 0, -1, 0, 0, 0]
- [0, 0, 0, 1/2, 0, 0]
- [0, 0, 0, 0, 0, 1]
- [0, 0, 0, 0, 1, 0]
form:
  integer_valued: true
integral:
  elementary_primes: [2]
  parity: odd
  level: 4
  modular_scale: false
  discriminant_group: [2]
  overlattice_count: 1
  bad_reduction_primes: [2]
  quadratic_character: -8
  genus_symbol: 'I_{4,2} (2: [1^5 2^1]_2)'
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
    densities: [17/16, 65/64, 17/16, 257/256, 15/16, 65/64, 15/16, 1025/1024]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10, O(L) generator 11, O(L) generator 12, O(L) generator 13, O(L) generator 14, O(L) generator 15, O(L) generator 16, O(L) generator 17, O(L) generator 18, O(L) generator 19, O(L) generator 20, O(L) generator 21, O(L) generator 22]
indefinite:
  isotropic: true
morphisms:
- target: 3RIN
  name: O(L) generator 1
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 1]
  - [0, 0, 0, 2, 1, -1]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3RIN
  name: O(L) generator 2
  matrix:
  - [0, 1, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3RIN
  name: O(L) generator 3
  matrix:
  - [1, 2, -2, 0, 0, 0]
  - [2, 1, -2, 0, 0, 0]
  - [2, 2, -3, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3RIN
  name: O(L) generator 4
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3RIN
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 3RIN
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 1, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 1, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [-1, 0, 1, 0, 0, 1]
  scale: 1
- target: 3RIN
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 1, 0]
  - [0, 0, 1, 0, 1, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, -1, 1, 0, 0, 1]
  scale: 1
- target: 3RIN
  name: O(L) generator 8
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 1, 0]
  - [0, 0, 1, 0, -1, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, -1, -1, 0, 0, 1]
  scale: 1
- target: 3RIN
  name: O(L) generator 9
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 1, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, -2, -1, 1]
  scale: 1
- target: 3RIN
  name: O(L) generator 10
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 3RIN
  name: O(L) generator 11
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3RIN
  name: O(L) generator 12
  matrix:
  - [0, 0, 1, 2, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [-1, 0, 2, 2, 0, 0]
  - [-1, 0, 1, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3RIN
  name: O(L) generator 13
  matrix:
  - [0, 1, 0, 0, 0, 1]
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 1]
  - [0, 0, 0, 1, 0, 0]
  - [0, -1, 1, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3RIN
  name: O(L) generator 14
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3RIN
  name: O(L) generator 15
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 2, 0, 0]
  - [0, -1, 2, 2, 0, 0]
  - [0, -1, 1, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3RIN
  name: O(L) generator 16
  matrix:
  - [-1, 0, 0, 0, 2, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [2, 0, 0, 0, -2, 1]
  scale: 1
- target: 3RIN
  name: O(L) generator 17
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 2, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 2, 0, 0, -2, 1]
  scale: 1
- target: 3RIN
  name: O(L) generator 18
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 2, 0, -1]
  - [0, -1, 2, 2, 0, -1]
  - [0, -1, 1, 1, 0, 0]
  - [0, 1, -1, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3RIN
  name: O(L) generator 19
  matrix:
  - [-1, 0, 2, 0, 2, 1]
  - [0, 1, 0, 0, 0, 0]
  - [-2, 0, 3, 0, 2, 1]
  - [0, 0, 0, 1, 0, 0]
  - [-1, 0, 1, 0, 1, 0]
  - [-2, 0, 2, 0, 0, 1]
  scale: 1
- target: 3RIN
  name: O(L) generator 20
  matrix:
  - [0, 0, 1, 2, 0, -1]
  - [0, 1, 0, 0, 0, 0]
  - [-1, 0, 2, 2, 0, -1]
  - [-1, 0, 1, -1, -2, 0]
  - [1, 0, -1, 0, 1, 0]
  - [0, 0, 0, -4, -4, 1]
  scale: 1
- target: 3RIN
  name: O(L) generator 21
  matrix:
  - [1, -2, 2, 0, 0, 0]
  - [2, -1, 2, 0, -2, 0]
  - [-2, -2, 1, 4, 4, -2]
  - [0, 2, -2, -3, -2, 1]
  - [0, -2, 2, 2, 1, -1]
  - [-4, 2, -4, 0, 2, -1]
  scale: 1
- target: 3RIN
  name: O(L) generator 22
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0001, 3ICW, 0002, 0016.
