---
tag: 5CQP
name: Constructed lattice 5CQP
latex: L_{\mathrm{5CQP}}
certifications:
  derive: 6aac9ce8c1b2dd888c64343106313d221a999e2975dd0a8223be6be2a078566e
  form.integer_valued: 7e27647cff72a8bc1bf100d81870937c4f75a1496a013e4a4f0c77ba1ddaf394
  integral.elementary_primes: eac067729b3a0195f453ff5bcf061dc5a492e3d72fe50a0d91b46c571bdf6147
  integral.genus_symbol: 0b2f575663ad46e59dcd2f0620d881c7963ee3c49b84758e3553081c51553bda
  integral.genus_class_count: c9f08096c9d4911dcf2646fa6cc1e7211bf364fb40e3ec65f8fde8d36da0c677
  definite.genus_mass: d5cf946d154a3b52188b66026b0ff48729948c24a2d33b7ad8598b6fba3ce466
  integral.overlattice_count: 861ba1cf3c35f9dabfec3333e40e6bef48ad04b7fd47fa19a255939f355b9f5d
  integral.spinor_genus_count: 19665ab0ec7236dfb2e66af8fdb6077f0cad54d159b40391556589d653af27aa
  integral.spinor_genera: 0a7f3178d5bf46f757e061539839346ee5096d50c8b587ec5659f5039db0bea7
  integral.hyperbolic_index: 12714bcbdf96f91a4f3bd58f87312835dfc58068f76a99fb61844b46d068643a
  definite.automorphism_group_order: 018bc98087a8fa06e41f4cba6598ec6c5bc3f9b5bf166c580181fae92f5a28cd
  definite.automorphism_group_generator_morphisms: 8b36bc360ed5a6ae388f5f00c72fe4204dd6c3db9b7b21790b8c95bd9733bd40
  integral.discriminant_sequence: ebb78d24d392ed7413b13ae5e6c354fa25871e46662ba78caa607f12fb8a057d
rank: 6
gram_tensor:
- [-1, 0, 0, 0, 0, 0]
- [0, -2, 0, 0, 0, 0]
- [0, 0, -2, 1, 0, 0]
- [0, 0, 1, -2, 0, 0]
- [0, 0, 0, 0, -4, 6]
- [0, 0, 0, 0, 6, -12]
signature: [0, 6]
determinant: 72
definiteness: negative_definite
dual_gram_tensor:
- [-1, 0, 0, 0, 0, 0]
- [0, -1/2, 0, 0, 0, 0]
- [0, 0, -2/3, -1/3, 0, 0]
- [0, 0, -1/3, -2/3, 0, 0]
- [0, 0, 0, 0, -1, -1/2]
- [0, 0, 0, 0, -1/2, -1/3]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 12
  discriminant_group: [2, 6, 6]
  discriminant_sequence:
    discriminant_factors: [2, 6, 6]
    discriminant_basis_lifts:
    - ['0', -3/2, '1', '-1', 1/2, '0']
    - ['0', 1/2, -1/3, 1/3, '0', '0']
    - ['0', '0', '0', '0', '0', 1/6]
    discriminant_quadratic_gram:
    - [1/2, 1/2, 1/2]
    - [1/2, 5/6, '0']
    - [1/2, '0', 2/3]
    discriminant_group_order: 24
    discriminant_generators:
    - - [1, 0, 3]
      - [0, 5, 0]
      - [1, 3, 4]
    - - [1, 0, 3]
      - [0, 5, 0]
      - [1, 3, 2]
    - - [1, 0, 3]
      - [0, 5, 0]
      - [0, 0, 1]
    image_generators:
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 1]
    - - [1, 0, 0]
      - [0, 5, 0]
      - [0, 0, 1]
    - - [1, 0, 0]
      - [0, 5, 0]
      - [0, 0, 1]
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 1]
    - - [0, 3, 3]
      - [0, 1, 0]
      - [1, 3, 5]
    - - [1, 0, 0]
      - [0, 1, 0]
      - [1, 3, 5]
    image_order: 24
    kernel_order: 24
    coset_representatives:
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 1]
    mm_trivial: true
    image_normal: true
    quotient_generator_cosets: [0, 0, 0]
    quotient_multiplication:
    - [0]
  overlattice_count: 12
  bad_reduction_primes: [2, 3]
  quadratic_character: -8
  genus_symbol: 'I_{0,6} (2: [1^3 2^3]_2; 3: 1^4 3^-2)'
  genus_class_count: 9
  spinor_genus_count: 1
  spinor_genera: [9]
  hyperbolic_index: 0
definite:
  genus_mass: 65/1536
  minimum: 1
  kissing_number: 2
  automorphism_group_order: 576
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6]
  minimal_vectors:
  - [-1, 0, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  perfect: false
  theta_series: [1, 2, 8, 16, 20, 36, 70, 108, 128]
  root_system: [A2, A1]
  roots:
  - type: G2
    scale: -2
    simple_roots:
    - [0, 0, 0, 0, 1, 0]
    - [0, 0, 0, 0, 0, 1]
  - type: G2
    scale: -1
    simple_roots:
    - [0, 0, 0, 1, 0, 0]
    - [0, 0, 1, -1, 0, 0]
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
  norms: [-1, -2, -4]
morphisms:
- target: 5CQP
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5CQP
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, -1, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5CQP
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, -1, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5CQP
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5CQP
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 2, -3]
  - [0, 0, 0, 0, 1, -1]
  scale: 1
- target: 5CQP
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, -3]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
related:
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICX, 3ID0, 3ID5.
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICX, 3ID0, 3ID5.
- tag: 3ID0
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICX, 3ID0, 3ID5.
- tag: 3ID5
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICX, 3ID0, 3ID5.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 3ICX, 3ID0, 3ID5.
