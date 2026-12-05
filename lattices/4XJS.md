---
tag: 4XJS
name: Constructed lattice 4XJS
latex: L_{\mathrm{4XJS}}
certifications:
  derive: bf9f6695b59b067de2a68e9f66db089391cfa5fa214bdbc1fc80e65b62d3f303
  form.integer_valued: 87c01b1672f75d05a877c84402982394eb7504c2374fec68671baeff5ac3da79
  integral.elementary_primes: 1bc56c2db40ec00d873bd378d66e8a9b12e64ce63aa32c4cecd5f7b6d9e1df5e
  integral.genus_symbol: 10f506fad8d232babcc64e5faf23eba40ae8ca3fa5bc0d55ff924f8c7b264300
  integral.genus_class_count: 32887813eac8cf7256397e50f3a3ee9ddfeea2ebbe81cede4a76c4f40fb0c03d
  integral.overlattice_count: ae959375e8d5ac68c7a40d2fae2cc21551c2bdd0cf7bf2d08fec2c14a71c6e34
  integral.spinor_genus_count: 6b4ca1442ab55711c3dfa9d86b473c879839944ef93948f06b1208ea41ad2bfb
  integral.spinor_genera: 49914097fd658b902aadc99a4097a20841c48d13840ab61f2a0d89bddd951ae7
  automorphisms.automorphism_group_order: be2acade0865cd5f41c31eb0bdd7d136c68e6a4cb6c9ff3372fbb7eccf12d711
  automorphisms.automorphism_group_generator_morphisms: 6ff6c1ceecd307eb111a913861cbe40736a35c3a6535c45983de7c6889cd38f8
  integral.primitive_orbits: 7a7adad083a187b9dfbde09bdb82e17e84308fc49469dd62869223f0b0a3a63c
  integral.modular_scale: 6ca6aee6f53eb2a4200c9fc257477007309baa304dc0fd934113c0bdeaee0f93
  integral.anisotropic_primes: 0f27353a46503c61751234016495bd98b730fe887ca9d394897025ec8ad236b2
  integral.local_representations: 0b91d15fa0c7c09bbf3d33a14e810e064821c07deeca962a08fac714b6f8f69f
  integral.local_densities: b58be4d4e32095dd24f25644263dea8239874c54d9897224226f1fd298f6504e
rank: 5
gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, -1, 0, 0, 0]
- [0, 0, 2, 0, 0]
- [0, 0, 0, 0, 1]
- [0, 0, 0, 1, 0]
signature: [2, 3]
determinant: -2
definiteness: indefinite
dual_gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, -1, 0, 0, 0]
- [0, 0, 1/2, 0, 0]
- [0, 0, 0, 0, 1]
- [0, 0, 0, 1, 0]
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
  genus_symbol: 'I_{2,3} (2: [1^4 2^1]_7)'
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
    densities: [1, 7/8, 1, 7/8, 1, 17/16, 1, 71/64]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10, O(L) generator 11, O(L) generator 12, O(L) generator 13, O(L) generator 14, O(L) generator 15, O(L) generator 16, O(L) generator 17, O(L) generator 18, O(L) generator 19, O(L) generator 20, O(L) generator 21, O(L) generator 22, O(L) generator 23, O(L) generator 24]
indefinite:
  isotropic: true
morphisms:
- target: 4XJS
  name: O(L) generator 1
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, -1, 1, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 2, -1, 1]
  scale: 1
- target: 4XJS
  name: O(L) generator 2
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 4XJS
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, -1]
  - [0, 1, 0, 0, -1]
  - [0, 0, 1, 0, 0]
  - [-1, -1, 0, 1, 1]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4XJS
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, -1]
  - [0, 1, 0, 0, 1]
  - [0, 0, 1, 0, 0]
  - [-1, 1, 0, 1, 1]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4XJS
  name: O(L) generator 5
  matrix:
  - [3, 0, -4, 0, 0]
  - [0, -1, 0, 0, 0]
  - [2, 0, -3, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 4XJS
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 1]
  - [0, 0, -2, 1, -1]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4XJS
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 4XJS
  name: O(L) generator 8
  matrix:
  - [0, -1, 0, 0, 0]
  - [-1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 4XJS
  name: O(L) generator 9
  matrix:
  - [0, -1, 0, 0, 0]
  - [-1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 0, 1]
  - [0, 0, 0, 1, 0]
  scale: 1
- target: 4XJS
  name: O(L) generator 10
  matrix:
  - [0, -1, 0, 0, 0]
  - [-1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 0, -1]
  - [0, 0, 0, -1, 0]
  scale: 1
- target: 4XJS
  name: O(L) generator 11
  matrix:
  - [0, 1, 0, 0, 0]
  - [1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 4XJS
  name: O(L) generator 12
  matrix:
  - [1, 0, 0, -1, 0]
  - [0, 1, 0, 1, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [1, -1, 0, -1, -1]
  scale: 1
- target: 4XJS
  name: O(L) generator 13
  matrix:
  - [0, -1, 0, -1, 0]
  - [-1, 0, 0, -1, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [-1, -1, 0, -1, -1]
  scale: 1
- target: 4XJS
  name: O(L) generator 14
  matrix:
  - [1, 0, 0, 0, -4]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, -3]
  - [-4, 0, 6, 1, -1]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4XJS
  name: O(L) generator 15
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1]
  - [0, 0, 0, -1, 0]
  scale: 1
- target: 4XJS
  name: O(L) generator 16
  matrix:
  - [0, 1, 0, 0, 0]
  - [-3, 0, -4, 0, 0]
  - [2, 0, 3, 0, 0]
  - [0, 0, 0, 0, -1]
  - [0, 0, 0, -1, 0]
  scale: 1
- target: 4XJS
  name: O(L) generator 17
  matrix:
  - [0, -1, 0, 0, 0]
  - [-1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 4XJS
  name: O(L) generator 18
  matrix:
  - [1, 0, 0, -2, 0]
  - [0, -3, 4, 0, 0]
  - [0, -2, 3, 0, 0]
  - [0, 0, 0, 1, 0]
  - [-2, 0, 0, 2, 1]
  scale: 1
- target: 4XJS
  name: O(L) generator 19
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 3, -1, 2]
  - [0, 0, 4, -1, 4]
  - [0, 0, -2, 1, -1]
  scale: 1
- target: 4XJS
  name: O(L) generator 20
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 2]
  - [0, 0, 1, 0, 0]
  - [0, -2, 0, 1, 2]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4XJS
  name: O(L) generator 21
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4XJS
  name: O(L) generator 22
  matrix:
  - [1, 0, 0, 0, -2]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, -1]
  - [-2, 0, 2, 1, 1]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4XJS
  name: O(L) generator 23
  matrix:
  - [-3, 0, 0, 2, 2]
  - [0, -1, 0, 0, 0]
  - [-2, 0, -1, 2, 1]
  - [-2, 0, 0, 2, 1]
  - [0, 0, 2, -1, 1]
  scale: 1
- target: 4XJS
  name: O(L) generator 24
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
related:
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICW, 0002, 0016.
- tag: '0002'
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICW, 0002, 0016.
- tag: '0016'
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICW, 0002, 0016.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 3ICW, 0002, 0016.
