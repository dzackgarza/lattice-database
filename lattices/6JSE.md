---
tag: 6JSE
name: Preamble genus representative 3.3.10.10.I[{1}^{-2}{2}^{1}]_{3}{5}^{-1}, enumeration 1
latex: \operatorname{GenRep}_{3,10,1}
certifications:
  derive: fd940b0d240a6731bd23589708454220a93cb10b70628bdfeeb82bbc75f1eada
  form.integer_valued: 987dc015b44549d38ecfb503d700154605fb6bcbc2b358e19cf358e1338fea26
  integral.elementary_primes: ca6ca302cd782a6b23a1ec57260eaf9d69a116f1b2345ac038208e3353b46533
  integral.genus_symbol: 30d7efc2b18fb01ce105bc022d7afb185f74e92ad4bbead535bbcc28bdb7b522
  integral.genus_class_count: 1e919edd450b0de9d8b816d2696e8c5bd6298d9c75fed16d94273dd93a4215d1
  definite.genus_mass: a6202e5e9117dd302484ddf39ea679c4685fa329ad52da06eac39d900d4d08cb
  integral.overlattice_count: dc3ee0aed07bb8fc651ee875006c313907f84665f23a13fe8b08a765090a527f
  integral.spinor_genus_count: b49a413094d1f9587a9b66016197444543d279e3ace3d6469f22cddbbe02eba7
  integral.spinor_genera: 5c3308388a27b8efc55cadd7a81ab6e96316349478182319abe997cb6d695d2a
  integral.hyperbolic_index: d32a14d15fa6f5e4e0e188f5b25861939942a5ec312812ae6d19636024c83d25
  definite.automorphism_group_order: 7d2b8175cf76dc841a6a1aec1b0851f68832c3dc6b441f472c9da25298287edf
  definite.automorphism_group_generator_morphisms: f0dc7878772edbaba55261cad34dc41a875645a29a86abe966efa7cb88f75f4a
  integral.discriminant_sequence: c5c08c94d4fcaf908d0291128a31b114f89cb1f8998e400be362631215a7012b
rank: 3
gram_tensor:
- [2, 0, -1]
- [0, 2, 0]
- [-1, 0, 3]
signature: [3, 0]
determinant: 10
definiteness: positive_definite
dual_gram_tensor:
- [3/5, 0, 1/5]
- [0, 1/2, 0]
- [1/5, 0, 2/5]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 20
  discriminant_group: [10]
  discriminant_sequence:
    discriminant_factors: [10]
    discriminant_basis_lifts:
    - [4/5, -1/2, -2/5]
    discriminant_quadratic_gram:
    - [9/10]
    discriminant_group_order: 2
    discriminant_generators:
    - - [9]
    image_generators:
    - - [9]
    - - [1]
    - - [9]
    image_order: 2
    kernel_order: 4
    coset_representatives:
    - - [1]
    mm_trivial: true
    image_normal: true
    quotient_generator_cosets: [0]
    quotient_multiplication:
    - [0]
  overlattice_count: 1
  bad_reduction_primes: [2, 5]
  genus_symbol: 'I_{3,0} (2: [1^-2 2^1]_3; 5: 1^2 5^-1)'
  genus_class_count: 2
  spinor_genus_count: 1
  spinor_genera: [2]
  hyperbolic_index: 0
definite:
  genus_mass: 3/16
  minimum: 2
  kissing_number: 4
  automorphism_group_order: 8
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3]
  minimal_vectors:
  - [-1, 0, 0]
  - [0, -1, 0]
  - [0, 1, 0]
  - [1, 0, 0]
  perfect: false
  theta_series: [1, 0, 4, 4, 4, 8, 0, 4, 4, 8, 10, 8, 8]
  root_system: [A1, A1]
  roots:
  - type: A1
    scale: 1
    simple_roots:
    - [0, 1, 0]
  - type: A1
    scale: 1
    simple_roots:
    - [1, 0, 0]
  - type: A1
    scale: 5
    simple_roots:
    - [1, 0, 2]
root_sublattice:
  invariant_factors: [1, 1, 2]
morphisms:
- target: 6JSE
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0]
  - [0, -1, 0]
  - [0, 0, -1]
  scale: 1
- target: 6JSE
  name: O(L) generator 2
  matrix:
  - [1, 0, 0]
  - [0, -1, 0]
  - [0, 0, 1]
  scale: 1
- target: 6JSE
  name: O(L) generator 3
  matrix:
  - [1, 0, -1]
  - [0, 1, 0]
  - [0, 0, -1]
  scale: 1
references:
- citation: DefLatDB revision 971d6880923b203f73bb164a478ce4074b13becd, genus 3.3.10.10.I[{1}^{-2}{2}^{1}]_{3}{5}^{-1}, class 1; isometric via the witness on card 6JSD, not the source Gram presentation.
  url: https://github.com/StevellM/DefLatDB/blob/971d6880923b203f73bb164a478ce4074b13becd/data/main/3.3.10.10.I%5B%7B1%7D%5E%7B-2%7D%7B2%7D%5E%7B1%7D%5D_%7B3%7D%7B5%7D%5E%7B-1%7D
---

The research preamble enumerated this Gram presentation. The integral isometry recorded on card `6JSD` identifies it with DefLatDB genus `3.3.10.10.I[{1}^{-2}{2}^{1}]_{3}{5}^{-1}`, class 1.

The class number and automorphism group order are inherited from the isometric lattice `6JSD`.
