---
tag: 3SBH
name: Constructed lattice 3SBH
latex: L_{\mathrm{3SBH}}
certifications:
  derive: 309f309d0aa6e175d5c4d6029896e541e8a38c64f9b7e34786a19d556bf34458
  form.integer_valued: 907aecdc069729aaed7b64b19c228ce7844c5e87e4be1b0a24b457d6322b09f3
  integral.elementary_primes: 207a19ddb0c7e599b9f300024262c1b89a9be2c1704c34ef96192ebc3f744dc5
  integral.genus_symbol: 638d7139ece7afe8e322bf0b8610b1e3ef633a43a52deca13430eed1aaa39dee
  integral.genus_class_count: 7781a0cdc66326f39efc964b876d7e67b573c15c0f2d334b48ab726f5496bc9f
  integral.overlattice_count: 61b4f24e0efbcbccc689935dddad29fd066e2ab25956ed5eec20aad62f840f45
  integral.spinor_genus_count: aa37ae4c31d537fdeacc52798118c20551a1f840cd980b41f02a080054577b94
  integral.spinor_genera: 6c588d09ac7df708960c806627271f0b3cf3269943f06a37034920ab5d7b829b
  integral.hyperbolic_index: 8439a41d3b9ab011d25848c36757e6ea5f6e797ce1caca4a1b848ce770a1945c
  automorphisms.automorphism_group_order: 53ba76f85451b44c2b27574c0239d1ac99c5ed3781e008aa86d6482eaca7ee67
  automorphisms.automorphism_group_generator_morphisms: 3f759ab8e4b4192f979b1e45e59e7408723cdbd034d7ded19f0d8fd2957b90a2
rank: 6
gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1, 0, 0, 0, 0]
- [0, 0, -1, 0, 0, 0]
- [0, 0, 0, -2, 0, 0]
- [0, 0, 0, 0, 0, -1]
- [0, 0, 0, 0, -1, 0]
signature: [3, 3]
determinant: -2
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1, 0, 0, 0, 0]
- [0, 0, -1, 0, 0, 0]
- [0, 0, 0, -1/2, 0, 0]
- [0, 0, 0, 0, 0, -1]
- [0, 0, 0, 0, -1, 0]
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
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10, O(L) generator 11, O(L) generator 12, O(L) generator 13, O(L) generator 14, O(L) generator 15, O(L) generator 16, O(L) generator 17, O(L) generator 18]
indefinite:
  isotropic: true
morphisms:
- target: 3SBH
  name: O(L) generator 1
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 1]
  - [0, 0, 0, 2, 1, -1]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3SBH
  name: O(L) generator 2
  matrix:
  - [2, 1, -2, 0, 0, 0]
  - [1, 2, -2, 0, 0, 0]
  - [2, 2, -3, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3SBH
  name: O(L) generator 3
  matrix:
  - [0, 1, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3SBH
  name: O(L) generator 4
  matrix:
  - [0, -1, 0, 0, 0, 0]
  - [-1, 0, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3SBH
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 3SBH
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, -1, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, -1, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [-1, 0, 1, 0, 0, 1]
  scale: 1
- target: 3SBH
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, -1, 0]
  - [0, 0, 1, 0, -1, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, -1, 1, 0, 0, 1]
  scale: 1
- target: 3SBH
  name: O(L) generator 8
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, -1, 0]
  - [0, 0, 1, 0, 1, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, -1, -1, 0, 0, 1]
  scale: 1
- target: 3SBH
  name: O(L) generator 9
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 1, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, -2, -1, 1]
  scale: 1
- target: 3SBH
  name: O(L) generator 10
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 3SBH
  name: O(L) generator 11
  matrix:
  - [0, 1, 0, 0, 0, 0]
  - [-1, 0, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3SBH
  name: O(L) generator 12
  matrix:
  - [2, 0, -1, -2, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [1, 0, 0, -2, 0, 0]
  - [-1, 0, 1, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3SBH
  name: O(L) generator 13
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 2, -1, -2, 0, 0]
  - [0, 1, 0, -2, 0, 0]
  - [0, -1, 1, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3SBH
  name: O(L) generator 14
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3SBH
  name: O(L) generator 15
  matrix:
  - [0, -1, 0, 0, 0, 1]
  - [-1, 1, 1, 0, -1, 0]
  - [0, -1, 0, 0, 1, 1]
  - [0, 0, 0, 1, 0, 0]
  - [-1, 0, 1, 0, 0, 0]
  - [0, 1, 1, 0, -1, 0]
  scale: 1
- target: 3SBH
  name: O(L) generator 16
  matrix:
  - [0, 1, 0, 0, -2, 0]
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 2, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 2, 2, 0, 0, -1]
  scale: 1
- target: 3SBH
  name: O(L) generator 17
  matrix:
  - [0, 1, 0, 0, 0, 0]
  - [-1, 0, 0, 0, 0, 1]
  - [0, 0, -1, 0, 0, 1]
  - [0, 0, 0, 1, 0, 0]
  - [-1, 0, 1, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3SBH
  name: O(L) generator 18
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
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ICX, 3ICY.
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ICX, 3ICY.
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ICX, 3ICY.
- tag: 3ICY
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ICX, 3ICY.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ICX, 3ICY.
