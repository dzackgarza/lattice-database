---
tag: 5NUN
name: Constructed lattice 5NUN
latex: L_{\mathrm{5NUN}}
certifications:
  derive: e1fae585080b291e30007872440ac4eee01ec98faba9f227b0fa5c8d34e98195
  form.integer_valued: 7afa90a5f05ea4560f6dd3db24af4ab998a75a16835eeeaf4de247739043178f
  integral.elementary_primes: 9813182865f49b5648af8a60f078171fbe24127c81b0660f2d9f363778106831
  integral.genus_symbol: 6497b4a1acd79c70d56c8a3286408467d2ae17707939f9c1ceac8f4790448770
  integral.genus_class_count: 093f39a6957aa20a1eb0012e56b1f8fbd809669008d36e23b384b2174adcf0bd
  integral.overlattice_count: 3f272dc4f0bcae206cb5f468e3760b7d4d1c236d3f29a933cd44a6e204830456
  integral.spinor_genus_count: a4de0fc0ed8acf3772bf6949ed10915f7b4f2cb945f6dc6989dbe19eb5386ec2
  integral.spinor_genera: c5a2486a73b298846b69ffef9b7d95c57ed03f61c60301f66e3a18ecc924e328
  integral.hyperbolic_index: 862e25448bdb4942d0dab8b072cba648f0c6a7f05ef0773f87c0fb8f16e20a8c
  automorphisms.automorphism_group_order: 67feb6a7528811bbc5b2f1975fba7394ab6da126c8828eccde626aaa10502f00
  automorphisms.automorphism_group_generator_morphisms: 541a7d5f9ac1bb54774f58c539db90f817c705d255caee8ffcd5bc7cf4525aa2
rank: 6
gram_tensor:
- [2, 0, 0, 0, 0, 0]
- [0, 2, 0, 0, 0, 0]
- [0, 0, 0, 2, 0, 0]
- [0, 0, 2, 0, 0, 0]
- [0, 0, 0, 0, 4, -6]
- [0, 0, 0, 0, -6, 12]
signature: [5, 1]
determinant: -192
definiteness: indefinite
dual_gram_tensor:
- [1/2, 0, 0, 0, 0, 0]
- [0, 1/2, 0, 0, 0, 0]
- [0, 0, 0, 1/2, 0, 0]
- [0, 0, 1/2, 0, 0, 0]
- [0, 0, 0, 0, 1, 1/2]
- [0, 0, 0, 0, 1/2, 1/3]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: even
  level: 12
  discriminant_group: [2, 2, 2, 2, 2, 6]
  overlattice_count: 122
  bad_reduction_primes: [2, 3]
  quadratic_character: 12
  genus_symbol: 'II_{5,1} (2: [2^-6]_2; 3: 1^-5 3^1)'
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
- target: 5NUN
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 5NUN
  name: O(L) generator 2
  matrix:
  - [0, -1, 0, 1, 0, 0]
  - [-1, 0, 0, 1, 0, 0]
  - [1, 1, 1, -1, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5NUN
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5NUN
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1, -1]
  scale: 1
- target: 5NUN
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, -1, 3]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5NUN
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, -1, 1, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 2, -1, 0]
  - [0, 0, 0, 1, -1, 1]
  scale: 1
- target: 5NUN
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5NUN
  name: O(L) generator 8
  matrix:
  - [0, 1, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
related:
- tag: '0002'
  relation: This presentation is obtained by orthogonal sum of 0002, 0002, 0013, 3ID6.
- tag: '0013'
  relation: This presentation is obtained by orthogonal sum of 0002, 0002, 0013, 3ID6.
- tag: 3ID6
  relation: This presentation is obtained by orthogonal sum of 0002, 0002, 0013, 3ID6.
---

The selected Gram tensor is obtained by orthogonal sum of 0002, 0002, 0013, 3ID6.
