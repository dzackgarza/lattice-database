---
tag: 3VPR
name: Constructed lattice 3VPR
latex: L_{\mathrm{3VPR}}
certifications:
  derive: 0cc40efb9d5cfbfe6254aed471646dd7e4a5f4e4b15013b4fad5923e9c44c364
  form.integer_valued: bfc338cd19c8823c6ee49fb50aefdd0b7229aa196b43f91f2bedac38c2951dbf
  integral.elementary_primes: a90064cbef2ebdfd36a8dde1597c507bab6b02702563a6659a1643116ba39c94
  integral.genus_symbol: f5419a8125eb59a2bf051458a447ba191f54dda77f6ab3ee7d1a74b9ca24fba7
  integral.genus_class_count: ab54d31f8c1d06231c4856c98583c11dfefe368ef01fc62e2a947953a5d385d2
  integral.overlattice_count: f52eecfde4e3125e77342a582a572e9dfa87afe182de7dca3748eeeef76ac7c1
  integral.spinor_genus_count: bfcb6e3390f8b0e9947d33fbc850f58d3c53c11febf3db854453c92e7517acf4
  integral.spinor_genera: b4272af41ab079eec6eb0c1c5e327a017065940a05dad55fef7351f93fd89e98
  automorphisms.automorphism_group_order: 61be7c94848eeeaa538dc966fff2c904be2361ac34243e2680ae276cfd05de89
  automorphisms.automorphism_group_generator_morphisms: 3147bc2f35ec012d3f5a121e80786453be12e4434c9f51c4bb72be0ff62183e7
  integral.primitive_orbits: da46d28f63edb03e5ece3a74acb31937f12e5db795102364a787ea6fdb26233d
  integral.modular_scale: f301fa5a6d13663ec9cc6802e87d1bcc675a98be0de96e5ad10ad6c32ce3144d
  integral.anisotropic_primes: c3405d490cd2e135580ac0b894ce1cd4cc0d491d6052c12d1eadc9d401c325a2
  integral.local_representations: 554c53edeff7bd37866e6dbaa2abd28edfdaf2d132c2582f1fb91c23240faaf9
  integral.local_densities: b16ff000a8fceed149212a41db76ef05953f7f40cdfc2d3569994826f90c3850
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, 2, 0, 0]
- [0, 0, 0, 0, -2]
- [0, 0, 0, -2, 0]
signature: [4, 1]
determinant: -8
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, 1/2, 0, 0]
- [0, 0, 0, 0, -1/2]
- [0, 0, 0, -1/2, 0]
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
  genus_symbol: 'I_{4,1} (2: [1^2 2^3]_3)'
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
    densities: [1, 5/4, 1, 5/4, 1, 7/8, 1, 25/32]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7]
indefinite:
  isotropic: true
morphisms:
- target: 3VPR
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 3VPR
  name: O(L) generator 2
  matrix:
  - [-1, -2, 0, -2, -2]
  - [-2, -1, 0, -2, -2]
  - [0, 0, 1, 0, 0]
  - [1, 1, 0, 2, 1]
  - [1, 1, 0, 1, 2]
  scale: 1
- target: 3VPR
  name: O(L) generator 3
  matrix:
  - [-3, 0, -4, -4, -4]
  - [0, 1, 0, 0, 0]
  - [-2, 0, -1, -2, -2]
  - [2, 0, 2, 3, 2]
  - [2, 0, 2, 2, 3]
  scale: 1
- target: 3VPR
  name: O(L) generator 4
  matrix:
  - [-1, 0, 0, -4, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [2, 0, 0, 4, 1]
  scale: 1
- target: 3VPR
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3VPR
  name: O(L) generator 6
  matrix:
  - [0, -1, 0, -2, 0]
  - [-1, 0, 0, -2, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [1, 1, 0, 2, 1]
  scale: 1
- target: 3VPR
  name: O(L) generator 7
  matrix:
  - [-1, 0, 0, 0, -2]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [1, 0, 0, 1, 1]
  - [0, 0, 0, 0, 1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0002, 3ICZ.
- tag: '0002'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0002, 3ICZ.
- tag: 3ICZ
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 0002, 3ICZ.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0001, 0002, 3ICZ.
