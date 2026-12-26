---
tag: 3JHW
name: Constructed lattice 3JHW
latex: L_{\mathrm{3JHW}}
certifications:
  derive: d1a88083580fc39fbdf9a4cdfa7657dd76db4b2f8ed06bad7054e148d483e23b
  form.integer_valued: 5b9a913f2e7360b39263c7faaf6b564980e81e2901ef58c05fa3c0e44820bf02
  integral.elementary_primes: 55b78276c018961764a3e7ad7f264645adb609c250c6c90ef69df3ebb937133e
  integral.genus_symbol: d112c5cb82facdec2cb8f554220944621ed7bcbc26abbcc4e9eddc37ae00587d
  integral.genus_class_count: b1bb78fa3cdc06a462d9c2c06cca213e0c53b258264a95d78f513ebd83f247a7
  integral.overlattice_count: 87cbd7dfc23d5a7c0c3c3971fa44ed02a7a209f87041300bd11dd870378fe40c
  integral.spinor_genus_count: 58f7bfd52d8a7645f7c8352138c7466e0f8ded45506f7e51f74bbf6087bf6d26
  integral.spinor_genera: 88db19690dd58c0e01c1ebe829d7868dd7fbe64ca9fce1f781ac672f8a825d42
  integral.hyperbolic_index: 2bd76985cd14b1073b942c14541891cf64cb51eb293d077b9b5b9928c207b93b
  automorphisms.automorphism_group_order: fb8210ee3f6d22d8d39913d010686678f090af0114f7eb7ce90562287c32152c
  automorphisms.automorphism_group_generator_morphisms: e0e2c6eeefcaf487f032e443f03dddbf7b240c08f8e6110f11d314f3748d61ff
  integral.primitive_orbits: 0a57774a2599cad607a6adafe60e213b580a7318186c4a29412e9e8d17deff22
  integral.modular_scale: 24f7d9076850c6a40ed428fb0be99fe6d54676ddb03b19daa1c730c38da76f06
  integral.anisotropic_primes: f76c011d78a56c00786dd17b20674aa0f68306f77b49b6b5687f4ecadef0972b
  integral.local_representations: d969683db106347bd1cbb3a1e9c4f1371a50c76cd8b28381d9736b3ded508437
  integral.local_densities: e53b0b86cb3d2d85ac43b8497f2fa25b5caeb353c2624dab9926017510b49bd0
rank: 6
gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1, 0, 0, 0, 0]
- [0, 0, 1, 0, 0, 0]
- [0, 0, 0, 1, 0, 0]
- [0, 0, 0, 0, -1, 0]
- [0, 0, 0, 0, 0, 2]
signature: [5, 1]
determinant: -2
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1, 0, 0, 0, 0]
- [0, 0, 1, 0, 0, 0]
- [0, 0, 0, 1, 0, 0]
- [0, 0, 0, 0, -1, 0]
- [0, 0, 0, 0, 0, 1/2]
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
  quadratic_character: 8
  genus_symbol: 'I_{5,1} (2: [1^5 2^1]_4)'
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
    densities: [15/16, 63/64, 17/16, 255/256, 17/16, 65/64, 15/16, 1023/1024]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8]
indefinite:
  isotropic: true
morphisms:
- target: 3JHW
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 3JHW
  name: O(L) generator 2
  matrix:
  - [0, -1, -1, 0, -1, 0]
  - [-1, 0, -1, 0, -1, 0]
  - [-1, -1, 0, 0, -1, 0]
  - [0, 0, 0, 1, 0, 0]
  - [1, 1, 1, 0, 2, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3JHW
  name: O(L) generator 3
  matrix:
  - [0, 0, 0, 0, -1, -2]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [1, 0, 0, 0, 2, 2]
  - [-1, 0, 0, 0, -1, -1]
  scale: 1
- target: 3JHW
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 3JHW
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3JHW
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3JHW
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3JHW
  name: O(L) generator 8
  matrix:
  - [0, 1, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0001, 0001, 0001, 3ICW, 0002.
