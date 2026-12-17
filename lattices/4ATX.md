---
tag: 4ATX
name: Constructed lattice 4ATX
latex: L_{\mathrm{4ATX}}
certifications:
  derive: 45e971d9b497a044162ffc074dfe12b9d335b26d30dd610eed57aae6f27a86ee
  form.integer_valued: c9c9301c9241d25d3a879771626961c3cfe21184deb8c763c7449d30f49c7cd9
  integral.elementary_primes: 65ea07496eb05786cd81797bbc297b8cd8ab6ff63c82b4c40ab96613df28310e
  integral.genus_symbol: 3f563b37cb3a064f9f4d826c8b4ab0501ca657f1aadd337a83d86f0d6bd031c8
  integral.genus_class_count: 7bed2023ee4e7daa31b3acd2f2e0fbfae142920e5a54b50612e76cdefdec1d04
  integral.overlattice_count: 4c66c43bb310b21008d1a58995316cf7093f2d98d2069c5f76eb1187f428b572
  integral.spinor_genus_count: 711cdcf7e2597291b216bf7f62740ae1e843cc8060a177805e8450dd94755cea
  integral.spinor_genera: 3ecfb24174cb04734e3090425d567472013d1a7aa2d009ff9de34ed09de3efae
  integral.hyperbolic_index: 7223446e226376d58aab097d4cb81414e264c9f24d8453947aca4b3bd7edbab5
  automorphisms.automorphism_group_order: 72f7ea4d19f0f8661260d292d9cd317492de71299866e4800b718d2aaa84f8e2
  automorphisms.automorphism_group_generator_morphisms: fdb55a0fda95bf94c7fe72688f4a59c1b541a9121eac63b02dd0548b1fe2b67f
rank: 6
gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, -1, 0, 0, 0, 0]
- [0, 0, 2, -1, 0, 0]
- [0, 0, -1, 2, 0, 0]
- [0, 0, 0, 0, -2, 3]
- [0, 0, 0, 0, 3, -6]
signature: [3, 3]
determinant: -9
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, -1, 0, 0, 0, 0]
- [0, 0, 2/3, 1/3, 0, 0]
- [0, 0, 1/3, 2/3, 0, 0]
- [0, 0, 0, 0, -2, -1]
- [0, 0, 0, 0, -1, -2/3]
form:
  integer_valued: true
integral:
  elementary_primes: [3]
  parity: odd
  level: 6
  discriminant_group: [3, 3]
  overlattice_count: 3
  bad_reduction_primes: [2, 3]
  quadratic_character: 1
  genus_symbol: 'I_{3,3} (2: [1^6]_0; 3: 1^4 3^-2)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 2
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10, O(L) generator 11, O(L) generator 12, O(L) generator 13, O(L) generator 14, O(L) generator 15, O(L) generator 16, O(L) generator 17, O(L) generator 18, O(L) generator 19, O(L) generator 20, O(L) generator 21, O(L) generator 22, O(L) generator 23, O(L) generator 24, O(L) generator 25, O(L) generator 26, O(L) generator 27, O(L) generator 28, O(L) generator 29]
indefinite:
  isotropic: true
morphisms:
- target: 4ATX
  name: O(L) generator 1
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 1, -1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4ATX
  name: O(L) generator 2
  matrix:
  - [2, -1, 0, 0, -2, 3]
  - [1, 0, 0, 0, -2, 3]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [2, -2, 0, 0, -2, 3]
  - [1, -1, 0, 0, -1, 1]
  scale: 1
- target: 4ATX
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, -3]
  - [0, 0, 0, 0, 1, -2]
  scale: 1
- target: 4ATX
  name: O(L) generator 4
  matrix:
  - [2, 1, 0, 0, 2, -3]
  - [-1, 0, 0, 0, -2, 3]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [2, 2, 0, 0, 2, -3]
  - [1, 1, 0, 0, 1, -2]
  scale: 1
