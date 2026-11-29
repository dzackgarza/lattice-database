---
tag: 3MZD
name: Constructed lattice 3MZD
latex: L_{\mathrm{3MZD}}
certifications:
  derive: 9fd99a8e690393bb24b0f8b9ca2826a2bba496bdd3c8aa53f8ae0b6a56e07588
  form.integer_valued: 6e86fc3a57d32bca0939973ea5bffdfc4a4ef41cbdf30994d1f75dd4feb25f12
  integral.elementary_primes: f5fb5525f36de834cf8ea38638d4899e178e82611b6dee285a89cf6a1c90e0c0
  integral.genus_symbol: 5a98aeb0ae873e823b6f38645f4829411e7370ca082ffb0c10fa7cb217d1f07c
  integral.genus_class_count: 044923beab785f6b2817aab62f59015d4ed116bfcba94a74d637f040ff4a7378
  integral.overlattice_count: b39c73ac02faad0589f5d072a9bfa8f7d7d2c0df8777e6cd67b0f07370609e70
  integral.spinor_genus_count: 9c65c48982b0c55c623c8b6b2008288d9b273e522aa17baa683527f2ce2376b7
  integral.spinor_genera: b94d0c3bca69beef80fa50dcd521c2d0ebfa409f2452a76e364d91259d8aa12a
  automorphisms.automorphism_group_order: 9eaa89da6c1df694e8d1dbcc90f075963d2fd18cdaccb5c40fa7911c75e09b8d
  automorphisms.automorphism_group_generator_morphisms: 447dd973632c659a9141014eed1409bd0f4bc968c28f2b96124c549447b25618
  integral.primitive_orbits: 673b173f9409807a758ad3048c233a4ab844309565405310b93b68dea44b8a05
  integral.modular_scale: 8a67c39a3b9ec8efacec9dd4d5b832a4d9dd184ce4878147cdfbe484981b1e1c
  integral.anisotropic_primes: ef428d7d51a96d88fce1f0b3874a35c4af089f5c669c916a70ce66709b6ba533
  integral.local_representations: ec2dc6caf8151c4313c6576979a41630f22c2ad32266d13a7da81b7bccb70ce1
  integral.local_densities: 234c79f20d8166a8806cd290fb0c462969fcce32922d74dc8d8ef29b266950fe
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, 1, 0, 0]
- [0, 0, 0, 2, 0]
- [0, 0, 0, 0, -2]
signature: [4, 1]
determinant: -4
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, 1, 0, 0]
- [0, 0, 0, 1/2, 0]
- [0, 0, 0, 0, -1/2]
form:
  integer_valued: true
integral:
  elementary_primes: [2]
  parity: odd
  level: 4
  modular_scale: false
  discriminant_group: [2, 2]
  overlattice_count: 2
  bad_reduction_primes: [2]
  genus_symbol: 'I_{4,1} (2: [1^3 2^2]_3)'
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
    densities: [1, 1, 5/4, 17/16, 1, 1, 3/4, 17/16]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6]
indefinite:
  isotropic: true
morphisms:
- target: 3MZD
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 2, -2]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [1, 0, 0, 0, 1]
  - [1, 0, 0, -1, 2]
  scale: 1
- target: 3MZD
  name: O(L) generator 2
  matrix:
  - [-1, -2, -2, 0, -4]
  - [-2, -1, -2, 0, -4]
  - [-2, -2, -1, 0, -4]
  - [0, 0, 0, 1, 0]
  - [2, 2, 2, 0, 5]
  scale: 1
- target: 3MZD
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3MZD
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3MZD
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3MZD
  name: O(L) generator 6
  matrix:
  - [0, 1, 0, 0, 0]
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 0002, 3ICX.
- tag: '0002'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 0002, 3ICX.
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 0002, 3ICX.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0001, 0001, 0002, 3ICX.
