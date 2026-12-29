# Lattice database

A database of lattices and the mathematical knowledge accumulated about them.
A *lattice* here is a free module $L$ of finite rank over $\mathbb{Z}$ with a symmetric bilinear form $b \colon L \times L \to \mathbb{Q}$.
The form can be definite, indefinite or degenerate, and its values need not be integers.

Each lattice has one record. The record of a lattice about which something particular is stored is a Markdown file, the *card* `lattices/<TAG>.md`: its YAML front matter is the record, and its body is prose about the lattice.
A lattice that is only an orthogonal sum of standard lattices has no file. It is a member of a family in `lattice-families/`, which states the summands and the rule once, and its record is generated from them ("Families of orthogonal sums" below).
The build reads the records, writes one page for each lattice, and writes one table, with one row per record, that the database page filters, sorts and exports.

The cards are the durable store of computations: invariants, identifications, relations
and maps. A lattice's Gram tensor supplies the input for further computations owned by
`dzack_research.preamble`. As those computations finish, their results become stored
knowledge about that lattice. A fixed collection of lattices can therefore support an
expanding corpus of mathematical results.

A stored field and its certificate describe two parts of that knowledge. The field
holds the value; the certificate records the completed computation or cited proof
that establishes it. For example, a genus class count transcribed from a table supplies
a source claim. A completed preamble computation of that count supplies independent
computational evidence, whether it confirms the claim or replaces it.

The site is served locally at <http://lattice-database.localhost/>, and published at <https://dzackgarza.github.io/lattice-database/> by `.github/workflows/pages.yml`. Its mathematics comes from `dzack_research.preamble` in the [research repository](https://github.com/dzackgarza/research): every recipe and workflow puts that repository's `src/` on `PYTHONPATH` (locally `~/research/src`).

## Layout

| Path | Contents |
| --- | --- |
| `lattices/<TAG>.md` | The record and the prose of one lattice |
| `geometric-objects/<slug>.md` | One locally ringed geometric space, its specialized data and cited prose |
| `geometric-families/<slug>.md` | One parameterized geometric family and its cited prose |
| `graphs/<slug>.md` | One weighted graph with stored classification labels and cited prose |
| `lie-groups/<slug>.md` | One Lie group as its own mathematical object; real orthogonal groups use canonical cards `o-p-q` with `p <= q` |
| `arithmetic-groups/<slug>.md` | One arithmetic subgroup attached to a lattice, with its ambient Lie group and parent arithmetic group when applicable |
| `genera/` | Genus records with representative isometry classes and mass |
| `lattice-families/<slug>.md` | One infinite family of lattices given by one construction in named integer parameters, with rank, signature and cited prose; or one family of the orthogonal sums of a list of lattices, with the permanent tags of its members |
| `lattice-polytopes/`, `toric-varieties/` | Based lattice polytopes, polar duals and normal-fan toric varieties |
| `geometric-maps/`, `moduli-problems/` | Geometric maps, fibrations and specified moduli problems |
| `integral-local-systems/`, `picard-fuchs-operators/` | Integral monodromy and period operators with geometric realizations |
| `geometric-bibliography.bib` | BibTeX entries cited by geometric object and family prose |
| `families.yaml` | Every family that a record may name, with one line of its meaning |
| `retired-tags.yaml` | Every permanent tag whose former record has been retired, with the reason and its current owner when one exists |
| `pages/<slug>.md` | One collection page: conditions on the database rows, and prose |
| `theory/<slug>.md` | One theory page: the definitions and conventions that the other pages link to |
| `src/latticedb/model.py` | The schema of a lattice card, including its outgoing morphisms, and its validators |
| `src/latticedb/geometric.py` | The schema of geometric families, projective varieties, manifolds and symmetric spaces |
| `src/latticedb/graphs.py` | Schema for weighted vertices, edges and stored graph-classification labels; no diagram recognition |
| `src/latticedb/catalogues.py` | Schemas of Lie groups, arithmetic groups, genera, polytopes, toric varieties, maps, local systems and operators |
| `src/latticedb/records.py` | Calls preamble-owned lattice operations for enrichment/CI verification and serializes returned values; writes cards as files |
| `src/latticedb/legacy_morphisms.py` | Restores explicit morphism scales from matching cards at the pinned import revision, whose schema declared omitted scales as 1; it leaves later morphisms unknown. It reads that revision from a checkout through `git`, or from a snapshot directory holding the revision's cards, so a checkout without the history, such as CI's single-commit clone, can read the same source |
| `src/latticedb/nebe_sloane.py` | Reads an entry of the Catalogue of Lattices (G. Nebe, N. J. A. Sloane) and writes it as the declared fields of a record |
| `src/latticedb/hashimoto.py` | Reads Tables 10.2 and 10.3 of Hashimoto for source intake and provenance collation; it is not part of mathematical verification |
| `src/latticedb/hoehn_mason.py` | Reads the Höhn--Mason ancillary data for source intake and provenance collation; it is not part of mathematical verification |
| `src/latticedb/genus.py`, `sage_genus.py` | Certification dispatch/serialization adapters for preamble-owned genus and orthogonal-group operations; they contain no lattice algorithms |
| `src/latticedb/corpus.py` | Reads every stored record and validates only the shape of each file |
| `src/latticedb/site.py` | Builds the site |
| `src/latticedb/templates/`, `assets/` | Page templates, styles and the database script |
| `sources/nebe_sloane/union.gz`, `<ENTRY>.json` | The catalogue's standard-format union archive and stored entries read from it or from individual pages |
| `sources/nipp/` | Nipp's quaternary and quinary source tables, read by `src/latticedb/nipp.py` |
| `sources/brandt_intrau/` | Brandt–Intrau–Schiemann's odd and even ternary form tables, read by `src/latticedb/brandt_intrau.py` |
| `sources/watson/watson.txt` | Watson's single-class genus representatives, read by `src/latticedb/watson.py` |
| `sources/normalized/*.jsonl.gz` | Reproducible source-row index: parsed Nipp, Brandt–Intrau–Schiemann, and Watson rows, plus every named Nebe–Sloane archive entry with its source sections and ordinal; the index computes no new mathematical invariants |
| `failures/` | The manual triage ledger for failed certification computations, one shard per group of card tags: each entry with its defining inputs, stderr, runtime, CI provenance and retry history |
| `sources/hashimoto/table_10_2.json`, `table_10_3.json` | Tables 10.2 and 10.3 of K. Hashimoto, arXiv:1012.2682, as printed, each row linked to the records of $\Lambda_G$ and $\Lambda^G$ by a twist and a change of basis |
| `sources/hoehn_mason/leech.json`, `lattices_<i>_<j>.json` | The Leech lattice and the 40 entries `lattices[i,j]` of the Magma file of G. Höhn and G. Mason, arXiv:1505.06420, whose coinvariant lattice is $\Lambda_G(-1)$ for a row of Table 10.2 of Hashimoto: the bases and the stabilizer generators as printed, each linked to its record by a twist and a change of basis |
| `tests/` | Tests of the validators, of the record commands and of the built site |

## Geometric objects

Each file in `geometric-objects/` has one permanent slug and a `kind` that names its mathematical category.
The current card kinds are `projective_complex_variety`, `complex_manifold`, `riemannian_symmetric_space` and `hermitian_symmetric_space`. They share a locally ringed-space record identity; fields belong to the category in which they are defined.

The category relations are refinements and structure-changing functors.
Schemes over $\mathbb C$ include smooth projective complex varieties.
Complex analytic spaces include complex manifolds.
Topological manifolds admit PL or differentiable refinements; a $C^\infty$ manifold has a sheaf of smooth functions and can carry a Riemannian metric.
A Hermitian symmetric space is both a Riemannian symmetric space and a complex manifold with a compatible Hermitian structure.
Analytification sends a finite-type complex scheme to a complex analytic space.
Its source and result are separate linked cards through `analytic_space` and `algebraic_model`. Forgetting a metric or changing a structure sheaf is a functor between categories.

A `projective_complex_variety` card describes a smooth connected projective complex variety or a class whose stated invariants are constant.
Its `dimension` is complex dimension; its required `hodge_poincare` is the Hodge–Poincaré series.
Symmetric-space cards give the connected group quotient, isotropy group, defining involution and metric normalization.
Their `rank` is symmetric-space rank.
A Hermitian card also gives complex dimension and can state its bounded realization and the parabolic presentation of its compact dual.
A compact dual is another symmetric-space card; a projective algebraic model of its analytic space has its own card.

The `diagrams` field on a symmetric-space card links to graph cards.
A graph card stores arbitrary YAML vertex and edge weights, edge direction, a named edge relation, and optional source-stated or preamble-computed `properties` labels.
Parallel edges and loops are permitted.
Coxeter, Dynkin, Satake or Vinberg recognition belongs to the preamble; lattice-db may request that recognition while validating, enriching, certifying, indexing or rendering a card, but contains no independent recognition algorithm.

On projective variety cards, `hodge_poincare` stores the nonzero terms of $H_X(u,v)=\sum_{p,q}h^{p,q}u^pv^q$, where $h^{p,q}=\dim_{\mathbb C}H^q(X,\Omega_X^p)$.
Each term has `p`, `q` and a positive `coefficient`; omitted terms have coefficient zero.
The optional `symmetry_group` is stored data.
Any derivation or validation of Hodge symmetry, Betti numbers, Euler characteristics or the symmetry group is delegated to the preamble; lattice-db may call those preamble operations as part of its database workflows but does not implement the mathematics itself.

`geometric-families/` holds parameterized families.
An instance names its `family` slug and integer `family_parameter`; verification checks that the family exists and that the parameter meets its minimum.
Each instance retains its own Hodge series.
`local_deformation_dimension` records the dimension of an unobstructed local complex deformation space.
`chern_numbers` stores source-stated or preamble-computed Chern-number index tuples and integral values; the schema only prevents duplicate index tuples.
The optional `betti_numbers` stores $b_0,\dots,b_{2n}$, $b_k=\operatorname{rank}H^k(X;\mathbb Z)$ for $n$ the complex dimension, and the optional `euler_characteristic` stores $\chi(X)$; both are transcribed from the card's source or computed by the preamble.
The schema checks only that `betti_numbers` has $2n+1$ entries.

An optional `cohomology_lattices` entry identifies $H^k(X;\mathbb Z)$ modulo torsion with a tagged lattice, under the named pairing and integer scale.
Verification checks that the tag exists and, when the card stores $b_k$, that the tagged lattice has rank $b_k$: the entry asserts an isomorphism with $H^k(X;\mathbb Z)/\mathrm{tors}$, whose rank is $b_k$ by definition.
Any comparison with Hodge numbers is a mathematical operation and therefore belongs to the preamble.
The pairing names the form: the Hodge numbers alone do not determine it.
The geometric object page links to the lattice page, and the lattice page links back.

```yaml
slug: k3-surface
name: Complex projective K3 surface
kind: projective_complex_variety
dimension: 2
hodge_poincare:
- {p: 0, q: 0, coefficient: 1}
- {p: 0, q: 2, coefficient: 1}
- {p: 1, q: 1, coefficient: 20}
- {p: 2, q: 0, coefficient: 1}
- {p: 2, q: 2, coefficient: 1}
symmetry_group: D4
local_deformation_dimension: 20
betti_numbers: [1, 0, 22, 0, 1]
euler_characteristic: 24
chern_numbers:
- {indices: [2], value: 24}
cohomology_lattices:
- degree: 2
  pairing: the cup-product intersection form
  tag: 027E
  scale: 1
```

