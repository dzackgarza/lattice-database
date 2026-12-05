---
tag: 5GMV
name: Constructed lattice 5GMV
latex: L_{\mathrm{5GMV}}
certifications:
  derive: aefca6c4b3c7404511d3de729245fd5d6dae906d9ad3911161b781ba94fbd4d0
  form.integer_valued: a7832ffcec816ff12f8437015f39037d9150ca06f6eb9627246711084afcc5a6
  integral.elementary_primes: 300b57d577dccad45171268da829e6af9e74b1f41d71d3f5de4b78d5b7c16feb
  integral.genus_symbol: 1e6fe6699b619caadd850c6b1d9cd5f97545becf9542ddc1812b8e833db05e9f
  integral.genus_class_count: d0fe4d8ed4c118200171ffe1f2feaceb625ee7d25e286717dd4e9c415f60bc64
  integral.overlattice_count: 4bfd31ef677c1ebedf11f8f3f340f0099efc378bc27d59c0802e7513cdf3284e
  integral.spinor_genus_count: 833b167a21d6159d3410939fe9a45ae7c54a217433a218983a0f7f75712389a8
  integral.spinor_genera: f72fcacfc522b95ab6032bdf161b51c96af687fa2a4af0070792732123eb6ea8
  automorphisms.automorphism_group_order: 1b6adf87fb0ceefa19cabd2e49d687ad54f9390dafffd53c738b52f1c6e31cee
  automorphisms.automorphism_group_generator_morphisms: 29b116249b64a8ff3607cdfb7b63c07d4fbc05c0fb2bc1be0edd3b678f103661
  integral.modular_scale: 0db38f5eabcddd19c34f96d2892efa20d57e834706a615182d919b2f57a2a50b
  integral.anisotropic_primes: ca4cff7ae68d63c66575768d67a6f3d8940e756a16b495887e6e034d887c22da
  integral.local_representations: d81d504ee1417880580052512e573dae0cc7173924739a56fbd11c351eafa853
  integral.local_densities: 7d99c58b9a9ac6d69bcc8ed3772fd6b6b3470b888eb87d4836066585f494d4a2
rank: 5
gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, -2, 1, 0, 0]
- [0, 1, -2, 0, 0]
- [0, 0, 0, 2, -3]
- [0, 0, 0, -3, 6]
signature: [2, 3]
determinant: -9
definiteness: indefinite
dual_gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, -2/3, -1/3, 0, 0]
- [0, -1/3, -2/3, 0, 0]
- [0, 0, 0, 2, 1]
- [0, 0, 0, 1, 2/3]
form:
  integer_valued: true
integral:
  elementary_primes: [3]
  parity: odd
  level: 6
  modular_scale: false
  discriminant_group: [3, 3]
  overlattice_count: 3
  bad_reduction_primes: [2, 3]
  genus_symbol: 'I_{2,3} (2: [1^5]_7; 3: 1^3 3^-2)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  anisotropic_primes: []
  local_representations: []
  local_densities:
  - prime: 2
    densities: [3/4, 3/4, 9/8, 39/32, 3/4, 3/4, 11/8, 39/32]
  - prime: 3
    densities: [2/3, 4/3, 26/27, 2/3, 4/3, 26/27, 2/3, 4/3]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10, O(L) generator 11, O(L) generator 12, O(L) generator 13, O(L) generator 14, O(L) generator 15, O(L) generator 16, O(L) generator 17, O(L) generator 18, O(L) generator 19, O(L) generator 20, O(L) generator 21, O(L) generator 22, O(L) generator 23, O(L) generator 24, O(L) generator 25, O(L) generator 26, O(L) generator 27, O(L) generator 28, O(L) generator 29, O(L) generator 30, O(L) generator 31, O(L) generator 32, O(L) generator 33, O(L) generator 34]
indefinite:
  isotropic: true
morphisms:
- target: 5GMV
  name: O(L) generator 1
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 2, -3]
  - [0, 0, 0, 1, -2]
  scale: 1
- target: 5GMV
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 5GMV
  name: O(L) generator 3
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5GMV
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 1, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5GMV
  name: O(L) generator 5
  matrix:
  - [1, 2, 2, -4, 6]
  - [0, -1, 1, 0, 0]
  - [-2, -2, -1, 4, -6]
  - [-4, -4, -4, 10, -15]
  - [-2, -2, -2, 5, -8]
  scale: 1
- target: 5GMV
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, -2, 1, 0]
  - [0, -2, 0, -1, 3]
  - [0, -3, 0, -2, 6]
  - [0, -1, -1, 0, 2]
  scale: 1
- target: 5GMV
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 2, 1, -3]
  - [0, 2, 0, 2, -3]
  - [0, 0, 3, 2, -6]
  - [0, -1, 2, 0, -2]
  scale: 1
- target: 5GMV
  name: O(L) generator 8
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 2, 0, 1, -3]
  - [0, 0, 2, 2, -3]
  - [0, -3, 3, 2, 0]
  - [0, -2, 1, 0, 2]
  scale: 1
