---
tag: 5GZK
name: Constructed lattice 5GZK
latex: L_{\mathrm{5GZK}}
certifications:
  derive: 4b0d65fdc657b61e066e26a6e1a89647343b025f524d3910192d507b81606f9c
  form.integer_valued: cf666ba6620b62836d6c71babb4aafa845142f29665f8c8a3fec0de18af833ed
  integral.elementary_primes: 9fb58de39d0f2fa2a8a597023c07ebcbdd45ecd7cff973f4d0c6b600d714badc
  integral.genus_symbol: 5e36150dff28078c7ce5c3cf83a9315766e39eddf9f3868458ba807bbe08e959
  integral.genus_class_count: 9e71a0a37cccb5399bb4eb4273957d8a92ed595bd3eb6148f30191e32cc2849b
  integral.overlattice_count: 2288c731f5b7197e92b3ccf0c47558472f230b8368b27293d8c4f5c8e7f57a7c
  integral.spinor_genus_count: 5a26ac4bc44c6ae482b1c0807dc858970f96ed1d3738676d5c05a086d7124459
  integral.spinor_genera: af3e66ada1de410585118a9fdd652ac9eaac49de2e35ff3eac6e2cb75b66bc28
  integral.hyperbolic_index: ca7508a4b04739db4dabf299e3890322d55910a227e4dd633ca7313d7f2b4113
  automorphisms.automorphism_group_order: 2090553c80562e4c62cdaf1bab0717681442ec4fd2a33ba8e20d94c64ff4d94c
  automorphisms.automorphism_group_generator_morphisms: 9d700037af8b6e6d1b96d1433ba48d6252a95287d25bb406ab4f35b502681f49
  integral.primitive_orbits: 63e9f52a2f04aa76d4d9bb6b983b1fb1f98cb494a6bdc02001c90012b6001268
  integral.modular_scale: 608947de4bb77ed2e08e7ce34c4099c7f6f9e983af186c1ec864c5c6c206fb73
  integral.anisotropic_primes: 6bef2eb5d030f4dc55fac10c3fec8c3955d24f6d1e8a58608d1e2eb5aebefa87
  integral.local_representations: 5c4697be43bedcb4efde26a07f447370fb4ba8936be0694a5e73fc3e56329af6
  integral.local_densities: 81bc787de2765252a48d1b507d51d1f90d5525f0ee0ff41956ab3831f92c259a
rank: 5
gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, 2, -1, 0, 0]
- [0, -1, 2, 0, 0]
- [0, 0, 0, 2, -3]
- [0, 0, 0, -3, 6]
signature: [4, 1]
determinant: -9
definiteness: indefinite
dual_gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, 2/3, 1/3, 0, 0]
- [0, 1/3, 2/3, 0, 0]
- [0, 0, 0, 2, 1]
- [0, 0, 0, 1, 2/3]
form:
  integer_valued: true
integral:
  elementary_primes: [3]
  parity: odd
  level: 6
  modular_scale: false
  discriminant_group: [3, 3]
  overlattice_count: 1
  bad_reduction_primes: [2, 3]
  genus_symbol: 'I_{4,1} (2: [1^5]_7; 3: 1^-3 3^2)'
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
    densities: [3/4, 3/4, 9/8, 39/32, 3/4, 3/4, 11/8, 39/32]
  - prime: 3
    densities: [4/3, 2/3, 28/27, 4/3, 2/3, 28/27, 4/3, 2/3]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10]
indefinite:
  isotropic: true
morphisms:
- target: 5GZK
  name: O(L) generator 1
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 1, -1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5GZK
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 2, -3]
  - [0, 0, 0, 1, -2]
  scale: 1
- target: 5GZK
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, -1, 3]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5GZK
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 5GZK
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, -1, 1]
  scale: 1
- target: 5GZK
  name: O(L) generator 6
  matrix:
  - [3, 2, 2, 0, 0]
  - [-2, -1, -2, 0, 0]
  - [-2, -2, -1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5GZK
  name: O(L) generator 7
  matrix:
  - [5, 6, 0, 0, 0]
  - [0, 0, 0, -1, 2]
  - [0, 0, 0, -1, 1]
  - [0, 1, -2, 0, 0]
  - [2, 3, -1, 0, 0]
  scale: 1
- target: 5GZK
  name: O(L) generator 8
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5GZK
  name: O(L) generator 9
  matrix:
  - [7, 6, 0, -6, 6]
  - [-4, -3, 0, 4, -4]
  - [-2, -2, 1, 2, -2]
  - [0, 0, 0, 1, -3]
  - [2, 2, 0, -1, 0]
  scale: 1
- target: 5GZK
  name: O(L) generator 10
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
related:
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 3ICW, 0012, 3ID4.
- tag: '0012'
  relation: This presentation is obtained by orthogonal sum of 3ICW, 0012, 3ID4.
- tag: 3ID4
  relation: This presentation is obtained by orthogonal sum of 3ICW, 0012, 3ID4.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 0012, 3ID4.
