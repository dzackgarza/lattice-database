---
tag: 5EEA
name: Constructed lattice 5EEA
latex: L_{\mathrm{5EEA}}
certifications:
  derive: eb6c0cf35691aac2256ad23fafb8170dd18e337cd0cb709d790c3ddac1f5553e
  form.integer_valued: f092457817c96ac7ea7e0aee559066b65e31a4404c60b8bcab7a11c041185283
  integral.elementary_primes: 3a30964bed2eb5a209260526313c5fe2a86edfd76e0230f85b630f352045a75e
  integral.genus_symbol: cfa783b440dfb51aa3c0e2af8bf06b966b4d2c0ae25378a90dc8055707c46e2e
  integral.genus_class_count: fb8227042fe3e459547446e16b7fc401340be3038a66789b5ddd0066645de894
  integral.overlattice_count: b5022e397616fe6fc93892c4910fea06d1d6e24b80910a62632968c30f85d38c
  integral.spinor_genus_count: 71c5572da2816e9aaeb18784cb5e1e992e17beee71244dc88442b9a9eb8002fb
  integral.spinor_genera: 7b33d5ea8cce694555c0cd1a053cb4dc5fb86cec51ee02aac3e0c02582861055
  integral.hyperbolic_index: a09358b808d798d80685fb3b365d1949dc32f2b9a1fbb5253dc3242cfddc20ac
  automorphisms.automorphism_group_order: 321d0aff15a5117d9cb4a0c2634c8ca7c238930ada75612899182e805311beea
  automorphisms.automorphism_group_generator_morphisms: 8c27b7a2e1008b1d4d3a6997ae0b0e86e4bcf1be12c1771c50ca07f349719c1a
  integral.primitive_orbits: ae574776eebdd3be0276ce570ba4a371436cc59e6d8d3e454984af5e96a42917
  integral.modular_scale: 4239f60a16d4cca2362dc500364c7b8b8ce1b71e777566888b9e66a5f3d5b894
  integral.anisotropic_primes: f70a135c82a6d07560bc7cc71304b85d78e11ec01f04a2fc99907a3b78b90b1a
  integral.local_representations: 6c47adba40f9759249e593c572b8c60d0198e4558bdcbc28d04c6223284285e5
  integral.local_densities: 8c2ea495ce3f88f30dea5b23dd1e1ce7ee4d2d80e5dc0233542c5b7ae6437e7e
rank: 5
gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, 0, 1, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, 0, -4, 6]
- [0, 0, 0, 6, -12]
signature: [1, 4]
determinant: 12
definiteness: indefinite
dual_gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, 0, 1, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, 0, -1, -1/2]
- [0, 0, 0, -1/2, -1/3]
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
  genus_symbol: 'I_{1,4} (2: [1^-3]_3 2^2; 3: 1^-4 3^-1)'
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
    densities: [1/2, 1/2, 7/4, 23/16, 1/2, 1/2, 5/4, 23/16]
  - prime: 3
    densities: [10/9, 10/9, 20/27, 10/9, 10/9, 22/27, 10/9, 10/9]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9, O(L) generator 10, O(L) generator 11, O(L) generator 12]
indefinite:
  isotropic: true
morphisms:
- target: 5EEA
  name: O(L) generator 1
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, -1, 3]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5EEA
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5EEA
  name: O(L) generator 3
  matrix:
  - [-1, -2, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [2, 2, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5EEA
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 2, 1, 2, 0]
  - [0, 1, 2, 2, 0]
  - [0, -2, -2, -3, 0]
  - [0, -1, -1, -2, 1]
  scale: 1
- target: 5EEA
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 2, 2, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, -2, -1, 0]
  - [0, 0, -1, -1, 1]
  scale: 1
- target: 5EEA
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5EEA
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, -1, 3]
  - [0, 0, 0, -1, 2]
  scale: 1
- target: 5EEA
  name: O(L) generator 8
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5EEA
  name: O(L) generator 9
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 3, 2, 0, 6]
  - [0, 2, 3, 0, 6]
  - [0, -3, -3, -1, -6]
  - [0, -1, -1, -1, -1]
  scale: 1
- target: 5EEA
  name: O(L) generator 10
  matrix:
  - [-1, -4, -2, 4, -12]
  - [2, 5, 2, -4, 12]
  - [0, 2, 1, -2, 6]
  - [0, -1, 0, 2, -3]
  - [0, -1, 0, 1, -2]
  scale: 1
- target: 5EEA
  name: O(L) generator 11
  matrix:
  - [-5, -6, -6, 0, -12]
  - [6, 7, 8, 2, 12]
  - [6, 6, 7, 0, 12]
  - [-6, -6, -8, -1, -12]
  - [-4, -4, -5, -1, -7]
  scale: 1
- target: 5EEA
  name: O(L) generator 12
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
related:
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 3ICW, 0016, 3ID5.
- tag: '0016'
  relation: This presentation is obtained by orthogonal sum of 3ICW, 0016, 3ID5.
- tag: 3ID5
  relation: This presentation is obtained by orthogonal sum of 3ICW, 0016, 3ID5.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 0016, 3ID5.
