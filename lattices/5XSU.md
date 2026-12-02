---
tag: 5XSU
name: Constructed lattice 5XSU
latex: L_{\mathrm{5XSU}}
certifications:
  derive: 89b782323a0aac12a49974b40d2809659663e0e1fcac0f089229122965f8ac07
  form.integer_valued: 90c298951ed058fbde3b29430fc3a1e0105e92295d7b6e637c06c8ce675679c4
  integral.elementary_primes: d3105168f1c8f793e00ed9a91598ee7aebe2e38481d8ff6089ff37985b4432a8
  integral.genus_symbol: 18876bc1edce9f7fe4fdb92fad684d2ade41d01bf052bfcbd28a394b539d4d20
  integral.genus_class_count: b62da42897383664d48a436eb6a76063cfce6f8c69a7d3eff799412015528fbc
  integral.overlattice_count: 91c3a5198b71aee04f8e45e5d9c66a41d34bcaed0a479071511bc2a7022685ec
  integral.spinor_genus_count: b573dd4c1381239adf74bd705030c79bd4c2bfc2c08d1ebe7eb4a9d0fdaef674
  integral.spinor_genera: 8c0e777a74498f6defd271f18efc38d1a05a3236b677d03a5cee8afbc97436fd
  integral.hyperbolic_index: fc4718008cf2e4027c1440c54bd8506e96c7c509af8b8c2c022ccae5e2190966
  automorphisms.automorphism_group_order: af2f2017cada792342a8653894b5b493b316ae10b04551135604ad43ebc3b404
  automorphisms.automorphism_group_generator_morphisms: 6add7a4b3b30acca9c047b756015dc0e32f665608899e99d22ea84417758f606
rank: 5
gram_tensor:
- [2, 0, 0, 0, 0]
- [0, -4, 6, 0, 0]
- [0, 6, -12, 0, 0]
- [0, 0, 0, -4, 6]
- [0, 0, 0, 6, -12]
signature: [1, 4]
determinant: 288
definiteness: indefinite
dual_gram_tensor:
- [1/2, 0, 0, 0, 0]
- [0, -1, -1/2, 0, 0]
- [0, -1/2, -1/3, 0, 0]
- [0, 0, 0, -1, -1/2]
- [0, 0, 0, -1/2, -1/3]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: even
  level: 12
  discriminant_group: [2, 2, 2, 6, 6]
  overlattice_count: 31
  bad_reduction_primes: [2, 3]
  genus_symbol: 'II_{1,4} (2: [2^5]_1; 3: 1^-3 3^2)'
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
- target: 5XSU
  name: O(L) generator 1
  matrix:
  - [13, 12, -18, -12, 24]
  - [-6, -5, 9, 6, -12]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [-4, -4, 6, 4, -7]
  scale: 1
- target: 5XSU
  name: O(L) generator 2
  matrix:
  - [3, 0, 0, -4, 6]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [2, 0, 0, -3, 6]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5XSU
  name: O(L) generator 3
  matrix:
  - [5, 0, 0, -6, 12]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [-2, 0, 0, 3, -5]
  scale: 1
- target: 5XSU
  name: O(L) generator 4
  matrix:
  - [7, 6, -6, -6, 12]
  - [-6, -5, 6, 6, -12]
  - [-2, -2, 3, 2, -4]
  - [0, 0, 0, 1, 0]
  - [-2, -2, 2, 2, -3]
  scale: 1
- target: 5XSU
  name: O(L) generator 5
  matrix:
  - [19, 12, -18, -24, 36]
  - [-6, -3, 6, 8, -12]
  - [0, 0, 1, 0, 0]
  - [12, 8, -12, -15, 24]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5XSU
  name: O(L) generator 6
  matrix:
  - [37, 30, -54, -36, 72]
  - [-6, -4, 9, 6, -12]
  - [6, 5, -8, -6, 12]
  - [0, 0, 0, 1, 0]
  - [-12, -10, 18, 12, -23]
  scale: 1
- target: 5XSU
  name: O(L) generator 7
  matrix:
  - [13, 12, -24, -12, 18]
  - [0, 1, 0, 0, 0]
  - [4, 4, -7, -4, 6]
  - [6, 6, -12, -5, 9]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5XSU
  name: O(L) generator 8
  matrix:
  - [33, 28, -48, -36, 60]
  - [-8, -6, 12, 9, -15]
  - [4, 4, -6, -4, 7]
  - [12, 9, -15, -14, 24]
  - [-4, -4, 7, 4, -6]
  scale: 1
related:
- tag: '0002'
  relation: This presentation is obtained by orthogonal sum of 0002, 3ID5, 3ID5.
- tag: 3ID5
  relation: This presentation is obtained by orthogonal sum of 0002, 3ID5, 3ID5.
---

The selected Gram tensor is obtained by orthogonal sum of 0002, 3ID5, 3ID5.
