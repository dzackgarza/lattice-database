---
tag: 6GBA
name: Constructed lattice 6GBA
latex: L_{\mathrm{6GBA}}
certifications:
  derive: df8de5dfd08dd9fb3ba5cfb1c6e6a0c0dcecc2508da574b6bfa8ab21e23e33f8
  form.integer_valued: c26f818b67a027379132c825967e5648298ac574edd42434f76f1a54fc34f815
  integral.elementary_primes: 883fd956539d4c3c1a009eb09cca95d03229a7ce1a230c7a8b6ea6db7de9c244
  integral.genus_symbol: c5db50f7afbcfb84066c6c70cdb651b03c6f5298e974641753db76834ebeedba
  integral.genus_class_count: c98aac0bf0b0f1c5f90b037b1c0d9cf20e9b88d7b1be011e4183477d6cff91a0
  definite.genus_mass: 01800e883318de547612cd114433b7cc55d88ca148996d4146e0448a84685e77
  integral.overlattice_count: fd0608eb046de4f2459a0c3cae7a62aded0ceff08665078b9d90d9ae1b1a810f
  integral.spinor_genus_count: 15b62c5b24561948bb25ab22a86fdc9c4862c31365a252d30530add5cb0459fb
  integral.spinor_genera: a134a29affac0f995870a6dd23fa955d6767d105a55422b5d5a049ea2234c39e
  integral.hyperbolic_index: f48864188da6525807547ed258b77d693eb88a92afa01c4cc4667993119c50db
  definite.automorphism_group_order: 16c4d489abc2ea144699494b6bf39be4a90b6eb868efc5f747d6897d9b0241da
  definite.automorphism_group_generator_morphisms: b3a2e3a2a202505ca05467ce228b7aae6167b7f11ae868c18352a2272908f79b
  integral.discriminant_sequence: b96410e0b1e4c59c10446cab87ffabb643b65fdb9c09552ec6f2c2ea2b5adc9b
  integral.discriminant_form: 442caa7a52a9a084721311ed2121c122803faabd00a0752dca9fe0a23b9a16e2
  integral.primitive_orbits: eef15fd98f9b8272732c8f32e65fb6b3dcccec2f20850c7008541309229eb981
  integral.discriminant_orbits: d3d201077b16d77acaa66159ea0f6bb717bcc1d6b84f87b7b4ddb294335e8e7d
  integral.modular_scale: ec91259af8a68965debf9821ed091a30be8016f69f2c6f77d06f067097f75f76
  definite.genus_theta_series: f155f62fee2c1ae3eb82e25a2994ed351b588f2d42def529733f6e59cc3d0217
  definite.theta_series_cuspidal_component: a6d92f428cc3444e24ece14aff7976de8a58480576ea9b760c968475f0cc29e9
  definite.siegel_eisenstein_coefficients: 69cb98313c3589e67c54f568ef400baff77efd59a275caa79058ff629ab623a4
  integral.anisotropic_primes: 161e76ac4b62edeca03014c68f2217a11ce0fd059dde85fd8b318ba52b2258b1
  integral.local_representations: 66d0c6908d3a2c2ae1d478e4e3f05105a3390c825f506d1b720f8e96f73c6d7f
  integral.local_densities: b2442ffd0ecd8b2c0a39ac9ff016a0a784ac77b79fcb19a35161d4ac9f3f242e
rank: 6
gram_tensor:
- [2, -1, 0, 0, 0, 0]
- [-1, 2, 0, 0, 0, 0]
- [0, 0, 2, -1, 0, 0]
- [0, 0, -1, 2, 0, 0]
- [0, 0, 0, 0, 2, -3]
- [0, 0, 0, 0, -3, 6]
signature: [6, 0]
determinant: 27
definiteness: positive_definite
dual_gram_tensor:
- [2/3, 1/3, 0, 0, 0, 0]
- [1/3, 2/3, 0, 0, 0, 0]
- [0, 0, 2/3, 1/3, 0, 0]
- [0, 0, 1/3, 2/3, 0, 0]
- [0, 0, 0, 0, 2, 1]
- [0, 0, 0, 0, 1, 2/3]
form:
  integer_valued: true