- target: 4ATX
  name: O(L) generator 5
  matrix:
  - [0, -1, 1, 1, 0, 0]
  - [1, 2, -1, -1, 0, 0]
  - [1, 1, 0, -1, 0, 0]
  - [0, 0, 1, -1, 0, 0]
  - [0, 0, 0, 0, -1, 3]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4ATX
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 2, -2, 3]
  - [0, 0, 2, 0, -1, 3]
  - [0, 0, -3, 3, -2, 0]
  - [0, 0, -2, 1, 0, -2]
  scale: 1
- target: 4ATX
  name: O(L) generator 7
  matrix:
  - [0, 1, -1, -1, 0, 0]
  - [-1, 2, -1, -1, 0, 0]
  - [-1, 1, 0, -1, 0, 0]
  - [0, 0, 1, -1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4ATX
  name: O(L) generator 8
  matrix:
  - [1, 0, 2, -1, 2, -3]
  - [0, 1, 10, -5, 10, -15]
  - [1, -5, 3, 5, 4, -6]
  - [0, 0, 8, -3, 8, -12]
  - [2, -10, 0, 12, 2, -3]
  - [1, -5, 0, 6, 1, -2]
  scale: 1
- target: 4ATX
  name: O(L) generator 9
  matrix:
  - [1, 0, 5, -1, -4, 3]
  - [0, 1, 1, 1, -2, 3]
  - [2, 0, 5, 1, -6, 6]
  - [-1, 1, 0, 1, 0, 0]
  - [4, -2, 6, 0, -8, 9]
  - [3, -1, 6, 0, -7, 7]
  scale: 1
- target: 4ATX
  name: O(L) generator 10
  matrix:
  - [1, 0, 4, -2, -4, 6]
  - [0, 5, 0, 6, 0, 0]
  - [0, 4, 0, 5, 0, 0]
  - [2, 2, 3, 1, -4, 6]
  - [4, 0, 8, -4, -10, 15]
  - [2, 0, 4, -2, -5, 7]
  scale: 1
- target: 4ATX
  name: O(L) generator 11
  matrix:
  - [3, 0, 0, 0, 2, -6]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [2, 0, 0, 0, 3, -6]
  - [2, 0, 0, 0, 2, -5]
  scale: 1
- target: 4ATX
  name: O(L) generator 12
  matrix:
  - [2, 1, 0, 0, -1, 0]
  - [-1, 0, 0, 0, 1, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [2, 2, 0, 0, -1, 0]
  - [1, 1, 0, 0, -1, 1]
  scale: 1
- target: 4ATX
  name: O(L) generator 13
  matrix:
  - [2, 3, -2, -2, 1, -3]
  - [-3, -8, 6, 6, -3, 9]
  - [-2, -6, 5, 4, -2, 6]
  - [0, 0, 1, -1, 0, 0]
  - [1, 3, -2, -2, 2, -3]
  - [1, 3, -2, -2, 1, -2]
  scale: 1
- target: 4ATX
  name: O(L) generator 14
  matrix:
  - [1, 0, 0, 3, 3, -6]
  - [0, 1, 0, -3, -3, 6]
  - [-1, -1, 1, 3, 4, -6]
  - [1, 1, 1, -4, -4, 6]
  - [0, 0, 0, 6, 7, -12]
  - [-1, -1, 0, 6, 7, -11]
  scale: 1
- target: 4ATX
  name: O(L) generator 15
  matrix:
  - [0, 1, 1, 1, 0, 0]
  - [-1, 2, 1, 1, 0, 0]
  - [1, -1, 0, -1, 0, 0]
  - [0, 0, 1, -1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4ATX
  name: O(L) generator 16
  matrix:
  - [5, 0, 2, -1, -5, 3]
  - [0, 5, 2, -7, 1, -3]
  - [1, 1, 2, -2, -1, 0]
  - [1, -3, 0, 4, -2, 3]
  - [7, -1, 3, 0, -8, 6]
  - [3, -1, 1, 1, -4, 4]
  scale: 1
- target: 4ATX
  name: O(L) generator 17
  matrix:
  - [1, 0, 0, 3, 3, -6]
  - [0, 1, 0, 3, 3, -6]
  - [1, -1, 2, 0, 1, -3]
  - [-1, 1, 0, 2, 2, -3]
  - [0, 0, 0, 3, 4, -6]
  - [1, -1, 1, 1, 2, -4]
  scale: 1
- target: 4ATX
  name: O(L) generator 18
  matrix:
  - [-1, 0, -2, 4, -2, 6]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [-2, 0, -1, 3, -2, 6]
  - [-2, 0, -2, 4, -1, 6]
  - [-2, 0, -2, 4, -2, 7]
  scale: 1
- target: 4ATX
  name: O(L) generator 19
  matrix:
  - [1, -6, -3, 9, 3, -3]
  - [-6, 1, -3, 3, 3, 3]
  - [-1, -1, 0, 2, 1, 0]
  - [4, -2, 2, 0, -1, -3]
  - [3, -9, -3, 12, 4, -6]
  - [1, -5, -2, 7, 2, -2]
  scale: 1
- target: 4ATX
  name: O(L) generator 20
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, -1, 2, -4, 4, -6]
  - [0, 0, 1, -4, 4, -6]
  - [0, -2, 3, -1, 0, 0]
  - [0, 2, -2, -2, 3, -3]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4ATX
  name: O(L) generator 21
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, -4, 4, -6]
  - [0, 0, 1, 3, -4, 6]
  - [0, 0, 0, -6, 7, -9]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4ATX
  name: O(L) generator 22
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, -6, -6, 12]
  - [0, 2, -1, -6, -6, 12]
  - [0, -2, 3, -1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 2, -2, -2, -2, 5]
  scale: 1