- target: 5GMV
  name: O(L) generator 9
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 1, -1]
  scale: 1
- target: 5GMV
  name: O(L) generator 10
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 0, -1, 3]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5GMV
  name: O(L) generator 11
  matrix:
  - [-1, 2, 2, -4, 6]
  - [0, -1, 1, 0, 0]
  - [2, -2, -1, 4, -6]
  - [-2, 2, 2, -5, 6]
  - [-2, 2, 2, -5, 7]
  scale: 1
- target: 5GMV
  name: O(L) generator 12
  matrix:
  - [1, -2, -2, -4, 6]
  - [0, 1, -1, 0, 0]
  - [-2, 2, 1, 4, -6]
  - [-2, 2, 2, 5, -6]
  - [-2, 2, 2, 5, -7]
  scale: 1
- target: 5GMV
  name: O(L) generator 13
  matrix:
  - [-3, 0, 0, -4, 6]
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [2, 0, 0, 3, -3]
  - [2, 0, 0, 3, -4]
  scale: 1
- target: 5GMV
  name: O(L) generator 14
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 5GMV
  name: O(L) generator 15
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 0, 1, -3]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 5GMV
  name: O(L) generator 16
  matrix:
  - [-3, 0, 0, 4, -6]
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [4, 0, 0, -6, 9]
  - [2, 0, 0, -3, 5]
  scale: 1
- target: 5GMV
  name: O(L) generator 17
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, -1, 3]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5GMV
  name: O(L) generator 18
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -2, 0, -2, 3]
  - [0, 0, -2, -1, 0]
  - [0, 0, -3, -2, 0]
  - [0, 1, -2, 0, -2]
  scale: 1
- target: 5GMV
  name: O(L) generator 19
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 2, 2, -3]
  - [0, 2, 0, 1, 0]
  - [0, -3, 3, 2, -6]
  - [0, -2, 1, 0, -2]
  scale: 1
- target: 5GMV
  name: O(L) generator 20
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5GMV
  name: O(L) generator 21
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, -1, 1, 0, 0]
  - [0, 0, 0, 1, -3]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 5GMV
  name: O(L) generator 22
  matrix:
  - [-1, -2, -2, -4, 6]
  - [0, 2, 0, 2, -3]
  - [-2, -2, 0, -3, 3]
  - [-4, -7, -1, -10, 12]
  - [-2, -4, -1, -6, 8]
  scale: 1
- target: 5GMV
  name: O(L) generator 23
  matrix:
  - [-1, 2, 2, -4, 6]
  - [0, -1, 1, 0, 0]
  - [2, 1, 2, -2, 0]
  - [4, 2, 2, -2, -3]
  - [2, 2, 2, -3, 1]
  scale: 1
- target: 5GMV
  name: O(L) generator 24
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 0, 2, -1, 3]
  - [0, 2, 0, 1, 0]
  - [0, 0, -3, 2, -6]
  - [0, -1, -1, 0, -2]
  scale: 1
- target: 5GMV
  name: O(L) generator 25
  matrix:
  - [-1, -2, -2, -4, 6]
  - [2, 2, 0, 3, -6]
  - [0, -2, 0, -2, 3]
  - [4, 7, 1, 10, -18]
  - [2, 4, 1, 6, -10]
  scale: 1
- target: 5GMV
  name: O(L) generator 26
  matrix:
  - [1, 2, 2, -4, 6]
  - [0, 1, -1, 0, 0]
  - [-2, 2, 1, -2, 0]
  - [2, -4, -4, 7, -6]
  - [2, -2, -2, 3, -1]
  scale: 1
- target: 5GMV
  name: O(L) generator 27
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 1, -1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5GMV
  name: O(L) generator 28
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5GMV
  name: O(L) generator 29
  matrix:
  - [-3, 0, 0, -2, 6]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [-2, 0, 0, 0, 3]
  - [-2, 0, 0, -1, 4]
  scale: 1
- target: 5GMV
  name: O(L) generator 30
  matrix:
  - [3, 0, 0, 4, -6]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [4, 0, 0, 6, -9]
  - [2, 0, 0, 3, -4]
  scale: 1
- target: 5GMV
  name: O(L) generator 31
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -2, 3]
  - [0, 0, 0, -1, 2]
  scale: 1
- target: 5GMV
  name: O(L) generator 32
  matrix:
  - [-1, 2, 2, -4, 6]
  - [-2, 1, 2, -4, 6]
  - [0, -1, 1, 0, 0]
  - [-4, 4, 4, -10, 15]
  - [-2, 2, 2, -5, 8]
  scale: 1
- target: 5GMV
  name: O(L) generator 33
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5GMV
  name: O(L) generator 34
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 2, 2, -3]
  - [0, 2, 0, 1, 0]
  - [0, 3, -3, -2, 6]
  - [0, 1, -2, -2, 4]
  scale: 1
related:
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ID0, 3ID4.
- tag: 3ID0
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ID0, 3ID4.
- tag: 3ID4
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ID0, 3ID4.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 3ID0, 3ID4.