The body of each geometric file is Pandoc Markdown.
Cite BibTeX keys from `geometric-bibliography.bib` with Pandoc citation syntax such as `[@Huybrechts2016K3]`. The site lists families and objects at `geometric-objects.html` and serves their pages under `geometric-families/` and `geometric-objects/`.

## Related mathematical records

Each additional catalogue uses one Markdown file per permanent slug.
Its front matter is parsed when the corpus is read.
`latticedb verify` checks structural/reference coherence and may call preamble-owned constructions and invariants to validate mathematical claims; it never reimplements those checks locally.
These records remain distinct from the lattice, geometric object and geometric family records they link.

| Catalogue | Defining data and links |
| --- | --- |
| `arithmetic-groups/<slug>.md` | One stored arithmetic subgroup $\Gamma\leq O(L)$, including standard subgroups (`O`, `SO`, `O+`, `SO+`, `Otilde`, `SOtilde`, `Otilde+`, `SOtilde+`) or named subgroups such as $\Gamma_{\mathrm{En},2}$. Its generators name self-isometries stored on the lattice card, and `index_in_orthogonal_group` is its index in $O(L)$; `latticedb certify` computes both for a card that states a `standard_name`, and a source-stated value is certified by its citation. It may also state relators, abstract structure, order, parent, a stabilized object, a hyperbolic chamber, orbit representatives, and the counts `line_orbits`, `plane_orbits` and `flag_orbits` of its orbits of primitive isotropic lines, of primitive isotropic planes and of isotropic flags (a flag count requires both counts it joins). |
| `genera/` | Signature, determinant, parity, genus symbol, representative lattice tags, class number, completeness and rational mass. For a complete list with known group orders, verification asks the preamble to compare the mass with $\sum 1/|O(L_i)|$. |
| `lattice-families/`, named parameters | Named integer `parameters` with their bounds, `constraints` such as `(p - q) % 8 == 0`, and the `construction` of a member, such as `Sum((II(1, 1), 2), (Line(-2), 2), Line(-2*d))`, whose integers are arithmetic in the parameters. `rank` and `signature` can be arithmetic in the parameters too. The schema checks the syntax, and that each parameter occurs. A member is named by the slug and its parameters, and has no tag unless a record states its tensor. |
| `lattice-families/`, orthogonal sums | The blocks, the bounds and the permanent tags of the members ("Families of orthogonal sums" below) |
| `lattice-polytopes/` | Vertices in a based free abelian group, ambient rank, source identifier, reflexivity, polar dual, and optional Delaunay sphere tied to a quadratic lattice. A toric ambient lattice is not the quadratic lattice of a lattice record. |
| `toric-varieties/` | A polytope and its normal fan, with optional subdivision rays. |
| `geometric-maps/` | Source and target geometric records; a fibration also names its generic fiber and can state its singular locus. |
| `moduli-problems/` | A family, moduli dimension, optional polarization orbit and arithmetic subgroup. |
| `integral-local-systems/` | A fibration over a smooth base, its source family, cohomological degree and rank; optional integral fiber lattice and matrices of monodromy around named loops. |
| `picard-fuchs-operators/` | Exact rational polynomial coefficients of $\sum_i a_i(x)(x\,d/dx)^i$, coordinate, normalization, singularities and exponents; each realization names a family, period and relation to the operator. |

`dual_gram_tensor` stores $G^{-1}$, so $L^*$ is a derived object of the lattice card rather than another card.
`integral.level` is the least $k$ for which $k b(x,x)$ is even on $L^*$; enrichment computes it for every nondegenerate lattice as half the level of $L(2)$, which is even with $L(2)^* = \tfrac12 L^*$; certification stores `integral.modular_scale` from `L.modular_scale()`: the $k$ with $L\cong L^*(k)$, or `false` when there is none.
A chosen isometry $L\to L^*(k)$, when one is worth storing, belongs to the `morphisms` data of the card of $L$ rather than to a separate morphism file.

A scaled dual $L^*(k)$ with $k \neq 1$ is a different lattice object, with Gram tensor $kG^{-1}$, and may have its own card.
A source title containing the word “dual” therefore does not by itself make a card redundant; only the raw dual $L^*$ is derived automatically from the owner card.

`definite.minimal_vectors` is a complete shell in the record basis, computed from `L.shortest_vectors()`; the schema checks that it has `kissing_number` distinct vectors of the record rank.
Enrichment computes `definite.perfect` from the preamble operation `L.is_voronoi_perfect()`. `definite.regular` applies to every definite integral lattice, and `definite.spinor_regular` is asked of every one of them: spinor genera are defined from rank 3, and on a binary lattice the owner refuses the call, which `certify` records as its refusal rather than withholding the request.
Certification stores `true` when the genus, or the spinor genus, of $L$ has one class, since then it holds only $L$.
The forms of the list of Jagy, Kaplansky and Schiemann, which contains every regular primitive positive ternary form, and of Jagy's list of the spinor regular forms that are not regular, which Earnest and Haensch prove complete, are cards: `just regular-ternaries` writes each row as a card, or adds its value to the card that already states its Gram tensor, and certifies the value by the row's citation, which also names the source that proves it.
A regular form is spinor regular, because its spinor genus lies in its genus, so each form of the first list also stores `definite.spinor_regular`, certified by its row's citation together with the definition of spinor regularity in Earnest and Haensch.
The 14 forms that Lemke Oliver proves regular under the generalized Riemann hypothesis store `true under GRH` for both fields.
A cited value is never recomputed.
For any other lattice, `L.is_regular()` or `L.is_spinor_regular()` searches for a value that the genus, or the spinor genus, represents and $L$ does not, and certification stores `false` when it finds one.
For a primitive ternary form the search always ends, because both lists are complete.
Otherwise the search does not end on a regular lattice whose genus has more than one class; that computation runs for a whole job and is then logged in `exceeded.yaml`. The Hermite invariant and packing density are exact functions of rank, determinant and minimum; a source decimal is never stored as an exact value.

Projective complex variety cards can also store Pontryagin numbers, a Beauville–Bogomolov Riemann–Roch polynomial, $\operatorname{Aut}^0$, homotopy groups, Fano and surface data, and a homogeneous, horospherical, Calabi–Yau complete-intersection or toric anticanonical construction.
A complete-intersection configuration stores its projective factors and equation multidegrees; the schema asks the preamble whether the configuration satisfies the Calabi–Yau degree and dimension equations.

## A record

```yaml
---
tag: '0016'
name: U
latex: U
aliases: ['II_{1,1}']
rank: 2
gram_tensor:
- [0, 1]
- [1, 0]
signature: [1, 1]
determinant: -1
definiteness: indefinite
integral:
  parity: even
  discriminant_group: []
  overlattice_count: 1
  genus_symbol: II_{1,1}
indefinite:
  isotropic: true
families: [even-unimodular]
---

$U$ is the lattice with basis $e, f$ and $b(e, e) = b(f, f) = 0$, $b(e, f) = 1$.
```

`gram_tensor` is the defining datum: the components $b(e_i, e_j)$ of the Gram tensor $b$, a symmetric $(0,2)$-tensor, in a basis $e_1, \dots, e_n$ of $L$.
A component is an integer or a string `p/q`. Floats are refused.
`dual_gram_tensor` is the Gram tensor $b^*$ of the dual lattice $L^*$ in the dual basis.
When populated, lattice-db obtains it from the preamble operation `L.dual_lattice()` and serializes the returned Gram tensor; lattice-db does not invert $G$ itself.
A raw dual lattice is therefore never a second record: $L^*$ is represented on the card of $L$.

For an integer $n$, the twist $L(n)$ is the same underlying free abelian group with bilinear form $nb$.
Twisting is not an equivalence relation in the catalogue: $L$, $L(2)$ and $L(-1)$ are different bilinear lattices and may each have their own cards when they are mathematically relevant.
In particular, cards such as $E_{10}$ and $E_{10}(2)$ must not be collapsed merely because their forms differ by a scalar.
A construction can still name a twist by reference to another card plus a scale when that is the natural description.
For example, `root_span.summands` can state a summand as $M(k)$ without asserting that the catalogue identifies $M(k)$ with $M$.

The Gram tensor is the defining mathematical input.
Lattice-db itself performs no mathematical computation.
Enrichment and certification construct the corresponding preamble objects, call preamble-owned operations, serialize the returned values into cards, and in the certification phase attach certificate hashes.
Potentially expensive exact invariants, including `integral.overlattice_count`, are requested only in the CI certification phase.
Archived intake sources are provenance, not verification oracles.
The build renders every card and may ask preamble operations for the values that publication needs; it does not implement those computations locally.
A person writes `name`, `latex`, `aliases`, `families`, `related`, `references` and the prose.
`latticedb certify` requests exact `integral.overlattice_count`, `integral.genus_symbol`, `integral.genus_class_count`, `integral.hyperbolic_index`, `integral.spinor_genus_count`, `integral.spinor_genera`, `integral.discriminant_sequence`, `integral.primitive_orbits`, `integral.discriminant_orbits`, `integral.modular_scale`, `integral.anisotropic_primes`, `integral.local_representations`, `integral.local_densities`, `definite.regular`, `definite.spinor_regular`, `definite.genus_mass`, `definite.genus_theta_series`, `definite.theta_series_cuspidal_component`, `definite.siegel_eisenstein_coefficients`, `definite.automorphism_group_order`, `definite.automorphism_group_generator_morphisms`, `root_span.roots`, `root_span.norms` and `hyperbolic.reflective` from the research preamble.
Lattice-db contains no implementation of these operations.
For a definite integral lattice, CI consumes `L.orthogonal_group()`: the preamble computes and frames $O(L)$, and lattice-db only serializes its cardinality and generator isometries.
Generator matrices are stored once, as isometries $L\to L$ (morphism entries from the card to itself with `scale: 1`), and the `definite` field stores their names.
On an indefinite lattice the same operation returns the order and the generators of $O(L)$: the card stores both in `automorphisms`, the order as an integer where the group is finite ($|O(U)| = 4$) and as `aleph0` where the owner states a countably infinite group.
The discriminant sequence and the two orbit series are likewise computed by lattice methods and serialized by the certification adapter.
A completed computation replaces any disagreeing authored value in the scope it computes and then certifies the resulting card value.
A computation has no time limit of its own: it runs until it finishes or the CI job ends.
Each finished value is stored and certified at once, and a computation still running when the job ends writes neither a replacement nor a certificate.
Certification stores `hyperbolic.reflective: true` when the preamble's Vinberg search completes.
For an integral lattice that is not definite, it stores `root_span.roots` and `root_span.norms` when the preamble's root search finds roots that generate $L$, which proves $L = \mathbb{Z}\Phi(L)$; the search does not end when $L \neq \mathbb{Z}\Phi(L)$, as for $U$.
A value it has not certified, and a `root_span` block that certification does not decide, are declared: the prose states the source of each one, and the page of the lattice marks `hyperbolic.reflective` *declared*.

An invariant that exists only under a hypothesis lives in a block named for that hypothesis.
The block itself is stored data: the schema validates its shape, while mathematical verification of the hypothesis belongs to the preamble.

