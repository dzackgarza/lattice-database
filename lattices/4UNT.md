---
tag: 4UNT
name: Constructed lattice 4UNT
latex: L_{\mathrm{4UNT}}
certifications:
  derive: c3d4150447de802d1ade5c835fbc4b4ae1573220e3dbe0d5a8abfe8335503866
  form.integer_valued: 9718155ace83cb19689d82ebacc1f3bff5144fe0ae387bee0c75730fa0c5f8d2
  integral.elementary_primes: 9d9af2840afd8443e63c3695312693c1c40b8968875cb733dbd68ee0c86c83cd
  integral.genus_symbol: b438bfa3c6535a34e78463fe69c26d1ae7d21ed6383049c04826353d24255746
  integral.genus_class_count: 3630ccd6a6fa83eebbcc1debf484169cac09a24e6019a7edf8e64ff1574ed205
  definite.genus_mass: 64fa12878cc95452cefe9d03e4c35c618198127a2986dda2ffab231c7f4ffe6b
  integral.overlattice_count: df54cc650a1371034ab9340779aa02036ba73971b2498b01340824894d5ec839
  integral.spinor_genus_count: 9d50bb6daa77970f1b3eb117150178ce3b45d8996019153bdf0f7f232ed2b824
  integral.spinor_genera: dea072afe921c2101f7b25a8762758bc330df3a2f6da9a02724974b7dd93a603
  integral.hyperbolic_index: b828f030677160c88da25ec1d0b5801a966cfca3837f371596a45be8412479bf
  definite.automorphism_group_order: 4fc50ea13ddf042389ea3647c3d15e07076ae728266d12007e67a6878fb160f6
  definite.automorphism_group_generator_morphisms: e2e391979c81cd6b6c4577e9ec50d7ef1874ac8d83d1cc0328b3961ba54654a7
  integral.discriminant_sequence: 45ea97172167a7d0e52a235ffda6c15f95772cad1eada97a24d89c9bcc10a9df
rank: 6
gram_tensor:
- [-1, 0, 0, 0, 0, 0]
- [0, -1, 0, 0, 0, 0]
- [0, 0, -1, 0, 0, 0]
- [0, 0, 0, -2, 0, 0]
- [0, 0, 0, 0, -2, 1]
- [0, 0, 0, 0, 1, -2]
signature: [0, 6]
determinant: 6
definiteness: negative_definite
dual_gram_tensor:
- [-1, 0, 0, 0, 0, 0]
- [0, -1, 0, 0, 0, 0]
- [0, 0, -1, 0, 0, 0]
- [0, 0, 0, -1/2, 0, 0]
- [0, 0, 0, 0, -2/3, -1/3]
- [0, 0, 0, 0, -1/3, -2/3]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 12
  discriminant_group: [6]
  discriminant_sequence:
    discriminant_factors: [6]
    discriminant_basis_lifts:
    - ['0', '0', '0', -1/2, 1/3, -1/3]
    discriminant_quadratic_gram:
    - [5/6]
    discriminant_group_order: 2
    discriminant_generators:
    - - [5]
    image_generators:
    - - [1]
    - - [1]
    - - [1]
    - - [5]
    - - [5]
    - - [1]
    image_order: 2
    kernel_order: 576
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
  genus_symbol: 'I_{0,6} (2: [1^-5 2^1]_4; 3: 1^-5 3^1)'
  genus_class_count: 2
  spinor_genus_count: 1
  spinor_genera: [2]
  hyperbolic_index: 0
definite:
  genus_mass: 23/23040
  minimum: 1
  kissing_number: 6
  automorphism_group_order: 1152
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6]
  minimal_vectors:
  - [-1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  perfect: false
  theta_series: [1, 6, 20, 56, 114, 160, 222, 324, 368]
  root_system: [A3, A2, A1]
  roots:
  - type: B3
    scale: -1/2
    simple_roots:
    - [1, -1, 0, 0, 0, 0]
    - [0, 1, -1, 0, 0, 0]
    - [0, 0, 1, 0, 0, 0]
  - type: G2
    scale: -1
    simple_roots:
    - [0, 0, 0, 0, 0, 1]
    - [0, 0, 0, 0, 1, -1]
  - type: A1
    scale: -1
    simple_roots:
    - [0, 0, 0, 1, 0, 0]
root_sublattice:
  invariant_factors: [1, 1, 1, 1, 1, 1]
  norms: [-1, -2]
morphisms:
- target: 4UNT
  name: O(L) generator 1
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4UNT
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4UNT
  name: O(L) generator 3
  matrix:
  - [0, 0, 1, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4UNT
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, -1]
  - [0, 0, 0, 0, 1, 0]
  scale: 1
- target: 4UNT
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, -1]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 4UNT
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
related:
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICW, 3ICW, 3ICX, 3ID0.
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICW, 3ICW, 3ICX, 3ID0.
- tag: 3ID0
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICW, 3ICW, 3ICX, 3ID0.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 3ICW, 3ICW, 3ICX, 3ID0.
