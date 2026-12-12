---
tag: 3NNQ
name: Constructed lattice 3NNQ
latex: L_{\mathrm{3NNQ}}
certifications:
  derive: 629a2878370481f65fa911913c2895ef98509a000d9fb53fbc77aa827b9237b6
  form.integer_valued: 75aef166163ef5eef308c34ecb2b53445863770a3efbaf55835238396f25d673
  integral.elementary_primes: 5e38399a745758febe2d84fe8317fe3780fcf1b7a08745dfa059eb4861f36755
  integral.genus_symbol: aa4621860e81a23620ca674a6d000dbbfa7fdcd6e7890c94fbec8744a31e38c5
  integral.genus_class_count: 8a63fbf73684f3bf684d2ed7734931c6ff842628369c5d21559043094beae6b2
  definite.genus_mass: 473daee46f1b9e6e813b3bcee0bdf02c3afc720d96f3afb8d10de6a6e432840e
  integral.overlattice_count: fd817d864eba984128a3e8b02f29f655f75fd52dc5e07cb68f7bad389f36a6bf
  integral.spinor_genus_count: 9a7905b0991fa72de2aff63a37059a24d641b15960e8b308e6e565530f664b98
  integral.spinor_genera: b9b428ccd0b586a3df77b07de3e193c4441417a6903f49b4f9bdff829b81e3df
  integral.hyperbolic_index: 80d3a32a47304deef0c69d27ab222f5187f9f38500b4ca0b159330a1a3a0badc
  definite.automorphism_group_order: 09feb158722945efa5ab7aa12ef97f98d2af5d15723c4efe25c987a3bd82673e
  definite.automorphism_group_generator_morphisms: ce87b098af6b2e19bf27f4c4a1c96e80c09aa9abdf8b85a25a6d1a4123ff5ddc
  integral.discriminant_sequence: ed2c2046d0d382d26a3a45c398ed8767fd31f1d634b95725718a2da70490254f
rank: 6
gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1, 0, 0, 0, 0]
- [0, 0, 1, 0, 0, 0]
- [0, 0, 0, 2, 0, 0]
- [0, 0, 0, 0, 4, -6]
- [0, 0, 0, 0, -6, 12]
signature: [6, 0]
determinant: 24
definiteness: positive_definite
dual_gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1, 0, 0, 0, 0]
- [0, 0, 1, 0, 0, 0]
- [0, 0, 0, 1/2, 0, 0]
- [0, 0, 0, 0, 1, 1/2]
- [0, 0, 0, 0, 1/2, 1/3]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 12
  discriminant_group: [2, 2, 6]
  discriminant_sequence:
    discriminant_factors: [2, 2, 6]
    discriminant_basis_lifts:
    - ['0', '0', '0', 1/2, '0', '0']
    - ['0', '0', '0', '0', 1/2, '0']
    - ['0', '0', '0', '0', '0', 1/6]
    discriminant_quadratic_gram:
    - [1/2, '0', '0']
    - ['0', '0', 1/2]
    - ['0', 1/2, 1/3]
    discriminant_group_order: 12
    discriminant_generators:
    - - [1, 0, 0]
      - [0, 1, 3]
      - [0, 1, 4]
    - - [1, 0, 0]
      - [0, 1, 3]
      - [0, 0, 1]
    - - [1, 0, 0]
      - [0, 1, 3]
      - [0, 0, 5]
    image_generators:
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 1]
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 1]
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 1]
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 1]
    - - [1, 0, 0]
      - [0, 0, 3]
      - [0, 1, 5]
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 1, 5]
    image_order: 12
    kernel_order: 96
    coset_representatives:
    - - [1, 0, 0]
      - [0, 1, 0]
      - [0, 0, 1]
    mm_trivial: true
    image_normal: true
    quotient_generator_cosets: [0, 0, 0]
    quotient_multiplication:
    - [0]
  overlattice_count: 4
  bad_reduction_primes: [2, 3]
  quadratic_character: -24
  genus_symbol: 'I_{6,0} (2: [1^-3 2^3]_0; 3: 1^-5 3^1)'
  genus_class_count: 4
  spinor_genus_count: 1
  spinor_genera: [4]
  hyperbolic_index: 0
definite:
  genus_mass: 23/4608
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
  theta_series: [1, 6, 14, 20, 36, 76, 120, 168, 242]
  root_system: [A3, A1]
  roots:
  - type: B3
    scale: 1/2
    simple_roots:
    - [1, -1, 0, 0, 0, 0]
    - [0, 1, -1, 0, 0, 0]
    - [0, 0, 1, 0, 0, 0]
  - type: G2
    scale: 2
    simple_roots:
    - [0, 0, 0, 0, 1, 0]
    - [0, 0, 0, 0, 0, 1]
  - type: A1
    scale: 1
    simple_roots:
    - [0, 0, 0, 1, 0, 0]
root_sublattice:
  invariant_factors: [1, 1, 1, 1, 1, 1]
  norms: [1, 2, 4]
morphisms:
- target: 3NNQ
  name: O(L) generator 1
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3NNQ
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3NNQ
  name: O(L) generator 3
  matrix:
  - [0, 0, 1, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3NNQ
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3NNQ
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 2, -3]
  - [0, 0, 0, 0, 1, -1]
  scale: 1
- target: 3NNQ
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
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 0002, 3ID6.
- tag: '0002'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 0002, 3ID6.
- tag: 3ID6
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 0002, 3ID6.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0001, 0001, 0002, 3ID6.
