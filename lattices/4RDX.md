---
tag: 4RDX
name: Constructed lattice 4RDX
latex: L_{\mathrm{4RDX}}
certifications:
  derive: e638278d439a119d8b515ce845e7b8d2452cc541447d4d38a83ca298f7d22bd0
  form.integer_valued: b9fcb816fff2a9621bb184b4f43a874c7e056216c7202854df16bc172e09b2ad
  integral.elementary_primes: 42f69068e15fb9baef57576b819eeae876977835dcd2738e06e44066b606e70a
  integral.genus_symbol: c0dd06be704f7309af563dd16135019b0f714b2ddc0d69d0aec661e667fd88b3
  integral.genus_class_count: b872ddbd3b7825e05c92d4d7fc034dbf47664ad899fb4066778e5126de18def1
  integral.overlattice_count: 4de36d86987ef072ce3fd706a6da0c39b50bc9f1d9c5e891dca41cd77d3f99c2
  integral.spinor_genus_count: 057d28a289c0e6d1c236d665242079c4066c1fb447ffdf55a285640b797b0893
  integral.spinor_genera: 2d0530671ca9f65b19592839f61b7512b494f6067f684fc40a8ac6de449d18e8
  integral.hyperbolic_index: b5ac1dc22ad3682c5305952247c4c8d11142535c4e29436cc8c0ddea6ecaba90
  automorphisms.automorphism_group_order: d194bf0f47d95300b78cb09522fb7bc4d3f6e333cd15fc8a7f70bd0ef31e4781
  automorphisms.automorphism_group_generator_morphisms: 4485bdb01b57701023f5048a93bdaa8d4a05e71cc90e957af0227de2c327689d
rank: 6
gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, -2, 1, 0, 0, 0]
- [0, 1, -2, 1, 0, 0]
- [0, 0, 1, -2, 1, 1]
- [0, 0, 0, 1, -2, 0]
- [0, 0, 0, 1, 0, -2]
signature: [1, 5]
determinant: -4
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0, 0]
- [0, -1, -1, -1, -1/2, -1/2]
- [0, -1, -2, -2, -1, -1]
- [0, -1, -2, -3, -3/2, -3/2]
- [0, -1/2, -1, -3/2, -5/4, -3/4]
- [0, -1/2, -1, -3/2, -3/4, -5/4]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 8
  discriminant_group: [4]
  overlattice_count: 2
  bad_reduction_primes: [2]
  quadratic_character: 1
  genus_symbol: 'I_{1,5} (2: [1^5]_5 [4^1]_7)'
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
- target: 4RDX
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 4RDX
  name: O(L) generator 2
  matrix:
  - [5, -2, 2, 4, -6, -2]
  - [0, 1, 0, 0, 0, 0]
  - [-2, 1, 0, -2, 3, 1]
  - [-2, 1, -1, -1, 3, 1]
  - [2, -1, 1, 2, -2, -1]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4RDX
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, 1, -1, 0, 0]
  - [0, -1, 2, -1, 0, 0]
  - [0, -2, 2, -1, 0, 0]
  - [0, -1, 1, -1, 1, 0]
  - [0, -1, 1, -1, 0, 1]
  scale: 1
- target: 4RDX
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 1, 0, -1]
  scale: 1
- target: 4RDX
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 2, -1, 0, 0]
  - [0, 0, 1, -1, 1, 0]
  - [0, 0, 1, -1, 0, 1]
  scale: 1
- target: 4RDX
  name: O(L) generator 6
  matrix:
  - [3, 0, 0, 2, -4, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [2, 0, 0, 2, -3, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 4RDX
  name: O(L) generator 7
  matrix:
  - [17, -16, 12, 8, -16, 0]
  - [4, -3, 3, 2, -4, 0]
  - [-8, 8, -5, -4, 8, 0]
  - [-8, 8, -6, -3, 8, 0]
  - [4, -4, 3, 2, -3, 0]
  - [-4, 4, -3, -2, 4, 1]
  scale: 1
- target: 4RDX
  name: O(L) generator 8
  matrix:
  - [9, -8, 0, 8, -8, 0]
  - [4, -3, 0, 4, -4, 0]
  - [0, 0, 1, 0, 0, 0]
  - [-4, 4, 0, -3, 4, 0]
  - [2, -2, 0, 2, -1, 0]
  - [-2, 2, 0, -2, 2, 1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 3IFE.
- tag: 3IFE
  relation: This presentation is obtained by orthogonal sum of 0001, 3IFE.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 3IFE.
