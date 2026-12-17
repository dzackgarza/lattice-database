---
tag: 5IDV
name: Constructed lattice 5IDV
latex: L_{\mathrm{5IDV}}
certifications:
  derive: 3433b3cb0bbfa57c8e822f2f7b96f1351a635f665f87c52b2c29b6ea82fbf113
  form.integer_valued: fe938edce5d194135e5c3ac47653d7cb6959cc99febecb5139f6b47954670fe6
  integral.elementary_primes: 072c67b84dd76c006b7868b6d89464961fb1600ca3f35596b844d10cee246304
  integral.genus_symbol: 2594f2a7ceca167f63310abea8f7f7203bf877ef3c00872ff1077fa7f3f5a69a
  integral.genus_class_count: 0d0b2c2559722c1112d04df4c6eae562c84713c7c323a6e40d80f8085f1ff153
  integral.overlattice_count: 4b4afc01c8b81ec1076f794bb14d1154065095a6ef3d23a41ed461989876b7c2
  integral.spinor_genus_count: 1208302f58d26d96ea6008940961cf3f80e93d0e6aeb3ce9fd7ecaf789d755eb
  integral.spinor_genera: bfd6790fb89ce08cdcd975d35ca5dcdc6f4048f6975aadfeb0580dfc397913cc
  integral.hyperbolic_index: 91f3a92adab6f82068688184784dfc7de871d30c1f51c4a9818134190a771c9f
  automorphisms.automorphism_group_order: cef7f770531ab9b4a4d8dcfd093ae0f528b8fea01f2f7c436b7a3327cb9e1cd6
  automorphisms.automorphism_group_generator_morphisms: a63ce45de867b2b393fc791a77a884d852988476da65e9ff035b9bd5d1b83db9
rank: 6
gram_tensor:
- [-1, 0, 0, 0, 0, 0]
- [0, 2, -1, 0, 0, 0]
- [0, -1, 2, -1, 0, 0]
- [0, 0, -1, 2, -1, -1]
- [0, 0, 0, -1, 2, 0]
- [0, 0, 0, -1, 0, 2]
signature: [5, 1]
determinant: -4
definiteness: indefinite
dual_gram_tensor:
- [-1, 0, 0, 0, 0, 0]
- [0, 1, 1, 1, 1/2, 1/2]
- [0, 1, 2, 2, 1, 1]
- [0, 1, 2, 3, 3/2, 3/2]
- [0, 1/2, 1, 3/2, 5/4, 3/4]
- [0, 1/2, 1, 3/2, 3/4, 5/4]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 8
  discriminant_group: [4]
  overlattice_count: 2
  bad_reduction_primes: [2]
  quadratic_character: 1
  genus_symbol: 'I_{5,1} (2: [1^5]_3 [4^1]_1)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 1
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8]
indefinite:
  isotropic: true
morphisms:
- target: 5IDV
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 5IDV
  name: O(L) generator 2
  matrix:
  - [5, -2, 2, 4, -6, -2]
  - [0, 1, 0, 0, 0, 0]
  - [-2, 1, 0, -2, 3, 1]
  - [-2, 1, -1, -1, 3, 1]
  - [2, -1, 1, 2, -2, -1]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5IDV
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, -1, 0, 0]
  - [0, -1, 2, -1, 0, 0]
  - [0, -2, 2, -1, 0, 0]
  - [0, -1, 1, -1, 1, 0]
  - [0, -1, 1, -1, 0, 1]
  scale: 1
- target: 5IDV
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 1, 0, -1]
  scale: 1
- target: 5IDV
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 2, -1, 0, 0]
  - [0, 0, 1, -1, 1, 0]
  - [0, 0, 1, -1, 0, 1]
  scale: 1
- target: 5IDV
  name: O(L) generator 6
  matrix:
  - [3, 0, 0, 2, -4, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [2, 0, 0, 2, -3, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5IDV
  name: O(L) generator 7
  matrix:
  - [17, -16, 12, 8, -16, 0]
  - [4, -3, 3, 2, -4, 0]
  - [-8, 8, -5, -4, 8, 0]
  - [-8, 8, -6, -3, 8, 0]
  - [4, -4, 3, 2, -3, 0]
  - [-4, 4, -3, -2, 4, 1]
  scale: 1
- target: 5IDV
  name: O(L) generator 8
  matrix:
  - [9, -8, 0, 8, -8, 0]
  - [4, -3, 0, 4, -4, 0]
  - [0, 0, 1, 0, 0, 0]
  - [-4, 4, 0, -3, 4, 0]
  - [2, -2, 0, 2, -1, 0]
  - [-2, 2, 0, -2, 2, 1]
  scale: 1
related:
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 3ICW, 0051.
- tag: '0051'
  relation: This presentation is obtained by orthogonal sum of 3ICW, 0051.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 0051.
