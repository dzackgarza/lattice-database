---
tag: 3THL
name: Constructed lattice 3THL
latex: L_{\mathrm{3THL}}
certifications:
  derive: 9638ae745e8bbea03d2c738c2dba346a15c851f9be784f6499ef84d35cc430ff
  form.integer_valued: e3c71448e207681bd738727920bec95a3c690ffc1cf37396e7f2d66ce84d3df2
  integral.elementary_primes: 03c57f565ae771130b03360ce1d144f89cd0a7e0b20880d6ab8c766ad4449677
  integral.genus_symbol: 5b90b7581dd9b018151f9175fa40db52afdbc78b1275c7fe6c6196ec85b6ba62
  integral.genus_class_count: dfa1e254d137b2667b6f658c43ca9105cc3ac41bcf1d6925c69feb8999f7d66b
  integral.overlattice_count: e16611b0e20e09da389707a13a4e642a8a3a6934a2fce84086aba0096d6e63f3
  integral.spinor_genus_count: 7afd070417f2c99a04d46a79f80598f8c00ff42f73b9e694fe2603614884b972
  integral.spinor_genera: c89c8c9d66aa30eb206ce755b8fbcc0b7b852bc893b81d16df6db2bb772120be
  integral.hyperbolic_index: c0e55933b4b1a9cb8e52100b57c93bd26f29012bd06df0272bcc3ec913cc9af7
  automorphisms.automorphism_group_order: 4574840edefa18fdb931bfbd017b1c94df631a550d1f3cf3c55d802ab38e3948
  automorphisms.automorphism_group_generator_morphisms: 16ad2b748b14f24af14cf1461b94a02e59b314b833699e761d6e759573bf05c9
  integral.primitive_orbits: a7c05337565a72fea5ac69e08534b4f46bc0c28475f3cbacbc368d2227b644ee
  integral.modular_scale: 5049e45fcf255a161889a56b78c45018074c5fb41f9237100a0548a7f6942925
  integral.anisotropic_primes: 4d1773db3c9f94f4d2029954ec921d883e5926e84406d7f28e1c43cbb81d1d1e
  integral.local_representations: 4260b516243f9fb6014431b3946ad59021150a6a67d88145878376886230e2c5
  integral.local_densities: de9ce8d376d4302e78e271b6d1ed6c6cde4959b39a910d9ba4d557dc5192077b
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, -1, 0, 0]
- [0, 0, 0, 4, -6]
- [0, 0, 0, -6, 12]
signature: [4, 1]
determinant: -12
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, -1, 0, 0]
- [0, 0, 0, 1, 1/2]
- [0, 0, 0, 1/2, 1/3]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 6
  modular_scale: false
  discriminant_group: [2, 6]
  overlattice_count: 4
  bad_reduction_primes: [2, 3]
  genus_symbol: 'I_{4,1} (2: [1^-3]_5 2^2; 3: 1^-4 3^1)'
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
    densities: [5/4, 1/2, 1/2, 49/32, 7/4, 1/2, 1/2, 23/16]
  - prime: 3
    densities: [10/9, 10/9, 22/27, 10/9, 10/9, 20/27, 10/9, 10/9]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7]
indefinite:
  isotropic: true
morphisms:
- target: 3THL
  name: O(L) generator 1
  matrix:
  - [-1, 0, -2, -2, 0]
  - [0, 1, 0, 0, 0]
  - [2, 0, 3, 2, 0]
  - [-2, 0, -2, -1, 0]
  - [-1, 0, -1, -1, 1]
  scale: 1
- target: 3THL
  name: O(L) generator 2
  matrix:
  - [-1, -2, -2, 0, 0]
  - [-2, -1, -2, 0, 0]
  - [2, 2, 3, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3THL
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 1, -1]
  scale: 1
- target: 3THL
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, -1, 3]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3THL
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 7, 0, 12]
  - [0, 0, -6, 1, -12]
  - [0, 0, -4, 0, -7]
  scale: 1
- target: 3THL
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3THL
  name: O(L) generator 7
  matrix:
  - [0, 1, 0, 0, 0]
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ID6.
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ID6.
- tag: 3ID6
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ID6.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0001, 3ICW, 3ID6.
