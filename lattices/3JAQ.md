---
tag: 3JAQ
name: Constructed lattice 3JAQ
latex: L_{\mathrm{3JAQ}}
certifications:
  derive: 1da67b8bfe1f9e2ea0e1cefe48e9de2db7e5f25a8e3d62532036fc82eaf69b53
  form.integer_valued: abaa4e6f5108dc51872c7e988edb7e83102b2748523624f44469394e142618ac
  integral.elementary_primes: 9a74a535cbdcb6f9ec1e26b98cd069a16c04867f6e710a16832cea504275288a
  integral.genus_symbol: f92141b25c59d78b6b73d6deef6de366c49f34b7226b8c6ba2cfa89765c6089e
  integral.genus_class_count: 929647ed001a2f3f4bc4a3b08d18ec44e6662b2972371179e4f439f3320e6473
  integral.overlattice_count: 59a50333b288fc5730965d33f7fec59a42d41517e29f6612a155e1ca56d0950c
  integral.spinor_genus_count: d33d8748cc3d9d011c1b63054817f64a8e51a251e493b9f34cf6d3d17ea8be26
  integral.spinor_genera: a6b5208689a367c784088c50aea5afb124ac8a7e2c68ab4e7203174c53d75a7a
  integral.hyperbolic_index: af7d8363998756f8ce5590e1c8793b8a663470b799b57b1584c1c67fd06e414d
  automorphisms.automorphism_group_order: be701012655c8a1aec558abff9e734b8c2f171d760ed70758b6b032e8bb91add
  automorphisms.automorphism_group_generator_morphisms: 8c24e4cba52474ec25d63422e71721a2a6094c35b7216e00e4bdd9e56bab8948
  integral.primitive_orbits: d0d6c3968ffa92f43fdafce0355ef8328244912a07a8503dd9ba9cb446c8b64c
  integral.modular_scale: 55e57525f9537add25390e3ad86a11dba78e559271799710f2e3b78b727237d5
  integral.anisotropic_primes: 527ba4c675e13550860b1ded81e1a74e9c64beb4cf30ddea9ee64a0dee372fd8
  integral.local_representations: dfa4b8c73bd4b804e00860d3c917b5a52c62223ef53690b2327dc2918dbcf44d
  integral.local_densities: 76ea4329967eb5e684299fb8be670dcd233b6d5f3a408cd4e36c5c2b3283dc26
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, 1, 0, 0]
- [0, 0, 0, 1, 0]
- [0, 0, 0, 0, -1]
signature: [4, 1]
determinant: -1
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, 1, 0, 0]
- [0, 0, 0, 1, 0]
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
  genus_symbol: I_{4,1}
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
    densities: [5/4, 5/4, 7/8, 25/32, 5/4, 5/4, 5/8, 25/32]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5]
indefinite:
  isotropic: true
morphisms:
- target: 3JAQ
  name: O(L) generator 1
  matrix:
  - [0, -1, -1, 0, -1]
  - [-1, 0, -1, 0, -1]
  - [-1, -1, 0, 0, -1]
  - [0, 0, 0, 1, 0]
  - [1, 1, 1, 0, 2]
  scale: 1
- target: 3JAQ
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3JAQ
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3JAQ
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3JAQ
  name: O(L) generator 5
  matrix:
  - [0, 1, 0, 0, 0]
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 0001, 3ICW.
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 0001, 3ICW.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0001, 0001, 0001, 3ICW.
