---
tag: 5ESW
name: Constructed lattice 5ESW
latex: L_{\mathrm{5ESW}}
certifications:
  derive: 772007eb68ebf86769e12c14070ea6544bd764836e177ab684322bf2bb61f7a8
  form.integer_valued: 99b95803b813c507a216f34dea9aef230e2176b7db88466f11b973bd38908af3
  integral.elementary_primes: a03934b7b3dbb522ca79220965e8a8bb902e8b4777b02101e88d4b1f1676f0f4
  integral.genus_symbol: 57134a7312eae58155cbf99ebd3d29ba6edb5f1b40885e245e90a738f65d8a02
  integral.genus_class_count: 62eb0a34d58afd88bb1b74901bed9bd5b7dbc068c8a159a106ec39d2d7724927
  integral.overlattice_count: 3ce67865929d77c775d4771974fb2e866c472b2d7a8c96716cebfc0d842ed36c
  integral.spinor_genus_count: e527756af8942c6dbe6f6d47208dd2532dd119454afe382945357c17f260f8e0
  integral.spinor_genera: c3eca51336de1fc4dcdf1730f4ab33a03a4779311e4df06dda6429cf76c29276
  integral.hyperbolic_index: 029e4c1b0dd4c5851192e0b5e79ce0b1743d2a5cd7103b32ceae9d40a1bf9904
  automorphisms.automorphism_group_order: 0eac2a0788cf602b70053d4c799b221c938121fd20b6ded211aa8e2893aaea35
  automorphisms.automorphism_group_generator_morphisms: e62f6b13c8f6e39a2b502a5febcfc04ef3bfad6885fedf4cb53f871053c07f65
  integral.primitive_orbits: 7ede52af5052ccfbf961a4a6292fbb09db315c7240514af5810b69cdbd6032d3
  integral.modular_scale: aa923ff499bd9e0b841a935fc77940e23212c8d489574c8cbf8e028e8bdd8707
  integral.anisotropic_primes: b68646f5d13f57aec6e1051a561cae617fc9a0348d3f1bb390185f3c63aa6763
  integral.local_representations: b48ec468db0522a5053b9eeeb64240a22c901f4b918681ebd79858090a05cfcf
  integral.local_densities: 812077dd5992f4b87c16d5962a45ab5546221c8c30dd706121d9c0c71179ecb2
rank: 5
gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, 0, -1, 0, 0]
- [0, -1, 0, 0, 0]
- [0, 0, 0, -2, 1]
- [0, 0, 0, 1, -2]
signature: [1, 4]
determinant: 3
definiteness: indefinite
dual_gram_tensor:
- [-1, 0, 0, 0, 0]
- [0, 0, -1, 0, 0]
- [0, -1, 0, 0, 0]
- [0, 0, 0, -2/3, -1/3]
- [0, 0, 0, -1/3, -2/3]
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
  genus_symbol: 'I_{1,4} (2: [1^-5]_7; 3: 1^4 3^1)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 1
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
    densities: [5/4, 5/4, 5/8, 25/32, 5/4, 5/4, 7/8, 25/32]
  - prime: 3
    densities: [8/9, 8/9, 34/27, 8/9, 8/9, 32/27, 8/9, 8/9]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6]
indefinite:
  isotropic: true
morphisms:
- target: 5ESW
  name: O(L) generator 1
  matrix:
  - [-1, 0, 2, 0, 0]
  - [2, 1, -2, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5ESW
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 5ESW
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 1, -1]
  scale: 1
- target: 5ESW
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1]
  - [0, 0, 0, 1, 0]
  scale: 1
- target: 5ESW
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, -1, 1, 1]
  - [0, 0, 1, 0, 0]
  - [0, 0, 1, 0, -1]
  - [0, 0, 1, -1, 0]
  scale: 1
- target: 5ESW
  name: O(L) generator 6
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
related:
- tag: 3ICW
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICY, 3ID0.
- tag: 3ICY
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICY, 3ID0.
- tag: 3ID0
  relation: This presentation is obtained by orthogonal sum of 3ICW, 3ICY, 3ID0.
---

The selected Gram tensor is obtained by orthogonal sum of 3ICW, 3ICY, 3ID0.
