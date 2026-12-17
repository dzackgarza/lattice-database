---
tag: 4SXI
name: Constructed lattice 4SXI
latex: L_{\mathrm{4SXI}}
certifications:
  derive: 8629dba8f185d27b77a5a3756ee9395c769187c6208380038cb8621ec8397d25
  form.integer_valued: 2bd788860e30f4d5bb1885bd881a6849c67d0baa97bef169f299a3ded66040a1
  integral.elementary_primes: 93d41f45f6ddc149e9e2c2126871a7968aa31d7ed4e09bfb06950733fc14ac94
  integral.genus_symbol: e2ab69d8c39a79d8bb5a9fb220a8e1e90c90ac7db2162173dd84778d25641d28
  integral.genus_class_count: c6a9e8c91e007292f6d0603ce9d75367a7110d6455000e9652d07998eb865b14
  definite.genus_mass: 0552de021d875f388467b6cdc51006988e944293b98a23c40f4c9d8d764be842
  integral.overlattice_count: 413f6628c32733bd2304979c405198e983aa492a7d68341e57d81c77772349a9
  integral.spinor_genus_count: e1d6b31dde642492bc4ebd6fc213432d62f57bc7c81521860a017681c0835cee
  integral.spinor_genera: 5bf4cb12b48a584f5ea029383d7e53fedf0c0aa94f641eaf2349c676a085f1f9
  integral.hyperbolic_index: 95935bee5f544e085b5ebf99333a969c902c2048b2ca18a9b7928d16e2147d1d
  definite.automorphism_group_order: 3fc2fde0e2b2d3696051788f26e9f0862eebb4b100c82ea049ca1856ae8bd5ca
  definite.automorphism_group_generator_morphisms: 72add2ac303d5c7c6f5860386f902775da8a23681eb6fab2cd8d108817789aae
  integral.discriminant_sequence: 81ac1c3f77fba2d938812e4154b1c74bccda33139ddfa020466490e35e4af8aa
rank: 6
gram_tensor:
- [-1, 0, 0, 0, 0, 0]
- [0, -1, 0, 0, 0, 0]
- [0, 0, -1, 0, 0, 0]
- [0, 0, 0, -1, 0, 0]
- [0, 0, 0, 0, -4, 2]
- [0, 0, 0, 0, 2, -4]
signature: [0, 6]
determinant: 12
definiteness: negative_definite
dual_gram_tensor:
- [-1, 0, 0, 0, 0, 0]
- [0, -1, 0, 0, 0, 0]
- [0, 0, -1, 0, 0, 0]
- [0, 0, 0, -1, 0, 0]
- [0, 0, 0, 0, -1/3, -1/6]
- [0, 0, 0, 0, -1/6, -1/3]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 6
  discriminant_group: [2, 6]
  discriminant_sequence:
    discriminant_factors: [2, 6]
    discriminant_basis_lifts:
    - ['0', '0', '0', '0', 1/2, '0']
    - ['0', '0', '0', '0', -1/6, 1/6]
    discriminant_quadratic_gram:
    - ['0', 1/2]
    - [1/2, 2/3]
    discriminant_group_order: 12
    discriminant_generators:
    - - [1, 3]
      - [1, 4]
    - - [1, 3]
      - [0, 1]
    - - [1, 3]
      - [0, 5]
    image_generators:
    - - [1, 0]
      - [0, 1]
    - - [1, 0]
      - [0, 1]
    - - [1, 0]
      - [0, 1]
    - - [1, 0]
      - [0, 1]
    - - [0, 3]
      - [1, 5]
    - - [1, 0]
      - [1, 5]
    image_order: 12
    kernel_order: 384
    coset_representatives:
    - - [1, 0]
      - [0, 1]
    mm_trivial: true
    image_normal: true
    quotient_generator_cosets: [0, 0, 0]
    quotient_multiplication:
    - [0]
  overlattice_count: 4
  bad_reduction_primes: [2, 3]
  quadratic_character: -3
  genus_symbol: 'I_{0,6} (2: [1^-4]_0 2^2; 3: 1^-5 3^-1)'
  genus_class_count: 2
  spinor_genus_count: 1
  spinor_genera: [2]
  hyperbolic_index: 0
definite:
  genus_mass: 1/2304
  minimum: 1
  kissing_number: 8
  automorphism_group_order: 4608
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6]
  minimal_vectors:
  - [-1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  perfect: false
  theta_series: [1, 8, 24, 32, 30, 96, 240, 256, 168]
  root_system: [D4]
  roots:
  - type: B4
    scale: -1/2
    simple_roots:
    - [1, -1, 0, 0, 0, 0]
    - [0, 1, -1, 0, 0, 0]
    - [0, 0, 1, -1, 0, 0]
    - [0, 0, 0, 1, 0, 0]
  - type: G2
    scale: -2
    simple_roots:
    - [0, 0, 0, 0, 0, 1]
    - [0, 0, 0, 0, 1, -1]
root_sublattice:
  invariant_factors: [1, 1, 1, 1, 1, 1]
  norms: [-1, -4]
morphisms:
- target: 4SXI
  name: O(L) generator 1
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4SXI
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4SXI
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4SXI
  name: O(L) generator 4
  matrix:
  - [0, 0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4SXI
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, -1]
  - [0, 0, 0, 0, 1, 0]
  scale: 1
- target: 4SXI
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, -1]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
related:
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICW, 3ICW, 3ICW, 3ID1.
- tag: 3ID1
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICW, 3ICW, 3ICW, 3ID1.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 3ICW, 3ICW, 3ICW, 3ID1.
