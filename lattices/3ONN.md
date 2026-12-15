---
tag: 3ONN
name: Constructed lattice 3ONN
latex: L_{\mathrm{3ONN}}
certifications:
  derive: edaa9a8885447c73badafa2e45c122f7f0e1562771632d64277c43575858ce4d
  form.integer_valued: 42ce343bb0ac1990927080cd6e7f82c318a3332bf0b38fce58d88b916945b9fc
  integral.elementary_primes: 9328b3103681be1f35106758a65aee38830b8aab9bb730fb98dff5a47cf30770
  integral.genus_symbol: 2b47202c1a84c947ee16045f2cdc7686cfb57e5d703eadf57eb324eb241cf78a
  integral.genus_class_count: a978027783e9d1a43a7187f4e5fd41c734a6b603b9a97a629917d8cd92cee281
  integral.overlattice_count: 01035dae45e44fbbffad13674e564a173bf7c2250aa8ac9cfe552a9f83d1eff5
  integral.spinor_genus_count: fa613d0337e947eb92c541f6f3b6dad1cd3a31ecd4dadd7b454e15d0e99bbcc9
  integral.spinor_genera: 106bc9797610226755bb4df6d1ce14e062a6facb02473d580a8dcc88ede95661
  automorphisms.automorphism_group_order: 9101e4bc573cff97ca34a197e1f9aae8ad346804342ad4cf6e0213bdc63cd8ae
  automorphisms.automorphism_group_generator_morphisms: c7f41d4b9049b2814d02200604f0405f23414e4bdb336ed6e2e57793e5e67675
  integral.primitive_orbits: f9034e128e98bfca98c58e94f973751c83dbf323f68dbde401c0fc549b276f88
  integral.modular_scale: 57ef32ddf9ed16d7837b508b48dd4b813b9ba97fc1901b28d1c401fe61a67032
  integral.anisotropic_primes: fe0a29e2f4840d4a8c93501f1ffc3307c9c4b7eedbf35da8033964ec72b17bfe
  integral.local_representations: 2ae4d321d258a903d0505ff46394706d58b3a4fcd6123dfcd39f85132b121445
  integral.local_densities: b8759ecd643947e29a615edb82edd52bb5fb38d001d3ccab193ed41f6b000861
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, 1, 0, 0]
- [0, 0, 0, 0, 2]
- [0, 0, 0, 2, 0]
signature: [4, 1]
determinant: -4
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, 1, 0, 0]
- [0, 0, 0, 0, 1/2]
- [0, 0, 0, 1/2, 0]
form:
  integer_valued: true
integral:
  elementary_primes: [2]
  parity: odd
  level: 2
  modular_scale: false
  discriminant_group: [2, 2]
  overlattice_count: 4
  bad_reduction_primes: [2]
  genus_symbol: 'I_{4,1} (2: [1^3]_3 2^2)'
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
    densities: [3/2, 3/2, 3/4, 9/16, 3/2, 3/2, 1/4, 9/16]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6]
indefinite:
  isotropic: true
morphisms:
- target: 3ONN
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 3ONN
  name: O(L) generator 2
  matrix:
  - [-1, -2, 0, 2, -2]
  - [-2, -1, 0, 2, -2]
  - [0, 0, 1, 0, 0]
  - [-1, -1, 0, 2, -1]
  - [1, 1, 0, -1, 2]
  scale: 1
- target: 3ONN
  name: O(L) generator 3
  matrix:
  - [0, 0, 1, 2, 0]
  - [0, 1, 0, 0, 0]
  - [1, 0, 0, -2, 0]
  - [0, 0, 0, 1, 0]
  - [1, 0, -1, -2, 1]
  scale: 1
- target: 3ONN
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3ONN
  name: O(L) generator 5
  matrix:
  - [-1, 0, 0, 4, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [2, 0, 0, -4, 1]
  scale: 1
- target: 3ONN
  name: O(L) generator 6
  matrix:
  - [-1, 0, 0, 0, -2]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [-1, 0, 0, 1, -1]
  - [0, 0, 0, 0, 1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 0013.
- tag: '0013'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 0013.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0001, 0001, 0013.
