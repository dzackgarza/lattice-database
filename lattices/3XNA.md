---
tag: 3XNA
name: Constructed lattice 3XNA
latex: L_{\mathrm{3XNA}}
certifications:
  derive: e92145e95b86ca84c1a7be398df4c34e1243986e1466b9397e1b87dfdd2550d0
  form.integer_valued: 29705d7e05a49496564fd82bebbc36ca7b2c5f95bd275f363ceccefe7c0a919c
  integral.elementary_primes: 644c73505b373da10a091cc69d207afab801b7dd9ea7c30814035b876f2b466b
  integral.genus_symbol: b3288202cdd4ba5aa82242c058e03c23e2f6d61ec91a984f371e869816cd4c5e
  integral.genus_class_count: d2bc2f15d806dea1fc9b8953b711fe066a0f02951ff103777e40b7447ed77b27
  integral.overlattice_count: 24a599d2fd8afb4a64f10bf1bb0071275d5b84e6e48651ff1c5f50fd6172c8e5
  integral.spinor_genus_count: 7691dd546d6e4e19f0c4c3c5a194f55ec3763dbb7fee25af31e5da8da99fe493
  integral.spinor_genera: 30c1b5c304a86419872be32170393d7c1e4d39f18390dca28ca016698e7635e9
  integral.hyperbolic_index: 7f806f00df4a94a987feb98c5bd66d76eb3cecf56a148b0df7cb009c71290ec7
  automorphisms.automorphism_group_order: 6c731445d1736cb4da26fe4f5db56cf312a287c2333794a6a044bf1c3c80a912
  automorphisms.automorphism_group_generator_morphisms: c74f689d63772ccb79603762ff3bec315babcbf8f602eecb2dce8f3b8bf1d155
  integral.primitive_orbits: 74696041a887ef92e1323f89d07504b4ee32c9cae0341d47ba24eea8ab986149
  integral.modular_scale: 09a5107e9559657f700e74ed38f47f780e8aa6a5786978d94c1eade2197b61ff
  integral.anisotropic_primes: a7d6e8c1d8c27402a72c6d4b2f64b66058edf721ebb2748d292b375c3c378fac
  integral.local_representations: b92378cf0dc138b77623294757897d88f453502526c163a68ad094aef1fd07dc
  integral.local_densities: 890caf61c4bc4efefcb0832af50edb383402b7332e180f1f0b88d1e3d5c48ed1
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, -2, 0, 0]
- [0, 0, 0, 2, -3]
- [0, 0, 0, -3, 6]
signature: [4, 1]
determinant: -6
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, -1/2, 0, 0]
- [0, 0, 0, 2, 1]
- [0, 0, 0, 1, 2/3]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 12
  modular_scale: false
  discriminant_group: [6]
  overlattice_count: 1
  bad_reduction_primes: [2, 3]
  genus_symbol: 'I_{4,1} (2: [1^-4 2^1]_1; 3: 1^-4 3^-1)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 1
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
  anisotropic_primes: []
  local_representations: []
  local_densities:
  - prime: 2
    densities: [1, 17/16, 1, 7/8, 1, 7/8, 1, 145/128]
  - prime: 3
    densities: [10/9, 10/9, 20/27, 10/9, 10/9, 22/27, 10/9, 10/9]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7]
indefinite:
  isotropic: true
morphisms:
- target: 3XNA
  name: O(L) generator 1
  matrix:
  - [-3, 0, -4, 0, 0]
  - [0, 1, 0, 0, 0]
  - [2, 0, 3, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3XNA
  name: O(L) generator 2
  matrix:
  - [0, -1, -2, -2, 3]
  - [-1, 0, -2, -2, 3]
  - [1, 1, 3, 2, -3]
  - [-1, -1, -2, -1, 3]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3XNA
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 2, -3]
  - [0, 0, 0, 1, -2]
  scale: 1
- target: 3XNA
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, -3]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 3XNA
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 7, 6, -6]
  - [0, 0, -12, -11, 12]
  - [0, 0, -4, -4, 5]
  scale: 1
- target: 3XNA
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3XNA
  name: O(L) generator 7
  matrix:
  - [0, 1, 0, 0, 0]
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICX, 3ID4.
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICX, 3ID4.
- tag: 3ID4
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICX, 3ID4.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0001, 3ICX, 3ID4.