| Block | Hypothesis on the lattice | Fields |
| --- | --- | --- |
| `form` | a stored bilinear form | `integer_valued` |
| `integral` | every $b(e_i, e_j)$ is an integer | `parity`, `elementary_primes`, `level`, `modular_scale`, `discriminant_group`, `discriminant_sequence`, `overlattice_count`, `delta`, `bad_reduction_primes`, `quadratic_character`, `genus_symbol`, `genus_class_count`, `spinor_genus_count`, `spinor_genera`, `hyperbolic_index`, `primitive_orbits`, `cusp_chambers`, `cusp_root_orbits`, `polarization_counts`, `discriminant_form`, `anisotropic_primes`, `local_representations`, `local_densities` |
| `automorphisms` | $b$ is not definite: $O(L)$ is stated by its order — an integer, or `aleph0` — with the names of its generators | `automorphism_group_order`, `automorphism_group_generator_morphisms` |
| `definite` | $b$ is positive or negative definite | `genus_mass`, `minimum`, `kissing_number`, `minimal_vectors`, `perfect`, `regular`, `spinor_regular`, `automorphism_group_order`, `automorphism_group_generator_morphisms`, `theta_series`, `genus_theta_series`, `theta_series_cuspidal_component`, `cusp_form_coordinates`, `siegel_eisenstein_coefficients`, `root_system`, `roots` |
| `root_span` | $b$ is not definite | `roots`, `norms`, `summands`, `embedding` |
| `root_sublattice` | $b$ is definite, or the record has `root_span` | `invariant_factors`, `norms` |
| `indefinite` | $b(x, x)$ takes both signs | `isotropic` |
| `hyperbolic` | $b$ is nondegenerate with signature $(1, n)$ or $(n, 1)$, rank at least 2 | `reflective` |

