---
tag: 5IDT
name: Constructed lattice 5IDT
latex: L_{\mathrm{5IDT}}
certifications:
  derive: 1f1c75218d7001e1428fbf78b061f827ed148d92153051e26f218109c5a14b91
  form.integer_valued: 024569a7892e3af09981b98ebb342d2d0afb039b2199c6b11b47af402fe2e608
  integral.elementary_primes: 0c6eedce1ce5888c42549b96f870a8c22822e1004d5d7fdc5fc31a6edc686680
  integral.genus_symbol: 266937527bf82e0940f7a84af4260877704206765ed381310ba6bb0ebc557274
  integral.genus_class_count: 8e8564f0f04c4804705b90f462d00e0c146c0a58e64f0b926d66fef839f2de98
  integral.overlattice_count: bfeba0b8e8c158a499ddd9482661acdca110281e2e2e9003733cf2477df01e96
  integral.spinor_genus_count: f66d683107f13a6cba6ffefa7b811fbb26d7ff892d3dc2074ff170b7da1efa1a
  integral.spinor_genera: 44b8bbff7b093b33b54bf84db63b5a0e533ebcf9ddc351d769acc4bf5b877ef5
  integral.hyperbolic_index: d34fb2bdfeec0369ce61630018804223f0fe1ceb7f15e8142f3f07aabadc523f
  automorphisms.automorphism_group_order: 4702a311c5d6cd28b1d1eb3b48140b9718793aa2870d90f70f155c39220b4bad
  automorphisms.automorphism_group_generator_morphisms: 4184476a1fce6833c75c758e8812fe355bcb3683f88304f69f0c04c21fe9cc5a
rank: 6
gram_tensor:
- [-1, 0, 0, 0, 0, 0]
- [0, 4, -2, 0, 0, 0]
- [0, -2, 4, -2, 0, 0]
- [0, 0, -2, 4, -2, 0]
- [0, 0, 0, -2, 4, -2]
- [0, 0, 0, 0, -2, 4]
signature: [5, 1]
determinant: -192
definiteness: indefinite
dual_gram_tensor:
- [-1, 0, 0, 0, 0, 0]
- [0, 5/12, 1/3, 1/4, 1/6, 1/12]
- [0, 1/3, 2/3, 1/2, 1/3, 1/6]
- [0, 1/4, 1/2, 3/4, 1/2, 1/4]
- [0, 1/6, 1/3, 1/2, 2/3, 1/3]
- [0, 1/12, 1/6, 1/4, 1/3, 5/12]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 24
  discriminant_group: [2, 2, 2, 2, 12]
  overlattice_count: 122
  bad_reduction_primes: [2, 3]
  quadratic_character: 12
  genus_symbol: 'I_{5,1} (2: [1^-1]_3 2^4 [4^1]_7; 3: 1^5 3^-1)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 0
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10, O(L) generator 11, O(L) generator 12, O(L) generator 13, O(L) generator 14]
indefinite:
  isotropic: true
morphisms:
- target: 5IDT
  name: O(L) generator 1
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 1, -1, 1, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5IDT
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 1, -1, 1, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5IDT
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 1, -1, 1]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5IDT
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1, -1]
  scale: 1
- target: 5IDT
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, -1, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5IDT
  name: O(L) generator 6
  matrix:
  - [3, 0, 2, 2, -2, 2]
  - [-1, 1, -1, -1, 1, -1]
  - [-2, 0, -1, -2, 2, -2]
  - [-2, 0, -2, -1, 2, -2]
  - [-1, 0, -1, -1, 2, -1]
  - [-1, 0, -1, -1, 1, 0]
  scale: 1
- target: 5IDT
  name: O(L) generator 7
  matrix:
  - [19, 30, 0, 0, -6, 6]
  - [-12, -19, 0, 0, 4, -4]
  - [-9, -15, 1, 0, 3, -3]
  - [-6, -10, 0, 1, 2, -2]
  - [-3, -5, 0, 0, 2, -1]
  - [-3, -5, 0, 0, 1, 0]
  scale: 1
- target: 5IDT
  name: O(L) generator 8
  matrix:
  - [13, 18, 0, 6, -6, 0]
  - [-8, -11, 0, -4, 4, 0]
  - [-7, -10, 1, -4, 3, 0]
  - [-6, -8, 0, -3, 2, 0]
  - [-2, -2, 0, -2, 1, 0]
  - [-1, -1, 0, -1, 0, 1]
  scale: 1
- target: 5IDT
  name: O(L) generator 9
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5IDT
  name: O(L) generator 10
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 0, 0, 0, -1]
  - [0, 1, 0, 0, 0, -1]
  - [0, 0, 1, 0, 0, -1]
  - [0, 0, 0, 1, 0, -1]
  - [0, 0, 0, 0, 1, -1]
  scale: 1
- target: 5IDT
  name: O(L) generator 11
  matrix:
  - [5, 8, 0, 0, -2, 0]
  - [-3, -5, 0, 0, 1, 0]
  - [-3, -5, 0, 0, 1, 1]
  - [-3, -5, 0, 0, 2, 0]
  - [-2, -3, -1, 1, 1, 0]
  - [-1, -2, 0, 1, 0, 0]
  scale: 1
- target: 5IDT
  name: O(L) generator 12
  matrix:
  - [5, 6, 2, -2, 2, 0]
  - [0, 0, 0, 1, -1, 0]
  - [-3, -4, -1, 2, -2, 0]
  - [-2, -3, 0, 1, -2, 1]
  - [-1, -2, 1, 0, -1, 0]
  - [-1, -1, 0, 0, -1, 0]
  scale: 1
- target: 5IDT
  name: O(L) generator 13
  matrix:
  - [7, 6, 4, 0, 2, -2]
  - [-4, -4, -2, 0, -1, 1]
  - [-3, -3, -2, 1, -1, 0]
  - [-4, -3, -3, 1, -2, 1]
  - [-3, -2, -2, 0, -1, 0]
  - [-2, -1, -2, 0, 0, 0]
  scale: 1
- target: 5IDT
  name: O(L) generator 14
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
related:
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3IFD.
- tag: 3IFD
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3IFD.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 3IFD.