- target: 4ATX
  name: O(L) generator 23
  matrix:
  - [4, -3, 0, 0, -3, 3]
  - [3, -2, 0, 0, -3, 3]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [3, -3, 0, 0, -2, 3]
  - [1, -1, 0, 0, -1, 2]
  scale: 1
- target: 4ATX
  name: O(L) generator 24
  matrix:
  - [-1, 0, 2, 2, 4, -6]
  - [0, 1, 0, 0, 0, 0]
  - [2, 0, -1, -2, -4, 6]
  - [0, 0, 1, -1, 0, 0]
  - [-2, 0, 2, 2, 5, -6]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4ATX
  name: O(L) generator 25
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, -1, 4, 4, -8, 12]
  - [0, -4, 9, 4, -12, 18]
  - [0, 0, 1, 3, -4, 6]
  - [0, -4, 8, 2, -9, 15]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4ATX
  name: O(L) generator 26
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, -17, 12, 12, 0, 0]
  - [0, -12, 9, 8, 0, 0]
  - [0, 0, 1, -1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4ATX
  name: O(L) generator 27
  matrix:
  - [2, 1, -3, 15, -16, 24]
  - [-19, 6, -3, -3, 10, 6]
  - [-13, 5, -4, 3, 2, 12]
  - [1, 1, -3, 8, -8, 12]
  - [2, 2, -6, 24, -25, 39]
  - [0, 2, -4, 14, -14, 23]
  scale: 1
- target: 4ATX
  name: O(L) generator 28
  matrix:
  - [4, 1, 0, 0, 1, -6]
  - [-1, 2, 2, -4, -3, 6]
  - [0, 0, 1, 0, 0, 0]
  - [0, -2, -2, 5, 4, -6]
  - [4, 0, -2, 4, 5, -12]
  - [3, 1, 0, 0, 1, -5]
  scale: 1
- target: 4ATX
  name: O(L) generator 29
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
  relation: This presentation is obtained by orthogonal sum of 0001, 3ICW, 0012, 3ID3.
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 0001, 3ICW, 0012, 3ID3.
- tag: '0012'
  relation: This presentation is obtained by orthogonal sum of 0001, 3ICW, 0012, 3ID3.
- tag: 3ID3
  relation: This presentation is obtained by orthogonal sum of 0001, 3ICW, 0012, 3ID3.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 3ICW, 0012, 3ID3.
