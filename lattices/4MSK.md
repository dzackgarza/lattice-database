---
tag: 4MSK
name: Constructed lattice 4MSK
latex: L_{\mathrm{4MSK}}
certifications:
  derive: 22badd56a6f9779ee7d3d928f69c5749b95305109ad361e5e540f4f4d68665cc
  form.integer_valued: 315954acca3c8ae74ba63328b8c42b01270eab0ca98de0806e561609eff53ed0
  integral.elementary_primes: 32b43d5670a2fe00bf5e79fe89bfc2cc5663bb1179d54118e6e9bff8b60a3613
  integral.genus_symbol: 0c63c32b7b336c550e55abc18f97a148ed6a70fba0a7e9adc0ef09370ad1ae07
  integral.genus_class_count: cb58ac57c0d0d3b256a3e6415c128172f7e88884ab2dc2a95aa30d9b14884f5f
  integral.overlattice_count: 5fef002519555120178a42da1f75aac351555c7e1b16053d2ac5ef14761df4a9
  integral.spinor_genus_count: 6198aa42445ca1697f31ea234576666bf4b567609e621f32c19bb301750b06d8
  integral.spinor_genera: f9a142db068b5c667410bc16eb99f0086ce35bfa6f07e53c8718fd5846b6bc07
  integral.hyperbolic_index: a31a2b8742a247f87c20b0619d0d0bd29c15944979b418643c52079ad3510ddc
  automorphisms.automorphism_group_order: da1adab09f3ee838e12182cc72818b7a1e6e1bb2801e77785de4681b2a042279
  automorphisms.automorphism_group_generator_morphisms: 4bf722030d8b94ad7f000a4e779840e87a2178cc4651e2e195c724199353672d
  integral.primitive_orbits: fa3963e8b9762f1ca0e8dc200a8f806c61eb3bcd5b38b102eb4137b7100d563f
  integral.modular_scale: 0ada389c303cb1bcb1e372b41d07a4211e80720c46ed68d042a7d576ef36dc2b
  integral.anisotropic_primes: 1961bb65dd59df1da43c7b7f06a0de6db24b65d850a366e3e937167b4bcf8831
  integral.local_representations: 0988be673a2186671ca1aa07c65d9fe8c045c3aaec4861388ce056ad150ef384
  integral.local_densities: 98d848f0c7ef4d3ccdef00d1ea8c16dadc5f17626d2acb93339afeb53338f4c5
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 0, 1, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, 0, 0, -1]
- [0, 0, 0, -1, 0]
signature: [3, 2]
determinant: 1
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 0, 1, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, 0, 0, -1]
- [0, 0, 0, -1, 0]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 2
  modular_scale: 1
  discriminant_group: []
  overlattice_count: 1
  bad_reduction_primes: [2]
  genus_symbol: I_{3,2}
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 2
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
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10, O(L) generator 11, O(L) generator 12, O(L) generator 13, O(L) generator 14, O(L) generator 15, O(L) generator 16, O(L) generator 17, O(L) generator 18, O(L) generator 19]
indefinite:
  isotropic: true
morphisms:
- target: 4MSK
  name: O(L) generator 1
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 4MSK
  name: O(L) generator 2
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4MSK
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 0, 0, 1]
  - [0, 0, 0, -1, 0]
  - [0, 0, 1, 0, 0]
  - [0, -1, 0, 0, 0]
  scale: 1
- target: 4MSK
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, -1, 0]
  - [0, 0, 0, 1, 0]
  - [0, -1, 0, 0, 1]
  scale: 1
- target: 4MSK
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1]
  - [0, 0, 0, 1, 0]
  scale: 1
- target: 4MSK
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 0, -1]
  - [0, 0, 0, -1, 0]
  scale: 1
- target: 4MSK
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, -1]
  - [0, -1, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4MSK
  name: O(L) generator 8
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, -1]
  - [0, -1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  scale: 1
- target: 4MSK
  name: O(L) generator 9
  matrix:
  - [1, 0, 0, -2, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [-2, 0, 0, 2, 1]
  scale: 1
- target: 4MSK
  name: O(L) generator 10
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, -1]
  - [0, 0, 1, 0, 0]
  - [0, 0, -1, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4MSK
  name: O(L) generator 11
  matrix:
  - [1, 0, 0, 0, -2]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [-2, 0, 0, 1, 2]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4MSK
  name: O(L) generator 12
  matrix:
  - [1, 2, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [-2, -2, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4MSK
  name: O(L) generator 13
  matrix:
  - [1, 0, 2, 0, 0]
  - [-2, 1, -2, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4MSK
  name: O(L) generator 14
  matrix:
  - [-1, 0, 2, 0, 2]
  - [2, 1, -2, 0, -2]
  - [0, 0, 1, 0, 0]
  - [-2, 0, 2, 1, 2]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4MSK
  name: O(L) generator 15
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, -1, 1, 1, -1]
  - [0, 1, 0, 0, 1]
  - [0, -1, 0, 1, 0]
  scale: 1
- target: 4MSK
  name: O(L) generator 16
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, -1, -2, 0]
  - [0, -1, 0, -2, 0]
  - [0, 0, 0, 1, 0]
  - [0, 2, 2, 4, 1]
  scale: 1
- target: 4MSK
  name: O(L) generator 17
  matrix:
  - [-1, 0, 0, 0, -2]
  - [0, 0, 1, 0, 2]
  - [0, 1, 0, 0, -2]
  - [0, 0, 0, 0, 1]
  - [2, 2, -2, 1, -2]
  scale: 1
- target: 4MSK
  name: O(L) generator 18
  matrix:
  - [1, 2, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [2, 1, -1, -1, -1]
  - [0, 1, 0, 0, 1]
  - [0, 1, 0, 1, 0]
  scale: 1
- target: 4MSK
  name: O(L) generator 19
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 0016, 3ICY.
- tag: '0016'
  relation: This presentation is obtained by orthogonal sum of 0001, 0016, 3ICY.
- tag: 3ICY
  relation: This presentation is obtained by orthogonal sum of 0001, 0016, 3ICY.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0016, 3ICY.
