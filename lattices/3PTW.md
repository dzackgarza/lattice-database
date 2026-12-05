---
tag: 3PTW
name: Constructed lattice 3PTW
latex: L_{\mathrm{3PTW}}
certifications:
  derive: 73d568f5d7467cecf5542800e6044868a61167d57092246ecf26f1a089280b97
  form.integer_valued: 5e7768e5c91e1a44e6db167369fcbd1a7e526d3b46166bfbcca251f194eb0079
  integral.elementary_primes: b4e21737ab20caceb1ba47006c7203611528c6ce8b5f6ad334b13250475a7481
  integral.genus_symbol: 21a17bf76eb4e7abb7ca10db721194df5e717c64b8485112486fb7fe4740f7c4
  integral.genus_class_count: b0c5ca65c3ced37f3a10269377ffaa0f5028d5fd5c88fb8395ac8a9508c670bb
  integral.overlattice_count: 4af8c5b4d0c162758e058b35677ea61aa4e4230b5f18b5438da64e0422576e0f
  integral.spinor_genus_count: 987f0a6739dd9d181b9b60ae897cc96ed763b1168eeef9e92821ef6733ce00da
  integral.spinor_genera: a56f61954b000c6f64502de5543422ddcfac6e5d31768770dfb321767ba664a2
  automorphisms.automorphism_group_order: c5ebe57a02604fc0c7d0e821691c593918b94cbdadce673afa209719529c6768
  automorphisms.automorphism_group_generator_morphisms: 0151b03af364d06a398fa41c95fd8b5d06eb3533a018b5ddd440d81e6ffe194e
  integral.primitive_orbits: 3256b3559b9faa2e157242e4555ef8153074881d4969a0aa9b235f5cb64003bb
  integral.modular_scale: 12685fa097b40e0a627047ea3c911682e40310a24a617af4f31b0d23ff1b5022
  integral.anisotropic_primes: 880ba93d26e6a5891b1e4241612bf0ec16fbce8010ffe805a10494dda09467e4
  integral.local_representations: d5d52224f3e34edac6366f0f24e09e5921a98d27ff7aacde2c69c51a5ce5aada
  integral.local_densities: dad32de3c60542e6f0c563081d2a8277843ef7b8f1b1ae1703cb241ec7771d21
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, -1, 0, 0]
- [0, 0, 0, -1, 0]
- [0, 0, 0, 0, 2]
signature: [3, 2]
determinant: 2
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, -1, 0, 0]
- [0, 0, 0, -1, 0]
- [0, 0, 0, 0, 1/2]
form:
  integer_valued: true
integral:
  elementary_primes: [2]
  parity: odd
  level: 4
  modular_scale: false
  discriminant_group: [2]
  overlattice_count: 1
  bad_reduction_primes: [2]
  genus_symbol: 'I_{3,2} (2: [1^4 2^1]_1)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  primitive_orbits:
    O:
      constant: 2
      z: []
      w: []
    O+:
      constant: 2
      z: []
      w: []
    SO:
      constant: 2
      z: []
      w: []
    SO+:
      constant: 2
      z: []
      w: []
    Otilde:
      constant: 2
      z: []
      w: []
    Otilde+:
      constant: 2
      z: []
      w: []
    SOtilde:
      constant: 2
      z: []
      w: []
    SOtilde+:
      constant: 2
      z: []
      w: []
  anisotropic_primes: []
  local_representations: []
  local_densities:
  - prime: 2
    densities: [1, 19/16, 1, 7/8, 1, 7/8, 1, 147/128]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10, O(L) generator 11, O(L) generator 12, O(L) generator 13, O(L) generator 14, O(L) generator 15, O(L) generator 16, O(L) generator 17, O(L) generator 18, O(L) generator 19, O(L) generator 20, O(L) generator 21, O(L) generator 22, O(L) generator 23, O(L) generator 24, O(L) generator 25, O(L) generator 26, O(L) generator 27, O(L) generator 28, O(L) generator 29, O(L) generator 30, O(L) generator 31, O(L) generator 32, O(L) generator 33, O(L) generator 34, O(L) generator 35, O(L) generator 36]
indefinite:
  isotropic: true
