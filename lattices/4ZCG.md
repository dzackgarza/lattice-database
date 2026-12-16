---
tag: 4ZCG
name: Constructed lattice 4ZCG
latex: L_{\mathrm{4ZCG}}
certifications:
  derive: b3d9dd5868fa825e95d439e9d7910ea9845bf5620c14fd03d11e806974269c05
  form.integer_valued: 9c1317a98159dfca23ea0c47686e3e8c4098c65ef39e983c40d0cafed58b0a2e
  integral.elementary_primes: 41b498c642a867a8050604ddd0a4aeafff51b260340f9c6f03b8ba4a47335483
  integral.genus_symbol: 9c887080350b7122a47f25d1b497a8bb4b3c1918714573072fce28c5c3d1355d
  integral.genus_class_count: afd9bbd3cca47423644d76dce35f7810144a6c375563355dcfddff832efcc7ed
  integral.overlattice_count: f72cfa96586ddeed1f882d1d7b519c43dbb0599318e96d7e09bfdde3df553401
  integral.spinor_genus_count: 0cf2554201fe79a5726dee519c704efeafdf929cdc12b81120c05e97bdc82746
  integral.spinor_genera: fc9f46fc63951f8f52b963405b8925d62f58de8cccd1ce4d8e323d50be1f0979
  automorphisms.automorphism_group_order: 2381643d8f0f84bf6ef9daa055d1d34026343d08000f72077f15f6cfe0c8e8ec
  automorphisms.automorphism_group_generator_morphisms: 2aad0c2512cb83f30dfbf3e067030ee3ef69b528ebe251fd607856de6f26cc24
  integral.primitive_orbits: 4f8dd4c5d77ab472012a3fbea5ee7a97159d5b70ebc66ece73b2925cf2fba47c
  integral.modular_scale: 6630bd1e1216cecb55bca30e09fa29c40ec7454c887f4b715480a1157ba136cc
  integral.anisotropic_primes: 82b2fa291300b9296074b9db1b1c0bad695617b700217b304b3dae2c19b86e03
  integral.local_representations: ed8330ea6d90da03ca407ee1887c1fdd53b08d0381721b0a02aa3094891fd49f
  integral.local_densities: 5cff53412d0e33059e1042f0332a5db58eb26bf22338ba32a3520f33726be693
rank: 5
gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, -1, 0, 0, 0]
- [0, 0, -2, 0, 0]
- [0, 0, 0, 0, 2]
- [0, 0, 0, 2, 0]
signature: [1, 4]
determinant: 8
definiteness: indefinite
dual_gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, -1, 0, 0, 0]
- [0, 0, -1/2, 0, 0]
- [0, 0, 0, 0, 1/2]
- [0, 0, 0, 1/2, 0]
form:
  integer_valued: true
integral:
  elementary_primes: [2]
  parity: odd
  level: 4
  modular_scale: false
  discriminant_group: [2, 2, 2]
  overlattice_count: 4
  bad_reduction_primes: [2]
  genus_symbol: 'I_{1,4} (2: [1^2 2^3]_5)'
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
    densities: [1, 5/8, 1, 5/4, 1, 5/4, 1, 45/64]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7]
indefinite:
  isotropic: true
morphisms:
- target: 4ZCG
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 4ZCG
  name: O(L) generator 2
  matrix:
  - [-1, -2, 0, -2, -2]
  - [-2, -1, 0, -2, -2]
  - [0, 0, 1, 0, 0]
  - [1, 1, 0, 2, 1]
  - [1, 1, 0, 1, 2]
  scale: 1
- target: 4ZCG
  name: O(L) generator 3
  matrix:
  - [-3, 0, -4, -4, -4]
  - [0, 1, 0, 0, 0]
  - [-2, 0, -1, -2, -2]
  - [2, 0, 2, 3, 2]
  - [2, 0, 2, 2, 3]
  scale: 1
- target: 4ZCG
  name: O(L) generator 4
  matrix:
  - [-1, 0, 0, -4, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [2, 0, 0, 4, 1]
  scale: 1
- target: 4ZCG
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4ZCG
  name: O(L) generator 6
  matrix:
  - [0, -1, 0, -2, 0]
  - [-1, 0, 0, -2, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [1, 1, 0, 2, 1]
  scale: 1
- target: 4ZCG
  name: O(L) generator 7
  matrix:
  - [-1, 0, 0, 0, -2]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [1, 0, 0, 1, 1]
  - [0, 0, 0, 0, 1]
  scale: 1
related:
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICW, 3ICX, 0013.
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICW, 3ICX, 0013.
- tag: '0013'
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICW, 3ICX, 0013.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 3ICW, 3ICX, 0013.
