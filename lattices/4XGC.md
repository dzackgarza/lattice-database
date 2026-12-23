---
tag: 4XGC
name: Constructed lattice 4XGC
latex: L_{\mathrm{4XGC}}
certifications:
  derive: 33acc822f7ed4d850a60ee3a4d4c01e0d5152524069fe42421ca7ac782b62956
  form.integer_valued: 306c4b39d517e6c8f623a34d38c7da0c261659a976c4da0304394b7b606fdabb
  integral.elementary_primes: fb5d61d6b1cf736042a91de725e17c00c779a9fbb964dd1978dd46ab29bc57ee
  integral.genus_symbol: 9626387071d96525f2c7212bbafd0a4c684a1bda7600da7d03981bdf247fc373
  integral.genus_class_count: 75efeefebe3ee9de6c7c59e69e8eeb8ef1d5ad568d2730392ded7f05bf6e9e3f
  integral.overlattice_count: 850f25634d058c1793cf28f2341153911fc8c3aaa878aaa581b168d1ff2af51b
  integral.spinor_genus_count: 62018d9cc3034eed5557f13767acaa661b9732c4a828e7a99ab5869177f00663
  integral.spinor_genera: 4b11c533ad4ff8f46b7bba70e8d92c19fa590cb5bd4e2b6aadbcd7f90860199a
  integral.hyperbolic_index: c160ea36d2449fd53dea4adcbf08f3c9219a698e907aad7063b75b1e23a7d705
  automorphisms.automorphism_group_order: 10e76f9722a47515d993584366cf87b13b7062306fc21fa9377933029320b3cf
  automorphisms.automorphism_group_generator_morphisms: 09f5b2ea48de897d3ea62e8abce3234011c2eb1d6f2a0d15419d7577c63e61c3
rank: 6
gram_tensor:
- [-1, 0, 0, 0, 0, 0]
- [0, -1, 0, 0, 0, 0]
- [0, 0, 2, 0, 0, 0]
- [0, 0, 0, -2, 0, 0]
- [0, 0, 0, 0, -2, 3]
- [0, 0, 0, 0, 3, -6]
signature: [1, 5]
determinant: -12
definiteness: indefinite
dual_gram_tensor:
- [-1, 0, 0, 0, 0, 0]
- [0, -1, 0, 0, 0, 0]
- [0, 0, 1/2, 0, 0, 0]
- [0, 0, 0, -1/2, 0, 0]
- [0, 0, 0, 0, -2, -1]
- [0, 0, 0, 0, -1, -2/3]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 12
  discriminant_group: [2, 6]
  overlattice_count: 2
  bad_reduction_primes: [2, 3]
  quadratic_character: 12
  genus_symbol: 'I_{1,5} (2: [1^-4 2^2]_6; 3: 1^-5 3^1)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 1
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10]
indefinite:
  isotropic: true
morphisms:
- target: 4XGC
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 4XGC
  name: O(L) generator 2
  matrix:
  - [-1, 0, -2, -2, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [1, 0, 2, 1, 0, 0]
  - [-1, 0, -1, 0, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4XGC
  name: O(L) generator 3
  matrix:
  - [0, -1, -2, 0, -2, 3]
  - [-1, 0, -2, 0, -2, 3]
  - [1, 1, 3, 0, 2, -3]
  - [0, 0, 0, 1, 0, 0]
  - [-1, -1, -2, 0, -1, 3]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4XGC
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 2, -3]
  - [0, 0, 0, 0, 1, -2]
  scale: 1
- target: 4XGC
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, -3]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 4XGC
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4XGC
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 3, 2, 2, -3]
  - [0, 0, -2, -1, -2, 3]
  - [0, 0, -2, -2, -1, 3]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4XGC
  name: O(L) generator 8
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 7, 0, 6, -6]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, -12, 0, -11, 12]
  - [0, 0, -4, 0, -4, 5]
  scale: 1
- target: 4XGC
  name: O(L) generator 9
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4XGC
  name: O(L) generator 10
  matrix:
  - [0, 1, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
related:
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICW, 0002, 3ICX, 3ID3.
- tag: '0002'
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICW, 0002, 3ICX, 3ID3.
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICW, 0002, 3ICX, 3ID3.
- tag: 3ID3
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICW, 0002, 3ICX, 3ID3.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 3ICW, 0002, 3ICX, 3ID3.
