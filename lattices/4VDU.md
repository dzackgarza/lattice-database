---
tag: 4VDU
name: Constructed lattice 4VDU
latex: L_{\mathrm{4VDU}}
certifications:
  derive: e2e3192ec37631cb3acf0d682a27bf53c8fe496a8aac9450a6778e4985f7e57d
  form.integer_valued: 9d233816830cdf00b18e4414501fb23b37ce03bb4d5cd181191773d39fdbaaa2
  integral.elementary_primes: c64abb88b6c83b635226f07906ae615a578e6eb19886168ca72bb871ab34ec62
  integral.genus_symbol: 7cdf91069e84d3823f9e9da2558c08ec9a0f2abd70a4ea3789881f7959fc271b
  integral.genus_class_count: 2647106e86e68325debc66618372a7dbc522f00a7669f04ce5ab8e52b67ad73b
  integral.overlattice_count: 1755a1422947a935983e7c72b9e9d1c32f77fe0676de6120ddd7f1a2180f6ba0
  integral.spinor_genus_count: b74cdb5072b1fccceb393296f6d61f19d5eb41417ea9ad4368a5b7434cd69b0d
  integral.spinor_genera: c98cedd7791fe8e85e693e821f4a485be0dc809f2cfc41a6919d4799190ce0e0
  automorphisms.automorphism_group_order: 27a64b320e59415e137f83b53bf0b541014ae10bd012147081ce25656594904e
  automorphisms.automorphism_group_generator_morphisms: b9735a1617cbddce1e12eb30dd281d5c357b69d0519983c51b0a315d24e33a26
  integral.primitive_orbits: 853c0001b2b94e93b2c2b34d7eb3aebe44352e6c0f10cb2421c9c808ea5c2547
  integral.modular_scale: 18fc93598c3e128d1bb4b5cfa72d5e72d581f14b1577b9379d93f5c5e9edc982
  integral.anisotropic_primes: 87d8b5c69756cb9daa079bdb1f12d6f3657dcf07b41b90518226c3be9da2e403
  integral.local_representations: 56094e288cf395688af4ea53efd8c04acb9c51f7656b427fa6aef876f100ff74
  integral.local_densities: 64c1187ecb6bb16500db117bb56a795f3318f6823b15ba1e3eafe16617e6d8b0
rank: 5
gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, -1, 0, 0, 0]
- [0, 0, -1, 0, 0]
- [0, 0, 0, 2, -1]
- [0, 0, 0, -1, 2]
signature: [2, 3]
determinant: -3
definiteness: indefinite
dual_gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, -1, 0, 0, 0]
- [0, 0, -1, 0, 0]
- [0, 0, 0, 2/3, 1/3]
- [0, 0, 0, 1/3, 2/3]
form:
  integer_valued: true
integral:
  elementary_primes: [3]
  parity: odd
  level: 6
  modular_scale: false
  discriminant_group: [3]
  overlattice_count: 1
  bad_reduction_primes: [2, 3]
  genus_symbol: 'I_{2,3} (2: [1^-5]_5; 3: 1^4 3^-1)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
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
    densities: [9/8, 3/4, 3/4, 81/64, 11/8, 3/4, 3/4, 39/32]
  - prime: 3
    densities: [8/9, 8/9, 32/27, 8/9, 8/9, 34/27, 8/9, 8/9]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10, O(L) generator 11, O(L) generator 12, O(L) generator 13, O(L) generator 14, O(L) generator 15, O(L) generator 16]
indefinite:
  isotropic: true
morphisms:
- target: 4VDU
  name: O(L) generator 1
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 0, -1]
  - [0, 0, 0, -1, 0]
  scale: 1
- target: 4VDU
  name: O(L) generator 2
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 0, 1]
  - [0, 0, 0, 1, 0]
  scale: 1
- target: 4VDU
  name: O(L) generator 3
  matrix:
  - [0, -1, 0, 0, 0]
  - [-1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4VDU
  name: O(L) generator 4
  matrix:
  - [-1, 1, 1, -1, -1]
  - [-1, -1, 1, -2, 1]
  - [-1, 1, -1, 1, -2]
  - [1, -1, 0, 0, 2]
  - [1, 0, -1, 2, 0]
  scale: 1
- target: 4VDU
  name: O(L) generator 5
  matrix:
  - [0, 0, -1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [3, 0, 0, 2, 2]
  - [2, 0, 0, 2, 1]
  - [0, 0, 0, 1, -1]
  scale: 1
- target: 4VDU
  name: O(L) generator 6
  matrix:
  - [0, 0, 1, 0, 0]
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 0, -1, 1]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4VDU
  name: O(L) generator 7
  matrix:
  - [0, 3, 0, 2, 2]
  - [-1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, -2, 0, -1, -2]
  - [0, 0, 0, 1, -1]
  scale: 1
- target: 4VDU
  name: O(L) generator 8
  matrix:
  - [-2, 1, -2, -2, -2]
  - [-1, -2, 2, 4, -2]
  - [-2, 2, -1, -2, -2]
  - [-2, 0, 0, 1, -3]
  - [0, -2, 2, 4, -1]
  scale: 1
- target: 4VDU
  name: O(L) generator 9
  matrix:
  - [0, 1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [-1, 0, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 1, -1]
  scale: 1
- target: 4VDU
  name: O(L) generator 10
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, -5, 6, -6]
  - [0, -5, -24, 30, -30]
  - [0, -2, -10, 13, -12]
  - [0, 2, 10, -12, 13]
  scale: 1
- target: 4VDU
  name: O(L) generator 11
  matrix:
  - [-7, 4, 8, -16, 8]
  - [4, -1, -4, 8, -4]
  - [8, -4, -7, 16, -8]
  - [8, -4, -8, 17, -8]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4VDU
  name: O(L) generator 12
  matrix:
  - [-5, 3, -3, -3, -6]
  - [3, -5, -3, 9, -3]
  - [-3, -3, -5, 6, -9]
  - [4, -5, -1, 8, 0]
  - [5, -1, 4, 0, 8]
  scale: 1
- target: 4VDU
  name: O(L) generator 13
  matrix:
  - [-1, -11, -19, 31, -14]
  - [5, -1, -1, 2, -7]
  - [13, 23, 35, -59, 13]
  - [8, 5, 7, -12, -4]
  - [-3, -15, -24, 40, -16]
  scale: 1
- target: 4VDU
  name: O(L) generator 14
  matrix:
  - [-1, 5, 7, -11, 10]
  - [-5, -1, -1, -2, -5]
  - [-1, -7, -7, 11, -13]
  - [-4, -3, -3, 2, -8]
  - [-3, 4, 5, -10, 6]
  scale: 1
- target: 4VDU
  name: O(L) generator 15
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 4, -3, 0, -6]
  - [0, -3, 4, 0, 6]
  - [0, 2, -2, 1, -4]
  - [0, 4, -4, 0, -7]
  scale: 1
- target: 4VDU
  name: O(L) generator 16
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
related:
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICW, 3ICW, 0012.
- tag: '0012'
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICW, 3ICW, 0012.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 3ICW, 3ICW, 0012.
