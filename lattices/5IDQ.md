---
tag: 5IDQ
name: Constructed lattice 5IDQ
latex: L_{\mathrm{5IDQ}}
certifications:
  derive: 700eeac1811627b4874215e15c71482e9acafdf53924d5763fdc4e59c1fda942
  form.integer_valued: fac78a2dfadd966b3a343867fad1a06601e2de13fa4113e76ad6e35a77374e0d
  integral.elementary_primes: 99767eed1048e7e3cab0cd778063cf5181db6b5d6b7b61baea626f1ae3fe80a2
  integral.genus_symbol: cd005aecb0f088a1849f2cdf274d068252c703cfe725543f5d42ff42979dd2d4
  integral.genus_class_count: f85f4202e7c5256387f5f3f65ff8a931813a95ea9fb35a8231dbfad8db9ed01f
  definite.genus_mass: 41895962895278174b95fc6d902c5d2e07e07170b43dbb2d4cd08851c1085325
  integral.overlattice_count: 3bb82ba792ea1dcd75b9cbf0b351d760de019df860c3a1afbd3c4b0bea3792ff
  integral.spinor_genus_count: e34b23d37cd5564c94b623b7059fdebbbf51bb9466d816846bdb4752f890de67
  integral.spinor_genera: 5aa1bb1aa61723fad5b330a59795b0f0f937372164b2f9f5f90b5191b2b5104e
  integral.hyperbolic_index: f505799b5ea6a19ab50eef7c0fb4f552c9b086e8643540669c20cf67e9805d07
  definite.automorphism_group_order: 59f7cd3276fa4b9e22fd30e85efbd30cbb0f2be7982981598efaef006ce91f8e
  definite.automorphism_group_generator_morphisms: 499f16f9f911bdebf2393a189e13c277fcf7f42aa5ffacde483597600afb5294
  integral.discriminant_sequence: 490ac21471f16513a5d395c065301c34899282bbe9c47b052af34474032daa96
rank: 6
gram_tensor:
- [-1, 0, 0, 0, 0, 0]
- [0, -2, 1, 0, 0, 0]
- [0, 1, -2, 1, 0, 0]
- [0, 0, 1, -2, 1, 0]
- [0, 0, 0, 1, -2, 1]
- [0, 0, 0, 0, 1, -2]
signature: [0, 6]
determinant: 6
definiteness: negative_definite
dual_gram_tensor:
- [-1, 0, 0, 0, 0, 0]
- [0, -5/6, -2/3, -1/2, -1/3, -1/6]
- [0, -2/3, -4/3, -1, -2/3, -1/3]
- [0, -1/2, -1, -3/2, -1, -1/2]
- [0, -1/3, -2/3, -1, -4/3, -2/3]
- [0, -1/6, -1/3, -1/2, -2/3, -5/6]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 12
  discriminant_group: [6]
  discriminant_sequence:
    discriminant_factors: [6]
    discriminant_basis_lifts:
    - ['0', -1/6, -1/3, -1/2, -2/3, 1/6]
    discriminant_quadratic_gram:
    - [1/6]
    discriminant_group_order: 2
    discriminant_generators:
    - - [5]
    image_generators:
    - - [1]
    - - [1]
    - - [1]
    - - [5]
    - - [1]
    - - [1]
    image_order: 2
    kernel_order: 1440
    coset_representatives:
    - - [1]
    mm_trivial: true
    image_normal: true
    quotient_generator_cosets: [0]
    quotient_multiplication:
    - [0]
  overlattice_count: 1
  bad_reduction_primes: [2, 3]
  quadratic_character: -24
  genus_symbol: 'I_{0,6} (2: [1^-5 2^1]_0; 3: 1^5 3^-1)'
  genus_class_count: 2
  spinor_genus_count: 1
  spinor_genera: [2]
  hyperbolic_index: 0
definite:
  genus_mass: 23/23040
  minimum: 1
  kissing_number: 2
  automorphism_group_order: 2880
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6]
  minimal_vectors:
  - [-1, 0, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0, 0]
  perfect: false
  theta_series: [1, 2, 30, 60, 92, 180, 200, 280, 450]
  root_system: [A5]
  roots:
  - type: A5
    scale: -1
    simple_roots:
    - [0, 0, 0, 0, 0, 1]
    - [0, 0, 0, 0, 1, 0]
    - [0, 0, 0, 1, 0, 0]
    - [0, 0, 1, 0, 0, 0]
    - [0, 1, 0, 0, 0, 0]
  - type: A1
    scale: -1/2
    simple_roots:
    - [1, 0, 0, 0, 0, 0]
root_sublattice:
  invariant_factors: [1, 1, 1, 1, 1, 1]
  norms: [-1, -2]
morphisms:
- target: 5IDQ
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
- target: 5IDQ
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 1, 0, -1, 1, 0]
  - [0, 1, 0, -1, 1, -1]
  - [0, 1, -1, 0, 1, -1]
  - [0, 1, -1, 0, 0, 0]
  scale: 1
- target: 5IDQ
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 0, -1, 1, 0, 0]
  - [0, 0, -1, 1, 0, -1]
  - [0, 1, -1, 1, 0, -1]
  - [0, 1, -1, 1, -1, 0]
  - [0, 1, -1, 0, 0, 0]
  scale: 1
- target: 5IDQ
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0, 1]
  - [0, 0, -1, 0, 1, 0]
  - [0, 0, -1, 1, 0, 0]
  scale: 1
- target: 5IDQ
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0, -1]
  - [0, 0, 0, 1, -1, 0]
  scale: 1
- target: 5IDQ
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0, 0]
  - [0, 0, 0, 1, -1, 1]
  - [0, 0, 0, 0, 0, 1]
  scale: 1
related:
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3IFB.
- tag: 3IFB
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3IFB.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 3IFB.
