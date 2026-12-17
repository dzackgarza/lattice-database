---
tag: 5AYI
name: Constructed lattice 5AYI
latex: L_{\mathrm{5AYI}}
certifications:
  derive: 3bad0dc67785e3eef981c2198fdf1352bc984f0e9e296ee4ba9a0479d22fc0fe
  form.integer_valued: b6cbcc86657e7611b42aa5fb442f61ceda3cbe4dfd0ca1708f64719c20a852a1
  integral.elementary_primes: 3a57c795b3037892d0a8b9ffa1d193c8ccd7dca0a28ad074555e8f55fe80d3cb
  integral.genus_symbol: 4696ac4b344054eac1b9b3ac4d90e1c9885665c6972e506c63e60769a887fba5
  integral.genus_class_count: cb250baf7103d87d2b9fbe65c393f5e253697fb19afb77fd04e9cd0f473b602a
  definite.genus_mass: 2ad36933d027cf7231aff77cd8b687f2339fae629a13766808e5b2deb709cb02
  integral.overlattice_count: 9d72a6b64e5531563a2200ca0291009b12112254c2d1b2562be23706bcdf8517
  integral.spinor_genus_count: 76e4b2a2cb41d2e5c98cde6e221f7c636da20461fd2867a5bade0d54955d4ccd
  integral.spinor_genera: bfd6025b67b5c988d9f8e14da2e9ae499c0bfb23f3c1578da24284b7481749d2
  integral.hyperbolic_index: cd5aea8e25db0373695606460266dc4de65c0da46f9ee212c4567afbaed45625
  definite.automorphism_group_order: c737a90bf0f4d52be967d7f962a4417233e52b2c5c67270cba9f424683860c3e
  definite.automorphism_group_generator_morphisms: d84f1569b40be1ae2c824f51c31ac69060cda9b0c06a2fd140ba212f17969fc9
  integral.discriminant_sequence: 7a7b8db79b874c2331184cdc9633098807378c827b91a81e3417a9e552c541fc
rank: 6
gram_tensor:
- [-1, 0, 0, 0, 0, 0]
- [0, -2, 0, 0, 0, 0]
- [0, 0, -2, 0, 0, 0]
- [0, 0, 0, -2, 1, 0]
- [0, 0, 0, 1, -2, 1]
- [0, 0, 0, 0, 1, -2]
signature: [0, 6]
determinant: 16
definiteness: negative_definite
dual_gram_tensor:
- [-1, 0, 0, 0, 0, 0]
- [0, -1/2, 0, 0, 0, 0]
- [0, 0, -1/2, 0, 0, 0]
- [0, 0, 0, -3/4, -1/2, -1/4]
- [0, 0, 0, -1/2, -1, -1/2]
- [0, 0, 0, -1/4, -1/2, -3/4]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 8
  discriminant_group: [2, 2, 4]
  discriminant_sequence:
    discriminant_factors: [2, 2, 4]
    discriminant_basis_lifts:
    - ['0', 1/2, '-1', -1/2, '-1', 1/2]
    - ['0', '0', 1/2, '0', '0', '0']
    - ['0', '0', '0', 1/4, 1/2, -1/4]
    discriminant_quadratic_gram:
    - [1/2, '0', 1/2]
    - ['0', 1/2, '0']
    - [1/2, '0', 1/4]
    discriminant_group_order: 8
    discriminant_generators:
    - - [0, 1, 0]
      - [1, 0, 0]
      - [1, 1, 3]
    - - [1, 0, 2]
      - [0, 1, 2]
      - [1, 1, 1]
    - - [1, 0, 2]
      - [0, 1, 2]
      - [1, 1, 3]
    image_generators:
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 1]
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 1]
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 1]
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 3]
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 1]
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 1]
    - - [0, 1, 2]
      - [1, 0, 2]
      - [0, 0, 1]
    image_order: 4
    kernel_order: 192
    coset_representatives:
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 1]
    - - [0, 1, 0]
      - [1, 0, 0]
      - [1, 1, 1]
    mm_trivial: false
    image_normal: true
    quotient_generator_cosets: [1, 1, 1]
    quotient_multiplication:
    - [0, 1]
    - [1, 0]
  overlattice_count: 5
  bad_reduction_primes: [2]
  quadratic_character: -4
  genus_symbol: 'I_{0,6} (2: [1^3 2^2 4^1]_2)'
  genus_class_count: 2
  spinor_genus_count: 1
  spinor_genera: [2]
  hyperbolic_index: 0
definite:
  genus_mass: 1/384
  minimum: 1
  kissing_number: 2
  automorphism_group_order: 768
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7]
  minimal_vectors:
  - [-1, 0, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  perfect: false
  theta_series: [1, 2, 16, 32, 60, 116, 128, 192, 252]
  root_system: [A3, A1, A1]
  roots:
  - type: C3
    scale: -1
    simple_roots:
    - [0, 0, 0, 0, 1, 0]
    - [0, 0, 0, 0, 0, 1]
    - [0, 0, 0, 1, 0, -1]
  - type: B2
    scale: -1
    simple_roots:
    - [0, 0, 1, 0, 0, 0]
    - [0, 1, -1, 0, 0, 0]
  - type: A1
    scale: -1/2
    simple_roots:
    - [1, 0, 0, 0, 0, 0]
root_sublattice:
  invariant_factors: [1, 1, 1, 1, 1, 1]
  norms: [-1, -2]
morphisms:
- target: 5AYI
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5AYI
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 1, -1, 1]
  - [0, 0, 0, 1, -1, 0]
  scale: 1
- target: 5AYI
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 0, -1, 1]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 1, -1, 0]
  scale: 1
- target: 5AYI
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, -1, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1, 1]
  scale: 1
- target: 5AYI
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1, -1]
  scale: 1
- target: 5AYI
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5AYI
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
related:
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICX, 3ICX, 3ID7.
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICX, 3ICX, 3ID7.
- tag: 3ID7
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICX, 3ICX, 3ID7.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 3ICX, 3ICX, 3ID7.
