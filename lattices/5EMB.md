---
tag: 5EMB
name: Constructed lattice 5EMB
latex: L_{\mathrm{5EMB}}
certifications:
  derive: 8ad696155285ae8b0c5e606161123ae6df171fd4a88d7e1341e73841c2211e03
  form.integer_valued: 49f14e60278dac35225da54242b3efb483df09850398cb03c9104472de03a166
  integral.elementary_primes: 5060165f82aaf4aa06cac82fa15da4eca0e8244864ff313a00ede51901edba13
  integral.genus_symbol: 847d4f3243178ce4eadc91903ae23d7ff17caac698b61eeef1cc21fb6ca8b01b
  integral.genus_class_count: 3b68e037b2f81577466fcc196bfd9c1956c55c78952fcef0eccc41a6f4088c00
  integral.overlattice_count: b3db1e749b834fc47baa5316d62290a0b3ad415fef0e813ab3875e4039ed6557
  integral.spinor_genus_count: 6eb9da618ead8524797c689790e43f9ed65c18c98476f502bba699b1998af86b
  integral.spinor_genera: ceb723f860215cc24512cf5491242043802722421f50d728cd8a48d8523dbc64
  integral.hyperbolic_index: 3340cc24dacca033224f4c2c754ba6c6b662a1519af8e8d509213d8dc65767b8
  automorphisms.automorphism_group_order: 99a65c2f714cbda1566adb904e01c56f382a8466dc85cfb05071e86b9a79a4ce
  automorphisms.automorphism_group_generator_morphisms: 920fe9f644058f571cbb16ae40a464fc4f30ad270f340b31ad2743c30501d334
rank: 5
gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, 0, -1, 0, 0]
- [0, -1, 0, 0, 0]
- [0, 0, 0, 0, 2]
- [0, 0, 0, 2, 0]
signature: [2, 3]
determinant: -4
definiteness: indefinite
dual_gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, 0, -1, 0, 0]
- [0, -1, 0, 0, 0]
- [0, 0, 0, 0, 1/2]
- [0, 0, 0, 1/2, 0]
form:
  integer_valued: true
integral:
  elementary_primes: [2]
  parity: odd
  level: 2
  discriminant_group: [2, 2]
  overlattice_count: 4
  bad_reduction_primes: [2]
  genus_symbol: 'I_{2,3} (2: [1^3]_7 2^2)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 1
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10, O(L) generator 11, O(L) generator 12, O(L) generator 13, O(L) generator 14, O(L) generator 15, O(L) generator 16, O(L) generator 17, O(L) generator 18, O(L) generator 19]
indefinite:
  isotropic: true
morphisms:
- target: 5EMB
  name: O(L) generator 1
  matrix:
  - [1, 0, 0, -4, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [2, 0, 0, -4, -1]
  scale: 1
- target: 5EMB
  name: O(L) generator 2
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 5EMB
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5EMB
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5EMB
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, -2, 0]
  - [0, 0, 0, 1, 0]
  - [0, -1, 0, 0, 1]
  scale: 1
- target: 5EMB
  name: O(L) generator 6
  matrix:
  - [1, 2, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [-2, -2, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5EMB
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, -2]
  - [0, -1, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5EMB
  name: O(L) generator 8
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, -2, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, -1, 0, -1]
  scale: 1
- target: 5EMB
  name: O(L) generator 9
  matrix:
  - [1, 0, -2, 0, 0]
  - [-2, -1, 2, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 5EMB
  name: O(L) generator 10
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, -2]
  - [0, 0, 1, 0, 0]
  - [0, 0, -1, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5EMB
  name: O(L) generator 11
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1]
  - [0, 0, 0, -1, 0]
  scale: 1
- target: 5EMB
  name: O(L) generator 12
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 5EMB
  name: O(L) generator 13
  matrix:
  - [1, 4, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [4, 0, -1, -4, -4]
  - [0, 2, 0, 1, 0]
  - [0, 2, 0, 0, 1]
  scale: 1
- target: 5EMB
  name: O(L) generator 14
  matrix:
  - [-1, 0, 2, 0, 0]
  - [2, 1, -2, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5EMB
  name: O(L) generator 15
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, -1, 2, -2, 2]
  - [0, 0, 1, 0, 1]
  - [0, 0, -1, 1, 0]
  scale: 1
- target: 5EMB
  name: O(L) generator 16
  matrix:
  - [1, 0, 0, 0, -2]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, -2]
  - [-1, -1, 0, 1, 1]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5EMB
  name: O(L) generator 17
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5EMB
  name: O(L) generator 18
  matrix:
  - [-1, -2, 0, 0, 4]
  - [-2, 0, 3, -2, -2]
  - [0, -1, 0, 0, 4]
  - [0, -1, 0, 0, 3]
  - [-2, -1, 2, -1, 0]
  scale: 1
- target: 5EMB
  name: O(L) generator 19
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
related:
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICY, 0013.
- tag: 3ICY
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICY, 0013.
- tag: '0013'
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICY, 0013.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 3ICY, 0013.
