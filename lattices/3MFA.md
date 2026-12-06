---
tag: 3MFA
name: Constructed lattice 3MFA
latex: L_{\mathrm{3MFA}}
certifications:
  derive: 4acce61f2e767651e7e17232a04a4c2e3ae5f59e54c655585ffdde7e706ade47
  form.integer_valued: d78f87bf8c52373694530e34b3991cc2cdd7b4c0b84b06bc8c87a730d1d8a3e4
  integral.elementary_primes: 2a15661a6d5749a043956d76d276e3a8e981fbf81abe2570ae24a4a9f7847767
  integral.genus_symbol: 0b1828c2c582106883194f4ceb0ee5bd184f714da7c1b18cac4060d15cd93d43
  integral.genus_class_count: 47bd20b1614b42017d13d5c56bdc1094e6d8249f400ab210a954f2328515732b
  integral.overlattice_count: c95a7c7c648c4f178d46f3b14133bb79f3f1a2d5dea613342f3c27c05d0f521f
  integral.spinor_genus_count: 6c9e6784e210cfc4b02a8ae95ba4cb9c7dad21f9cd5d959c393bd1dc986a81fa
  integral.spinor_genera: 11b1414fae2ae4930a151c1d5ad798e42ff81d441e16b34ca95215c4e6decfd2
  integral.hyperbolic_index: 94bec6f54800c72a594fc55d5274cfcd1033def60a7181aaf2ba96cb559979ac
  automorphisms.automorphism_group_order: 3aa679af344dc9208dbe12a6e596f99b4491623d79d57afd3a953ff19065dad5
  automorphisms.automorphism_group_generator_morphisms: c683481b9fe4c7bd966374f42ebddbbbc371b72e0db25977bab6eb7ebe0cd77c
rank: 6
gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1, 0, 0, 0, 0]
- [0, 0, 1, 0, 0, 0]
- [0, 0, 0, -1, 0, 0]
- [0, 0, 0, 0, 2, -1]
- [0, 0, 0, 0, -1, 2]
signature: [5, 1]
determinant: -3
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, 1, 0, 0, 0, 0]
- [0, 0, 1, 0, 0, 0]
- [0, 0, 0, -1, 0, 0]
- [0, 0, 0, 0, 2/3, 1/3]
- [0, 0, 0, 0, 1/3, 2/3]
form:
  integer_valued: true
integral:
  elementary_primes: [3]
  parity: odd
  level: 6
  discriminant_group: [3]
  overlattice_count: 1
  bad_reduction_primes: [2, 3]
  quadratic_character: 12
  genus_symbol: 'I_{5,1} (2: [1^-6]_2; 3: 1^5 3^-1)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 1
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8]
indefinite:
  isotropic: true
morphisms:
- target: 3MFA
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 3MFA
  name: O(L) generator 2
  matrix:
  - [0, -1, -1, -1, 0, 0]
  - [-1, 0, -1, -1, 0, 0]
  - [-1, -1, 0, -1, 0, 0]
  - [1, 1, 1, 2, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3MFA
  name: O(L) generator 3
  matrix:
  - [0, 0, 0, -1, -1, -1]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [1, 0, 0, 2, 1, 1]
  - [-1, 0, 0, -1, 0, -1]
  - [-1, 0, 0, -1, -1, 0]
  scale: 1
- target: 3MFA
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1, -1]
  scale: 1
- target: 3MFA
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 0, 1]
  - [0, 0, 0, 0, 1, 0]
  scale: 1
- target: 3MFA
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3MFA
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 3MFA
  name: O(L) generator 8
  matrix:
  - [0, 1, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 3ICW, 0012.
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 3ICW, 0012.
- tag: '0012'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0001, 3ICW, 0012.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0001, 0001, 3ICW, 0012.
