---
tag: 4FOB
name: Constructed lattice 4FOB
latex: L_{\mathrm{4FOB}}
certifications:
  derive: 06d45df6b7dd9983fdabe3878ba75307956f983d4b9921957856c18174d30075
  form.integer_valued: f4f59afcd02b87bc63ab9781a51e0fc76372f018f554879ac4a4d17fb64d91c7
  integral.elementary_primes: 8664a2d0420cb0e78b1160b10baf15ff1ab5e10335f4430a5957cd250ff9b9fe
  integral.genus_symbol: 30199775ce5ace22d0ccfa11707fe6fda6a4624e34d8aa7a90c8be8edefde487
  integral.genus_class_count: 7c2c72b65bb7e83971864debb1af3b4469b29821b798a230e541661a505b781c
  integral.overlattice_count: daa3485274dd9e55dfaa38f89cab75d2ecc98002cf4fa862988ba55705fb20da
  integral.spinor_genus_count: 848c53f221db6eba75791bb960a03361f6081b70670d9946e014c4c8e93248fa
  integral.spinor_genera: 54a0399efa28e1d095b93b40cd4d7e86fe57df27ef49184310b2600f35cd4079
  automorphisms.automorphism_group_order: c4cea149af8cd8da6bd5612e03cbffbb1a7a1fa4539f494c62f126acf0a5a819
  automorphisms.automorphism_group_generator_morphisms: 6aff13d7073c61d390863b905511e2d1daca4b2839f69f48687d59986dde5c1e
  integral.primitive_orbits: b48f589a3bf79d63f068d11cc7564e0b8af87fa54ca1d8e7c35597e1d7231587
  integral.modular_scale: ac311598e833fabcb2606d9e2f02e29af9404d974464d1ad21227d4f0e9c953b
  integral.anisotropic_primes: d9c751fdc5888ed86278cf81aeda7365ea9afe0d6b144d3a1e4d6f322bb631e2
  integral.local_representations: 5435da118c30a03e1e5836de3b67919149fc1f2f8d7e2f535e026c81e5aa2e8b
  integral.local_densities: b8acc3f2df7e1e1997336fee02a91656dafbb6bc504c5ba13d56e82c0b4ebd0a
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 2, 0, 0, 0]
- [0, 0, -2, 0, 0]
- [0, 0, 0, 2, -3]
- [0, 0, 0, -3, 6]
signature: [4, 1]
determinant: -12
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1/2, 0, 0, 0]
- [0, 0, -1/2, 0, 0]
- [0, 0, 0, 2, 1]
- [0, 0, 0, 1, 2/3]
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
    Otilde:
      constant: 3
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
- target: 4FOB
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 4FOB
  name: O(L) generator 2
  matrix:
  - [-1, 2, -2, 0, 0]
  - [1, 0, 1, 0, 0]
  - [1, -1, 2, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4FOB
  name: O(L) generator 3
  matrix:
  - [-1, 0, -4, -2, 0]
  - [0, 1, 0, 0, 0]
  - [2, 0, 5, 2, 0]
  - [-4, 0, -8, -3, 0]
  - [-2, 0, -4, -2, 1]
  scale: 1
- target: 4FOB
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4FOB
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 1, -1]
  scale: 1
- target: 4FOB
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, -1, 3]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4FOB
  name: O(L) generator 7
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 7, 0, 6]
  - [0, 0, -12, 1, -12]
  - [0, 0, -8, 0, -7]
  scale: 1
- target: 4FOB
  name: O(L) generator 8
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 2, 1, 0]
  - [0, -2, 3, 1, 0]
  - [0, 4, -4, -1, 0]
  - [0, 2, -2, -1, 1]
  scale: 1
- target: 4FOB
  name: O(L) generator 9
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 0002, 3ICX, 3ID4.
- tag: '0002'
  relation: This presentation is obtained by orthogonal sum of 0001, 0002, 3ICX, 3ID4.
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 0001, 0002, 3ICX, 3ID4.
- tag: 3ID4
  relation: This presentation is obtained by orthogonal sum of 0001, 0002, 3ICX, 3ID4.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0002, 3ICX, 3ID4.
