---
tag: 4QWE
name: Constructed lattice 4QWE
latex: L_{\mathrm{4QWE}}
certifications:
  derive: 1994091f567d80caa690a74eaffb7dab76f851e2b2b10bc344261ad5b03e4abf
  form.integer_valued: 783a04a734a6808ef7008f5b8beba02ea472704b8d55368c5b6a5d004737fd05
  integral.elementary_primes: 6eefe1253ab1960f02266c390002ace825c1e256432fbc657357690b32ee02eb
  integral.genus_symbol: 22b847c103615915d2a3d4d9e341a9792ccbb552d13d10da9f1b12e418128e1f
  integral.genus_class_count: 62b5c0b6e093d53800bf4cf1cdaa4e9ef5eecc1a46778f0f0e3ff14137e5242a
  integral.overlattice_count: 514aa24b0065e6cc04e82113856f042631ec28a5552f81671d87a77c6b3c2dd1
  integral.spinor_genus_count: 3bf82c8b0dfef5a62477bf3876b2f7791720a82cfe58497bde5a7156a2afb992
  integral.spinor_genera: ac3e16707f64a508272463479d429987bbdd8055e23dd8a0e193c59447ef1f6f
  integral.hyperbolic_index: f601e1bdf261c0baacec9a4cd5b6d0fd48d707ab23fb908c6dd7f4a0dc439dc6
  definite.automorphism_group_order: ea5e78f6f65981e7c65eacfecfbb0e6ea3208e9436e37f9a4839140fbb55b299
  definite.automorphism_group_generator_morphisms: d227af6969527ec8fec4015a5c27739da0a7135152ac6811df8d0cbbfe179a72
  integral.discriminant_sequence: e5650059f71bedc019f050f6d785f782817ff7e6a93b04ea65262cff7cc80a6c
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 2, -3, 0, 0]
- [0, -3, 6, 0, 0]
- [0, 0, 0, 4, -6]
- [0, 0, 0, -6, 12]
signature: [5, 0]
determinant: 36
definiteness: positive_definite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 2, 1, 0, 0]
- [0, 1, 2/3, 0, 0]
- [0, 0, 0, 1, 1/2]
- [0, 0, 0, 1/2, 1/3]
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
    - ['0', '0', 1/3, 1/2, '0']
    - ['0', '0', '0', '0', 1/6]
    discriminant_quadratic_gram:
    - [2/3, 1/2]
    - [1/2, 1/3]
    discriminant_group_order: 24
    discriminant_generators:
    - - [5, 3]
      - [3, 4]
    - - [5, 3]
      - [0, 1]
    - - [5, 3]
      - [0, 5]
    image_generators:
    - - [1, 0]
      - [0, 1]
    - - [5, 0]
      - [0, 1]
    - - [5, 0]
      - [0, 1]
    - - [4, 3]
      - [3, 5]
    - - [1, 0]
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
  genus_symbol: 'I_{5,0} (2: [1^3]_5 2^2; 3: 1^-3 3^-2)'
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
    scale: 2
    simple_roots:
    - [0, 0, 0, 1, 0]
    - [0, 0, 0, 0, 1]
  - type: G2
    scale: 1
    simple_roots:
    - [0, 1, 0, 0, 0]
    - [0, 0, 1, 0, 0]
  - type: A1
    scale: 1/2
    simple_roots:
    - [1, 0, 0, 0, 0]
root_sublattice:
  invariant_factors: [1, 1, 1, 1, 1]
  norms: [1, 2, 4]
morphisms:
- target: 4QWE
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4QWE
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 2, -3, 0, 0]
  - [0, 1, -1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4QWE
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, -3, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4QWE
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 2, -3]
  - [0, 0, 0, 1, -1]
  scale: 1
- target: 4QWE
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, -3]
  - [0, 0, 0, 0, -1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 3ID4, 3ID6.
- tag: 3ID4
  relation: This presentation is obtained by orthogonal sum of 0001, 3ID4, 3ID6.
- tag: 3ID6
  relation: This presentation is obtained by orthogonal sum of 0001, 3ID4, 3ID6.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 3ID4, 3ID6.
