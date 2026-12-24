---
slug: even-unimodular
name: Indefinite even unimodular lattices II(p,q)
parameters:
  p:
    minimum: 1
  q:
    minimum: 1
constraints:
- (p - q) % 8 == 0
construction: II(p, q)
rank: p + q
signature: [p, q]
---

$II_{p,q}$ for $p, q \geq 1$ and $p \equiv q \pmod 8$: $\min(p, q)$ copies of the hyperbolic plane $U$ and then $|p - q|/8$ copies of $E_8$, scaled by $-1$ when $q > p$.
An indefinite even unimodular lattice is determined up to isometry by its signature (J.-P. Serre, *A Course in Arithmetic*, Springer, 1973, Chapter V, Section 2). A definite one is not, so the family has no definite member.
