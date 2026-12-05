---
tag: 4JLM
name: Constructed lattice 4JLM
latex: L_{\mathrm{4JLM}}
certifications:
  derive: 5d292680244c9da476dc08e358b590ff9e8d728fe43f20926e8cd897e92a8c44
  form.integer_valued: 2477908954dfe80f2f4bb11e588f59a485707f16afd6d121c7212b74a8777d96
  integral.elementary_primes: b12f522dac6c9edd908b40b765114e270130e160eba4f6de33ac99600e229f81
  integral.genus_symbol: 65384b856ab7beab1cc743073eb641e266986c0701667f0f4ca6813d2614f927
  integral.genus_class_count: 916b588b0fa6e90010acc5fbce39379c425ac0b264e52ee7551db81b325658d3
  integral.overlattice_count: 6ac01b17522a042495e5d1d563f070493a53f3f2a6fcdd6bcee4f8a2e29ca603
  integral.spinor_genus_count: 1db890764c9185271bfc89403ea4ae360e3092b7b4cc6f60cf6134072e93ed8d
  integral.spinor_genera: 353fea2dd653789d8324d2369ce77013be5d8ec3d3324210b1e2051acc76e418
  automorphisms.automorphism_group_order: 3f151fe5399fa2952cc40ceb89a3b4e015db649c6cfd5b4c078ccb6c591028af
  automorphisms.automorphism_group_generator_morphisms: ce0ef5f094af89bc97045628940d03ef7e1a471fa49f5b391014be3c17605d3b
  integral.primitive_orbits: 1a17a79f0734855675125202e194380b057461c902a17bccffb51bc0795e59d3
  integral.modular_scale: 3d2008a15b8b7fc06341c6dfa70d5957260e0b3323a76f727d7f2c63a8216921
  integral.anisotropic_primes: 111ca0dbf7734c26de9a29763bd680e40dae8814bd41a686a6a88ae2224f284e
  integral.local_representations: ec051264de3198839ebb03c604199c7fcca2eeb8b0a6c64b976df126d2eaf7f9
  integral.local_densities: e97291031531b3bfedff60c075d4291543bbc056c184a33cd11b784be9087525
rank: 5
gram_tensor:
- [1, 0, 0, 0, 0]
- [0, -2, 0, 0, 0]
- [0, 0, -2, 0, 0]
- [0, 0, 0, -2, 1]
- [0, 0, 0, 1, -2]
signature: [1, 4]
determinant: 12
definiteness: indefinite
dual_gram_tensor:
- [1, 0, 0, 0, 0]
- [0, -1/2, 0, 0, 0]
- [0, 0, -1/2, 0, 0]
- [0, 0, 0, -2/3, -1/3]
- [0, 0, 0, -1/3, -2/3]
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
  genus_symbol: 'I_{1,4} (2: [1^-3 2^2]_7; 3: 1^4 3^1)'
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
    densities: [1, 1, 3/4, 17/16, 1, 1, 5/4, 17/16]
  - prime: 3
    densities: [8/9, 8/9, 34/27, 8/9, 8/9, 32/27, 8/9, 8/9]
automorphisms:
  automorphism_group_order: aleph0
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4, O(L) generator 5, O(L) generator 6, O(L) generator 7, O(L) generator 8, O(L) generator 9]
indefinite:
  isotropic: true
morphisms:
- target: 4JLM
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 4JLM
  name: O(L) generator 2
  matrix:
  - [3, 0, -4, 0, 0]
  - [0, 1, 0, 0, 0]
  - [2, 0, -3, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4JLM
  name: O(L) generator 3
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 1, -1]
  scale: 1
- target: 4JLM
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 0, 1]
  - [0, 0, 0, 1, 0]
  scale: 1
- target: 4JLM
  name: O(L) generator 5
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4JLM
  name: O(L) generator 6
  matrix:
  - [5, 4, -4, 2, 2]
  - [-2, -1, 2, -1, -1]
  - [2, 2, -1, 1, 1]
  - [-2, -2, 2, 0, -1]
  - [-2, -2, 2, -1, 0]
  scale: 1
- target: 4JLM
  name: O(L) generator 7
  matrix:
  - [19, 0, -24, 6, 6]
  - [0, 1, 0, 0, 0]
  - [12, 0, -15, 4, 4]
  - [-6, 0, 8, -1, -2]
  - [-6, 0, 8, -2, -1]
  scale: 1
- target: 4JLM
  name: O(L) generator 8
  matrix:
  - [9, 4, -12, 0, 0]
  - [-2, 0, 3, 0, 0]
  - [6, 3, -8, 0, 0]
  - [0, 0, 0, 1, 0]
  - [0, 0, 0, 0, 1]
  scale: 1
- target: 4JLM
  name: O(L) generator 9
  matrix:
  - [13, 0, -12, 12, 0]
  - [0, 1, 0, 0, 0]
  - [6, 0, -5, 6, 0]
  - [-8, 0, 8, -7, 0]
  - [-4, 0, 4, -4, 1]
  scale: 1
related:
- tag: '0001'
  relation: This presentation is obtained by orthogonal sum of 0001, 3ICX, 3ICX, 3ID0.
- tag: 3ICX
  relation: This presentation is obtained by orthogonal sum of 0001, 3ICX, 3ICX, 3ID0.
- tag: 3ID0
  relation: This presentation is obtained by orthogonal sum of 0001, 3ICX, 3ICX, 3ID0.
---

The selected Gram tensor is obtained by orthogonal sum of 0001, 3ICX, 3ICX, 3ID0.
