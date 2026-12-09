---
tag: 3GYD
name: watson 5:5
latex: watson 5:5
aliases: []
certifications:
  derive: 66a5ea523ca5eecef1ee3b3f31356e7003bf067747fe562a0dcf99219f8b9889
  form.integer_valued: 3a072ed88730ee15215dcf3aa1273c6e84be09021792a0bb301f60fa2d693448
  integral.elementary_primes: 6ae565cc4e123596062018a9de38c81b4ac92d35b4652eb4b155909c3ff7bc83
  integral.genus_symbol: 2e5e0887121890ce2534f9ba334e8c4119c0e9f51aefd13ebdb65d8106fb65b8
  integral.genus_class_count: 91f3af57c143588992f8459f216d3c332675f2d2833697e3ddd00df5ae329bb4
  integral.overlattice_count: 4090b281e700c937b27f955e55e811602e533f6d92ebe7efb60851f74d44d98d
  integral.spinor_genus_count: e448f30aafc087bf8eda177b73e864692b7487c3856058ff4f59151bfd50a0ac
  integral.spinor_genera: fba98bf8d20fda5623a6282d55a4c69f535c6e5d278c2f1bf7393e27f2d8adc4
  integral.hyperbolic_index: 4e724cb669158d1e8366243b30c6391af94bbf29d281712c7c03079c00e5739d
  definite.automorphism_group_order: c6f85bb0737ccfdea24b17add96c49794d842fdb198485ad5e239da5308ff3ae
  definite.automorphism_group_generator_morphisms: 1a4accb4b7f94491408cc6f6c636b5c46cd5356616d06069e1f2aaf147d052c3
rank: 5
gram_tensor:
- [2, -1, -1, -1, 1]
- [-1, 8, 3, 3, -3]
- [-1, 3, 8, 3, -3]
- [-1, 3, 3, 8, -3]
- [1, -3, -3, -3, 8]
signature: [5, 0]
determinant: 3750
definiteness: positive_definite
dual_gram_tensor:
- [17/30, 1/30, 1/30, 1/30, -1/30]
- [1/30, 1/6, -1/30, -1/30, 1/30]
- [1/30, -1/30, 1/6, -1/30, 1/30]
- [1/30, -1/30, -1/30, 1/6, 1/30]
- [-1/30, 1/30, 1/30, 1/30, 1/6]
form:
  integer_valued: true
integral:
  elementary_primes: []
  parity: even
  level: 60
  discriminant_group: [5, 5, 5, 30]
  overlattice_count: 27
  bad_reduction_primes: [2, 3, 5]
  genus_symbol: 'II_{5,0} (2: 1^-4 [2^1]_7; 3: 1^4 3^-1; 5: 1^-1 5^-4)'
  genus_class_count: 1
  spinor_genus_count: 1
  spinor_genera: [1]
  hyperbolic_index: 0
definite:
  minimum: 2
  kissing_number: 2
  automorphism_group_order: 96
  automorphism_group_generator_morphisms: [O(L) generator 1, O(L) generator 2, O(L) generator 3, O(L) generator 4]
  minimal_vectors:
  - [-1, 0, 0, 0, 0]
  - [1, 0, 0, 0, 0]
  perfect: false
  theta_series: [1, 0, 2, 0, 0, 0, 0, 0, 18]
  root_system: [A1]
  roots:
  - type: A3
    scale: 5
    simple_roots:
    - [0, 0, 0, 1, 1]
    - [0, 0, 1, -1, 0]
    - [0, 1, -1, 0, 0]
  - type: A1
    scale: 1
    simple_roots:
    - [1, 0, 0, 0, 0]
root_sublattice:
  invariant_factors: [1, 1, 1, 1]
morphisms:
- target: 3GYD
  name: O(L) generator 1
  matrix:
  - [-1, 0, 0, 0, 0]
  - [0, -1, 0, 0, 0]
  - [0, 0, -1, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 0, 0, -1]
  scale: 1
- target: 3GYD
  name: O(L) generator 2
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 0, 0, 0, -1]
  - [0, 0, 0, 1, 0]
  - [0, 0, 1, 0, 0]
  - [0, -1, 0, 0, 0]
  scale: 1
- target: 3GYD
  name: O(L) generator 3
  matrix:
  - [1, -1, -1, -1, 1]
  - [0, 0, 0, 0, 1]
  - [0, -1, 0, 0, 0]
  - [0, 0, 0, -1, 0]
  - [0, 0, 1, 0, 0]
  scale: 1
- target: 3GYD
  name: O(L) generator 4
  matrix:
  - [1, 0, 0, 0, 0]
  - [0, 1, 0, 0, 0]
  - [0, 0, 1, 0, 0]
  - [0, 0, 0, 0, -1]
  - [0, 0, 0, -1, 0]
  scale: 1
families: []
related: []
references:
- citation: Watson, primitive lattices of class number one, 5:5.
  url: https://www.math.rwth-aachen.de/~Gabriele.Nebe/LATTICES/Classi/watson
---

Source entry `watson:5:5` gives this Gram tensor.
