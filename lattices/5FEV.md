---
tag: 5FEV
name: Constructed lattice 5FEV
latex: L_{\mathrm{5FEV}}
certifications:
  derive: f804a2897abe485721d537e26d94cf359435c8f4a913317e5af2781f5a25b303
  form.integer_valued: 604f4f3084381aa33ce7e9641d7615c092400c396d830c1b87e9a68d61029e7b
  integral.elementary_primes: fd94f65ab27c5f1f1ccccca9575efaa5618b23c0c0cb61f6c0597c2ae3a6642c
  integral.genus_symbol: 99ead880a0ca03eeeea6a44a500c202e3eef1c6d3dcf6d55abe0ca65947b9deb
  integral.genus_class_count: c8e3c14ac0583e0a0424f5c34a925c998576e4f385e34ecc0825b2759719ea0a
  integral.overlattice_count: e620694f2941c0a9d1d4df39ad7a5fdce852a80b7cb2b11c6c68ae8177fda5b7
  integral.spinor_genus_count: 5e95f981a61c3e3de0a20effdab432a64c152e8077cf94d42d6945f71a233d72
  integral.spinor_genera: 637d696b19fc143f05d283852025c09118bdbce6cb8f80466ae91ba3379a7593
  automorphisms.automorphism_group_order: ff31ebf5794f308cedb8aed2c806b3e8fae2120e6737048b6d83218018b52a68
  automorphisms.automorphism_group_generator_morphisms: a8c6db32e27203f664c16b6f05a01e1c4fba87e9ee25d00eb9049c6a0b9c6655
  integral.primitive_orbits: 488fd6ed1198997f984f16bdc74a449e489d3fdbf57b9ec9ed7fe6fb9bc3cfbe
  integral.modular_scale: 7bcf9d47d4c6c7774bd4318d13919490d60491435b378db16529f13b29806537
  integral.anisotropic_primes: 56e016cbd346a384f88343ba9bdf392e82e001f5ffaf5d7194abecdea8c26d55
  integral.local_representations: 9bc9b8cc67ab96e172c9e638fedc63c8e6068cd349c2ad6137500f8a95f215e3
  integral.local_densities: ed2c352e11e980a7ecebf17d577bc2703ccc634f20a824b4370e4724d956e4ca
rank: 5
gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, 0, 2, 0, 0]
- [0, 2, 0, 0, 0]
- [0, 0, 0, -2, 1]
- [0, 0, 0, 1, -2]
signature: [1, 4]
determinant: 12
definiteness: indefinite
dual_gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, 0, 1/2, 0, 0]
- [0, 1/2, 0, 0, 0]
- [0, 0, 0, -2/3, -1/3]
- [0, 0, 0, -1/3, -2/3]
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
  genus_symbol: 'I_{1,4} (2: [1^-3]_7 2^2; 3: 1^4 3^1)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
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
      constant: 3
      z: []
      w: []
    Otilde+:
      constant: 3
      z: []
      w: []
    SOtilde:
      constant: 3
      z: []
      w: []
    SOtilde+:
      constant: 3
      z: []
      w: []
  anisotropic_primes: []
  local_representations: []
  local_densities:
  - prime: 2
    densities: [3/2, 3/2, 1/4, 9/16, 3/2, 3/2, 3/4, 9/16]
  - prime: 3
    densities: [8/9, 8/9, 34/27, 8/9, 8/9, 32/27, 8/9, 8/9]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7]
indefinite:
  isotropic: true
morphisms:
- target: 5FEV
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 5FEV
  name: O(L) generator 2
  matrix:
  - [-3, -4, -4, -2, -2]
  - [2, 3, 2, 1, 1]
  - [2, 2, 3, 1, 1]
  - [-2, -2, -2, 0, -1]
  - [-2, -2, -2, -1, 0]
  scale: 1
- target: 5FEV
  name: O(L) generator 3
  matrix:
  - [-1, -4, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [2, 4, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5FEV
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 1, -1]
  scale: 1
- target: 5FEV
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1]
  - [0, 0, 0, 1, 0]
  scale: 1
- target: 5FEV
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5FEV
  name: O(L) generator 7
  matrix:
  - [-1, 0, -2, 0, 0]
  - [1, 1, 1, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
related:
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 3ICW, 0013, 3ID0.
- tag: '0013'
  relation: This presentation is obtained by orthogonal sum of 3ICW, 0013, 3ID0.
- tag: 3ID0
  relation: This presentation is obtained by orthogonal sum of 3ICW, 0013, 3ID0.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 0013, 3ID0.
