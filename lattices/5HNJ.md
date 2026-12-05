---
tag: 5HNJ
name: Constructed lattice 5HNJ
latex: L_{\mathrm{5HNJ}}
certifications:
  derive: 3d335c9ab1438fc849f1c60346401ab330f47a70b38b134e64f7ae62abf06219
  form.integer_valued: f1406539a098958ffcead46947fc792febb552f23fa63d78d490add821fbfc73
  integral.elementary_primes: 82aa3476196f8e6843546f2dc3687161369ac5cf64c1d59a6309614d7da16a27
  integral.genus_symbol: a01218bca795bd59facf3b75135fe520a577b710594cd25af7da14c895c34e4b
  integral.genus_class_count: 09c7771126000752d506eda88957ae21de9f7ad9809512c2ffb275fd7f3bbea1
  integral.overlattice_count: c649f4b4bdf51d8fe4b41c79fb093b81532f126898646e33b8a10e15cbfd9f60
  integral.spinor_genus_count: bdfdb5f02b0990aa77a0ca290311aff23f7e435b09f2a554c67a78d74da3a7e0
  integral.spinor_genera: 2768afd94b1218a956234a5b6e5aae6c9c734538a79b8274a6645bdc77e15fa9
  integral.hyperbolic_index: 406debc96e4644a0571ce682f2daba0e7ad76c55497ebcfd7dcbddbdb2f5735a
  definite.automorphism_group_order: 84d9aefd2fe234b5bb6200284651d56322db4c7ad5c3900cf4b240077921eed3
  definite.automorphism_group_generator_morphisms: 76114e7cce7485fad269bf53ec3e3040ea1a9fe5991b1e2b8a3023ecd0ad217c
  integral.discriminant_sequence: aa40ccf8dbdb84e5ea922e5614fa236439c48e65756d83b11a51ed0751fab723
rank: 5
gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, -2, 3, 0, 0]
- [0, 3, -6, 0, 0]
- [0, 0, 0, -2, 3]
- [0, 0, 0, 3, -6]
signature: [0, 5]
determinant: -9
definiteness: negative_definite
dual_gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, -2, -1, 0, 0]
- [0, -1, -2/3, 0, 0]
- [0, 0, 0, -2, -1]
- [0, 0, 0, -1, -2/3]
form:
  integer_valued: true
integral:
  elementary_primes: [3]
  parity: odd
  level: 6
  discriminant_group: [3, 3]
  discriminant_sequence:
    discriminant_factors: [3, 3]
    discriminant_basis_lifts:
    - ['0', '0', -1/3, '0', '0']
    - ['0', '0', '0', '0', 1/3]
    discriminant_quadratic_gram:
    - [1/3, '0']
    - ['0', 1/3]
    discriminant_group_order: 8
    discriminant_generators:
    - - [0, 1]
      - [2, 0]
    - - [2, 0]
      - [0, 1]
    image_generators:
    - - [1, 0]
      - [0, 1]
    - - [1, 0]
      - [0, 2]
    - - [1, 0]
      - [0, 2]
    - - [0, 1]
      - [1, 0]
    image_order: 8
    kernel_order: 72
    coset_representatives:
    - - [1, 0]
      - [0, 1]
    mm_trivial: true
    image_normal: true
    quotient_generator_cosets: [0, 0]
    quotient_multiplication:
    - [0]
  overlattice_count: 1
  bad_reduction_primes: [2, 3]
  genus_symbol: 'I_{0,5} (2: [1^5]_7; 3: 1^-3 3^2)'
  genus_class_count: 2
  spinor_genus_count: 1
  spinor_genera: [2]
  hyperbolic_index: 0
definite:
  minimum: 1
  kissing_number: 2
  automorphism_group_order: 576
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4]
  minimal_vectors:
  - [-1, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0]
  perfect: false
  theta_series: [1, 2, 12, 24, 38, 72, 36, 24, 156]
  root_system: [A2, A2]
  roots:
  - type: G2
    scale: -1
    simple_roots:
    - [0, 0, 0, 1, 0]
    - [0, 0, 0, 0, 1]
  - type: G2
    scale: -1
    simple_roots:
    - [0, 1, 0, 0, 0]
    - [0, 0, 1, 0, 0]
  - type: A1
    scale: -1/2
    simple_roots:
    - [1, 0, 0, 0, 0]
root_sublattice:
  invariant_factors: [1, 1, 1, 1, 1]
  norms: [-1, -2]
morphisms:
- target: 5HNJ
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5HNJ
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 2, -3]
  - [0, 0, 0, 1, -1]
  scale: 1
- target: 5HNJ
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, -3]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 5HNJ
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 0, -1, 3]
  - [0, 0, 0, -1, 2]
  - [0, 2, -3, 0, 0]
  - [0, 1, -1, 0, 0]
  scale: 1
related:
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ID3, 3ID3.
- tag: 3ID3
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ID3, 3ID3.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 3ID3, 3ID3.
