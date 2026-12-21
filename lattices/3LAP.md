---
tag: 3LAP
name: Constructed lattice 3LAP
latex: L_{\mathrm{3LAP}}
certifications:
  derive: ec936977fcf890b78957453a98788a21221b30fce2764398c7da055558631a3e
  form.integer_valued: eb8094066dd7bc72571eb30b0992bc8752a1bdbf189a01b79296966bf49733c9
  integral.elementary_primes: 8bcb6cafc4349feced2962810b910e6dcce1e3609f31fce9fcbee7415d2c81f8
  integral.genus_symbol: e9e3fe0a834810e15b00121de4c4b83e683cc74c7119e0c2ac900184a90fed77
  integral.genus_class_count: 47e63c87a5551869e5c5b15c13641c957fc98ef6571d78cf0a71edfe7423fe2e
  integral.overlattice_count: 9fcd6bfc572f03e8c83c595055babc1cbdeeca8b29f84f6fa282600c9d37bbea
  integral.spinor_genus_count: 86dfac5f520b52bf5db9e2fa76511bb26c9533442a38474ff5eaf4e726a1d602
  integral.spinor_genera: 6aba2cd03eb44509bc51f9c386b9fe0f7d452e6e606b4de12626d777cf80e8aa
  integral.hyperbolic_index: 37092483d968eaac24e38c40a6d81d918cd3683d573243c3eccc76d3b4431963
  automorphisms.automorphism_group_order: eae697f13bd40d571febeec43e67e5abb09fc3309ea11c4d4ec4b8826ed181a2
  automorphisms.automorphism_group_generator_morphisms: 4f2244e502726d69c2a14ad08e4deb8d403b6406dde925509bd01c28fb1cd94e
  integral.primitive_orbits: 00eda874f5d3f61e8217ad27e6d2c053d038db90c1182912fd34432fa592adf4
rank: 6
gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1, 0, 0, 0, 0]
- [0, 0, 1, 0, 0, 0]
- [0, 0, 0, -1, 0, 0]
- [0, 0, 0, 0, -1, 0]
- [0, 0, 0, 0, 0, -2]
signature: [3, 3]
determinant: -2
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1, 0, 0, 0, 0]
- [0, 0, 1, 0, 0, 0]
- [0, 0, 0, -1, 0, 0]
- [0, 0, 0, 0, -1, 0]
- [0, 0, 0, 0, 0, -1/2]
form:
  integer_valued: true
integral:
  elementary_primes: [2]
  parity: odd
  level: 4
  discriminant_group: [2]
  overlattice_count: 1
  bad_reduction_primes: [2]
  quadratic_character: 8
  genus_symbol: 'I_{3,3} (2: [1^5 2^1]_0)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 2
  primitive_orbits:
    O:
      constant: 1
      z: []
      w: []
    O+:
      constant: 1
      z: []
      w: []
    SO:
      constant: 1
      z: []
      w: []
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10, O(L) generator 11, O(L) generator 12, O(L) generator 13, O(L) generator 14, O(L) generator 15, O(L) generator 16, O(L) generator 17, O(L) generator 18, O(L) generator 19, O(L) generator 20, O(L) generator 21, O(L) generator 22, O(L) generator 23, O(L) generator 24, O(L) generator 25, O(L) generator 26]
indefinite:
  isotropic: true
