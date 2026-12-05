---
tag: 4WTU
name: Constructed lattice 4WTU
latex: L_{\mathrm{4WTU}}
certifications:
  derive: 1842941fe82ffc09a0f3aa0285dfc083ae89ff5816328fb8c2d9e4aa744821db
  form.integer_valued: b7fcf3ef982cbd8bca71ac4b57a2ddcbf62391621b444be03f087d2892aa9ead
  integral.elementary_primes: 88cfb9593163151f937fc62f511a37a86fb87965e2ac1da0c759840a8bf39a95
  integral.genus_symbol: b8949de1b91a5fb3f3a0f7e38e62bc2d16102ae8a592f3f65506e40e54bc9bef
  integral.genus_class_count: 3fe86deb252f29b0af5e5316fd089f9a5bf8472436e4d289157b5e9139357748
  integral.overlattice_count: 5f7430fa82bdbb4c56522a744d411d337ff5bc68b3853a9b23a7fb1db1e03b1b
  integral.spinor_genus_count: bf95b57f0625971a4ef128b255f95f41e918848837f14baaf6773a6f57251cc3
  integral.spinor_genera: d7bd5962919384af52f590a951fbb7e0cb32ec0d539a16b8d04c0fd4c1e55dc8
  automorphisms.automorphism_group_order: 786f2754302f1c13596ad85756a505818399995697e66a842bbbf5c8f0dcb227
  automorphisms.automorphism_group_generator_morphisms: 43872955c9b2dc38d349caf77a0aa6eef8647295dd90e67b9ba99a227de99f1a
  integral.primitive_orbits: 088dc9cfd33e8534cd66483a82eb64fff774d68f1329af0654852c35795519ff
  integral.modular_scale: f85fe3936b3af9e6d2585d9d640e11150c0ef78273d7ffc97cc3db2e1f55b6d5
  integral.anisotropic_primes: 1296eaa94cf3c38d09029898252b613e38d017e09d35a600e1c7634e755a51e7
  integral.local_representations: 5a4965a2e80a2af22f32a29df757ba350186fbaf618f1256f220fc121efd15b8
  integral.local_densities: 399159d9bee06eea509f5905cedf2d421857ebdbb7103f375617bcc8b7d04ec4
rank: 5
gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, -1, 0, 0, 0]
- [0, 0, 2, 0, 0]
- [0, 0, 0, -2, 0]
- [0, 0, 0, 0, -2]
signature: [1, 4]
determinant: 8
definiteness: indefinite
dual_gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, -1, 0, 0, 0]
- [0, 0, 1/2, 0, 0]
- [0, 0, 0, -1/2, 0]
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
  genus_symbol: 'I_{1,4} (2: [1^2 2^3]_5)'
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
    densities: [1, 5/8, 1, 5/4, 1, 5/4, 1, 45/64]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7]
indefinite:
  isotropic: true
morphisms:
- target: 4WTU
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 4WTU
  name: O(L) generator 2
  matrix:
  - [-1, 0, -2, 0, -2]
  - [0, 1, 0, 0, 0]
  - [1, 0, 2, 0, 1]
  - [0, 0, 0, 1, 0]
  - [-1, 0, -1, 0, 0]
  scale: 1
- target: 4WTU
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1]
  - [0, 0, 0, 1, 0]
  scale: 1
- target: 4WTU
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4WTU
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 3, 2, 2]
  - [0, 0, -2, -1, -2]
  - [0, 0, -2, -2, -1]
  scale: 1
- target: 4WTU
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4WTU
  name: O(L) generator 7
  matrix:
  - [0, 1, 0, 0, 0]
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
related:
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICW, 0002, 3ICX, 3ICX.
- tag: '0002'
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICW, 0002, 3ICX, 3ICX.
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICW, 0002, 3ICX, 3ICX.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 3ICW, 0002, 3ICX, 3ICX.
