# Handoff: lattice construction corpus

## Storage

Use the PostgreSQL snapshot and the matching checkout as described in README. The construction writer reserves permanent addresses in the same transaction that checks ordered tensors and family membership. Author notes in `notes/<TAG>.md`. Measure coverage over records and generated family members.

## Ambient task

Populate the lattice database with records for the bounded constructions of known untwisted indecomposable integral lattices. The research preamble owns every lattice construction and mathematical test. This repository owns cards, exact Gram-tensor identity, construction relations, inclusion maps, indices, and persistence.

The requested working range is rank at most 10 and total form scale at most 2. Include canonical orthogonal sums, twists, tensor products, and proper integral overlattices. The canonical orthogonal sums are the members of one family record, `lattice-families/standard-sums.md`, which gives each its permanent tag and generates its record. Store every other produced Gram presentation on one permanent card or join an existing record with that exact Gram tensor. Isometric presentations with different Gram tensors can have different cards. Tag allocation must continue beyond four base-36 digits.

The preamble's construction enumeration is unbounded. A database run may select a finite prefix or source set. The indecomposable and untwisted subcategories are property categories; their known objects supply specimens, not the full class.

## Completion condition

1. The preamble supplies the known standard families and property predicates. Every seed used by the corpus passes the untwisted and indecomposable predicates. **Status:** complete for the known rank-10 family used by the sum corpus; the authoring command checked every seed before construction.
2. The canonical unordered sum family through rank 10 and form content 2 is stored as one family record of 80 blocks and 141,807 members with permanent tags. Each member has a valid defining Gram tensor. Exact duplicate tensors have one record. Every stored construction link has a reciprocal link. **Status:** complete. The entire generated card interval passed schema, rank, exact Gram-index, and reciprocal-link checks.
3. Tensor products of the known scaled seed presentations, in both factor orders, are stored through the same rank and content bounds. The corpus also stores selected compositions from the preamble's unbounded construction iterator. **Status:** authoring commands exist; live corpus coverage is pending.
4. Proper integral overlattices of the selected seed, tensor, and sum presentations are stored within the bounds. Each computed inclusion is recorded as a morphism on its source card and passes preamble-backed map verification. **Status:** authoring commands exist; live corpus coverage is pending.
5. The whole newly generated family, ordered tensor index, and disk use are validated at one persisted revision. The actual coverage is stated. A finite prefix or run budget does not establish exhaustive closure. **Status:** pending.

Full gluing at rank 10 exceeds the present card layout. For \(U(2)^5\), the discriminant bilinear group is a 10-dimensional symplectic space over \(\mathbb F_2\). Its isotropic subgroup counts by dimension are \(1, 1023, 86955, 782595, 782595, 75735\), obtained by counting ordered isotropic bases and dividing by the number of bases of each subspace. Hence this one source has 1,728,903 proper overlattice inclusions. The current schema stores each inclusion matrix on the source card; the matrices alone would exceed [GitHub's 100 MiB single-object limit](https://docs.github.com/en/repositories/creating-and-managing-repositories/repository-limits). A complete rank-10 gluing corpus needs a storage representation for this family before it can be published. Run budgets give a selected corpus in the current schema.

## Next work, ranked

1. Run the ordered tensor authoring command on the known family. Then run the proper-overlattice authoring commands on selected seed, tensor, and sum presentations, starting at low rank. Record the exact source and inclusion ranges covered.
2. Compare the resulting coverage with the requested rank and content bounds. Extend the corpus while storage permits. Keep the unbounded preamble enumeration available for further deterministic prefixes.
3. Validate the completed construction corpus at one persisted revision, including every stored gluing map, then check the database verification command and repository delivery gate.
