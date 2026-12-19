---
tag: 6FSP
name: Constructed lattice 6FSP
latex: L_{\mathrm{6FSP}}
certifications:
  derive: 637647a37549408208e60003b7b4ec09ec4ccff973e9ba11fc46e451068475d8
  form.integer_valued: cb2a38e9d3fd92c2e1f48613e63c1931ddde4db1c50cabfeb105a4486b1815c7
  integral.elementary_primes: ece9c006da83a6e04b549b978e19452692cc437683d1b92e0c058bdcfab3f6ae
  integral.genus_symbol: 5c863f6503083936f0e4bedf6ee95f402e4bd679178cc9c9c15cd54bfcf805c6
  integral.genus_class_count: 629d1e0e83959d9e1eaaea1174afa17484ae48d19b936e043450535d135d1e80
  definite.genus_mass: 12e6039f1c0cfa61cc3594f98c90f3c182da3ecd1f0b23b2189cf12e7cb280dd
  integral.overlattice_count: 97b6757e32b6d6495e2ef1abe455d4e3b9d6e1044dc2248a7089d8352c54b281
  integral.spinor_genus_count: 83b3080d553bc585820187c0dc60fb55f9008897b4782e8ea3d6334325344e96
  integral.spinor_genera: 54a9402044e6597d257f387fb953e027763fbf0966d22dfd897c3786459e8e83
  integral.hyperbolic_index: 50056c79f824bc80ca9e45b538fecacafcaa18c62e0dc3c7a9982b209ef6fe2b
  definite.automorphism_group_order: 52ae3061c689ef623d655b1459c4b0045822db795532cc2d2bfe8d12b07b99a1
  definite.automorphism_group_generator_morphisms: 452ae119d61e8666287a05852bca825780fc4a4bb974a65223fae608f12e2f2e
  integral.discriminant_sequence: 01e7f4abfa91ecdc1764320314a8536608348619fa9d65751042eec3b492bb46
  integral.discriminant_form: 7f5d03098d78d244f736287b59a47f224eeaac712519c4c3c36797b8a52e4610
  integral.primitive_orbits: 3517c264155c0884b6a3a93d83eecf3f763fe53704043e90c1a8797f4741329f
  integral.discriminant_orbits: 92d6108baa09584eaa72ef20bdc4aa4ba0c80644df292b8321ee7c6cc172679f
  integral.modular_scale: 99585cece54351aeb1b7d6f98cd1317c10f2536ac05062a048ba92d68737e5f6
  definite.genus_theta_series: 551c9b49e62d6ee86c6fee4eda362a0bbdd4f664ecd071aa3da824c5c7bff31e
  definite.theta_series_cuspidal_component: 1cb6c2643a5dc65bf9f62c34bcb7b8154d780028d187d77378baeed60a375cfe
  definite.siegel_eisenstein_coefficients: 8620572b65bb274cf6cebce4d0bfca10fa7873d0a61ca38c6bace58b00e2ebfe
  integral.anisotropic_primes: 68c2172aa5c74bcd2ddeae28a7901e1cec50b170d2202d0595f27894513d0153
  integral.local_representations: ef14692cb5f7869919d30a54a0184b2197adae0f123520834abad72da3656dd5
  integral.local_densities: d3b0f0adbabdddab902a5f245c3efa83055b642bb23cddb4c6713a2eb61228b2
rank: 6
gram_tensor:
- [-2, 1, 0, 0, 0, 0]
- [1, -2, 0, 0, 0, 0]
- [0, 0, -2, 3, 0, 0]
- [0, 0, 3, -6, 0, 0]
- [0, 0, 0, 0, -2, 3]
- [0, 0, 0, 0, 3, -6]
signature: [0, 6]
determinant: 27
definiteness: negative_definite
dual_gram_tensor:
- [-2/3, -1/3, 0, 0, 0, 0]
- [-1/3, -2/3, 0, 0, 0, 0]
- [0, 0, -2, -1, 0, 0]
- [0, 0, -1, -2/3, 0, 0]
- [0, 0, 0, 0, -2, -1]
- [0, 0, 0, 0, -1, -2/3]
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
    - ['0', '0', '0', 1/3, '0', '0']
    - [1/3, -1/3, '0', '0', '0', '0']
    - ['0', '0', '0', '0', '0', 1/3]
    discriminant_quadratic_gram:
    - [4/3, '0', '0']
    - ['0', 4/3, '0']
    - ['0', '0', 4/3]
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
  genus_symbol: 'II_{0,6} (2: 1^-6; 3: 1^3 3^3)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 0
  primitive_orbits:
    O:
      constant: 0
      z: [0, 0, 0, 0]
      w: [0, 1, 0, 1]
    SO:
      constant: 0
      z: [0, 0, 0, 0]
      w: [0, 1, 0, 1]
    Otilde:
      constant: 0
      z: [0, 0, 0, 0]
      w: [0, 3, 0, 3]
    SOtilde:
      constant: 0
      z: [0, 0, 0, 0]
      w: [0, 3, 0, 3]
    O+:
      constant: 0
      z: [0, 0, 0, 0]
      w: [0, 1, 0, 1]
    SO+:
      constant: 0
      z: [0, 0, 0, 0]
      w: [0, 1, 0, 1]
    Otilde+:
      constant: 0
      z: [0, 0, 0, 0]
      w: [0, 3, 0, 3]
    SOtilde+:
      constant: 0
      z: [0, 0, 0, 0]
      w: [0, 3, 0, 3]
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
    densities: [2/3, 4/3, 26/27, 2/3, 4/3, 28/27, 2/3, 4/3]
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
  - [0, 0, -2, -1, 0, 0]
  - [0, 0, -1, -1, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, 0, -2, -1]
  - [0, 0, 0, 0, -1, -1]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1, 1]
  - [0, 0, 0, 0, 2, 1]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 1, 1, 0, 0]
  - [0, 0, 2, 1, 0, 0]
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
    scale: -1
    simple_roots:
    - [0, 0, 0, 0, 1, 0]
    - [0, 0, 0, 0, 0, 1]
  - type: G2
    scale: -1
    simple_roots:
    - [0, 0, 1, 0, 0, 0]
    - [0, 0, 0, 1, 0, 0]
  - type: G2
    scale: -1
    simple_roots:
    - [0, 1, 0, 0, 0, 0]
    - [1, -1, 0, 0, 0, 0]
root_sublattice:
  invariant_factors: [1, 1, 1, 1, 1, 1]
  norms: [-2]
morphisms:
- target: 6FSP
  name: O(L) generator 1
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 2, -3]
  - [0, 0, 0, 0, 1, -1]
  scale: 1
- target: 6FSP
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, -3]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 6FSP
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 0, -1, 3]
  - [0, 0, 0, 0, -1, 2]
  - [0, 0, 2, -3, 0, 0]
  - [0, 0, 1, -1, 0, 0]
  scale: 1
- target: 6FSP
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
- tag: 3ID0
  relation: This presentation is obtained by orthogonal sum of 3ID0, 3ID3, 3ID3.
- tag: 3ID3
  relation: This presentation is obtained by orthogonal sum of 3ID0, 3ID3, 3ID3.
---

The selected Gram tensor is obtained by orthogonal sum of 3ID0, 3ID3, 3ID3.
