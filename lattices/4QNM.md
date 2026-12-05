---
tag: 4QNM
name: Constructed lattice 4QNM
latex: L_{\mathrm{4QNM}}
certifications:
  derive: 66c08d795431eb43a95fb5a1c531f5dec5a283dae3f86e56919741f26e0a938b
  form.integer_valued: 5efdd217dd4972d0957ac94b323395d8cb0e4e1a2b1bd537e272de83faaebf2e
  integral.elementary_primes: 032577396543565807c27fa9a372f174581145900ec4f3abf46c9c4b4b8e310d
  integral.genus_symbol: a6a7fa2628bf5b39829b51de6bf388e2054cba6cc8112d388f6a8563d441eb39
  integral.genus_class_count: 3c90b24cacc56b321fa79353847678a664cfc56421d5549d8b2cef826dadb767
  integral.overlattice_count: bb8bda31c4905a5192009177aacf19adbe08ec9f81c967f3fb157a758d44e651
  integral.spinor_genus_count: 5868a09b6a7808d2e8a9996f89f48f510dfd19cabf01610c790fe3ecdf5ebfea
  integral.spinor_genera: 167eeb58c8b2e0bd9818da7992e47d7594535ed3b77fb293489031c58ef50e37
  integral.hyperbolic_index: c69f3b1ede3bec52a7d458cc21c8a3f55d5bc9a763bb41a116857d0839dae89a
  automorphisms.automorphism_group_order: f26f7edb8c16310d331f330e2cc62b8e8abe681921c916030dba5847d950c74d
  automorphisms.automorphism_group_generator_morphisms: 2cbda6cd43e636427b343f6c886611bf8dbf551350c45d57b3a338abbe5b4bf5
  integral.primitive_orbits: 9c333ce57e241ba8a63d8e5a861a8f67843b9b170d40293e483cdccdb06de242
  integral.modular_scale: a36b2e73a6f57637fd56b0a376c0876863d9d13bdae6a6420e9a42f7b26508ac
  integral.anisotropic_primes: cad163d1c9e13153070dac975eea89b4f2cafa72b3ec6059f1e8409887044116
  integral.local_representations: cc986cb26d01fef61ccadf3d24c61c4ae0843f3b0c55709045791cd06b3c7229
  integral.local_densities: 6a15f12ffb50b0530548e23427c8cd8563533820363ddb83c4968fd17462255f
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, -2, 3, 0, 0]
- [0, 3, -6, 0, 0]
- [0, 0, 0, -2, 3]
- [0, 0, 0, 3, -6]
signature: [1, 4]
determinant: 9
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, -2, -1, 0, 0]
- [0, -1, -2/3, 0, 0]
- [0, 0, 0, -2, -1]
- [0, 0, 0, -1, -2/3]
form:
  integer_valued: true
integral:
  elementary_primes: [3]
  parity: odd
  level: 6
  modular_scale: false
  discriminant_group: [3, 3]
  overlattice_count: 1
  bad_reduction_primes: [2, 3]
  genus_symbol: 'I_{1,4} (2: [1^5]_1; 3: 1^3 3^2)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 1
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
    SO+:
      constant: 1
      z: []
      w: []
    Otilde:
      constant: 1
      z: []
      w: []
    Otilde+:
      constant: 1
      z: []
      w: []
    SOtilde:
      constant: 1
      z: []
      w: []
    SOtilde+:
      constant: 1
      z: []
      w: []
  anisotropic_primes: []
  local_representations: []
  local_densities:
  - prime: 2
    densities: [11/8, 3/4, 3/4, 83/64, 9/8, 3/4, 3/4, 39/32]
  - prime: 3
    densities: [2/3, 4/3, 28/27, 2/3, 4/3, 28/27, 2/3, 4/3]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8]
indefinite:
  isotropic: true
morphisms:
- target: 4QNM
  name: O(L) generator 1
  matrix:
  - [13, 12, -18, -12, 24]
  - [-6, -5, 9, 6, -12]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [-4, -4, 6, 4, -7]
  scale: 1
- target: 4QNM
  name: O(L) generator 2
  matrix:
  - [3, 0, 0, -4, 6]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [2, 0, 0, -3, 6]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4QNM
  name: O(L) generator 3
  matrix:
  - [5, 0, 0, -6, 12]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [-2, 0, 0, 3, -5]
  scale: 1
- target: 4QNM
  name: O(L) generator 4
  matrix:
  - [7, 6, -6, -6, 12]
  - [-6, -5, 6, 6, -12]
  - [-2, -2, 3, 2, -4]
  - [0, 0, 0, 1, 0]
  - [-2, -2, 2, 2, -3]
  scale: 1
- target: 4QNM
  name: O(L) generator 5
  matrix:
  - [19, 12, -18, -24, 36]
  - [-6, -3, 6, 8, -12]
  - [0, 0, 1, 0, 0]
  - [12, 8, -12, -15, 24]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4QNM
  name: O(L) generator 6
  matrix:
  - [37, 30, -54, -36, 72]
  - [-6, -4, 9, 6, -12]
  - [6, 5, -8, -6, 12]
  - [0, 0, 0, 1, 0]
  - [-12, -10, 18, 12, -23]
  scale: 1
- target: 4QNM
  name: O(L) generator 7
  matrix:
  - [13, 12, -24, -12, 18]
  - [0, 1, 0, 0, 0]
  - [4, 4, -7, -4, 6]
  - [6, 6, -12, -5, 9]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4QNM
  name: O(L) generator 8
  matrix:
  - [33, 28, -48, -36, 60]
  - [-8, -6, 12, 9, -15]
  - [4, 4, -6, -4, 7]
  - [12, 9, -15, -14, 24]
  - [-4, -4, 7, 4, -6]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 3ID3, 3ID3.
- tag: 3ID3
  relation: This presentation is obtained by orthogonal sum of 0001, 3ID3, 3ID3.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 3ID3, 3ID3.