All invariant blocks and computed fields may be absent on a sparse card.
A populated field is either authored/source-stated or the serialized result of a preamble operation.
`definite.automorphism_group_generator_morphisms` and `automorphisms.automorphism_group_generator_morphisms` are lists of names of isometries $L\to L$ on the same card (morphism entries with `scale: 1`); their certificates commit to the corresponding matrices, not to the chosen names.
An indefinite lattice's $O(L)$ may be finite — $|O(U)| = 4$ — or countably infinite, so its card states the group in `automorphisms` by its order and its generators: `latticedb certify` asks the preamble operation `L.orthogonal_group()` for both, and the order is an integer where the group is finite and `aleph0` where the owner states a countably infinite group (`theory/indefinite-lattices.md`).
`integral.primitive_orbits` maps each of `O`, `SO`, `O+`, `SO+`, `Otilde`, `SOtilde`, `Otilde+` and `SOtilde+` to the coefficients `constant`, `z` and `w` of the series $F_{L,\Gamma}(z, w)$, null where a coefficient is not known and `aleph0` where the owner states a countably infinite count (`theory/orbits.md`).
`z` and `w` count the $\Gamma$-orbits of primitive vectors of norm $n$ and $-n$; `constant` counts the $\Gamma$-orbits of primitive isotropic **lines**, the rank-one isotropic sublattices, and not of vectors: the primitive vectors of a line $\mathbb{Z}v$ are its two generators $v$ and $-v$ and no others, because $kv$ is imprimitive for $|k| \geq 2$, so the vector count is twice the line count unless an orbit is its own negative.
The two counts differ where a vector orbit is not its own negative — the orbits of $v$ and of $-v$ are one line orbit unless $-v = \gamma v$ — and agree on a definite card, where both are 0.
`planes` counts the $\Gamma$-orbits of primitive isotropic planes, the $1$-cusps of the Baily–Borel boundary, on a lattice of signature $(2, n)$, and is absent where no source or computation states it.
It is a computation of the row and not of a second row: `latticedb certify --field 'primitive_orbits[Otilde].planes'` asks the preamble for the subgroup's retained cusp row of rank two, `g.cusps(2)`, which keeps a span per orbit and constructs the plane only when a reader asks for its representative, and stores the count beside the row's `constant`.
A run asks this part of a row when it names the part, or when it names its cards and no field — `certify --tag 6JRR`, which is what a dispatched run does; the sharded nightly, which names no card, asks no part of any row, because it is the owner's plane walk and not its line walk — on $T_{\mathrm{Co}}$ 1813–2171 s for a kernel row, where the same row's line count is 122–172 s (sage-extensions#286) — and because a cardinality cannot stand in for it: the gathered row `g.isotropic_orbit_representatives(2)` holds one constructed plane per orbit, 13.9 GiB on those rows, where the span row answers the same count at 3.5 GiB.
`orbit_lengths` gives the sizes of those orbits, in the order the row's citation names them, where a source states the split and not only the count: their sum is the number of primitive isotropic planes and their number is the number of orbits, so a row that states `planes` agrees with one of the two readings — a source that counts orbits states the count, and a source that counts $1$-cusps states the total. It is absent where no source states the split.
A key that is not one of the eight standard groups is the slug of an `arithmetic-groups/` card of the same lattice, such as `gamma-en-2`, and its coefficients are that subgroup's; `latticedb verify` refuses a key that names no such card.
The same eight keys name the subgroups whose `index_in_orthogonal_group` and generators the arithmetic-group cards of a lattice state: `latticedb certify` asks the preamble for the group a card's `standard_name` names — `L.Aut()` for `O`, `L.SO()`, `L.O_plus()`, `L.stable_orthogonal_group()` and the intersections of those — and stores the index, the order of the subgroup's finite character image $O(L)/\Gamma$ rather than an enumeration of its cosets, and the isometries `g.group_generators()` returns. For a kernel of the discriminant reduction $\rho_L\colon O(L)\to O(A_L)$ that order is $|O(A_L,q)|$, read from the finite discriminant group in a second and not from the $|O(A_L,q)|$-element coset space. A generator is one isometry $L\to L$, so each is stored once, as a `morphisms` entry of the lattice card with `scale: 1`, and the group card lists their names; the two fields are certified on the lattice card under `arithmetic-group.<slug>.index_in_orthogonal_group` and `arithmetic-group.<slug>.generator_morphisms`, whose hashes commit to the index and to the sorted matrices, not to the chosen names. A card whose `standard_name` is absent, such as a named subgroup a source defines, has no owner operation that presents it and is left alone.
The same group also presents its three orbit counts — `g.cusps(1)`, `g.cusps(2)` and the incidence relation `g.tits_building_incidence_by_divided_classes()` those rows carry, with `g.tits_building_incidence()` where the divided-class route refuses — and `latticedb certify` stores them as the group card's `line_orbits`, `plane_orbits` and `flag_orbits` under `arithmetic-group.<slug>.line_orbits`, `…plane_orbits` and `…flag_orbits`, three counts of one walk stored together because a flag count is schema-checked against the two counts it joins.
A run asks for one when it names it, and a named `flag_orbits` takes the line and plane counts it joins (and no others, so a named line count buys no plane walk), or when it names its cards and no field: the incidence is 6132–7973 s on $T_{\mathrm{Co}}$'s kernel rows (sage-extensions#286, image run 44392429173), so the sharded nightly pays it on no group card, and most cards state these counts from a source — a count a card states with its `data.reference` is certified by that citation and is not computed.
An indefinite card states the constant term alone, the number of $0$-cusps of the Baily–Borel boundary, and its row states `planes` where a source or a named run has counted them.
The row is requested on every integral card, definite or indefinite: the preamble returns the coefficients it owns for that lattice, and its certificate binds the constant term, the plane count where the row states one, and the first four $z$- and $w$-coefficients.
`integral.cusp_chambers` gives, for a subgroup $\Gamma$ and one of its $0$-cusps $\mathbb{Z}v$, the chamber of the reflection subgroup of the stabilizer of $v$ in the hyperbolic lattice $v^\perp/\mathbb{Z}v$: the keys are the eight standard groups and the slug of an arithmetic-group card of the same lattice, as in `primitive_orbits`, and the rows of one key are its cusps.
A row states the cusp, the walls as the source prints them — each wall with the source's own name for it and its coordinates in the record basis — the statement, printed page and figure that print them, and then the wall count, the Gram matrix of the walls and the Coxeter diagram, which are functions of the walls and of the card's Gram tensor and not new source claims (theory/orbits.md#chamber-at-a-cusp).
A wall has negative square and is orthogonal to the cusp, and the walls span $v^\perp/\mathbb{Z}v$ over $\mathbb{Q}$; a row that fails either is a transcription defect.
The diagram is a list of edges, one for each pair of walls with $b(w_i, w_j) \neq 0$, carrying the $m$ with $g_{ij} = \cos(\pi/m)$, which is the order of the product of the two reflections, or `inf` when $|g_{ij}| = 1$; a wall of square $\neq -2$ is drawn with an arrow in the source, and the arrow is not stored, because the Gram matrix it points from is.
A lattice of signature $(1, n)$ has no $0$-cusp of a Baily–Borel boundary, and its row states the fundamental polyhedron of the reflection group of $L$ itself: no `cusp`, the statement, printed page and figure that print its Coxeter diagram, its `ideal_vertices` when the source prints them, and its walls when the source prints those.
An ideal vertex is a vertex of the polyhedron on the light cone; by Vinberg's criterion the ideal vertices are the maximal parabolic subdiagrams of rank $n - 1$ of the diagram, those each of whose connected components is an extended Dynkin diagram and whose number of vertices minus its number of components is $n - 1$ (È. B. Vinberg, *The groups of units of certain quadratic forms*, Mat. Sb. 87 (1972); Sterk, (4.3.3), p. 18).
$0$ is a cocompact chamber.
A source that prints the parabolic subdiagrams only modulo the symmetries of the diagram states a count of orbits, which is not the number of ideal vertices.
A row states those orbits in `parabolic_orbits`, one entry per orbit and each entry the subdiagrams of the orbit as the names of their walls, and states `ideal_vertices` only where the number of vertices themselves is known: the vertices of one class are different vertices of the chamber.
`latticedb certify` never requests the field: no preamble operation searches for a chamber, and a Vinberg search is not run to fill or check a row. It is certified by the citation of the statement that prints the walls together with the program that computed the three invariants from the Gram tensor, in the manner of `polarization_counts`. A row that states only `ideal_vertices` is certified by the citation alone: that count is printed, not computed.
A chamber that no source prints is a computed row: it states no `statement`, page or figure, `genus.store_cusp_chambers` writes it, and its certificate's provenance names the preamble operation and the revision that returned it, because no citation proves it.
`genus.cite_cusp_chambers` writes it: it stores the rows of one subgroup on top of the complete loaded block, joins the citation to the card's references, and writes the field's one certificate, whose hash commits to every row of every subgroup of the card. A row already on the card is neither dropped nor contradicted — it keeps its cusp, statement, page, figure and its walls — so a fuller reading of a figure of the same source adds walls to that cusp's row and a further statement adds its cusp's row; a lost or moved wall, or a changed cusp, statement, page or figure, stops the writer.
`integral.cusp_root_orbits` gives, for a subgroup $\Gamma$ and one of its $0$-cusps $\mathbb{Z}v$, the orbits of the cusp's root classes in the boundary lattice $K_J = v^\perp/\mathbb{Z}v$ under the stabilizer $\Gamma_v$: the keys are the eight standard groups and the slug of an arithmetic-group card of the same lattice, as in `cusp_chambers`, and the rows of one key are its cusps (theory/orbits.md#root-classes-at-a-cusp).
A root class is the class of a root of $K_J$, a vector of square $-2$; the walls of the chamber at that cusp of square $-4$ are no roots, and the family is the roots among them, so `latticedb verify` reports a class that is not orthogonal to its cusp or whose square is not $-2$.
A row states the cusp, the statement and page that print the chamber when a source prints it, one representative per orbit with the classes of the orbit, the number of orbits, and, as `chamber_symmetries`, the image of the cusp stabilizer in the symmetry group of the chamber's Coxeter diagram (Sterk 1991, (4.3.2)-(4.3.3), pp. 17-18): its order and its generators as permutations of the chamber's walls, stored where a source states that every diagram symmetry is realized in $\Gamma_v$.
A class is stated as a lift in the record basis and not in a basis of $K_J$, which no source names: two lifts state one class exactly when their difference is a rational multiple of $v$, so a row states its classes without choosing a basis, and a row that states one class twice is refused.
A count is a decided value or no value: two classes that an exhibited isometry of $\Gamma_v$ carries one to the other are one orbit, while a singleton is no proof of inequivalence, because a generating family of $\Gamma_v$ is not certified at a primitive isotropic line (sage-extensions#603, the owner's issue for it; #312 supplied the image and its membership test). `latticedb certify` never requests the field, for the same reason it never requests `cusp_chambers`.
A computation decides a row in three cases that need no generating family of $\Gamma_v$: a source proves the count, the cusp's root family is a single class, whose orbits are one orbit whatever the group acting is, or a symmetry of the chamber that a source states is realized in $\Gamma_v$ carries one root class to another, which is an exhibited isometry and therefore an identification. `genus.store_cusp_root_orbits` writes such a row and certifies it, with the program and its revision as the certificate's provenance and the hash committing to every row of every subgroup of the card; a row already stored at one of the cusps is neither dropped nor changed, and a second computation that states that cusp differently stops the writer.
`integral.polarization_counts` maps the degree $2d$ of a numerical polarization of an Enriques surface, written as its decimal text (`'2'`, `'4'`, ..., `'72'`) because a stored mapping has string keys, to the line of Dutour Sikirić–Hulek's Table 4 for that degree (arXiv:2302.01679, p. 17), whose two entries are stored under the names the table gives them: `#h` is the number of orbits of primitive vectors of degree $2d$ in $M(1/2) = U \oplus E_8(-1) = \operatorname{Num}(S)$, the lattice the polarization lies in (Section 2, p. 6), and `#Γ̄_h` is the number of conjugacy classes of the modular groups $\bar\Gamma_h = \pi_M(O(M, h)) \subset O^+(\mathbb{F}_2^{10})$ that those polarizations define ((5) and Question 2.1, p. 7). The table prints that second line as `#Γ_h`, the conjugacy classes of $\Gamma_h = \pi_N^{-1}(\pi_M(O(M, h))) \subset O(N)$, and the two counts agree because $\pi_N$ is onto with its kernel in every $\Gamma_h$.
Each row cites the table and its page, and the two cumulative columns of the table are not stored, each being the sum of the rows up to its degree.
The field is certified by the table's citation, never recomputed: `latticedb certify` does not request it (`genus.applies`), and `genus.cite` writes it with the citation as the certificate's provenance.
`integral.discriminant_form` states three invariants of $(A_L, q_L)$: `orthogonal_group_order` is $|O(A_L, q_L)|$, `isotropic_classes` is the number of classes with $q_L(x) = 0$ and `isotropic_orbits` the number of $O(A_L, q_L)$-orbits on them (`theory/discriminant-forms.md`). `latticedb certify` computes them from the Gram tensor at the owner's discriminant quadratic form, and requests them on every even integral card: the class partition is the owner's call, and a card whose class set outruns the job is recorded in `exceeded.yaml` rather than withheld here.

### Orthogonal, arithmetic and Lie groups

A nondegenerate lattice card records the lattice $L$, not the groups built from it.
Its canonical integral orthogonal group is $O(L)$, and base change gives an inclusion
$$
O(L) \hookrightarrow O(L_{\mathbb R}), \qquad L_{\mathbb R}=L\otimes_{\mathbb Z}\mathbb R.
$$
If $L$ has signature $(p,q)$, the real quadratic space determines the Lie group $O(L_{\mathbb R})$, which is isomorphic to the canonical Lie-group card $O(\min(p,q),\max(p,q))$.
The isomorphism to the standard $O(p,q)$ model is not a choice of basis stored on the lattice card.

`lie-groups/<slug>.md` owns the Lie group itself: dimension, real rank, components, Lie algebra, maximal compact factors and references.
Real orthogonal cards use slugs `o-p-q` with $p\leq q$.

`arithmetic-groups/<slug>.md` owns a stored arithmetic group such as $O(L)$, $SO(L)$, $O^+(L)$, $\widetilde O(L)$ or a named subgroup such as $\Gamma_{\mathrm{En},2}$.
The card names its lattice, its ambient Lie group, its parent arithmetic group when one is stored, and any generators, index, orbit representatives or cited group description.
Supplied generators describe that arithmetic-group card; they never stand in for the canonical mathematical object $O(L)$.

A lattice uses `orthogonal_group` when the database has a first-class card for its $O(L)$ and `arithmetic_groups` for the arithmetic-group cards attached to it.
A lattice need not materialize an $O(L)$ card merely to know its ambient real Lie group; its signature already determines the link to `o-p-q`.

`integral.overlattice_count` is the number of integral lattices $M$ with $L \subseteq M \subseteq L^*$, with $M = L$ counted.
A lattice $M \supseteq L$ of finite index is integral exactly when $H = M/L$ is a subgroup of the discriminant group $A_L = L^*/L$ on which the form $b_{A_L}(x + L, y + L) = b(x, y) + \mathbb{Z}$ vanishes, so the field is the number of those subgroups.
It counts subgroups, not their orbits under the isometries of $L$, and it counts every integral $M$: for an even $L$ some $M$ can be odd.
For $U(2)$ the count is 4, and 3 of the 4 lattices are even.
Certification asks the exact lattice/discriminant-form API for this cardinality.
If that computation has not completed, the field is absent and uncertified; there is no approximation or subgroup-count cutoff.

`integral.delta` is Nikulin's invariant $\delta$ of an even lattice with $2 A_L = 0$, and it is required for exactly those lattices, $A_L = 0$ included: 0 when $b(x, x)$ is an integer for every $x$ in $L^*$, and 1 otherwise.
With the rank $r$ and $A_L \cong (\mathbb{Z}/2)^a$ it gives Nikulin's $(r, a, \delta)$.
Because $2 L^* \subseteq L$, every $2 b(x, y)$ with $x, y \in L^*$ is an integer, so $\delta = 0$ exactly when every diagonal entry of $G^{-1}$ is an integer.

`integral.bad_reduction_primes` stores the preamble-returned set $\Sigma_L$ of primes that divide $2 \det L$ when that computation has been populated.
`integral.quadratic_character` is, for rank $2m$ and a nonzero determinant, the discriminant of $\mathbb{Q}(\sqrt{D})$ with $D = (-1)^m \det L$, and 1 when $D$ is a square.

The theta series of a definite integral $L$ splits into the theta series of its genus and a cusp form.
Each series below is a list of the coefficients of $q^0, \dots, q^N$, integers or strings `p/q`, where $N$ is the bound of `definite.theta_series`: 12, 8, 6 or 4 for rank at most 4, at most 8, at most 12, or greater.

| Field | Meaning | Type | Hypothesis |
| --- | --- | --- | --- |
| `definite.genus_mass` | Smith–Minkowski–Siegel mass $\sum_{[M]\in\operatorname{gen}(L)}1/\lvert O(M)\rvert$, independently computed by the preamble; for negative definite forms use the positive definite sign convention | positive exact rational; certificate `<TAG> definite.genus_mass` | definite, integral |
| `definite.genus_theta_series` | $\theta_{\operatorname{gen}(L)} = \sum_i \theta_{L_i}/\lvert O(L_i)\rvert \big/ \sum_i 1/\lvert O(L_i)\rvert$ over the classes $L_i$ of the genus: the Eisenstein component of $\theta_L$ by the Siegel–Weil formula | list of rationals, entry 0 is 1 | definite, integral |
| `definite.theta_series_cuspidal_component` | $\theta_L - \theta_{\operatorname{gen}(L)}$, a cusp form; zero when the genus has one class | list of rationals, entry 0 is 0 | definite, integral |
| `definite.cusp_form_coordinates` | the coordinates of the cuspidal component in the reduced row echelon basis of $S_{n/2}(\Gamma_0(2\ell), \chi)$, $\ell$ the level and $\chi$ the character of `integral.quadratic_character` | list of rationals | definite, integral, even rank |
| `definite.siegel_eisenstein_coefficients` | entry $m - 1$ is the Siegel product of the real density and the local densities $\beta_p(L, m)$: the coefficient of $q^m$ of $\theta_{\operatorname{gen}(L)}$, computed independently | list of rationals | definite, integral |
| `integral.local_densities` | for each prime $p \mid 2\det L$ in increasing order, `prime` and `densities`, whose entry $m - 1$ is $\beta_p(L, m) = \lim_k p^{k(1-n)} \#\{x \in L/p^kL : b(x, x) \equiv m \bmod p^k\}$, $m = 1, \dots, N$ | list of records | integral, $\det L \neq 0$ |
| `integral.local_representations` | for each prime $p \mid 2\det L$ at which $L \otimes \mathbb{Z}_p$ does not represent every nonzero $p$-adic integer, `prime` and `classes`: each square class of $\mathbb{Q}_p^\times$ with a represented element, by `representative` (for $p = 2$ one of 1, 3, 5, 7, 2, 6, 10, 14; for odd $p$ one of $1, \nu, p, p\nu$ with $\nu$ the least nonresidue) and the `least_valuation` $v$ at which it is represented; the class is then represented exactly in valuations $v + 2j$ | list of records | integral, $\det L \neq 0$ |
| `integral.anisotropic_primes` | the primes $p \mid 2\det L$, in increasing order, at which $L \otimes \mathbb{Q}_p$ is anisotropic; the real place is not listed | list of primes | integral, $\det L \neq 0$ |

The last two list only primes dividing $2 \det L$.
At any other prime $p$, $L \otimes \mathbb{Z}_p$ is unimodular, and the rank and the determinant decide both.
A form $\langle d \rangle$ of rank 1 is anisotropic and represents exactly the class of $d$, from valuation 0. A form of rank 2 is isotropic, and represents every nonzero $p$-adic integer, when $-\det L$ is a square modulo $p$.
Otherwise it is anisotropic and represents exactly the elements of even valuation, the classes $1$ and $\nu$ from valuation 0. A form of rank at least 3 is isotropic and represents every nonzero $p$-adic integer.
So a binary card states every prime: the anisotropic primes are the listed ones and the primes that are inert in $\mathbb{Q}(\sqrt{-\det L})$.
Certification requests both fields at every rank.
It requests `definite.siegel_eisenstein_coefficients` from rank 2, because Siegel's Hauptsatz requires more than one variable.
It does not yet request `definite.cusp_form_coordinates`: the preamble does not present the space of cusp forms.

The mathematical relation of these fields to zeta functions of the quadrics $Q(x)=n$ is documented on `theory/zeta.md`; the site does not derive those formulas from the card.

`fields.html` is generated from `model.py`.

The fields that a person writes follow these conventions:

| Field | Convention | Examples |
| --- | --- | --- |
| `name` | Plain text, as the lattice is written on a blackboard: `+` for the orthogonal sum, `^n` for a power, `*` for the dual lattice, `(k)` for the form scaled by $k$, `<a>` for the rank-one lattice with $b(e, e) = a$ | `E8`, `A3*`, `U + E8(-1)`, `E8^2 + A1`, `<2> + <-2>`, `I_{1,3}`, `I_{11,0}`, `affine D5`, `Lambda10` |
| `latex` | The same name as TeX, without `$` | `E_{8}`, `A_{3}^{*}`, `U \oplus E_{8}(-1)`, `\langle 2 \rangle`, `\mathrm{I}_{1,3}`, `\mathrm{I}_{11,0}`, `\widetilde{D}_{5}`, `\Lambda_{10}` |
| `aliases` | Other names in the literature and the names of the same lattice in other conventions, each as plain text; the name of the entry when the source is a catalogue | `II_{4,4}`; `LAMBDA16`, `BW16`, `Barnes-Wall lattice`; `(r, a, delta) = (15, 7, 1)` |
| `families` | Keys of `families.yaml`. Membership is stored explicitly; the build never derives family membership from invariants. To add a family, add its key and one line of meaning to `families.yaml` in the same change as its first member | `irreducible-root-lattice`, `even-unimodular`, `laminated` |
| `related.relation` | One sentence that states the related lattice in terms of \(L\): the map or the change of form; TeX between `\(` and `\)` | `The dual lattice \(L^*\).`; `The same module with the form \(-b\).`; `The same module with the form \(2b\).` |
| `references.citation` | Author initials and surnames, the title, and the locator that the source uses; with `url` when the source is on the web | `G. Nebe and N. J. A. Sloane, Catalogue of Lattices, entry LAMBDA9.`; `V. Alexeev, "Reflective hyperbolic 2-elementary lattices, K3 surfaces and hyperkahler manifolds", arXiv:2209.09110v4, Theorem 1.1.` |

The page `fields.html` also lists every family with its meaning and the number of its lattices.

The prose is Pandoc Markdown.
`$...$` is inline TeX and `$$...$$` is display TeX.

Prose, field descriptions and site copy state mathematics by its standard name and in symbols: "primitive sublattice", not "sublattice with a torsion-free quotient".
A root of $L$ is a primitive $r$ with $b(r, r) \neq 0$ and $s_r \in O(L)$; $\Phi(L)$ is the set of roots, and $\Phi_S(L)$ the set of roots with $b(r, r) \in S$, for $S \subseteq \mathbb{Q}$.
$\mathbb{Z}\Phi_S(L)$ is the sublattice that $\Phi_S(L)$ generates, and $L$ is an $S$-root lattice when $L = \mathbb{Z}\Phi_S(L)$.
The definitions have no hypothesis on the signature or on the values of $b$.
The vectors with $b(r, r) = \pm 2$ are $\Phi_{\{\pm 2\}}(L)$, never "the roots" of $L$.

The root sublattice of $L$ is $R(L) := \mathbb{Z}\Phi(L)$, and each record states it.
A definite record states $\Phi(L)$ in `definite.roots`: each irreducible component with its type, its scale and its simple roots.
The build lists $\Phi(L)$ and compares.
In `root_span.roots`, a record that is not definite states roots that generate $\mathbb{Z}\Phi(L)$.
When they do not generate $L$, the prose proves that no root of $L$ is outside the sublattice that they generate, and `root_span.summands` and `root_span.embedding` state $\mathbb{Z}\Phi(L)$ as an orthogonal sum of twists of records with its embedding in $L$.
A summand is a record with a scale, `{tag: '0001', scale: 2}` for $\langle 1 \rangle(2)$, and the rows of `embedding` have the Gram tensor of $M_1(k_1) \oplus M_2(k_2) \oplus \cdots$.
A root is a row of integers: its coordinates in the basis $e_1, \dots, e_n$ of the record.
The page of the lattice writes it as $\sum_i c_i e_i$, and states the orthogonal decomposition of $L$ that the basis gives.
A record that is not definite and has no `root_span` block is not decided, and its page says so.

## Families of orthogonal sums

`lattice-families/standard-sums.md` holds the orthogonal sums of the known untwisted indecomposable integral lattices and their scales `1`, `-1`, `2`, `-2`.

| Field | Meaning |
| --- | --- |
| `blocks` | The tags of the summands, in the order in which every sum lists them. Each block has a card |
| `minimum_length`, `maximum_length` | The least and the greatest number of summands, with repetition; no `maximum_length` means no bound |
| `maximum_rank` | The greatest rank of a member |
| `tags` | Runs `[first tag, count]`: the permanent tags of the members, in the order of the members |
| `cards` | The tags of the members that have a card, because something more than the sum is stored about them |

A member is a nondecreasing sequence of positions in `blocks`. The members are in lexicographic order, a sequence before its extensions, so the rule and the runs give the tag of every member and the member of every tag without a list of either.
`corpus.read_card` gives the record of a member without a card in the form of a card: the Gram tensor is the orthogonal sum, and the relations to its summands and the inclusion of each summand come from the same rule. Search, verification, certification and the site read members and cards alike.
A command that stores a value of a member, such as `certify`, writes the card `lattices/<TAG>.md` with the generated record and the new value. The family still gives its tag. A card that Git tracks and the worktree lacks is an error, never a generated record.

`latticedb member standard-sums 0002=3 0012=1` prints the member with three copies of `0002` and one of `0012`: its blocks, its Gram tensor and its permanent tag. A block count must be nonnegative. Zero copies of a known block have the same effect as omitting it. Without blocks the command lists members, from `--from`, at most `--count` of them, and with `--containing TAG` only those that contain a block.

`latticedb member k3-polarized d=3` prints the member of a family with parameters. `latticedb member root-a --from 2 --count 3` lists its members, those with the least sum of parameters first, and `--maximum-rank` bounds them by the rank; a family without a last member needs one of the two bounds.
`latticedb member "Sum((II(1, 1), 2), Scale(-1, Root(E, 8)), Line(-6))"` prints the lattice of any construction, with its exact encoding.
The answer names the permanent tag when a record states the same ordered Gram tensor, and with it the certifications of that record. The command never writes a record: the lattice of an address needs no tag.

## Tags

A tag is at least four characters from `0-9` and `A-Z`. Tags continue in base 36 past `ZZZZ`; the name of a card is its tag.
A tag is permanent: it never moves to another lattice, and a record is never renumbered.
When a record leaves the corpus, its tag goes to `retired-tags.yaml` with the lattice that was there and why it is not a record.
When the lattice of a retired tag is stated by another record, the entry ends with `its Gram tensor is stated by lattice card <TAG>`, and the site keeps a page at the retired address with a link to that record.
Verification reports a reused tag, and an entry that names an absent record.
The address of a lattice is `tag/<TAG>.html`.

## Workflows

**Seed:** `just seed` converts stored source rows into `lattices/<TAG>.md`. Each card keeps its permanent tag, defining Gram tensor, source identity and citation.
Seeding reads the source rows and writes cards.
A row whose Gram tensor a card already states joins that card: its citation, families, related lattices and prose are added there, its other stated values must agree with the card's, and no second card is written.
A source that proves a value of its rows certifies it: `just regular-ternaries` stores each regular or spinor regular ternary form's value with a certificate whose provenance is the row's citation.
A row of `integral.primitive_orbits` is certified the same way by `genus.cite_orbit_row`: it stores the row under its group key, joins the citation with its locator to the card's references, and writes the field's one certificate, whose hash commits to the projected row set and whose provenance names the citation of every row that carries one, the cited row's first.

**Author:** Write or edit `lattices/<TAG>.md` for a lattice without a stored source row.
The tag names its permanent page.
State only data and claims that the card can support.
`just populate-standard-sums` authors a card for each of the preamble's known untwisted
indecomposable integral specimens and their scales `1`, `-1`, `2`, `-2`, up to rank 10 and
form content 2 by default, and one family record for all their canonical unordered sums. It
writes no card for a sum, and a second run with the same bounds changes nothing. A family states
one fixed rule: other bounds or other specimens give a new family, whose members have no tags.
`just populate-construction-prefix --max-expressions N` takes the first `N` expressions
from the preamble's unbounded construction enumeration. Its seed family is the same
known property-category family. Eligible twists, sums, tensor products and proper
integral overlattices become individual cards; a gluing inclusion is stored as a
morphism on its source card. The expression count limits one database run, not the
preamble iterator or the class of lattices.
`just populate-standard-products` visits tensor products of every known untwisted
indecomposable seed at scales `1`, `-1`, `2`, `-2`, then the proper integral
overlattices of those presentations. `--max-inclusions-per-source N` optionally
limits how many preamble inclusions this database run visits for each source;
without it, the command visits all of them. Construction and gluing results
join cards by exact Gram tensor and store reciprocal relations and inclusion maps.
`just populate-overlattices --start-tag TAG --end-tag TAG` visits proper integral
overlattices of existing cards in that tag interval, ordered by rank and tag.
`--max-sources N` and `--max-inclusions-per-source N` are optional run budgets.
The source cards can be sums or tensor products, so this command also covers
gluings after those constructions have been authored.

**Enrich:** `just enrich` calls preamble-owned operations and stores their returned values on existing cards without changing certification status.
A sparse card remains a site card while it awaits preamble computation.

**Certify:** `just certify` is the CI orchestration phase.
For an eligible card and computation, it uses the Gram tensor to request a result
from the preamble, stores the returned value, and records its certificate. An empty
field receives its first value; an equal authored or source value gains computational
evidence; a disagreeing value is replaced by the computed result. A matching completed
certificate makes the stored result reusable in subsequent certification runs.

A consumer that needs one card's values certifies that card alone: `latticedb certify --tag 6JRR --minutes 30`, or from the checkout `just certify --tag 6JRR --minutes 30`, which runs the same command with the research preamble on `PYTHONPATH` and the repository's Sage Python.
Run it from the checkout that holds `lattices/` and `certificates/`, repeat `--tag` to name several cards, and leave `--tag` off only for the CI phase, which takes the whole corpus and divides it with `--shard i/n`.
It writes the card `lattices/<TAG>.md`, which a member of a family of sums gains with its first value, and whose computed fields are replaced and whose `certifications` gain one entry per completed value, `certificates/<group>.yaml` with each certificate's hash and provenance, and `failures.yaml` for a computation whose worker died; a computation still running when `--minutes` ends stays in `exceeded.yaml` and certifies nothing.
It prints each card's stored values as it stores them and exits 0 unless a worker failed on an error.
A preamble call that raises, or an owner value the database rejects (`_rational`, #4), ends that Sage worker and not the run: its input and stderr go to `failures.yaml`, every value completed before the raise is stored and certified, and the command then exits non-zero with `ChildProcessError: <path>/sage_genus.py failed on <TAG> (exit status 1)` and the worker's traceback on stderr, which quarantines that computation until `retry-computation` releases it.
A worker that the run itself ended is not such an error. When the machine runs out of memory, or a signal kills the worker, the card is left as it was, the computation's cost is logged in `exceeded.yaml` with the memory the worker held and the floor the run was keeping (`peak_bytes`, `limit_bytes`) or with the signal, and the command continues with the rest of its queue and still exits 0.

**Verify:** `just verify` is read-only.
A Gram tensor determines its lattice, so two cards stating one Gram tensor are a verification error.
Card uniqueness compares the stated tensors entrywise; isometric forms in different bases may have separate cards.
It checks structural/reference/certificate coherence and delegates mathematical validation of stored claims to the corresponding preamble lattice, morphism, group or other mathematical object.
Lattice-db contains no second implementation of those operations.
Archived intake sources are not verification oracles.
`just build` may likewise call preamble-owned projections while rendering cards.

## Certificates

For a fixed input, a completed computation certifies its value permanently.
The value itself is stored only on the lattice card.
The card's `certifications` map cites one SHA-256 certificate hash for each completed computation.
That hash commits to the computation name, the card's Gram tensor and the stored result.
`certificates/` stores the same hash with the program and version that computed it, but does not duplicate the result.
`certificates/<group>.yaml` holds the certificates of the cards whose tag hash falls in `<group>`, one of 256 buckets of the SHA-256 hash that also assigns certification shards, so no file outgrows the Git host's 100 MB limit, a checkpoint rewrites only the groups whose cards changed, and no two of the sixteen shards write the same file.
Thus a certificate states a fact $I(G)=v$ without creating a second store of $v$.
It does not expire when the implementation changes.
Editing $G$ or $v$ breaks the card's hash commitment; a computation that times out or otherwise does not finish has no certificate.

| Name | Computation | Inputs |
| --- | --- | --- |
| `<tag> derive` | The enrichment fields, recomputed by certification and certified together | The Gram tensor |
| `<tag> <block>.<field>` | A value returned by a preamble operation, such as `0012 integral.genus_symbol` | The Gram tensor |
| `<tag> arithmetic-group.<slug>.<field>` | The index of an arithmetic-group card in $O(L)$, or the self-isometries of $L$ that generate it, named as the group card's `data.index_in_orthogonal_group` and `data.generator_morphisms` | The Gram tensor |

`latticedb certify` requests a preamble computation exactly when the card does not already cite the matching completed certificate.
It writes the returned result to the card whether or not an authored value was already present, then writes the hash citation to `certifications` and writes only the hash and computation provenance to `certificates/`. Derivation runs in the same streamed queue, immediately before the remaining computations for its card.
Cards with a source identity and no Gram tensor are sparse permanent records awaiting
defining data. Once a Gram tensor is supplied, certification can construct the lattice;
a Gram-only card first receives its derived hypotheses, which select the applicable
later computations.

### Daily accumulation of results

The scheduled certification workflow is a computation-and-storage loop over the cards.
Each run requests eligible computations that lack matching completed certificates,
stores completed results and their certificates, and pushes progress to `main`.
Subsequent runs reuse the certified values and spend their budgets on the remaining
eligible work. The queue and interruption log determine which unfinished work is
retried. A run may preserve useful results even when another computation fails.

Measure daily growth from persisted changes on `main`, using UTC day boundaries.
For each card and named computation, compare the stored result and its matching
certificate before and after the interval:

| Persisted change | Knowledge added |
| --- | --- |
| An absent result gains a value and certificate | A newly stored computed result |
| An existing uncertified value gains a matching certificate | Computational evidence establishing the stored value |
| A stored value is replaced and the replacement is certified | A corrected result with computational evidence |

Report these outcomes separately when the question asks how much previously unknown
data was computed. A total of new certificates measures accumulated certified
computations across these outcomes. The `derive` certificate covers a bundle of
fields, so counting individual populated fields requires comparing that bundle too.
Source-proved certificates carry citation provenance and can be counted separately
from certificates produced by computation.

A positive daily gradient means that persisted results or evidence increased in each
reported day. Establish unattended daily operation from scheduled runs and their
persisted output over that same interval; record manual runs alongside the days they
contributed to. Workflow conclusions describe execution status, while the committed
card and certificate changes establish what the database retained.

`exceeded.yaml` is the permanent log of computations that a certification job ended before they finished.
An entry maps the computation name — `<tag> <stage>`, or `<tag> worker` for a worker that died before it announced a stage — to a hash of that name and the Gram tensor, and to the seconds the computation had run when the job's timeout ended it.
Certification starts the entry at zero elapsed seconds, checkpoints actual runtime every thirty seconds and on graceful termination, and deletes it when the computation finishes.
A hard kill retains the latest checkpoint; an early interruption remains eligible for retry.
An entry also says what ended the computation when the run killed it: `killed_by` is `memory` when the run killed the worker to keep its memory floor and otherwise the signal that killed it, with `peak_bytes` the memory the worker held when the run measured it and `limit_bytes` the floor the run keeps available.
A computation that ran for at least five hours is held for manual triage and an
explicit retry decision.
A computation that ran for less is requested first in its phase by the next job, after any required derivation.
An entry is `lost` from the start of its computation until the job's final checkpoint.
An entry that is still lost was running when its runner died. The next certification
run recovers it into manual triage before scheduling further work.
If a worker crashes on a card, certification records the failed computation in
`failures.yaml`. A fresh worker takes the card's computations that had not started,
then the other cards, and certification fails once the queue is done.
A worker that crashes before starting any computation is not replaced.
A changed Gram tensor changes the hash, so the entry no longer applies.
After a faster implementation lands, record the repair and release the computation
with `just retry-computation`, as described below.

The queue runs on `--workers` Sage processes, by default one per CPU. A worker holds one card at a time and takes the next only when that card is done, so a computation that never returns holds back only its own worker.
After the interrupted computations, cards are queued by rank and then absolute determinant, so each job reaches as many cards as it can.
While other requests wait, resumed computations hold at most all but one worker,
leaving capacity for further work. Actual progress depends on those computations
finishing and their results being persisted.
The semi-decisions (`roots`, `norms`, `reflective`, `regular`, `spinor_regular`) of every card are queued after all the other fields of every card, since one that does not return holds its worker for the rest of the job.
A cut search leads that phase: every job ends inside a search, and resuming it at the start of the next job would hold its workers through the fields that every procedure finishes.
A card that still needs derivation carries its record into that later request, and the worker derives it again only to select the searches that apply.
When less than a tenth of the machine's memory is available, certification kills the worker holding the most memory and reports that card as a cost, so a computation that outgrows the runner costs its own card and not the whole job.
Its computation enters the manual triage ledger and stays out of automatic retries
while its disposition is `open`, and its `exceeded.yaml` entry keeps the memory it held
and the floor it crossed.
A worker killed by any other signal is recorded the same way, with the signal that ended
it; a container out-of-memory kill arrives as signal 9. Neither ends the run.
The nightly workflow runs `--shard i/16` on sixteen runners; a card belongs to the shard given by a SHA-256 hash of its tag, so the shards partition the corpus.
Every half hour and at the end of its job, each shard pushes what it has certified since its last push onto `main` (`.github/scripts/persist.sh`), so a runner that dies loses at most half an hour.
The shard takes a snapshot of its files in a separate Git index. It compares this tree with its own snapshot at the last successful push, starting from the checkout tree for the first push.
It merges that change into the current `main` and pushes a fast-forward. The merged tree may contain another runner's certificates that the shard has never read. Using it as the base for the next comparison would turn those missing local entries into deletions.
A path `main` also changed is merged by the driver `.gitattributes` names for it, one path at a time, and a path the drivers cannot merge — or a push `main` does not take — is reported as that shard's failure and named, with the run continuing.
`.gitattributes` merges the files of `certificates/`, `exceeded.yaml` and `failures/`
key by key with `latticedb merge-keyed-map`. The fields and searches workflows can both update the same bucket.
It merges a card key by key too, with `python -m latticedb.card_merge` (`latticedb/card_merge.py`):
the fields run and the searches run reach the same card and each rewrites it from the copy it checked
out, so a certification block is a map two runs add entries to, and a whole-file resolution would
leave a certificate in `certificates/` that its card no longer cites.
Each key's change comes from the side that made one, and a key both runs changed takes the incoming
run — the one that computed it.

### Manual triage and retry

`failures/` is the durable work queue for ordinary worker errors, memory failures
and computations that exhaust a full certification window. Each computation has an
`open`, `retry` or `resolved` disposition and a history of attempts. An attempt records
its Gram tensor and input hash, reason, captured stderr (including any traceback),
elapsed seconds and timestamp. Hosted attempts also name the CI run and the exact
database and research revisions. A process killed without emitting stderr still has
its exit reason, input and provenance.

An `open` entry quarantines that computation on that input. Other computations remain
eligible. An error before a worker announces its first computation creates a
`<TAG> worker` entry, which quarantines that card's requests until its worker problem
is investigated. A changed defining input is eligible independently of the old failure.

Inspect the evidence and record the repair or investigation that justifies a retry:

```sh
just certification-failures
just retry-computation 3GRU integral.discriminant_sequence --note 'Describe the preamble repair or reproduction experiment'
```

Commit the triage decision for the next CI run, or reproduce on that one card locally
with `just certify --tag 3GRU --minutes 10 --workers 1`. Retry clears the matching
interruption entry while retaining the failure evidence and note. A completed result
resolves its matching entry; another failure appends an attempt and reopens it.
At startup, certification also resolves entries whose matching completed certificates
have since landed from another runner.
CI checkpoints, recovery patches and final pushes include the triage ledger alongside
completed results. Certification also recovers matching historical full-window timeouts
and lost-runner entries from `exceeded.yaml`. Recovered attempts name that file as their
evidence source; their recorded time and run provenance describe when they entered
triage, while the original exception output may be available only in older CI logs.

Run ordinary enrichment for selected cards with `just enrich --tag <tag>`. Certification is run by the nightly CI certification workflow; a selected card can be certified explicitly with `just certify --tag <tag>` when debugging that workflow.

## Morphisms

A lattice card owns every stored morphism whose domain is that lattice.
Each item of its `morphisms` list names the target card and records a map $\varphi:S(c)\to T$ with $b_T(\varphi x,\varphi y)=c\,b_S(x,y)$.
The domain is therefore structural and is not duplicated inside the morphism.

```yaml
morphisms:
- target: 027E
  name: $U \oplus E_8(-1) \hookrightarrow U^3 \oplus E_8(-1)^2$
  description: The inclusion as the first summand $U$ and the first summand $E_8(-1)$.
  matrix:
  - [1, 0, 0, 0, 0, 0, 0, 0, 0, 0]
  - ...
  row_subdivisions: [2, 4, 6, 14]
  column_subdivisions: [2]
```

The matrix is in the bases of the two records, with rank $T$ rows and rank $S$ columns: column $j$ lists the coordinates of $\varphi(e_j)$.
A morphism with `scale: c` has domain the twist $S(c)$ of its source card $S$, so $b_T(\varphi x,\varphi y)=c\,b_S(x,y)$.
This is notation for that map, not a database normalization rule: $S(c)$ may itself also have a lattice card.

The `scale` field may be absent while a card awaits source transcription; its value then remains unknown.
Scale-dependent verification and generation require an explicit value.
Use `--scale 1` when authoring a scale-one morphism.

The subdivisions are the lines of a block matrix, as SageMath's `M.subdivisions()` returns them: a line $k$ lies between rows (or columns) $k$ and $k + 1$.
Verification constructs the morphism $S(c) \to T$ in the preamble, which accepts the matrix exactly when $M^{\top} G_T M = c \, G_S$, and asks the preamble whether the parts that the lines cut are orthogonal summands of $T$ (rows) and of $S$ (columns).

`latticedb enrich-summand-maps` asks the preamble operation `Lattices(ZZ).coordinate_diagonal_embeddings` for these embeddings and writes each one on its source lattice card, with the morphism naming its orthogonal-sum target $T$.
The preamble computes them as follows; lattice-db only matches the returned lattices to cards and serializes the matrices.
The orthogonal summands of $T$ are the connected components of the graph on its basis in which $e_i$ and $e_j$ are adjacent when $b(e_i, e_j) \neq 0$; group them by their Gram matrix, $T = \bigoplus_M M^{n_M}$.
The diagonal $x \mapsto (x, \ldots, x)$ embeds $M(k)$ into $M^k$.
For each $M$, a partition $\lambda$ of an integer $m \leq n_M$, with its parts placed on consecutive summands, gives an embedding $\bigoplus_M \bigoplus_j M(\lambda_j) \to T$; with $g = \gcd_j \lambda_j$, it is a morphism of scale $g$ from the record with the summands $M(\lambda_j / g)$, when the corpus holds one.
Up to the permutations of isometric summands there are $\prod_M \sum_{m \leq n_M} p(m)$ such embeddings, with $p$ the partition function; the identity of $T$ is not written.

The page of the source lattice renders its outgoing morphisms and matrices.
The page of a target lattice derives its incoming-morphism links by indexing all source cards; incoming maps are never stored a second time.

`just morphism S T --name ... --matrix ...` appends the morphism to lattice card `S`. Scheduled verification checks its equation.
From SageMath, for a matrix `M` whose columns are the images (a morphism `phi` gives `M = phi.matrix().transpose()`, because SageMath lists the images in rows):

```python
import json
rows, columns = M.subdivisions()
print(json.dumps([[int(x) for x in row] for row in M.rows()]), json.dumps(rows), json.dumps(columns))
```

The three outputs are the values of `--matrix`, `--row-subdivisions` and `--column-subdivisions`.

## Collection pages

A file `pages/<slug>.md` gives the page `collection/<slug>.html`, which lists the lattices whose database row satisfies every condition of `where`.

```yaml
---
title: Even unimodular lattices
summary: Integral lattices with determinant $1$ or $-1$ on which every value $b(x, x)$ is even.
where:
  properties: [even, unimodular]
---
```

A key of `where` is a key of a row of `lattices.json`, for example `rank`, `definiteness`, `properties` or `families`. For a key whose value is a list, the list must contain each required value.
In `title` and `summary`, backticks mark code and dollar signs mark TeX. The body is Pandoc Markdown.
The build fails for a key that no row has and for a collection with no member.

## Theory pages

A file `theory/<slug>.md` gives the page `theory/<slug>.html`, and `theory.html` lists these pages in the order of `order`. Each definition and convention of the site is stated on one theory page, under a heading with an explicit anchor such as `{#signature}`. A lattice page, a collection page, a morphism page and the prose of a record link to that anchor.

```yaml
---
title: Definite lattices
summary: The invariants that a record of a definite lattice states, and the sign convention for negative definite forms.
order: 6
---
```

The build fails when two theory pages have the same `order`. At the end, the build reads every page that it wrote and fails for an internal link to a file that does not exist or to an anchor that the destination page does not have.

## The database page

`database.html` loads `lattices.json` and shows one row for each lattice.
It has filter panes for rank, definiteness, properties and families, a builder for conditions on any column, text search, column selection, and CSV export.

The query string selects filters, so a filtered view has an address:

| Parameter | Selects | Example |
| --- | --- | --- |
| `rank` | ranks | `database.html?rank=8,16` |
| `definiteness` | definiteness | `database.html?definiteness=positive definite` |
| `property` | properties; a row must have all of them | `database.html?property=even,unimodular` |
| `family` | families; a row must have all of them | `database.html?family=irreducible-root-lattice` |
| `q` | text search | `database.html?q=Lambda` |
| `signature` | nondegenerate lattices of signature (p, q); repeat for both orders | `database.html?signature=2,3&signature=3,2` |

## Commands

The `latticedb` command line owns the five workflows (seed, author, enrich, certify, verify), source collation, the build and deployment.
The `justfile` calls it.

| Recipe | Effect |
| --- | --- |
| `just seed` | Convert stored source rows into permanent lattice cards |
| `just regular-ternaries` | Seed the regular and spinor regular ternary forms as cards whose `definite.regular` or `definite.spinor_regular` is certified by citation |
| `just new ...` | Author a lattice card from a Gram tensor and supplied fields |
| `just populate-standard-sums ...` | Author the small twists of known untwisted indecomposable lattices and one family record of their canonical sums |
| `just populate-standard-products ...` | Author ordered tensor products of those twists and their proper integral overlattices |
| `just populate-overlattices ...` | Author proper integral overlattices of selected existing cards |
| `just populate-construction-prefix ...` | Store a chosen prefix of the preamble's unbounded construction enumeration |
| `just morphism S T ...` | Append a morphism with domain `S` and codomain `T` to lattice card `S` |
| `just enrich ...` | Compute and store additional fields on existing cards |
| `just certify ...` | CI orchestration: store preamble-returned uncertified scopes and attach certificate hashes |
| `just verify` | Report stored-card inconsistencies, using preamble-owned mathematics where required |
| `just duplicates` | List the tags that share a Gram tensor |
| `just deduplicate` | Join each record into the earliest record of its Gram tensor, with its values, certificates, names, citations, morphisms and prose, and retire its tag |
| `just build` | Render every lattice card into `_site/` |
| `just deploy` | Build, link `_site/` to `/var/www/static-sites/lattice-database`, and check that nginx serves it |
| `just tag` | Print the tag for the next new record |
| `just test` | Run the focused lattice-db model/schema tests with the preamble available; no preamble-free layering rule is imposed |
| `just test-validation` | CI-only mathematical and integration validation under Sage/preamble |
| `just test-source-intake` | Exercise archived-source importers and source-to-card collation; provenance only |

`just test` runs `tests/test_model.py` with the preamble available.
Its engine-import test states the boundary: no module under `src/latticedb` imports Sage, PARI/cypari2, python-flint or fpylll directly.
A second test imports `latticedb.cli`, the entry point `latticedb certify` runs, and holds the session scalars the imported modules publish to the objects `sage_extensions.rings` binds itself: a name that the owner deletes or renames fails there, in this gate, instead of after a certification job has started a container (run 44031688787).
Mathematical validation in CI is performed by construction of the corresponding preamble objects; underlying algorithms and constructor contracts are tested at their preamble owners.

`just test-source-intake` exercises the Hashimoto and Höhn--Mason readers and their collation against the cards produced from those sources.
These tests detect importer/transcription drift.
They do not certify a lattice invariant and do not contribute to `just verify`.

The build needs `pandoc` and [Lychee](https://lychee.cli.rs/installation/) (0.23.0 or later) on the executing Python environment's `PATH`.
Lychee checks all generated HTML pages, including local assets and HTML anchors, offline before publication; a failed check fails the build.
The `pages` workflow writes the same site in parts (`python -m latticedb.publish`): twelve shards render the pages of the lattices and check their links without Sage, one job renders the weighted graphs with it, and one job puts the parts together and checks the other pages.
The pages load MathJax and DataTables from a CDN. Ordinary enrichment uses the preamble's lattice computations.
`latticedb certify` runs under SageMath's Python and starts its computation worker with that same interpreter.
Card reads use PyYAML's LibYAML safe parser; the shared CI environment installs its native wheel so corpus loading does not consume the computation budget.
The nightly workflow provisions the bridge's Oscar project, saves completed values even after a computation failure or timeout, and triggers a site build when it finishes.

The scheduled complete-suite workflow divides the database tests over sixteen jobs with
[pytest-split](https://jerry-git.github.io/pytest-split/), without fail-fast, retaining
certificate-reference coverage (`tests/test_stored_records.py`, #5 and #21) even when stale
preamble imports fail collection. The `--continue-on-collection-errors` option does not make
collection failures successful. The owner-contract suite runs in a job of its own, against sage-extensions main (the owner installed through research's shim).
Its timing recorder needs the exact checkout's Git HEAD: the root container uses
`safe.directory` through Git's environment config, checks the toplevel to exclude an enclosing
repository, and verifies HEAD (#29). Julia bridge startup occurs before pytest, so initialization
does not consume the owner's 60-second test ceiling (sage-extensions#237). The owner suite's
`--no-time-gates` disables its separate 20-second performance verdicts on cold CI runners,
not the contract assertions or their per-test timeouts.

## Sources to absorb

For source intake, search the local Zotero library first.
Read the source's attached extraction and PDF before searching outside Zotero.

The corpus must absorb the whole Catalogue of Lattices (G. Nebe, N. J. A. Sloane), <https://www.math.rwth-aachen.de/~Gabriele.Nebe/LATTICES/>. `sources/nebe_sloane/` holds the absorbed entries and the catalogue's `union.gz` archive.
The definite records include the laminated lattices $\Lambda_9$ to $\Lambda_{20}$, $K_{12}$, $\kappa_7$ to $\kappa_9$, $BW_{16}$, the Leech lattice $\Lambda_{24}$, the 23 other Niemeier lattices, and the binary `BGF.2.2112`, `BGF.2.213`, `BGF.2.214`, and `BGF.2.216` entries.

All rows in the four normalized bulk archives have source references on permanent lattice cards:
119,635 Nipp rows, 36,399 Brandt–Intrau rows, 3,494 Watson rows and 823 Nebe–Sloane rows
(source-locator reconciliation, 2026-10-23). These are source-row counts, not distinct-lattice counts.
There are no pending cards in `lattices/source/`.

Source intake has several independently checkable stages: the archived row, its
normalized representation, the permanent card carrying its source locator, and the
source claims transcribed into that card. Reconcile coverage by matching each
normalized row's source and locator to card references. Then inspect the represented
cards for defining data and the other source claims still to transcribe. The staging
directory records work waiting to be seeded; the source-to-card comparison establishes
which entries are represented.

The remaining work includes supplying defining Gram tensors on 66 existing Nebe–Sloane cards.
The archive's `D_n*` entries print exact halves, while `Bring8` and `mcc` print rounded
decimal Gram components that require source-specific exact data. Their sparse cards already exist.
`Shimada_86` also has a card, `3HVR`, with a Gram tensor; its two conflicting source matrices
are described in the [source audit](sources/INVARIANT-AUDIT.md#shimada_86-source-conflict).
Source-reference coverage establishes transcription provenance, not mathematical correctness
or complete transcription of every source field.

Source intake is one-way.
A source contributes the claims it states — Gram tensors, identifications, invariants, relations, generators and maps — and every claim that belongs to the mathematical corpus lands in the appropriate card, relation, morphism or catalogue record.
The source can be used to check that this seeding/import step copied what it was meant to copy, but it is not an oracle afterward.
Computable claims are certified independently by mathematics or computation from the stored defining data.
Two sources stating the same value are useful provenance, but agreement between sources is not a substitute for certification.

- **DefLatDB** (Simon Brandhorst and Stevell Muller, [pinned source revision 971d688](https://github.com/StevellM/DefLatDB/tree/971d6880923b203f73bb164a478ce4074b13becd)): all 8,676 positive primitive integral genera, comprising 16,017,165 source representatives. The compressed manifest `sources/deflatdb/genera.jsonl.gz` gives source labels, archive hashes, class numbers and exact sums of reciprocal source automorphism-group orders. A source-backed complete genus names its ordered archive rows, not millions of permanent tags. The manifest is included in the ordinary genus catalogue. The archive directory is ignored; original ZIPs are read directly. Run `just deflatdb fetch` or supply `--source PATH` on an existing archive directory. Commands: `genera --rank 3 --determinant 10`, `members LABEL --start 1 --limit 20`, `member LABEL ORDINAL`, `materialize LABEL ORDINAL`, `exact-join`, `lookup TAG` (or `lookup --gram JSON`), `collate TAG [TAG ...]`, `benchmark LABEL [--ordinal N]`, and `verify-source`, each under `just deflatdb`. Lookup uses the preamble’s positive primitive integral reduction and genus equality, retaining the signed rational scale. Collation persists a verified integral change of basis when the source and existing presentation differ. The benchmark compares independently certified values and enumerated classes with the source and retains matching isometries on ordinary cards. In Sage, `load("lookup.sage")` provides `deflatdb_member(label, ordinal, source=None)` and `deflatdb_lookup(L, source=None, start=1, limit=20)`. Existing exact-Gram cards keep their tag, stored values and certificates; conflicting source claims are cited and reported. A source-only order or class count is not a computational certificate. Hecke level and genus-symbol conventions remain source metadata.

- **Watson's single-class genera**, `Classi/watson` on the catalogue site: 3494 primitive lattices of one class per genus, in machine-readable rows of the lower-triangular Gram entries, dimension by dimension; Lorch's completion is arXiv:1208.5638. A module `latticedb watson` reads it and seeds each representative with the table's claim `integral.genus_class_count = 1`; certification recomputes that field from the Gram tensor.

- **The Brandt-Intrau-Schiemann tables** of odd and even primitive positive ternary forms of discriminant at most 1000, `Brandt_1.html` and `Brandt_2.html` on the catalogue site, as recomputed by Schiemann: rank-3 integral records with genus data.

- **The rank-3 Lorentzian lattices of Allcock, in Dutour-Sikiric's database**, <https://github.com/MathieuDutSik/GeometryDatabase_Rank3_Lorentzian_lattices>: the file `RK3_all` holds 3441 lattices, each row the Gram matrix, the simple roots, the source label `W` for the Weyl group and the ordinal `L` of the lattice within that group, in PARI-readable form; these labels are neither group orders nor subgroup indices (converted to GAP by `Convert_Allcock_RK3`). Every row is read on 2026-10-02: 3415 have signature $(2,1)$, 25 signature $(1,2)$ and one is positive definite; 933 are even and 2508 odd.
  This is the source of indefinite records the Catalogue does not give (it supplies one, `Shimada_86`): rank-3 indefinite integral lattices with their roots, which is exactly what `root_span` and the `hyperbolic` block ask for, and `RK3_explicit` (704) and `RK3_implicit` (715) split the reflective and non-reflective lists of Allcock's 1989 Bielefeld preprint.
  A module `latticedb allcock` reads `RK3_all`; scalar twists or sign changes are not automatically identified with existing cards.
  Reached from Martinet's page of links to those working on lattices, <http://jamartin.perso.math.cnrs.fr/>.

- **AN06 — Alexeev and Nikulin, *Del Pezzo and K3 Surfaces* (2006)**, <https://arxiv.org/abs/math/0406536>: start with the Zotero item `RYAAK5WJ`, its attached extraction and PDF. Absorb every Coxeter diagram printed in its tables, including the reflection-chamber diagrams of Table 1 and the extremal K3 diagrams of Table 2, as weighted graph cards.
  Keep each table and row label, page, vertex marking, and edge weight with its source citation.

- **Jagy's table** of positive ternary forms that are spinor regular but not regular, `Jagy.txt` on the catalogue site: sextuples $(a, b, c, d, e, f)$ of a form's coefficients, so the Gram tensor is their symmetric matrix divided by 2. The 29 rows, numbered as in Table 1 of Earnest and Haensch, arXiv:1711.05811v2, are stored in `sources/earnest_haensch/spinor_regular_ternaries.txt` and read by `latticedb.regular_ternaries`, which seeds each row as a card.

- **The 913 regular ternary forms of Jagy, Kaplansky and Schiemann** (Mathematika 44 (1997), 332-341), as tabulated with the same numbering in Tables 1 and 2 of Doyle, Muskat, Pehlivan and Williams, Integers 19 (2019), #A45, <https://math.colgate.edu/~integers/t45/t45.pdf>: even forms in rows 1-665 and odd forms in rows 666-913, each with its discriminant.
  The extracted text loses minus signs; the printed discriminant fixes the sign of $def$, which determines the class.
  The rows, with the source that proves each regular, are stored in `sources/jagy_kaplansky_schiemann/regular_ternaries.txt` and read by `latticedb.regular_ternaries`, which seeds each row as a card.
  A row whose cross coefficients $d, e, f$ are even gives the Gram tensor of $b(x, x) = Q(x)$, and any other row that of $b(x, x) = 2Q(x)$, as in the Brandt–Intrau–Schiemann tables.
  Oh (Acta Arith.
  147 (2011)) proves rows 384, 469, 489, 559, 578, 609, 858 and 895 regular, and Lemke Oliver (Bull.
  London Math.
  Soc.
  46 (2014), Theorem 1.1) proves the remaining 14 regular under the generalized Riemann hypothesis.

- **Kirschmer's tables of genera of small class number**, <https://www.math.uni-bielefeld.de/~mkirschm/forms/>: a survey misread first, and now corrected.
  The page's own notation section states what each file holds: `res_orth.tar.bz2` is genera of *definite* quadratic lattices over *totally real number fields*, rank 3 to 16, class number 1 or 2, each genus printed as a diagonal matrix over $K$ with a $\mathbb{Z}_K$-module; `unimod.m` and the hermitian, quaternionic-hermitian and binary-form tables are likewise over number fields, and `maxgen.m` is one-class genera of maximal integral lattices over number fields.
  These are exact claims about lattices — over $\mathbb{Z}_K$, which the corpus has no record kind for.
  Absorbing them is the schema gaining that kind, an owner decision of some size, not a reason to discard the data; reading them for the $\mathbb{Z}$-lattice the $\mathbb{Z}$-trace or norm gives is a construction that would also need its place.
  The page is the citation the corpus already uses: the completeness of the class-number-one $\mathbb{Z}$-lattices rests on it (Watson, Kirschmer-Lorch arXiv:1208.5638), and it is the reference for a genus's class number stated in prose.
  Indefinite records over $\mathbb{Z}$ arrive meanwhile from the rank-3 Lorentzian database above and from papers (Nikulin's tables, Hashimoto, Gritsenko–Hulek–Scholsche, the K3 and Leech coinvariant lattices).

- **LMFDB's lattices collection**, <https://beta.lmfdb.org/Lattice/>: 39,293 positive definite integral lattices, dimensions at most 24, the largest class number 56. The Source page states the Gram matrices come from the Catalogue and its tables.
  The data of Haensch and Anni (<https://github.com/annahaensch/lattice_data>, Magma and PARI) include `class_number`, automorphism-group order and generators, `level`, theta coefficients and `genus_reps`. The record fields hold class number, group order, level and theta data; named subgroup morphisms and `genera/` hold the group and genus claims when entries are identified.
  The two representatives of genus `3.11.22` are the forms `1 2 6 2 0 0` and `1 1 11 0 0 0` that Brandt–Intrau–Schiemann prints under discriminant $-44$.
  The Source page cites Kirschmer and Lorch, arXiv:1208.5638, for the completeness of class-number-one lattices.
  The stored `density` and `hermite` are exact mathematics printed as decimals, the schema's standing case of it: the Hermite invariant $\gamma_n(L)=\lambda_1/\det^{1/n}$ and the packing density $\Delta(L)=V_n(\sqrt{\lambda_1}/2)/\sqrt{\det}=\pi^{n/2}\lambda_1^{n/2}/\bigl(2^n\,\Gamma(\tfrac n2+1)\sqrt{\det}\bigr)$ — $\pi/4$ for $\mathbb{Z}^2$, $\pi^4/384$ for $E_8$.
  Sampled against the API on 2026-10-02 at rows of dimensions 2 to 24: both formulas reproduce the stored values to the full printed precision except the last one or two digits, whose rounding mode varies by row — a rendering choice, which is why the absorption takes the formula and never the decimal.
  The values lie in $\mathbb{Q}(\pi^{n/2}, \sqrt{\det})$, a symbolic real a record can hold exactly.
  `shortest` gives coordinates in the printed basis and is the row's choice of basis, not a claim.
  The API route is <https://beta.lmfdb.org/api/lat_lattices/?_format=json>, read on 2026-10-02: it answers only for a client that first loads a page of the site and returns its `human=1` cookie, the beta gate; a request without it is redirected.
  A module reading this source needs that two-step fetch.

- **Martinet's perfect lattices**, <http://jamartin.perso.math.cnrs.fr/Lattices/index.html>: the perfect lattices of dimensions at most 7 in `perf2to7` and the dimension-8 sets in PARI/GP files (`p8.gp.gz` and siblings), readable by `cypari2`; perfectness is a property a record states in its prose, and the Grams are definite integral records.

- **Borcherds's tables of lattices**, <http://math.berkeley.edu/~reb/lattices/>: for each of the 665 odd unimodular and 121 even determinant-2 lattices of dimension 25 the root system, the order of the orthogonal group modulo the reflection group, and the orbits of norm $0,-2,-4,-6$ vectors of $I\!I_{25,1}$ with coordinates and simple-root counts; King's table of masses of the 32-dimensional even unimodular lattices by root system; the `norm*` and Magma-format files, all read on 2026-10-02. It prints no Gram tensor, so it writes no record — its claims land on records the corpus already holds: the twenty-four norm-zero vectors identify the Niemeier lattices as the orthogonal complements of norm-zero vectors of $I\!I_{25,1}$, which is `related` material and outgoing morphism data on the twenty-three Niemeier cards, with the page as the reference; the root system and the group order are the same fields of the rank-25 positive-definite records, the order derived from the stated group structure: Table −2 gives $|O(L)|=|R||G|$ for the even determinant-2 case, while Table −4 gives $|O(L)|=2|R||G|$ for the odd unimodular case, with $R$ the root-reflection group and $G$ the chamber stabilizer — these table values are provenance for `definite.automorphism_group_order`, which certification computes from the Gram tensor; King's mass is a genus-level statement about the 32-dimensional records the corpus does not yet have, to be carried when they arrive.

- **Cohn's kissing-number table**, <https://cohn.mit.edu/kissing-numbers>: the best known bounds per dimension, its lower bounds originally the Catalogue's table and later improvements naming their lattices — a citation for `definite.kissing_number`, which enrichment computes from the Gram tensor; the table is provenance, not a check.

- **Dutour-Sikiric's Delaunay polytopes of the Niemeier lattices**, <https://github.com/MathieuDutSik/delaunaypolytopeniemeier.github.io>: the `lattice-polytopes/` schema can record their vertices and Delaunay sphere in the basis of each Niemeier lattice.
  The source values and coordinate identifications remain to be imported.

- **Sloane's packing tables**, <https://neilsloane.com/packings/>: the best known sphere packings by dimension, one file per configuration.
  The lattice files are exact: `E8.8.240.txt` (read on 2026-10-02) prints the 240 minimal vectors of $E_8$ as integer rows in an orthonormal coordinate system, with a comment citing SPLAG page 120 — that is $\Phi(L)$ for a record the corpus holds, landing as `definite.roots` and the kissing count of the $E_8$ record, an identification and a check, the same kind of claim the Catalogue's entry carries.
  The non-lattice files are point configurations — the 3-simplex file is four rows of $\pm 1/\sqrt{3}$, verified to be the correctly-rounded exact values — objects the schema has no place for; under the rule that a claim with no place gains one, that placement is a schema question, and the decimals are a rendering of it, not a reason the data is discarded.

Sources read on 2026-10-02 that yield nothing, each because the page is not data or is not there — never inexactness of a rendering, and never because another source names the same lattice:

- Scholl's packungen site, <http://www.home.unix-ag.org/scholl/packungen/>: an interactive search over images, no lattice data to read.

- Schiemann's extrep pages: moved with his KIT group and not answering as data on 2026-10-02.

`form.integer_valued` records the preamble's integrality predicate, including `false`; absence claims nothing.
`integral.elementary_primes` is `[p]` for a nontrivial elementary abelian discriminant group of prime exponent `p`, `[]` for a negative answer, and absent when unknown.
Certification names are `<tag> form.integer_valued` and `<tag> integral.elementary_primes`. Collection labels read these stored values.
