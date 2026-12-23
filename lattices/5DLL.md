---
tag: 5DLL
name: Constructed lattice 5DLL
latex: L_{\mathrm{5DLL}}
certifications:
  derive: 39e5c2a58541a893475885452ebca50a7c74c9c8a6b155bd3f2a5863198636f9
  form.integer_valued: e60041b4496a50926f1c8b788ec494e295ceb2f8aa794548630610c8e0d9875a
  integral.elementary_primes: ae590766e10626c4b07ff3ef40b2a1bcc12de2720c48b80fd8f584dab12ce1ca
  integral.genus_symbol: a480300d27df76116b23b83a66869560b4830eb5a39a9401228bde4434fc2121
  integral.genus_class_count: ee6729d24c5d1c5c7d7996e54782d89577f123f3e114f63b0997511ab060b76c
  definite.genus_mass: 257d4b9ba957bf43bb391ba8c088ef858155e89a684847b7605dfb2090ca02a8
  integral.overlattice_count: 119ed8fe221cf08e951d2dfe283ef477306342b9dcc3ae1fe822e0cb88630c8b
  integral.spinor_genus_count: 4a83fd36a4875626e2103239db911825aebc24bd3ff7545ca138563a3a9ddcf5
  integral.spinor_genera: 33cc2ec9868241bc3c56eab6b06bcb86f28d31c394c19bb729a5b5429c2aa371
  integral.hyperbolic_index: 8b1c5c5901aaa2b720cc4d9bb125e1d98410de612eedb51e78681a5a9f967cf1
  definite.automorphism_group_order: 08f55029cedc270cdd856da1db3ce1966ea7afebe9271014e59f41864b89d5ef
  definite.automorphism_group_generator_morphisms: dd72c68bbb9976672086716e1aa540bedcc9550b1f9abcc69871f0b2430ed783
  integral.discriminant_sequence: 2085dce6df3b78ea0c557d79a65e3a8f261d8182d2347af8ad82f661c6f34db3
rank: 6
gram_tensor:
- [-1, 0, 0, 0, 0, 0]
- [0, -2, 0, 0, 0, 0]
- [0, 0, -2, 1, 0, 0]
- [0, 0, 1, -2, 1, 0]
- [0, 0, 0, 1, -2, 1]
- [0, 0, 0, 0, 1, -2]
signature: [0, 6]
determinant: 10
definiteness: negative_definite
dual_gram_tensor:
- [-1, 0, 0, 0, 0, 0]
- [0, -1/2, 0, 0, 0, 0]
- [0, 0, -4/5, -3/5, -2/5, -1/5]
- [0, 0, -3/5, -6/5, -4/5, -2/5]
- [0, 0, -2/5, -4/5, -6/5, -3/5]
- [0, 0, -1/5, -2/5, -3/5, -4/5]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 20
  discriminant_group: [10]
  discriminant_sequence:
    discriminant_factors: [10]
    discriminant_basis_lifts:
    - ['0', -1/2, 2/5, -1/5, 1/5, -2/5]
    discriminant_quadratic_gram:
    - [3/10]
    discriminant_group_order: 2
    discriminant_generators:
    - - [9]
    image_generators:
    - - [1]
    - - [1]
    - - [1]
    - - [9]
    - - [1]
    image_order: 2
    kernel_order: 480
    coset_representatives:
    - - [1]
    mm_trivial: true
    image_normal: true
    quotient_generator_cosets: [0]
    quotient_multiplication:
    - [0]
  overlattice_count: 1
  bad_reduction_primes: [2, 5]
  quadratic_character: -40
  genus_symbol: 'I_{0,6} (2: [1^-5 2^1]_6; 5: 1^-5 5^1)'
  genus_class_count: 3
  spinor_genus_count: 1
  spinor_genera: [3]
  hyperbolic_index: 0
definite:
  genus_mass: 79/23040
  minimum: 1
  kissing_number: 2
  automorphism_group_order: 960
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5]
  minimal_vectors:
  - [-1, 0, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  perfect: false
  theta_series: [1, 2, 22, 44, 72, 140, 164, 240, 322]
  root_system: [A4, A1]
  roots:
  - type: A4
    scale: -1
    simple_roots:
    - [0, 0, 0, 0, 0, 1]
    - [0, 0, 0, 0, 1, 0]
    - [0, 0, 0, 1, 0, 0]
    - [0, 0, 1, 0, 0, 0]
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
- target: 5DLL
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5DLL
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 0, 0, -1]
  - [0, 0, 1, 0, 0, -1]
  - [0, 0, 1, -1, 1, -1]
  - [0, 0, 1, -1, 0, 0]
  scale: 1
- target: 5DLL
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, -1, 1, 0]
  - [0, 0, 0, -1, 1, -1]
  - [0, 0, 1, -1, 1, -1]
  - [0, 0, 0, 0, 1, -1]
  scale: 1
- target: 5DLL
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, -1, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 1, -1]
  - [0, 0, 0, -1, 1, 0]
  scale: 1
- target: 5DLL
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
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICX, 3IF5.
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICX, 3IF5.
- tag: 3IF5
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICX, 3IF5.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 3ICX, 3IF5.