morphisms:
- target: 3PTW
  name: O(L) generator 1
  matrix:
  - [0, 1, 0, 0, 0]
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3PTW
  name: O(L) generator 2
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 3PTW
  name: O(L) generator 3
  matrix:
  - [1, 1, 1, 0, 0]
  - [-1, 1, 0, 1, 0]
  - [1, 0, 1, -1, 0]
  - [0, 1, 1, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3PTW
  name: O(L) generator 4
  matrix:
  - [-1, 1, -1, 0, 0]
  - [1, 1, 0, -1, 0]
  - [1, 0, 1, -1, 0]
  - [0, 1, -1, -1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3PTW
  name: O(L) generator 5
  matrix:
  - [0, 0, 0, 1, 2]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [-1, 0, 0, 2, 2]
  - [-1, 0, 0, 1, 1]
  scale: 1
- target: 3PTW
  name: O(L) generator 6
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3PTW
  name: O(L) generator 7
  matrix:
  - [0, 1, 0, 0, 0]
  - [1, 0, 0, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3PTW
  name: O(L) generator 8
  matrix:
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, -2]
  - [0, 0, 0, -1, 0]
  - [1, 0, 2, 0, -2]
  - [-1, 0, -1, 0, 1]
  scale: 1
- target: 3PTW
  name: O(L) generator 9
  matrix:
  - [1, -1, 0, 1, 0]
  - [-1, -1, -1, 0, 0]
  - [0, 1, 1, -1, 0]
  - [-1, 0, -1, -1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3PTW
  name: O(L) generator 10
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 2]
  - [0, 1, 2, 0, -2]
  - [0, 0, 0, 1, 0]
  - [0, -1, -1, 0, 1]
  scale: 1
- target: 3PTW
  name: O(L) generator 11
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3PTW
  name: O(L) generator 12
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3PTW
  name: O(L) generator 13
  matrix:
  - [0, 1, 0, 0, 0]
  - [-1, 0, 0, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 3PTW
  name: O(L) generator 14
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 3PTW
  name: O(L) generator 15
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 0, 1, 0, -2]
  - [0, -1, 2, 0, -2]
  - [0, 0, 0, -1, 0]
  - [0, -1, 1, 0, -1]
  scale: 1
- target: 3PTW
  name: O(L) generator 16
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3PTW
  name: O(L) generator 17
  matrix:
  - [0, 1, 0, 0, 0]
  - [-1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 3PTW
  name: O(L) generator 18
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 3PTW
  name: O(L) generator 19
  matrix:
  - [0, 1, 0, 0, 0]
  - [1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 3PTW
  name: O(L) generator 20
  matrix:
  - [-1, -1, 0, -1, 0]
  - [-1, 1, 1, 0, 0]
  - [0, -1, -1, -1, 0]
  - [1, 0, -1, 1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 3PTW
  name: O(L) generator 21
  matrix:
  - [0, 0, 0, -1, 2]
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, -2, 2]
  - [0, 0, 1, 0, 0]
  - [0, -1, 0, -1, 1]
  scale: 1
- target: 3PTW
  name: O(L) generator 22
  matrix:
  - [-1, 1, -1, 0, 0]
  - [1, 1, 0, 1, 0]
  - [0, 1, -1, 1, 0]
  - [-1, 0, -1, -1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3PTW
  name: O(L) generator 23
  matrix:
  - [0, -1, 0, 0, 0]
  - [-1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 3PTW
  name: O(L) generator 24
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 0, -1, -2]
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 2, 2]
  - [0, -1, 0, -1, -1]
  scale: 1
- target: 3PTW
  name: O(L) generator 25
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 3PTW
  name: O(L) generator 26
  matrix:
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 2]
  - [0, 0, 0, -1, 0]
  - [1, 0, 2, 0, 2]
  - [1, 0, 1, 0, 1]
  scale: 1
- target: 3PTW
  name: O(L) generator 27
  matrix:
  - [-3, 0, 0, -4, -4]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [4, 0, 0, 5, 4]
  - [-2, 0, 0, -2, -1]
  scale: 1
- target: 3PTW
  name: O(L) generator 28
  matrix:
  - [0, -1, 0, 0, 0]
  - [-1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3PTW
  name: O(L) generator 29
  matrix:
  - [0, 1, 0, 0, 0]
  - [0, 0, 0, 1, -2]
  - [1, 0, 0, 2, -2]
  - [0, 0, -1, 0, 0]
  - [-1, 0, 0, -1, 1]
  scale: 1
- target: 3PTW
  name: O(L) generator 30
  matrix:
  - [-2, -1, -2, 0, 0]
  - [-1, -2, -2, 0, 0]
  - [-2, -2, -3, 0, 0]
  - [0, 0, 0, -3, -4]
  - [0, 0, 0, -2, -3]
  scale: 1
- target: 3PTW
  name: O(L) generator 31
  matrix:
  - [-1, -2, -2, 0, 0]
  - [-2, -1, -2, 0, 0]
  - [2, 2, 3, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3PTW
  name: O(L) generator 32
  matrix:
  - [0, 2, 2, 1, -2]
  - [-2, 1, 0, 2, 0]
  - [2, 0, 1, -2, 0]
  - [-1, 2, 2, 2, -2]
  - [1, 0, 0, -1, 1]
  scale: 1
- target: 3PTW
  name: O(L) generator 33
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -3, -4, 0, 4]
  - [0, 4, 5, 0, -4]
  - [0, 0, 0, 1, 0]
  - [0, 2, 2, 0, -1]
  scale: 1
- target: 3PTW
  name: O(L) generator 34
  matrix:
  - [0, 1, 0, 0, 0]
  - [1, 0, 0, 0, 0]
  - [0, 0, 3, 0, -4]
  - [0, 0, 0, 1, 0]
  - [0, 0, 2, 0, -3]
  scale: 1
- target: 3PTW
  name: O(L) generator 35
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 3, 2, 2, 0]
  - [0, -2, -1, -2, 0]
  - [0, -2, -2, -1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3PTW
  name: O(L) generator 36
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ICW, 0002.
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ICW, 0002.
- tag: '0002'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ICW, 0002.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ICW, 0002.
