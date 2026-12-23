---
tag: 5CPC
name: Constructed lattice 5CPC
latex: L_{\mathrm{5CPC}}
certifications:
  derive: a391994a41da6580a8c4b95e972dd1d1950b38413e33104e6ebc932b4acba82e
  form.integer_valued: e4e54a01c7e6ae01934912e5d7c3a13cf2e4777a7dbd63e63e76fdca1df8a30a
  integral.elementary_primes: 671a2deb8d890441c1acbe1e93a13d12db9a140cae274093556701bede75ae15
  integral.genus_symbol: d86bb001eee3893f9a5235e9a4408783b70337cb6929c6138a1ca0890d62bef1
  integral.genus_class_count: 52b61f1f9da6695f431dad2cd456b84199109ca947f6066cac2123d093d7089a
  definite.genus_mass: 68904c6979f5f2f32f15c4d743807d824538e9c1969c6f44c3388344092f2bfc
  integral.overlattice_count: 5cb40eb8384e4f7568694bfe6314ee594a0ca23b9d7581b24b535da914d66d2d
  integral.spinor_genus_count: a586a201802ddd46bd1de6f7a73b059533d759bd12549dbf5ee8c1eb0bef0261
  integral.spinor_genera: a3a25435eed237fa735551dfa777c6fc1573f088bd54abd85f69d2ba2fe6cb10
  integral.hyperbolic_index: 37904efe27671886538b51bbb1ab7e712799c7167691c34a1ef5c5604bf65e4f
  definite.automorphism_group_order: db1e8a3e3daaa601ef6060035029437c845588436eea6f655276b2cdac62218f
  definite.automorphism_group_generator_morphisms: f4f77450441d1721abd416920100167f0df1747ccf991c8b8ba120007d90c630
  integral.discriminant_sequence: cd492c638c1ed05db168a347a073009922f2f400f475d0d97c8e27c336d2a489
rank: 6
gram_tensor:
- [-1, 0, 0, 0, 0, 0]
- [0, -2, 0, 0, 0, 0]
- [0, 0, -2, 1, 0, 0]
- [0, 0, 1, -2, 0, 0]
- [0, 0, 0, 0, -2, 3]
- [0, 0, 0, 0, 3, -6]
signature: [0, 6]
determinant: 18
definiteness: negative_definite
dual_gram_tensor:
- [-1, 0, 0, 0, 0, 0]
- [0, -1/2, 0, 0, 0, 0]
- [0, 0, -2/3, -1/3, 0, 0]
- [0, 0, -1/3, -2/3, 0, 0]
- [0, 0, 0, 0, -2, -1]
- [0, 0, 0, 0, -1, -2/3]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 12
  discriminant_group: [3, 6]
  discriminant_sequence:
    discriminant_factors: [3, 6]
    discriminant_basis_lifts:
    - ['0', '0', 1/3, -1/3, '0', '0']
    - ['0', -1/2, '0', '0', '0', -1/3]
    discriminant_quadratic_gram:
    - [1/3, '0']
    - ['0', 5/6]
    discriminant_group_order: 8
    discriminant_generators:
    - - [0, 2]
      - [2, 3]
    - - [2, 0]
      - [0, 1]
    - - [2, 0]
      - [0, 5]
    image_generators:
    - - [1, 0]
      - [0, 1]
    - - [1, 0]
      - [0, 5]
    - - [1, 0]
      - [0, 5]
    - - [0, 2]
      - [2, 3]
    - - [1, 0]
      - [0, 1]
    image_order: 8
    kernel_order: 144
    coset_representatives:
    - - [1, 0]
      - [0, 1]
    mm_trivial: true
    image_normal: true
    quotient_generator_cosets: [0, 0, 0]
    quotient_multiplication:
    - [0]
  overlattice_count: 1
  bad_reduction_primes: [2, 3]
  quadratic_character: -8
  genus_symbol: 'I_{0,6} (2: [1^5 2^1]_6; 3: 1^-4 3^2)'
  genus_class_count: 4
  spinor_genus_count: 1
  spinor_genera: [4]
  hyperbolic_index: 0
definite:
  genus_mass: 13/3840
  minimum: 1
  kissing_number: 2
  automorphism_group_order: 1152
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5]
  minimal_vectors:
  - [-1, 0, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  perfect: false
  theta_series: [1, 2, 14, 28, 62, 120, 112, 168, 230]
  root_system: [A2, A2, A1]
  roots:
  - type: G2
    scale: -1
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
  norms: [-1, -2]
morphisms:
- target: 5CPC
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5CPC
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 2, -3]
  - [0, 0, 0, 0, 1, -1]
  scale: 1
- target: 5CPC
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, -3]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 5CPC
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 0, 0, 1]
  - [0, 0, 0, 0, -1, 2]
  - [0, 0, 2, -1, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  scale: 1
- target: 5CPC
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
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICX, 3ID0, 3ID3.
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICX, 3ID0, 3ID3.
- tag: 3ID0
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICX, 3ID0, 3ID3.
- tag: 3ID3
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICX, 3ID0, 3ID3.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 3ICX, 3ID0, 3ID3.
