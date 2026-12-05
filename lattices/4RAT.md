---
tag: 4RAT
name: Constructed lattice 4RAT
latex: L_{\mathrm{4RAT}}
certifications:
  derive: 9488e77e9d39aec8f319f14f112f9e74a88b93f3dd5531f8bf7ba2fff018150f
  form.integer_valued: a61be0bb0dce57b6a21453816791a3a135b8172361d362e7550afa4d9a36b977
  integral.elementary_primes: 8dc4716a0e9833bf5325da05b5fa54dff1142ab5ddc745cc9cfa34bd3c6951b9
  integral.genus_symbol: 2aa2ca1ca068b5c2f4b17e83499a85f3485af2a6ed63aeb98be8ee5f1a2b78e2
  integral.genus_class_count: 6c7b7071c713506840b4cbf150b3a599c028c43d9dd051cb06f26c19b3f9ef50
  integral.overlattice_count: b7a3f2b3424c685fa882473aa42570266ba37a8c28139eb2832f13b6da58d052
  integral.spinor_genus_count: b0e5f3bbfcfcdde131d4dcc0d02b759e98b8ca43a4bf375ff0dd8852c68e7fcc
  integral.spinor_genera: 3c94d08deeeb11182b8b582ddf17795bc3101694eafa98ee7278041e5d9e98f7
  integral.hyperbolic_index: fbc53a694c206a63e0ef57628add1dc99bc05af8db4c50ba152f4b0dd5f537a7
  automorphisms.automorphism_group_order: 1c75209b902c610851417c6b54577e6745a87b64d8cbcfb45649680d1c2936ce
  automorphisms.automorphism_group_generator_morphisms: d060669140f151cca10d85a7293f3451662e0c54553d47b102e563bd1dbf273c
  integral.primitive_orbits: b004f8ab8269d7327a0df83e72001bcaef49fa22e58f107430a09f618893cc22
  integral.modular_scale: 1beb78148fd41f4604bc0609553c3c1b6a414f6af764576820b961140a4eea05
  integral.anisotropic_primes: 0bd2d04767d4e6ed4feb3b366b2a73b1a3daa8f34005dd60577801116e3bce6f
  integral.local_representations: a8d0a34cde6a0362786e2b1cbbd2ae57f0bfbfe6ced69d3d46ad132f9e162a72
  integral.local_densities: cec0041df06251fffaf71065b531d70c0980326ee53796dfc5f9531d1cf2e1ab
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, -2, 1, 0, 0]
- [0, 1, -2, 1, 0]
- [0, 0, 1, -2, 1]
- [0, 0, 0, 1, -2]
signature: [1, 4]
determinant: 5
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, -4/5, -3/5, -2/5, -1/5]
- [0, -3/5, -6/5, -4/5, -2/5]
- [0, -2/5, -4/5, -6/5, -3/5]
- [0, -1/5, -2/5, -3/5, -4/5]
form:
  integer_valued: true
integral:
  elementary_primes: [5]
  parity: odd
  level: 10
  modular_scale: false
  discriminant_group: [5]
  overlattice_count: 1
  bad_reduction_primes: [2, 5]
  genus_symbol: 'I_{1,4} (2: [1^-5]_1; 5: 1^4 5^1)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 1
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
    densities: [7/8, 5/4, 5/4, 47/64, 5/8, 5/4, 5/4, 25/32]
  - prime: 5
    densities: [24/25, 24/25, 24/25, 24/25, 146/125, 24/25, 24/25, 24/25]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8]
indefinite:
  isotropic: true
morphisms:
- target: 4RAT
  name: O(L) generator 1
  matrix:
  - [11, -10, 10, 0, -10]
  - [4, -3, 4, 0, -4]
  - [-2, 2, -1, 0, 2]
  - [2, -2, 2, 1, -2]
  - [6, -6, 6, 0, -5]
  scale: 1
- target: 4RAT
  name: O(L) generator 2
  matrix:
  - [5, -2, 2, 4, -6]
  - [0, 1, 0, 0, 0]
  - [-2, 1, 0, -2, 3]
  - [-2, 1, -1, -1, 3]
  - [2, -1, 1, 2, -2]
  scale: 1
- target: 4RAT
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, -1, 1, 0]
  - [0, -1, 0, 1, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4RAT
  name: O(L) generator 4
  matrix:
  - [3, 0, 0, 2, -4]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [2, 0, 0, 2, -3]
  scale: 1
- target: 4RAT
  name: O(L) generator 5
  matrix:
  - [5, -6, 4, 2, -2]
  - [2, -2, 2, 1, -1]
  - [-2, 3, -1, -1, 1]
  - [-2, 3, -2, 0, 1]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4RAT
  name: O(L) generator 6
  matrix:
  - [145, -132, 120, 36, -144]
  - [48, -43, 40, 12, -48]
  - [-36, 33, -29, -9, 36]
  - [0, 0, 0, 1, 0]
  - [72, -66, 60, 18, -71]
  scale: 1
- target: 4RAT
  name: O(L) generator 7
  matrix:
  - [91, -90, 60, 30, -90]
  - [42, -41, 28, 14, -42]
  - [-6, 6, -3, -2, 6]
  - [6, -6, 4, 3, -6]
  - [48, -48, 32, 16, -47]
  scale: 1
- target: 4RAT
  name: O(L) generator 8
  matrix:
  - [49, -48, 36, 16, -48]
  - [20, -19, 15, 6, -20]
  - [-8, 8, -5, -4, 8]
  - [0, 0, 0, -1, 0]
  - [24, -24, 18, 7, -23]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 3IF5.
- tag: 3IF5
  relation: This presentation is obtained by orthogonal sum of 0001, 3IF5.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 3IF5.
