---
tag: 4RZQ
name: Constructed lattice 4RZQ
latex: L_{\mathrm{4RZQ}}
certifications:
  derive: 09943bf258cae747910168ac0584dbe454c4865ae1cd54e0f8f99c81eccc8d31
  form.integer_valued: cd8b6546035490cecb0fb62d48c4b101609ba006d223f47706299601ff30f140
  integral.elementary_primes: 86ade821ca99a66d9d986deabe6320c1b8cd8eaae63b71c9f402f8357ee770d4
  integral.genus_symbol: 4bfd5927d8becc7efa0b8620249478e245f572fcb076cff9b096b22c27018017
  integral.genus_class_count: fd6a96091075635707d095688c49c0f4213f122de965dc74fa09836068c8903c
  integral.overlattice_count: e257127c80e0df393a732b8639947a178376e42a4eb33114a1a9e8668e90e017
  integral.spinor_genus_count: 910b8485b0c3c214688d6b2aa37c0a6706468950c17c74b1b8c094e4665a8203
  integral.spinor_genera: ae35aa2f789c47e4c74f8d931bf125a09dc3bdcbef5b9c1a335e591db193ecf9
  integral.hyperbolic_index: ec1fd2aeec4eff430f6df21e3621fd1ac61083110a273c426128ba1a20e5b1d3
  automorphisms.automorphism_group_order: a7525a59d1f72513d0a08edd07eea884f1d1337e0cb19678e5b91f28d532d7e1
  automorphisms.automorphism_group_generator_morphisms: 40e9b05fbf4d21bb940857bbccc25ff0f00a466750139f060b31867ed6ed8b02
  integral.primitive_orbits: 20d98b108370a6f49956cde51bd723770bd833d7054cbf5f78cf89ddf9c37515
  integral.modular_scale: 3a00c3bce4b82475cf89b926de7fcfecdee4205422383c5c06ea04a39ef3fae4
  integral.anisotropic_primes: 3db2eeb3ef287ad4805508bc66189a7e75d131f42b4228d55787a4bb9d0910e5
  integral.local_representations: 7d4e4363e2494229a3b6f086c1cf5344cecf4013968cbc3ad428ece582909c5a
  integral.local_densities: efea849806639dc5f544b115805b5dd6a5080dd75fa482987090021757c82f01
rank: 5
gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, -1, 0, 0, 0]
- [0, 0, -1, 0, 0]
- [0, 0, 0, -1, 0]
- [0, 0, 0, 0, 2]
signature: [1, 4]
determinant: 2
definiteness: indefinite
dual_gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, -1, 0, 0, 0]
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
  genus_symbol: 'I_{1,4} (2: [1^4 2^1]_5)'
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
  anisotropic_primes: []
  local_representations: []
  local_densities:
  - prime: 2
    densities: [1, 13/16, 1, 9/8, 1, 9/8, 1, 109/128]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6]
indefinite:
  isotropic: true
morphisms:
- target: 4RZQ
  name: O(L) generator 1
  matrix:
  - [0, 0, -1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [-1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4RZQ
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4RZQ
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4RZQ
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -3, 0, 0, -4]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 2, 0, 0, 3]
  scale: 1
- target: 4RZQ
  name: O(L) generator 5
  matrix:
  - [0, 1, 0, 0, 0]
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4RZQ
  name: O(L) generator 6
  matrix:
  - [0, -1, 1, 1, -2]
  - [-1, 0, 1, 1, -2]
  - [1, 1, 0, -1, 2]
  - [1, 1, -1, 0, 2]
  - [1, 1, -1, -1, 3]
  scale: 1
related:
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICW, 3ICW, 3ICW, 0002.
- tag: '0002'
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICW, 3ICW, 3ICW, 0002.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 3ICW, 3ICW, 3ICW, 0002.
