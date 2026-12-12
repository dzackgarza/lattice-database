---
tag: 3ETP
name: watson 2:129
latex: watson 2:129
aliases: []
certifications:
  derive: 5a4b658f5a091e110e75009c7f8d7ccaa3698e5737facd8046687537137b9983
  form.integer_valued: 815e19b71349ccf5ff605b7968b3e3b9630969d4f2c4d40e52e97b06a07195b7
  integral.elementary_primes: 8ca0b854d3b513c8d18c66c77b28f7144d1fd399840b900d4fabce1f6fac299c
  integral.genus_symbol: 8a013641fc5029cbc4305dc0fceb178d8a63ad13fc6160c2d4f75bce92045216
  integral.genus_class_count: 16ba053dd62a5a5490d275b8c00a52f8de5de46e70ed6f702b2a845b2a3a2dab
  integral.overlattice_count: b9643049d74a73528df54319973e0f5a54017dfcb071ca355a770c5259d78abc
  integral.hyperbolic_index: 4e9872693404803b28c0c9c38330d7822711320ccee07aaabe16de0c18b0e5be
  definite.automorphism_group_order: 8f94fe114c46385a572b48327381c7fbd381db8c17744c690b5968617662b026
  definite.automorphism_group_generator_morphisms: dc4ff6ebeb2aac0e0b22a97c20f1482a416bb2703a0e9511c9adbefdfcaea480
  integral.primitive_orbits: 67cd75e98cfb83d031e7dad2876f915962dc6d5fe998a1036f827c6b95c0fb33
  integral.modular_scale: 7df2acd53f80638d3baef69738c17e99212075b43fe8e59a8fdbaacf9d6b5049
  definite.genus_theta_series: 626160f485340c2fe16d7e9d982553c1491249304a862f7b00f9ba3c93dfde30
  definite.theta_series_cuspidal_component: 15746c1c69484a8caab291b99d9c522084c296eae29c665d431c1820062600a8
  definite.siegel_eisenstein_coefficients: 66adc054a69610b6fab652585889ba3561f579d34745676dec334311627e8d2e
  integral.anisotropic_primes: e324ab1b909e3ce3eb630c166ced0dd1d9fa8a54d2471eaf140913d210384c97
  integral.local_representations: aa305e678f9633b0a3a25bb1285eeefbe0cc6cd1d5a945b5ee634e2d286c6b33
  integral.local_densities: 9877e62a95cde5bd1c5b9d5314ca639a6f5bc9cee6951041554f99303433f736
  integral.discriminant_sequence: 2cd4a6d24c17365fd2c7e95f4a18bef01c2e881208a2e9c640fe140a80b8f53b
  definite.genus_mass: f1e8f8a4e11599ac4ad9fc337ac046e482f0f0e0227a510f44c316ed1a1f50aa
rank: 2
gram_tensor:
- [1, 0]
- [0, 6]
signature: [2, 0]
determinant: 6
definiteness: positive_definite
dual_gram_tensor:
- [1, 0]
- [0, 1/6]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 12
  modular_scale: 6
  discriminant_group: [6]
  discriminant_sequence:
    discriminant_factors: [6]
    discriminant_basis_lifts:
    - ['0', 1/6]
    discriminant_quadratic_gram:
    - [1/6]
    discriminant_group_order: 2
    discriminant_generators:
    - - [5]
    image_generators:
    - - [1]
    - - [5]
    image_order: 2
    kernel_order: 2
    coset_representatives:
    - - [1]
    mm_trivial: true
    image_normal: true
    quotient_generator_cosets: [0]
    quotient_multiplication:
    - [0]
  overlattice_count: 1
  bad_reduction_primes: [2, 3]
  quadratic_character: -24
  genus_symbol: 'I_{2,0} (2: [1^-1 2^1]_0; 3: 1^1 3^-1)'
  genus_class_count: 1
  hyperbolic_index: 0
  primitive_orbits:
    O:
      constant: 0
      z: [1, 0, 0, 0]
      w: [0, 0, 0, 0]
    SO:
      constant: 0
      z: [1, 0, 0, 0]
      w: [0, 0, 0, 0]
    Otilde:
      constant: 0
      z: [1, 0, 0, 0]
      w: [0, 0, 0, 0]
    SOtilde:
      constant: 0
      z: [2, 0, 0, 0]
      w: [0, 0, 0, 0]
    O+:
      constant: 0
      z: [1, 0, 0, 0]
      w: [0, 0, 0, 0]
    SO+:
      constant: 0
      z: [1, 0, 0, 0]
      w: [0, 0, 0, 0]
    Otilde+:
      constant: 0
      z: [2, 0, 0, 0]
      w: [0, 0, 0, 0]
    SOtilde+:
      constant: 0
      z: [2, 0, 0, 0]
      w: [0, 0, 0, 0]
  anisotropic_primes: [2, 3]
  local_representations:
  - prime: 2
    classes:
    - representative: 1
      least_valuation: 0
    - representative: 7
      least_valuation: 0
    - representative: 6
      least_valuation: 1
    - representative: 10
      least_valuation: 1
  - prime: 3
    classes:
    - representative: 1
      least_valuation: 0
    - representative: 6
      least_valuation: 1
  local_densities:
  - prime: 2
    densities: [2, 0, 0, 2, 0, 2, 2, 0, 2, 2, 0, 0]
  - prime: 3
    densities: [2, 0, 0, 2, 0, 2, 2, 0, 2, 2, 0, 0]
definite:
  genus_mass: 1/4
  minimum: 1
  kissing_number: 2
  automorphism_group_order: 4
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2]
  minimal_vectors:
  - [-1, 0]
  - [1, 0]
  perfect: false
  theta_series: [1, 2, 0, 0, 2, 0, 2, 4, 0, 2, 4, 0, 0]
  genus_theta_series: [1, 2, 0, 0, 2, 0, 2, 4, 0, 2, 4, 0, 0]
  theta_series_cuspidal_component: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
  siegel_eisenstein_coefficients: [2, 0, 0, 2, 0, 2, 4, 0, 2, 4, 0, 0]
  root_system: []
  roots:
  - type: A1
    scale: 3
    simple_roots:
    - [0, 1]
  - type: A1
    scale: 1/2
    simple_roots:
    - [1, 0]
root_sublattice:
  invariant_factors: [1, 1]
  norms: [1, 6]
morphisms:
- target: 3ETP
  name: O(L) generator 1
  matrix:
  - [-1, 0]
  - [0, -1]
  scale: 1
- target: 3ETP
  name: O(L) generator 2
  matrix:
  - [1, 0]
  - [0, -1]
  scale: 1
families: []
related: []
references:
- citation: Watson, primitive lattices of class number one, 2:129.
  url: https://www.math.rwth-aachen.de/~Gabriele.Nebe/LATTICES/Classi/watson
---

Source entry `watson:2:129` gives this Gram tensor.