integral:
  elementary_primes: [3]
  parity: even
  level: 3
  modular_scale: 3
  discriminant_group: [3, 3, 3]
  discriminant_sequence:
    discriminant_factors: [3, 3, 3]
    discriminant_basis_lifts:
    - ['0', '0', -1/3, 1/3, '0', '0']
    - [1/3, -1/3, '0', '0', '0', '0']
    - ['0', '0', '0', '0', '0', 1/3]
    discriminant_quadratic_gram:
    - [2/3, '0', '0']
    - ['0', 2/3, '0']
    - ['0', '0', 2/3]
    discriminant_group_order: 48
    discriminant_generators:
    - - [0, 0, 1]
      - [2, 0, 0]
      - [0, 2, 0]
    - - [2, 0, 0]
      - [0, 2, 0]
      - [0, 0, 1]
    - - [2, 0, 0]
      - [0, 2, 0]
      - [0, 0, 2]
    - - [2, 0, 0]
      - [0, 0, 2]
      - [0, 2, 0]
    image_generators:
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 2]
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 2]
    - - [0, 0, 2]
      - [0, 1, 0]
      - [2, 0, 0]
    - - [1, 0, 0]
      - [0, 0, 1]
      - [0, 1, 0]
    image_order: 48
    kernel_order: 216
    coset_representatives:
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 1]
    mm_trivial: true
    image_normal: true
    quotient_generator_cosets: [0, 0, 0, 0]
    quotient_multiplication:
    - [0]
  overlattice_count: 5
  bad_reduction_primes: [2, 3]
  quadratic_character: -3
  genus_symbol: 'II_{6,0} (2: 1^-6; 3: 1^-3 3^-3)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 0
  primitive_orbits:
    O:
      constant: 0
      z: [0, 1, 0, 1]
      w: [0, 0, 0, 0]
    SO:
      constant: 0
      z: [0, 1, 0, 1]
      w: [0, 0, 0, 0]
    Otilde:
      constant: 0
      z: [0, 3, 0, 3]
      w: [0, 0, 0, 0]
    SOtilde:
      constant: 0
      z: [0, 3, 0, 3]
      w: [0, 0, 0, 0]
    O+:
      constant: 0
      z: [0, 1, 0, 1]
      w: [0, 0, 0, 0]
    SO+:
      constant: 0
      z: [0, 1, 0, 1]
      w: [0, 0, 0, 0]
    Otilde+:
      constant: 0
      z: [0, 3, 0, 3]
      w: [0, 0, 0, 0]
    SOtilde+:
      constant: 0
      z: [0, 3, 0, 3]
      w: [0, 0, 0, 0]
  discriminant_form:
    orthogonal_group_order: 48
    isotropic_classes: 9
    isotropic_orbits: 2
  discriminant_orbits:
    Otilde:
      constant: 9
      z: [0, 1, 0, 1]
      w: [0, 1, 0, 1]
    SOtilde:
      constant: 9
      z: [0, 1, 0, 1]
      w: [0, 1, 0, 1]
    Otilde+:
      constant: 9
      z: [0, 1, 0, 1]
      w: [0, 1, 0, 1]
    SOtilde+:
      constant: 9
      z: [0, 1, 0, 1]
      w: [0, 1, 0, 1]
    O:
      constant: 2
      z: [0, 1, 0, 1]
      w: [0, 1, 0, 1]
    SO:
      constant: 2
      z: [0, 1, 0, 1]
      w: [0, 1, 0, 1]
    O+:
      constant: 2
      z: [0, 1, 0, 1]
      w: [0, 1, 0, 1]
    SO+:
      constant: 2
      z: [0, 1, 0, 1]
      w: [0, 1, 0, 1]
  anisotropic_primes: []
  local_representations:
  - prime: 2
    classes:
    - representative: 1
      least_valuation: 2
    - representative: 3
      least_valuation: 2
    - representative: 5
      least_valuation: 2
    - representative: 7
      least_valuation: 2
    - representative: 2
      least_valuation: 1
    - representative: 6
      least_valuation: 1
    - representative: 10
      least_valuation: 1
    - representative: 14
      least_valuation: 1
  local_densities:
  - prime: 2
    densities: [0, 9/4, 0, 27/16, 0, 9/4, 0, 117/64]
  - prime: 3
    densities: [4/3, 2/3, 28/27, 4/3, 2/3, 26/27, 4/3, 2/3]
definite:
  genus_mass: 1/10368
  minimum: 2
  kissing_number: 18
  automorphism_group_order: 10368
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4]
  minimal_vectors:
  - [-1, -1, 0, 0, 0, 0]
  - [-1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, -1, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -2, -1]
  - [0, 0, 0, 0, -1, -1]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1, 1]
  - [0, 0, 0, 0, 2, 1]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 1, 1, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  - [1, 1, 0, 0, 0, 0]
  perfect: false
  theta_series: [1, 0, 18, 0, 108, 0, 234, 0, 234]
  genus_theta_series: [1, 0, 18, 0, 108, 0, 234, 0, 234]
  theta_series_cuspidal_component: [0, 0, 0, 0, 0, 0, 0, 0, 0]
  siegel_eisenstein_coefficients: [0, 18, 0, 108, 0, 234, 0, 234]
  root_system: [A2, A2, A2]
  roots:
  - type: G2
    scale: 1
    simple_roots:
    - [0, 0, 0, 0, 1, 0]
    - [0, 0, 0, 0, 0, 1]
  - type: G2
    scale: 1
    simple_roots:
    - [0, 0, 0, 1, 0, 0]
    - [0, 0, 1, -1, 0, 0]
  - type: G2
    scale: 1
    simple_roots:
    - [0, 1, 0, 0, 0, 0]
    - [1, -1, 0, 0, 0, 0]
root_sublattice:
  invariant_factors: [1, 1, 1, 1, 1, 1]
  norms: [2]
morphisms:
- target: 6GBA
  name: O(L) generator 1
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 2, -3]
  - [0, 0, 0, 0, 1, -1]
  scale: 1
- target: 6GBA
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, -3]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 6GBA
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 0, 0, 1]
  - [0, 0, 0, 0, -1, 2]
  - [0, 0, 2, -1, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  scale: 1
- target: 6GBA
  name: O(L) generator 4
  matrix:
  - [0, 0, 0, 0, 0, 1]
  - [0, 0, 0, 0, -1, 2]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [2, -1, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  scale: 1
related:
- tag: '0012'
  relation: This presentation is obtained by orthogonal sum of 0012, 0012, 3ID4.
- tag: 3ID4
  relation: This presentation is obtained by orthogonal sum of 0012, 0012, 3ID4.
---

The selected Gram tensor is obtained by orthogonal sum of 0012, 0012, 3ID4.
