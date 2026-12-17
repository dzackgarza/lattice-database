---
tag: 5DMF
name: Constructed lattice 5DMF
latex: L_{\mathrm{5DMF}}
certifications:
  derive: eb659be561118f9f35d8438003439c523e6cc4560da9ddeed1ad1126a6231270
  form.integer_valued: 63706404310f737150ecb04db10a042f72fb3240186e03d4f00d2fb56296eb32
  integral.elementary_primes: a51247c1c32139b000247a0becba4029336ce71aaa1d57eedff6358f290419a6
  integral.genus_symbol: 1f7c97263fa3f0b8731b8be99946245a4d674fb4465d742482a80dc908c63e5b
  integral.genus_class_count: c44c68d015c68995916fd6c31c900db3e6e4b587ccb8577453648b8b3958cca2
  definite.genus_mass: eb06d160edcfe005d511d6b8d68bf5b12916e7020df4c833a7be1b451d8cd341
  integral.overlattice_count: 553df46a5b944dda5ffbdf62a18f38ff8f4a933a927df5e0cc6bb21b388b2c2b
  integral.spinor_genus_count: b0864765d577e20c966bbfe4006f8ed738dc7b7b5ad1f4da874a6e55a4c12b17
  integral.spinor_genera: 57bf2b55026e5c98f808aa6a459f00e39becc75f290898bc06a0bed7ad872528
  integral.hyperbolic_index: 63b88e32bf2d951e06fb8375d98d77076f24d6a9051f4d700d6caa81257c3e35
  definite.automorphism_group_order: ec48ff30dc0ea66bffcfa996f2f5cafd26b867da149cd7965e90172721302de5
  definite.automorphism_group_generator_morphisms: 697b725823d6df1a7d342003d82d63d9363d90ff0336ca3d8fbf6b05633a2591
  integral.discriminant_sequence: d220fca8228dd243229d8b9d5d34e1f667fb5fc465835df37d06988c55560342
rank: 6
gram_tensor:
- [-1, 0, 0, 0, 0, 0]
- [0, -2, 0, 0, 0, 0]
- [0, 0, -2, 1, 0, 0]
- [0, 0, 1, -2, 1, 1]
- [0, 0, 0, 1, -2, 0]
- [0, 0, 0, 1, 0, -2]
signature: [0, 6]
determinant: 8
definiteness: negative_definite
dual_gram_tensor:
- [-1, 0, 0, 0, 0, 0]
- [0, -1/2, 0, 0, 0, 0]
- [0, 0, -1, -1, -1/2, -1/2]
- [0, 0, -1, -2, -1, -1]
- [0, 0, -1/2, -1, -1, -1/2]
- [0, 0, -1/2, -1, -1/2, -1]
form:
  integer_valued: true
integral:
  elementary_primes: [2]
  parity: odd
  level: 4
  discriminant_group: [2, 2, 2]
  discriminant_sequence:
    discriminant_factors: [2, 2, 2]
    discriminant_basis_lifts:
    - ['0', -1/2, 1/2, '0', '0', -1/2]
    - ['0', '0', -1/2, '0', 1/2, '0']
    - ['0', '0', -1/2, '0', '0', 1/2]
    discriminant_quadratic_gram:
    - [1/2, 1/2, '0']
    - [1/2, '0', 1/2]
    - ['0', 1/2, '0']
    discriminant_group_order: 6
    discriminant_generators:
    - - [1, 1, 1]
      - [0, 1, 1]
      - [0, 1, 0]
    - - [1, 1, 1]
      - [0, 0, 1]
      - [0, 1, 0]
    image_generators:
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 1]
    - - [1, 1, 1]
      - [0, 0, 1]
      - [0, 1, 0]
    - - [1, 1, 1]
      - [0, 0, 1]
      - [0, 1, 0]
    - - [1, 0, 0]
      - [0, 1, 1]
      - [0, 0, 1]
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 1]
    image_order: 6
    kernel_order: 768
    coset_representatives:
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 1]
    mm_trivial: true
    image_normal: true
    quotient_generator_cosets: [0, 0]
    quotient_multiplication:
    - [0]
  overlattice_count: 4
  bad_reduction_primes: [2]
  quadratic_character: -8
  genus_symbol: 'I_{0,6} (2: [1^3 2^3]_2)'
  genus_class_count: 2
  spinor_genus_count: 1
  spinor_genera: [2]
  hyperbolic_index: 0
definite:
  genus_mass: 1/1536
  minimum: 1
  kissing_number: 2
  automorphism_group_order: 4608
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5]
  minimal_vectors:
  - [-1, 0, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  perfect: false
  theta_series: [1, 2, 26, 52, 74, 144, 196, 288, 362]
  root_system: [D4, A1]
  roots:
  - type: F4
    scale: -1
    simple_roots:
    - [0, 0, 1, 0, -1, 0]
    - [0, 0, 0, 0, 1, -1]
    - [0, 0, 0, 0, 0, 1]
    - [0, 0, 0, 1, 0, 0]
  - type: A1
    scale: -1
    simple_roots:
    - [0, 1, 0, 0, 0, 0]
  - type: A1
    scale: -1/2
    simple_roots:
    - [1, 0, 0, 0, 0, 0]
root_sublattice:
  invariant_factors: [1, 1, 1, 1, 1, 1]
  norms: [-1, -2]
morphisms:
- target: 5DMF
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5DMF
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 0, 1, -1]
  - [0, 0, 1, -1, 1, -1]
  - [0, 0, 1, -1, 1, 0]
  - [0, 0, 1, 0, 0, -1]
  scale: 1
- target: 5DMF
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 1, 1, -1, -1]
  - [0, 0, 0, 1, 0, -1]
  - [0, 0, 0, 1, -1, 0]
  scale: 1
- target: 5DMF
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, -1, 0]
  - [0, 0, 0, 1, -2, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1, 1]
  scale: 1
- target: 5DMF
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
related:
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICX, 3IF8.
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICX, 3IF8.
- tag: 3IF8
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICX, 3IF8.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 3ICX, 3IF8.
