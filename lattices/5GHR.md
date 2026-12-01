---
tag: 5GHR
name: Constructed lattice 5GHR
latex: L_{\mathrm{5GHR}}
certifications:
  derive: 332514e8548397fd11323f61c0895f390677e573b50ce97b838bf9426f56dcc9
  form.integer_valued: 017d545b2bb08a5fe8a0deda2737a465b89d81e1799fe20387acb7d3992dcb9c
  integral.elementary_primes: b2ae75b5575f5dd3dbffd54098d3b1e72fdfa159f71cd314f8b50f62188a0d7a
  integral.genus_symbol: 93e53b5b3f7f7cd94856165e7f673ccb024ebbe43b98396043e1e5713e7f0cbf
  integral.genus_class_count: 0d3218701ac99c2f459a78d145486662306f025fdd0aa176fa6d4046b9660a93
  integral.overlattice_count: dc19e869f76ea3d9a7b9982cc313446844e23165a45b1fdf759ea1f9671e94a0
  integral.spinor_genus_count: d4d0dac8a425eb97d95f0d2251962ab418b6ec013eec5afeee21c4d2c8329b01
  integral.spinor_genera: c6d14da80fc5b2e650eb2e7e6998e1c8386ffcdec8465c908d4a4942b165058c
  integral.hyperbolic_index: 8902c836cb2fafa01fe76bc51c0955729c9938817778a06eb31acf9722a7bbaf
  definite.automorphism_group_order: 8aba1252eba7de6787f4d8f9d26bbc708470325faa9420c90427c264a783caed
  definite.automorphism_group_generator_morphisms: f9e8c8a92707d6cf25ba8ee37141de7a9067c533b0c87c505da91e308387e507
  integral.discriminant_sequence: 46a3952ee1ea45969316e4db7b4936c14c86eff6cdd884c18a9a6d6459913f6f
rank: 5
gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, -2, 1, 0, 0]
- [0, 1, -2, 0, 0]
- [0, 0, 0, -4, 2]
- [0, 0, 0, 2, -4]
signature: [0, 5]
determinant: -36
definiteness: negative_definite
dual_gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, -2/3, -1/3, 0, 0]
- [0, -1/3, -2/3, 0, 0]
- [0, 0, 0, -1/3, -1/6]
- [0, 0, 0, -1/6, -1/3]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 6
  discriminant_group: [6, 6]
  discriminant_sequence:
    discriminant_factors: [6, 6]
    discriminant_basis_lifts:
    - ['0', -1/3, 1/3, 1/6, 1/3]
    - ['0', '0', '0', -1/6, 1/6]
    discriminant_quadratic_gram:
    - ['0', 5/6]
    - [5/6, 2/3]
    discriminant_group_order: 24
    discriminant_generators:
    - - [2, 3]
      - [3, 5]
    - - [5, 4]
      - [0, 1]
    - - [5, 4]
      - [3, 1]
    image_generators:
    - - [1, 0]
      - [0, 1]
    - - [5, 4]
      - [0, 1]
    - - [5, 4]
      - [0, 1]
    - - [4, 5]
      - [3, 5]
    - - [1, 2]
      - [3, 5]
    image_order: 24
    kernel_order: 12
    coset_representatives:
    - - [1, 0]
      - [0, 1]
    mm_trivial: true
    image_normal: true
    quotient_generator_cosets: [0, 0, 0]
    quotient_multiplication:
    - [0]
  overlattice_count: 12
  bad_reduction_primes: [2, 3]
  genus_symbol: 'I_{0,5} (2: [1^3]_3 2^2; 3: 1^3 3^-2)'
  genus_class_count: 2
  spinor_genus_count: 1
  spinor_genera: [2]
  hyperbolic_index: 0
definite:
  minimum: 1
  kissing_number: 2
  automorphism_group_order: 288
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5]
  minimal_vectors:
  - [-1, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0]
  perfect: false
  theta_series: [1, 2, 6, 12, 8, 12, 54, 84, 18]
  root_system: [A2]
  roots:
  - type: G2
    scale: -2
    simple_roots:
    - [0, 0, 0, 0, 1]
    - [0, 0, 0, 1, -1]
  - type: G2
    scale: -1
    simple_roots:
    - [0, 0, 1, 0, 0]
    - [0, 1, -1, 0, 0]
  - type: A1
    scale: -1/2
    simple_roots:
    - [1, 0, 0, 0, 0]
root_sublattice:
  invariant_factors: [1, 1, 1, 1, 1]
  norms: [-1, -2, -4]
morphisms:
- target: 5GHR
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5GHR
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, -1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5GHR
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, -1, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5GHR
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, -1]
  - [0, 0, 0, 1, 0]
  scale: 1
- target: 5GHR
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, -1]
  - [0, 0, 0, 0, -1]
  scale: 1
related:
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ID0, 3ID1.
- tag: 3ID0
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ID0, 3ID1.
- tag: 3ID1
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ID0, 3ID1.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 3ID0, 3ID1.
