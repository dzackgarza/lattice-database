---
tag: 4PZO
name: Constructed lattice 4PZO
latex: L_{\mathrm{4PZO}}
certifications:
  derive: 282ab9baa2c4cac7466fe13d2bf79a9a72a05331e9cac4a2d82d0ca437ed5809
  form.integer_valued: dcb94b4a1b46f6d8e951bdbe80416939ba22a3c542a3813410520fbe9e27ee07
  integral.elementary_primes: 73db36efcf5f0471309693df1e126a2d8c5689f10eeed8c2140671928b6dc438
  integral.genus_symbol: cd1063b2e41d225e34aa2ad551c8f1bb292919e8b867eac096a831a129fd0f0f
  integral.genus_class_count: ccdd3f90fcf07696e28dd243a9f9880f0d4c331bcc30e558a3ba8306a4d73e80
  integral.overlattice_count: fe9a90dd82c2be9c057ce485622c1b8cd99e75b1a0bff377932704287e8cb5f1
  integral.spinor_genus_count: 9f48e9aa8b1e18339c6cac8aa822f76b5d7dbeeb32ce43b74859e5c4849a4719
  integral.spinor_genera: 8ff789aa4a1072f178c3eb5c20105e73494a32e65ee3daee5d67083d0274a862
  integral.hyperbolic_index: 785387e137d12aec3f821ad8b8ee7d0d12ff0ff367ecfa34b2dc3c3769ee79ed
  definite.automorphism_group_order: fdc1d2324054b305442a256f9b2b6f98c3c5316e692c09c9105ba6b9a7794035
  definite.automorphism_group_generator_morphisms: 5a3edb5daf7cc6fc5d912ee0a13443cf42bc290a6c5ae4b04f7d065960204019
  integral.discriminant_sequence: 66d1055ef2020fe3755809cf4143786278ae34bd7aee4fb87f94b1914b372165
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 2, -1, 0, 0]
- [0, -1, 2, 0, 0]
- [0, 0, 0, 2, -3]
- [0, 0, 0, -3, 6]
signature: [5, 0]
determinant: 9
definiteness: positive_definite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 2/3, 1/3, 0, 0]
- [0, 1/3, 2/3, 0, 0]
- [0, 0, 0, 2, 1]
- [0, 0, 0, 1, 2/3]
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
    - ['0', 1/3, -1/3, '0', '0']
    - ['0', '0', '0', '0', 1/3]
    discriminant_quadratic_gram:
    - [2/3, '0']
    - ['0', 2/3]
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
  genus_symbol: 'I_{5,0} (2: [1^5]_1; 3: 1^3 3^2)'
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
    scale: 1
    simple_roots:
    - [0, 0, 0, 1, 0]
    - [0, 0, 0, 0, 1]
  - type: G2
    scale: 1
    simple_roots:
    - [0, 0, 1, 0, 0]
    - [0, 1, -1, 0, 0]
  - type: A1
    scale: 1/2
    simple_roots:
    - [1, 0, 0, 0, 0]
root_sublattice:
  invariant_factors: [1, 1, 1, 1, 1]
  norms: [1, 2]
morphisms:
- target: 4PZO
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4PZO
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 2, -3]
  - [0, 0, 0, 1, -1]
  scale: 1
- target: 4PZO
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, -3]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 4PZO
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 0, 0, 1]
  - [0, 0, 0, -1, 2]
  - [0, 2, -1, 0, 0]
  - [0, 1, 0, 0, 0]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 0012, 3ID4.
- tag: '0012'
  relation: This presentation is obtained by orthogonal sum of 0001, 0012, 3ID4.
- tag: 3ID4
  relation: This presentation is obtained by orthogonal sum of 0001, 0012, 3ID4.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0012, 3ID4.
