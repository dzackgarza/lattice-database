---
tag: 6BWV
name: Constructed lattice 6BWV
latex: L_{\mathrm{6BWV}}
certifications:
  derive: 7bdbf97620b4b41eb38f809d1a3730a313da7ce21d60cd776b0fd81b7e6a610e
  form.integer_valued: 3c870249a940d36116735ad55fa434ef6a85f48f1620f3a467a786fb394208bd
  integral.elementary_primes: a6cec34a6f06ca9f1c63758b39d3f6e08a5b31264ce81932146f2d6d87dde08f
  integral.genus_symbol: 800bd3af92c2a7f0d3135dadaf2e985424c362e967e62392d876dd35bbf2735a
  integral.genus_class_count: a53857d80ad632cd8bc5fb3792f4ab769c57f041b3835dc758e90211c227c242
  integral.overlattice_count: 4c00114ea233564ca84f83198f08e36f8a8310606f4055311e09cc17609e3fc0
  integral.spinor_genus_count: c2b68b6bfc0d6869cf1fb29a7ebbeb091b4a1811ccdf22474ca60d5527eac729
  integral.spinor_genera: 1e953124dbe2a7433d68d7dd0569827c7b075067c241338a2f86e10b75be4fcc
  integral.hyperbolic_index: 63ecfeda4e4506609febeb79033d7f31a4335540b1424a2d79e6743b47c887b4
  automorphisms.automorphism_group_order: 712317276245d95bf1743e949fc4df2178705c923278e568da76978edc7fc268
  automorphisms.automorphism_group_generator_morphisms: e6811627861edd5fe63148470500b9f9c43ade76deabb005c2a6493b51024858
rank: 6
gram_tensor:
- [0, -1, 0, 0, 0, 0]
- [-1, 0, 0, 0, 0, 0]
- [0, 0, -2, 1, 0, 0]
- [0, 0, 1, -2, 1, 0]
- [0, 0, 0, 1, -2, 1]
- [0, 0, 0, 0, 1, -2]
signature: [1, 5]
determinant: -5
definiteness: indefinite
dual_gram_tensor:
- [0, -1, 0, 0, 0, 0]
- [-1, 0, 0, 0, 0, 0]
- [0, 0, -4/5, -3/5, -2/5, -1/5]
- [0, 0, -3/5, -6/5, -4/5, -2/5]
- [0, 0, -2/5, -4/5, -6/5, -3/5]
- [0, 0, -1/5, -2/5, -3/5, -4/5]
form:
  integer_valued: true
integral:
  elementary_primes: [5]
  parity: even
  level: 5
  discriminant_group: [5]
  overlattice_count: 1
  bad_reduction_primes: [2, 5]
  quadratic_character: 5
  genus_symbol: 'II_{1,5} (2: 1^-6; 5: 1^5 5^1)'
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
- target: 6BWV
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, 0, -1, 0, 0]
  - [0, 0, 0, 0, -1, 0]
  - [0, 0, 0, 0, 0, -1]
  scale: 1
- target: 6BWV
  name: O(L) generator 2
  matrix:
  - [1, -1, -1, 1, 1, -1]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 1, 1, 0, -1, 1]
  - [0, 1, 1, -1, 0, 1]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 6BWV
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 0, 0, 0, -1]
  - [0, 0, -1, 1, 0, -1]
  - [0, 0, -1, 0, 1, -1]
  - [0, 0, -1, 0, 0, 0]
  scale: 1
- target: 6BWV
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1, -1]
  scale: 1
- target: 6BWV
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [-1, 1, 1, -2, 1, 0]
  - [0, 0, 1, 0, 0, 0]
  - [-1, 0, 1, -1, 1, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 6BWV
  name: O(L) generator 6
  matrix:
  - [3, -1, -3, 2, 0, 1]
  - [-4, 3, 6, -4, 0, -2]
  - [2, -1, -2, 2, 0, 1]
  - [-2, 1, 3, -1, 0, -1]
  - [-2, 1, 3, -2, 1, -1]
  - [-2, 1, 3, -2, 0, 0]
  scale: 1
- target: 6BWV
  name: O(L) generator 7
  matrix:
  - [1, -1, -1, 2, -1, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 1, 1, -1, 1, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 6BWV
  name: O(L) generator 8
  matrix:
  - [3, -2, -4, 3, 1, 0]
  - [-2, 3, 4, -3, -1, 0]
  - [1, -1, -1, 1, 1, 0]
  - [-2, 2, 4, -3, 0, 0]
  - [-2, 2, 4, -2, -1, 0]
  - [-1, 1, 2, -1, -1, 1]
  scale: 1
related:
- tag: 3ICY
  relation: This presentation is obtained by orthogonal sum of 3ICY, 3IF5.
- tag: 3IF5
  relation: This presentation is obtained by orthogonal sum of 3ICY, 3IF5.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICY, 3IF5.
