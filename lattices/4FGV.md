---
tag: 4FGV
name: Constructed lattice 4FGV
latex: L_{\mathrm{4FGV}}
certifications:
  derive: caf2c911ecabb2c258fcece6c824024184a74fb62a7fa2fb99ccc3281b29c997
  form.integer_valued: 2bb9d2d8302a967bb225b21de4e1ebbef7d89528fd0e3a4909d625c4fa55c057
  integral.elementary_primes: 9d2f7e5eb019a68a4ba2ac257fbe22e6bd09f41fb95d8da48b682d949b70000a
  integral.genus_symbol: ecf710d02437205786f93a1b842266f7b7b9a6355a83b84c6ed6b829581319ce
  integral.genus_class_count: 24e0a5f40ca53842fdedd82b4e8f10c878fdbd4e04614102e7bee7e29cc966a4
  integral.overlattice_count: 30a2a37859134e80258904cad3925a27e9b78e7510657019e2afe8fb1529e8e5
  integral.spinor_genus_count: 90f0678098437e3a3923d7ca9d8a0867ea45c1491ffa37ce5d75b817770cbc03
  integral.spinor_genera: a2af2f75b303d4477754808bc1d0d3f0f8419284f1acc355e64abc727568636f
  automorphisms.automorphism_group_order: 39d2af0e8145706b90e8b2ab500695aa4074d21a8c505b98587abc4029e43844
  automorphisms.automorphism_group_generator_morphisms: d834c02578b6eb6d70bb1c67e307693748390bd6ac462c95d29da480298c9c65
  integral.primitive_orbits: 3d65733528d90ccd4a547e1aa212339fb4ef0a823a15f0c51c1554b7ee8b0cb1
  integral.modular_scale: bfc3e2019bb49eea505b954cd180bb10baa4e1a77369b8895958c94632743c8e
  integral.anisotropic_primes: 4548c68fef62f2c35a518fe2ffa904757037b0728e5d3e86f5ba3d192527aef5
  integral.local_representations: 874da4af3d2f3e2b11bb4f4e72f06f13e17f3eef685cfe89bd847ffd5fa435cc
  integral.local_densities: 69f16756e243bd78b16eaaf8deb72a498b1ab1a9615182656a8613b89df69088
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 2, 0, 0, 0]
- [0, 0, -2, 0, 0]
- [0, 0, 0, 2, -1]
- [0, 0, 0, -1, 2]
signature: [4, 1]
determinant: -12
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1/2, 0, 0, 0]
- [0, 0, -1/2, 0, 0]
- [0, 0, 0, 2/3, 1/3]
- [0, 0, 0, 1/3, 2/3]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: odd
  level: 12
  modular_scale: false
  discriminant_group: [2, 6]
  overlattice_count: 2
  bad_reduction_primes: [2, 3]
  genus_symbol: 'I_{4,1} (2: [1^-3 2^2]_1; 3: 1^4 3^-1)'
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
    Otilde+:
      constant: 3
      z: []
      w: []
    SOtilde:
      constant: 3
      z: []
      w: []
    SOtilde+:
      constant: 3
      z: []
      w: []
  anisotropic_primes: []
  local_representations: []
  local_densities:
  - prime: 2
    densities: [5/4, 1, 1, 31/32, 3/4, 1, 1, 17/16]
  - prime: 3
    densities: [8/9, 8/9, 32/27, 8/9, 8/9, 34/27, 8/9, 8/9]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9]
indefinite:
  isotropic: true
morphisms:
- target: 4FGV
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 4FGV
  name: O(L) generator 2
  matrix:
  - [-1, 2, -2, 0, 0]
  - [1, 0, 1, 0, 0]
  - [1, -1, 2, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4FGV
  name: O(L) generator 3
  matrix:
  - [-1, 0, -4, -2, -2]
  - [0, 1, 0, 0, 0]
  - [2, 0, 5, 2, 2]
  - [-2, 0, -4, -1, -2]
  - [-2, 0, -4, -2, -1]
  scale: 1
- target: 4FGV
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4FGV
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 1, -1]
  scale: 1
- target: 4FGV
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1]
  - [0, 0, 0, 1, 0]
  scale: 1
- target: 4FGV
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 7, 6, 0]
  - [0, 0, -8, -7, 0]
  - [0, 0, -4, -4, 1]
  scale: 1
- target: 4FGV
  name: O(L) generator 8
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 2, 1, 1]
  - [0, -2, 3, 1, 1]
  - [0, 2, -2, 0, -1]
  - [0, 2, -2, -1, 0]
  scale: 1
- target: 4FGV
  name: O(L) generator 9
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0002, 3ICX, 0012.
