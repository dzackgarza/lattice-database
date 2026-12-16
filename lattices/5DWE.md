---
tag: 5DWE
name: Constructed lattice 5DWE
latex: L_{\mathrm{5DWE}}
certifications:
  derive: 01a23c7eb7b780024db3d1a86fc6a40d64f117e5e0001c0a5d77a984a618dee7
  form.integer_valued: 2eb3b8af60491e74110f32a36e087dc0ded45435472f7b34eb048ba1897ccaf7
  integral.elementary_primes: 1c5647297d3ac0a3ef72bcb0475713c28545ed2f2ce55ea9ac271b9264465329
  integral.genus_symbol: 8149255cf57bce0d52ad3f49fd19eee815945f108834a9fd8a6df7556779e245
  integral.genus_class_count: 6881ba39577ba85fdff8cf27aef192063a372aca1cfec92a18a72b8685fd2f5a
  integral.overlattice_count: 83beb025dc34d4ebe82713aa152f49e825293e2ced6a68edb19ef1c01a959927
  integral.spinor_genus_count: 35a9e9dd15fa0ce8a8fa04eda61e62f83d6471f55605bb85f58e268881fcba6c
  integral.spinor_genera: 298c7e7d389e48baddb8bf30d76db4637675ac331395d769002de1a2f3234f42
  integral.hyperbolic_index: 8c85b5c719cd9e01ad66f6cbfe149ce5094728f729bbbda987a89a4854e4448b
  automorphisms.automorphism_group_order: 7c599c85c7a61c28e52da146c105951cecacc9156774ad142f329e554a81ae20
  automorphisms.automorphism_group_generator_morphisms: 290c9bd1333e1bac00c3e3666ca5d71f06be44bff827c27a58ec913e58b7ed0b
  integral.primitive_orbits: 3be2262744024211350b95ff390232324996d912c0e068a832798d0ffbd395c9
  integral.modular_scale: 81aec8dc322252f01c60995496efcf539065d23cefe5e19ca7620cb71e0da397
  integral.anisotropic_primes: 92469880273a3c296025b88637dc3b0adb88c11d07ee52c1490589b0cdf6ba6e
  integral.local_representations: a7045a95b1405f46a80725b6a9daf0da13aa4c43cb99a839935adda866a89497
  integral.local_densities: c35b81c339f4786a99d9c284619f010bcd6b524655d8e826a3687f8a075652ad
rank: 5
gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, 0, 1, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, 0, 0, 2]
- [0, 0, 0, 2, 0]
signature: [2, 3]
determinant: -4
definiteness: indefinite
dual_gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, 0, 1, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, 0, 0, 1/2]
- [0, 0, 0, 1/2, 0]
form:
  integer_valued: true
integral:
  elementary_primes: [2]
  parity: odd
  level: 2
  modular_scale: false
  discriminant_group: [2, 2]
  overlattice_count: 4
  bad_reduction_primes: [2]
  genus_symbol: 'I_{2,3} (2: [1^3]_7 2^2)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 1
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
      constant: 4
      z: []
      w: []
    Otilde+:
      constant: 4
      z: []
      w: []
    SOtilde:
      constant: 4
      z: []
      w: []
    SOtilde+:
      constant: 4
      z: []
      w: []
  anisotropic_primes: []
  local_representations: []
  local_densities:
  - prime: 2
    densities: [1/2, 1/2, 5/4, 23/16, 1/2, 1/2, 7/4, 23/16]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10, O(L) generator 11, O(L) generator 12, O(L) generator 13, O(L) generator 14, O(L) generator 15, O(L) generator 16, O(L) generator 17, O(L) generator 18, O(L) generator 19, O(L) generator 20]
indefinite:
  isotropic: true
morphisms:
- target: 5DWE
  name: O(L) generator 1
  matrix:
  - [1, 0, 0, -4, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [2, 0, 0, -4, -1]
  scale: 1
- target: 5DWE
  name: O(L) generator 2
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 5DWE
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5DWE
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5DWE
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 2, 0]
  - [0, 0, 0, 1, 0]
  - [0, -1, 0, 0, 1]
  scale: 1
- target: 5DWE
  name: O(L) generator 6
  matrix:
  - [1, -2, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [-2, 2, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5DWE
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 2]
  - [0, -1, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5DWE
  name: O(L) generator 8
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 2, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, -1, 0, -1]
  scale: 1
- target: 5DWE
  name: O(L) generator 9
  matrix:
  - [1, 0, 2, 0, 0]
  - [-2, -1, -2, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 5DWE
  name: O(L) generator 10
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 2]
  - [0, 0, 1, 0, 0]
  - [0, 0, -1, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5DWE
  name: O(L) generator 11
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1]
  - [0, 0, 0, -1, 0]
  scale: 1
- target: 5DWE
  name: O(L) generator 12
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 5DWE
  name: O(L) generator 13
  matrix:
  - [1, 4, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [-4, 0, -1, 4, 4]
  - [0, 2, 0, 1, 0]
  - [0, 2, 0, 0, 1]
  scale: 1
- target: 5DWE
  name: O(L) generator 14
  matrix:
  - [1, 0, 0, 0, -4]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [-2, 0, 0, 1, 4]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5DWE
  name: O(L) generator 15
  matrix:
  - [1, 0, 2, 2, 0]
  - [2, 1, 2, -4, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [1, 0, 4, 1, 1]
  scale: 1
- target: 5DWE
  name: O(L) generator 16
  matrix:
  - [-1, -2, 0, 0, 2]
  - [0, 1, 0, 0, 0]
  - [2, 2, 1, 0, -2]
  - [-1, -1, 0, 1, 1]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5DWE
  name: O(L) generator 17
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5DWE
  name: O(L) generator 18
  matrix:
  - [-1, 0, 0, 6, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [-3, 0, 0, 9, 1]
  scale: 1
- target: 5DWE
  name: O(L) generator 19
  matrix:
  - [-1, 0, 6, 0, 6]
  - [-6, -3, -6, 8, 0]
  - [0, 0, -3, 0, -2]
  - [-3, -1, 0, 3, 3]
  - [0, 0, 4, 0, 3]
  scale: 1
- target: 5DWE
  name: O(L) generator 20
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
related:
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 3ICW, 0016, 0013.
- tag: '0016'
  relation: This presentation is obtained by orthogonal sum of 3ICW, 0016, 0013.
- tag: '0013'
  relation: This presentation is obtained by orthogonal sum of 3ICW, 0016, 0013.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 0016, 0013.
