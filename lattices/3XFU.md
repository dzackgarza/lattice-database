---
tag: 3XFU
name: Constructed lattice 3XFU
latex: L_{\mathrm{3XFU}}
certifications:
  derive: 3231915ee8d5f3aea5882deac33586c7f276910ee8527d267b6dee696029603a
  form.integer_valued: d7e572d26c577bf6ecfb947d8a0babce119adbd703f29f1bb01dac9b059cb8e5
  integral.elementary_primes: 73af86808c42aefb6f53d34bd7d98c0c92c03806ee028686a00b1def11ae4255
  integral.genus_symbol: 4219c6384622abf4f8481cda26491d8de7c0ede0b7aaf9eaecf8ed74e0aabd6f
  integral.genus_class_count: 9d542f7521151b281fb9f0bc0c2e448cf76ab5f3a4ea8d6706eee97033a4082b
  integral.overlattice_count: 6da8e1e45d3aca3b6fc86b809849ae9dc5a15eec9fb9e12d6b271a1d0305675b
  integral.spinor_genus_count: fcf3b873f0a80f2c726328feffdfa3d954c295e4632b4b30f552f49174a69ea2
  integral.spinor_genera: ed56dd1f862762574feb29425b3f6434c74d4cad71b5bd305ca23513375ccc73
  integral.hyperbolic_index: 20a1d1deaabbac948a8f7cf5b77acf52d08c24f3bca357fcd22e63439c271970
  automorphisms.automorphism_group_order: ba338ee615e80d9d8173f663fbb95ccf527b7ca72b18e297c8d7b8b39899b76b
  automorphisms.automorphism_group_generator_morphisms: 44dc187b90a9dbeb11708880b935da458db0e6a9d1914c061a5ad0156d20291f
  integral.primitive_orbits: a2f5dbdf784cd5f16746cea56ef857087344395dd82b52a5470c3a21deb33b2a
  integral.modular_scale: dff71859bff0675cb4bd06d0457db2b0a2d143a43bc9400e30c77962f36e9930
  integral.anisotropic_primes: a98de7eea1cf5ba4ddebd3d144de72c8499af510eb4e0972663c37847a15b94b
  integral.local_representations: 452580816a4900992a814a57f1cc39be1a8d00e511e05efbf35e0940f611f0ba
  integral.local_densities: c567f2b7ab1cef88d04a445c65185f309955e3a5967589d9c46e6e6bff67198f
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1, 0, 0, 0]
- [0, 0, -2, 0, 0]
- [0, 0, 0, 2, -1]
- [0, 0, 0, -1, 2]
signature: [4, 1]
determinant: -6
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, 1, 0, 0, 0]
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
  discriminant_group: [6]
  overlattice_count: 1
  bad_reduction_primes: [2, 3]
  genus_symbol: 'I_{4,1} (2: [1^-4 2^1]_1; 3: 1^-4 3^-1)'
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
      constant: 2
      z: []
      w: []
    Otilde+:
      constant: 2
      z: []
      w: []
    SOtilde:
      constant: 2
      z: []
      w: []
    SOtilde+:
      constant: 2
      z: []
      w: []
  anisotropic_primes: []
  local_representations: []
  local_densities:
  - prime: 2
    densities: [1, 17/16, 1, 7/8, 1, 7/8, 1, 145/128]
  - prime: 3
    densities: [10/9, 10/9, 20/27, 10/9, 10/9, 22/27, 10/9, 10/9]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7]
indefinite:
  isotropic: true
morphisms:
- target: 3XFU
  name: O(L) generator 1
  matrix:
  - [-3, 0, -4, 0, 0]
  - [0, 1, 0, 0, 0]
  - [2, 0, 3, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3XFU
  name: O(L) generator 2
  matrix:
  - [0, -1, -2, -2, 1]
  - [-1, 0, -2, -2, 1]
  - [1, 1, 3, 2, -1]
  - [-1, -1, -2, -1, 1]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3XFU
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 1, -1]
  scale: 1
- target: 3XFU
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, -1]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 3XFU
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 7, 6, 0]
  - [0, 0, -8, -7, 0]
  - [0, 0, -4, -4, 1]
  scale: 1
- target: 3XFU
  name: O(L) generator 6
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 3XFU
  name: O(L) generator 7
  matrix:
  - [0, 1, 0, 0, 0]
  - [1, 0, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICX, 0012.
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICX, 0012.
- tag: '0012'
  relation: This presentation is obtained by orthogonal sum of 0001, 0001, 3ICX, 0012.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 0001, 3ICX, 0012.