morphisms:
- target: 3LAP
  name: O(L) generator 1
  matrix:
  - [0, 0, 1, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3LAP
  name: O(L) generator 2
  matrix:
  - [0, 0, -1, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [-1, 0, 0, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3LAP
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 3LAP
  name: O(L) generator 4
  matrix:
  - [-1, 1, 0, 1, 0, 0]
  - [1, 1, 0, 0, -1, 0]
  - [0, 0, 1, 0, 0, 0]
  - [-1, 0, 0, 1, 1, 0]
  - [0, 1, 0, 1, -1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3LAP
  name: O(L) generator 5
  matrix:
  - [1, 0, 1, -1, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [-1, 0, 1, 0, 1, 0]
  - [-1, 0, 0, 1, 1, 0]
  - [0, 0, 1, -1, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3LAP
  name: O(L) generator 6
  matrix:
  - [0, 1, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3LAP
  name: O(L) generator 7
  matrix:
  - [1, 0, 1, -1, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [1, 0, -1, 0, 1, 0]
  - [1, 0, 0, -1, 1, 0]
  - [0, 0, -1, 1, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3LAP
  name: O(L) generator 8
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 1, -1, 0, 0]
  - [0, -1, 1, 0, 1, 0]
  - [0, -1, 0, 1, 1, 0]
  - [0, 0, 1, -1, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3LAP
  name: O(L) generator 9
  matrix:
  - [0, 0, 1, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3LAP
  name: O(L) generator 10
  matrix:
  - [-1, 2, -2, 2, 2, 0]
  - [-2, 1, -2, 2, 2, 0]
  - [-2, 2, -1, 2, 2, 0]
  - [-2, 2, -2, 3, 2, 0]
  - [-2, 2, -2, 2, 3, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3LAP
  name: O(L) generator 11
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 2, -1, 0, -2]
  - [0, 0, 1, 0, 0, -2]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, -1, 1, 0, 1]
  scale: 1
- target: 3LAP
  name: O(L) generator 12
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3LAP
  name: O(L) generator 13
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 2, 0, 0, -1, -2]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0, -2]
  - [0, -1, 0, 0, 1, 1]
  scale: 1
- target: 3LAP
  name: O(L) generator 14
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 1, -1, 0, 0]
  - [0, -1, 1, 0, -1, 0]
  - [0, -1, 0, 1, -1, 0]
  - [0, 0, -1, 1, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3LAP
  name: O(L) generator 15
  matrix:
  - [2, 0, 0, -1, 0, -2]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [1, 0, 0, 0, 0, -2]
  - [0, 0, 0, 0, 1, 0]
  - [-1, 0, 0, 1, 0, 1]
  scale: 1
- target: 3LAP
  name: O(L) generator 16
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3LAP
  name: O(L) generator 17
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 1, 0, -1, 0]
  - [0, -1, 1, -1, 0, 0]
  - [0, 0, -1, 1, 1, 0]
  - [0, -1, 0, -1, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3LAP
  name: O(L) generator 18
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, -1, -1, 0, -1, 0]
  - [0, -1, 1, -1, 0, 0]
  - [0, 0, 1, -1, 1, 0]
  - [0, 1, 0, 1, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3LAP
  name: O(L) generator 19
  matrix:
  - [1, 0, 1, -1, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [1, 0, -1, 0, 1, 0]
  - [0, 0, -1, 1, 1, 0]
  - [1, 0, 0, -1, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3LAP
  name: O(L) generator 20
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3LAP
  name: O(L) generator 21
  matrix:
  - [1, 1, 0, 1, 0, 0]
  - [-1, 1, 0, 0, 1, 0]
  - [0, 0, 1, 0, 0, 0]
  - [1, 0, 0, 1, -1, 0]
  - [0, 1, 0, 1, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3LAP
  name: O(L) generator 22
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 2, 0, 1, 0, -2]
  - [0, 0, 1, 0, 0, 0]
  - [0, -1, 0, 0, 0, 2]
  - [0, 0, 0, 0, 1, 0]
  - [0, -1, 0, -1, 0, 1]
  scale: 1
- target: 3LAP
  name: O(L) generator 23
  matrix:
  - [1, 1, 0, 0, 1, 0]
  - [-1, 1, 0, 1, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 1, 0, 1, 1, 0]
  - [1, 0, 0, -1, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3LAP
  name: O(L) generator 24
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 2, 0, 0, 1, -2]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, -1, 0, 0, 0, 2]
  - [0, -1, 0, 0, -1, 1]
  scale: 1
- target: 3LAP
  name: O(L) generator 25
  matrix:
  - [2, 0, 0, 0, -1, -2]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [1, 0, 0, 0, 0, -2]
  - [-1, 0, 0, 0, 1, 1]
  scale: 1
- target: 3LAP
  name: O(L) generator 26
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 3ICW, 3ICW, 3ICX.
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 3ICW, 3ICW, 3ICX.
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 3ICW, 3ICW, 3ICX.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0001, 0001, 3ICW, 3ICW, 3ICX.
