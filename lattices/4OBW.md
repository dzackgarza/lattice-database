---
tag: 4OBW
name: Constructed lattice 4OBW
latex: L_{\mathrm{4OBW}}
certifications:
  derive: b89c868a3030bddd02e89b33b3c6892ae882d77e2755e2520bd37519d64fd323
  form.integer_valued: 0a095cc0093e2505c2ec54b5f5fc014c4fb4231b33b5ed0248450b80c5335228
  integral.elementary_primes: 5e036ab0eed11ce66246aa901eabe0a5f824e9528c1b5f223b7be770a08b6e70
  integral.genus_symbol: 81dbe2614e9012088412eadb89b2c47b22ebb7de9d71afa4456132d40614cacf
  integral.genus_class_count: db52d07807cc272c1c85822797c7b92177263587eff9902a210ae0a508f36c14
  integral.overlattice_count: 2b22cef5b8617552b638a583b307ce81c6acbf7ff88507273a07a4e09e1e6b08
  integral.spinor_genus_count: 5d227d720efc0207cfbc9273e12d6125a9e2104c84b524f0a838d3a6b623de77
  integral.spinor_genera: a635c04639d2106dabdaf7862b71e8f5de629804a0baa44b9776f8c54c76b298
  integral.hyperbolic_index: 34ef6710949538eba177e0db65d90aeb8c60bebc98db65e32a6359aadcced718
  automorphisms.automorphism_group_order: 481afc99846ebf2ea13aa039590f08e8cfb15d960994aff14f9498fa957870d1
  automorphisms.automorphism_group_generator_morphisms: ddf3b61aa896829213742a19f586930a936971b6cd4b946e7f12a8d3b13ef2d5
  integral.primitive_orbits: 46b5dc4310d87c70d9fb3131e1b35f45824b8825732d4b90ebb76ab16b0c788e
  integral.modular_scale: f1c513e2253a4c0902515b372d47466e371bc4caf6cc12d951d52de01fcda852
  integral.anisotropic_primes: cd018e57679c8a7e742454241304cac52a90bbdc3e1d5705588e979ad9862ede
  integral.local_representations: 1733ab9252dac70c78ae2a77560e1f7ab31ac0884c36f9782938ea5bc4b9014d
  integral.local_densities: bd48308a1608a7ab4eb0c7c36f029a8bf657766a3765881db50039221fd1210a
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 0, 2, 0, 0]
- [0, 2, 0, 0, 0]
- [0, 0, 0, 0, -2]
- [0, 0, 0, -2, 0]
signature: [3, 2]
determinant: 16
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 0, 1/2, 0, 0]
- [0, 1/2, 0, 0, 0]
- [0, 0, 0, 0, -1/2]
- [0, 0, 0, -1/2, 0]
form:
  integer_valued: true
integral:
  elementary_primes: [2]
  parity: odd
  level: 2
  modular_scale: false
  discriminant_group: [2, 2, 2, 2]
  overlattice_count: 31
  bad_reduction_primes: [2]
  genus_symbol: 'I_{3,2} (2: [1^1]_1 2^4)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 0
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
      constant: 15
      z: []
      w: []
    Otilde+:
      constant: 15
      z: []
      w: []
    SOtilde:
      constant: 15
      z: []
      w: []
    SOtilde+:
      constant: 15
      z: []
      w: []
  anisotropic_primes: []
  local_representations:
  - prime: 2
    classes:
    - representative: 1
      least_valuation: 0
    - representative: 3
      least_valuation: 2
    - representative: 5
      least_valuation: 0
    - representative: 7
      least_valuation: 2
    - representative: 2
      least_valuation: 3
    - representative: 6
      least_valuation: 3
    - representative: 10
      least_valuation: 3
    - representative: 14
      least_valuation: 3
  local_densities:
  - prime: 2
    densities: [5/2, 0, 0, 35/16, 3/2, 0, 0, 15/8]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10, O(L) generator 11, O(L) generator 12, O(L) generator 13, O(L) generator 14, O(L) generator 15, O(L) generator 16, O(L) generator 17, O(L) generator 18, O(L) generator 19]
indefinite:
  isotropic: true
morphisms:
- target: 4OBW
  name: O(L) generator 1
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 4OBW
  name: O(L) generator 2
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4OBW
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 0, 0, 1]
  - [0, 0, 0, -1, 0]
  - [0, 0, 1, 0, 0]
  - [0, -1, 0, 0, 0]
  scale: 1
- target: 4OBW
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, -1]
  - [0, 0, 1, 0, 0]
  - [0, 0, -1, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4OBW
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, -1, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 1, 0, 1]
  scale: 1
- target: 4OBW
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, -1, 0]
  - [0, 0, 0, 1, 0]
  - [0, -1, 0, 0, 1]
  scale: 1
- target: 4OBW
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, -2]
  - [0, -2, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4OBW
  name: O(L) generator 8
  matrix:
  - [1, 0, 0, -2, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [-1, 0, 0, 1, 1]
  scale: 1
- target: 4OBW
  name: O(L) generator 9
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 4OBW
  name: O(L) generator 10
  matrix:
  - [1, 0, 0, 0, -4]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [-2, 0, 0, 1, 4]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4OBW
  name: O(L) generator 11
  matrix:
  - [1, 0, 2, 0, 0]
  - [-1, 1, -1, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4OBW
  name: O(L) generator 12
  matrix:
  - [1, 4, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [-2, -4, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4OBW
  name: O(L) generator 13
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, -1, 1, 1, -1]
  - [0, 1, 0, 0, 1]
  - [0, -1, 0, 1, 0]
  scale: 1
- target: 4OBW
  name: O(L) generator 14
  matrix:
  - [-1, 0, 0, -2, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [1, 0, 0, 1, 1]
  scale: 1
- target: 4OBW
  name: O(L) generator 15
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1]
  - [0, 0, 0, 1, 0]
  scale: 1
- target: 4OBW
  name: O(L) generator 16
  matrix:
  - [1, 2, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [-1, -1, 1, -1, 0]
  - [0, 0, 0, 1, 0]
  - [0, -1, 0, 0, 1]
  scale: 1
- target: 4OBW
  name: O(L) generator 17
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 1, 1, 1]
  - [0, 0, 1, 0, 0]
  - [0, 0, -1, -1, 0]
  - [0, 0, -1, 0, -1]
  scale: 1
- target: 4OBW
  name: O(L) generator 18
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4OBW
  name: O(L) generator 19
  matrix:
  - [-1, -4, 0, 0, -2]
  - [0, -2, -1, -2, -1]
  - [-1, 0, 1, 1, 1]
  - [0, 4, 1, 2, 2]
  - [1, 1, -1, -1, 0]
  scale: 1
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0013, 3ICZ.
