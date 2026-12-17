---
tag: 4BQV
name: Constructed lattice 4BQV
latex: L_{\mathrm{4BQV}}
certifications:
  derive: c1ea5ac3ada305469764231f8ab50dcc6bbee17c37b0d81e62340015c9a76fbb
  form.integer_valued: 68eca284f887e1defd52935695c5cf2e6c2accfffa7c27ff42727ed5a85430bd
  integral.elementary_primes: 5641b012dee7b096d208daed389561b6f72711915d04a640bc9439faa0a9cca5
  integral.genus_symbol: d2c240fa3eca55ad13a97cd22ab8568fa188bc1ba45c4566c10f131b93a87bda
  integral.genus_class_count: 917bfbe5b34b9431398d31a539ff4b8968937327a14dc3999134bd45b4bf87a5
  integral.overlattice_count: e8ae032b24693b9e0db249b7902e8e045a42682b27208eace80e82be493fcdbb
  integral.spinor_genus_count: 2eb5b4f3190a43c199627b9db31b9690aa485c9470f340ff632501b06a94f503
  integral.spinor_genera: 016c0ec745efec7939a0cacf2f6c836d496f7331e4ad7bf0744ba4f372c14ccf
  integral.hyperbolic_index: 176e1514481831e0926d5ac5e9de1000b2c835f89f029e0085af7bc72aa2ab92
  automorphisms.automorphism_group_order: 45185ae65428f0a32c696bcaaffd46cc0184fbe07a8a424461b0eafe67c90f3e
  automorphisms.automorphism_group_generator_morphisms: d5751523b84d60d65ce97ca6482d6eaa65c2da513180382b137d5e49af4916ee
rank: 6
gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 2, 0, 0, 0, 0]
- [0, 0, 2, 0, 0, 0]
- [0, 0, 0, 2, 0, 0]
- [0, 0, 0, 0, 2, 0]
- [0, 0, 0, 0, 0, -2]
signature: [5, 1]
determinant: -32
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1/2, 0, 0, 0, 0]
- [0, 0, 1/2, 0, 0, 0]
- [0, 0, 0, 1/2, 0, 0]
- [0, 0, 0, 0, 1/2, 0]
- [0, 0, 0, 0, 0, -1/2]
form:
  integer_valued: true
integral:
  elementary_primes: [2]
  parity: odd
  level: 4
  discriminant_group: [2, 2, 2, 2, 2]
  overlattice_count: 31
  bad_reduction_primes: [2]
  quadratic_character: 8
  genus_symbol: 'I_{5,1} (2: [1^1 2^5]_4)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 0
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8]
indefinite:
  isotropic: true
morphisms:
- target: 4BQV
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 4BQV
  name: O(L) generator 2
  matrix:
  - [-1, 2, 0, 0, 0, -2]
  - [1, 0, 0, 0, 0, 1]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [1, -1, 0, 0, 0, 2]
  scale: 1
- target: 4BQV
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4BQV
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4BQV
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4BQV
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4BQV
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 1, 0, 1]
  - [0, 1, 0, -1, 0, -1]
  - [0, 1, -1, 0, 0, -1]
  - [0, 0, 0, 0, 1, 0]
  - [0, -1, 1, 1, 0, 2]
  scale: 1
- target: 4BQV
  name: O(L) generator 8
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 0002, 0002, 0002, 0002, 3ICX.
- tag: '0002'
  relation: This presentation is obtained by orthogonal sum of 0001, 0002, 0002, 0002, 0002, 3ICX.
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 0001, 0002, 0002, 0002, 0002, 3ICX.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0002, 0002, 0002, 0002, 3ICX.
