---
tag: 4RDY
name: Constructed lattice 4RDY
latex: L_{\mathrm{4RDY}}
certifications:
  derive: ee321b48896be6c7d06cefd5b752eba1bfb00eb1aceb5d8dc3de4a3dbbd9389c
  form.integer_valued: 2889a5c72bf022c242c4e75ac450e231f270f28e76987c0e3048b970c368c321
  integral.elementary_primes: 6da00909fab0b52b6f06e683b1bb1985735ed4d1256bf1378f8fff7c667b8f37
  integral.genus_symbol: 7bc383024774d1f89a609d5e9580f82dd25b5a8dd21e0b462d24bd63778b3293
  integral.genus_class_count: c283e77805ffea211fa63a1e82f17bb43e150e3d666b2cf353b262f3915edfc6
  definite.genus_mass: cc9b81da5ef66261ca8fdef4c8411212212e4d1312f75bcecf726ce93731ccf5
  integral.overlattice_count: f4bd49037b398675c205c6f8bfebbe043dc775097bbbca0235f91dab8a5c26b9
  integral.spinor_genus_count: 794ec3671cb4ce61b5d997cc8cd94040e47017e7bca5363e98208e3c9f721289
  integral.spinor_genera: 47ba69b0dd3af93ab1dcf415327261e19e6d5ea9d3dc00072becb50f69e38deb
  integral.hyperbolic_index: 6ebc0adb6df3619af4c2acc0200195fb730c94715d37d67487f4f126163c03b2
  definite.automorphism_group_order: bb390e9729942046a30b0484c0843fe76611463d6cdbbeb57b6eaf2d34b1f060
  definite.automorphism_group_generator_morphisms: 718d7d512997f1656b480229aa4729474282aa6cd8293ef13a3534fc5314c98e
  integral.discriminant_sequence: d1d78e65858b34ee35fb2e718b547e651355ece4d3cf45c6152bfa2792e0a320
rank: 6
gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 2, -1, 0, 0, 0]
- [0, -1, 2, -1, 0, 0]
- [0, 0, -1, 2, -1, -1]
- [0, 0, 0, -1, 2, 0]
- [0, 0, 0, -1, 0, 2]
signature: [6, 0]
determinant: 4
definiteness: positive_definite
dual_gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1, 1, 1, 1/2, 1/2]
- [0, 1, 2, 2, 1, 1]
- [0, 1, 2, 3, 3/2, 3/2]
- [0, 1/2, 1, 3/2, 5/4, 3/4]
- [0, 1/2, 1, 3/2, 3/4, 5/4]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 8
  discriminant_group: [4]
  discriminant_sequence:
    discriminant_factors: [4]
    discriminant_basis_lifts:
    - ['0', -1/2, '0', -1/2, -1/4, 1/4]
    discriminant_quadratic_gram:
    - [1/4]
    discriminant_group_order: 2
    discriminant_generators:
    - - [3]
    image_generators:
    - - [1]
    - - [3]
    - - [1]
    image_order: 2
    kernel_order: 3840
    coset_representatives:
    - - [1]
    mm_trivial: true
    image_normal: true
    quotient_generator_cosets: [0]
    quotient_multiplication:
    - [0]
  overlattice_count: 2
  bad_reduction_primes: [2]
  quadratic_character: -4
  genus_symbol: 'I_{6,0} (2: [1^5]_5 [4^1]_1)'
  genus_class_count: 2
  spinor_genus_count: 1
  spinor_genera: [2]
  hyperbolic_index: 0
definite:
  genus_mass: 1/3840
  minimum: 1
  kissing_number: 2
  automorphism_group_order: 7680
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3]
  minimal_vectors:
  - [-1, 0, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  perfect: false
  theta_series: [1, 2, 40, 80, 92, 180, 320, 480, 380]
  root_system: [D5]
  roots:
  - type: C5
    scale: 1
    simple_roots:
    - [0, 1, 0, 0, 0, 0]
    - [0, 0, 1, 0, 0, 0]
    - [0, 0, 0, 1, 0, 0]
    - [0, 0, 0, 0, 0, 1]
    - [0, 0, 0, 0, 1, -1]
  - type: A1
    scale: 1/2
    simple_roots:
    - [1, 0, 0, 0, 0, 0]
root_sublattice:
  invariant_factors: [1, 1, 1, 1, 1, 1]
  norms: [1, 2]
morphisms:
- target: 4RDY
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4RDY
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 0, 1, -1, -1]
  - [0, 1, 0, 1, -1, -1]
  - [0, 1, -1, 2, -1, -1]
  - [0, 1, -1, 1, -1, 0]
  - [0, 0, 0, 1, -1, 0]
  scale: 1
- target: 4RDY
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 0, 1, -1, -1]
  - [0, 1, -1, 1, -1, -1]
  - [0, 2, -1, 1, -1, -1]
  - [0, 1, -1, 1, 0, -1]
  - [0, 1, 0, 0, 0, -1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 0051.
- tag: '0051'
  relation: This presentation is obtained by orthogonal sum of 0001, 0051.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0051.
