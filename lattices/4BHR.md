---
tag: 4BHR
name: Constructed lattice 4BHR
latex: L_{\mathrm{4BHR}}
certifications:
  derive: 5e63e9d4be146429297730e9d8ae1451815807f79bf07ead89e8acb211a69663
  form.integer_valued: 75b6c339cf15a3c353718a1336bfa30c90984e873f42cbf28df8a0686c572ef4
  integral.elementary_primes: a7296b14ee8a33ec73a9b701e1c18e08f553b8c0bc5cb76390e80c128017e858
  integral.genus_symbol: 1363160513da95e007861dd4dd564530956dba1ecfcbdf510f03b77bb3929fa8
  integral.genus_class_count: 76a9cfb662461d53ada71bcd292016cf06b030cc5aeaeff5972959bd0df5a85d
  integral.overlattice_count: 19c9234c050d9e3e9a6b999d446665087b1fe1f58aebe1c76da9cb47fe275c8d
  integral.spinor_genus_count: 4a6ae00a7e14322faeddf9cb351fed3204927fbd7d74d97a84dbb67eb8f3f9c3
  integral.spinor_genera: 3e8d1c0bf477d179900eedf635617004335f412fc29479390b2fb953e298047e
  automorphisms.automorphism_group_order: 901f6631e6ff853a66034f7ceee145ec810a8a6af2ab5a8a7edff4de837dedea
  automorphisms.automorphism_group_generator_morphisms: f0cac281d65fa1a5005db78697a9640d9209de2758db0e597e539c092aaf91e5
  integral.primitive_orbits: 64be0125c67e065b28254646afc928c7604ab702d30c5f5f0d97d38e4ae68ce6
  integral.modular_scale: cfdcac5b77f677fd20d80d74d4db53e8b90b2b19ae4de54cb534dd9bd12328c1
  integral.anisotropic_primes: 74ddca11c18192f5cb65292b8a74c45be87dbf65415f5b78c7836d8340efc4c5
  integral.local_representations: cc08851702468382d7999f9702502ff8bdf661bc4edcf38c5e6787659d473946
  integral.local_densities: 98d0de7c0eb673b4d39e4ae6ccc9b995f235efbe0233ba9f7ae1ae942ab37977
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, -1, 0, 0, 0]
- [0, 0, 2, -1, 0]
- [0, 0, -1, 2, -1]
- [0, 0, 0, -1, 2]
signature: [4, 1]
determinant: -4
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, -1, 0, 0, 0]
- [0, 0, 3/4, 1/2, 1/4]
- [0, 0, 1/2, 1, 1/2]
- [0, 0, 1/4, 1/2, 3/4]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 8
  modular_scale: false
  discriminant_group: [4]
  overlattice_count: 2
  bad_reduction_primes: [2]
  genus_symbol: 'I_{4,1} (2: [1^4]_4 [4^1]_7)'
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
    densities: [1, 3/2, 1, 9/16, 1, 3/2, 1, 9/16]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6]
indefinite:
  isotropic: true
morphisms:
- target: 4BHR
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 4BHR
  name: O(L) generator 2
  matrix:
  - [0, 1, -1, 0, -1]
  - [-1, 2, -1, 0, -1]
  - [-1, 1, 0, 0, -1]
  - [-1, 1, -1, 1, -1]
  - [-1, 1, -1, 0, 0]
  scale: 1
- target: 4BHR
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 1, -1]
  scale: 1
- target: 4BHR
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 1, -1, 1]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4BHR
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 0, 0, 1]
  - [0, 0, 0, 1, 0]
  - [0, 0, 1, 0, 0]
  scale: 1
- target: 4BHR
  name: O(L) generator 6
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 3ICW, 0023.
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 0001, 3ICW, 0023.
- tag: '0023'
  relation: This presentation is obtained by orthogonal sum of 0001, 3ICW, 0023.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 3ICW, 0023.
