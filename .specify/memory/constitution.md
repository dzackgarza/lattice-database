# lattice-database constitution

The existing repository governing sources are [AGENTS.md](../../AGENTS.md) and [README.md](../../README.md). Preserve their requirements, mathematical definitions, and acceptance criteria. Every authorized work unit follows the [shared native Spec Kit workflow](https://github.com/dzackgarza/ai/blob/main/spec-kit/workflows/README.md). The global policy supplies common constitution defaults and contribution alignment. The existing repository rules and owning issue retain substantive obligations, evidence and delivery. No local copy of Frontier or owner-sdd is required.

## Sources

| ID | Source |
| --- | --- |
| AG | [AGENTS.md](../../AGENTS.md): purpose, preamble ownership, workflows, storage, certification |
| RD | [README.md](../../README.md): schema ("A record"), "Workflows", "Certificates", "Morphisms", "Commands" |
| HO | [HANDOFF.md](../../HANDOFF.md): construction-corpus contract with the research preamble |
| TODO | [TODO.md](../../TODO.md) and the issue ledger [#1](https://github.com/dzackgarza/lattice-database/issues/1) |
| CON | [CONTRIBUTING.md](../../CONTRIBUTING.md) |

## Core Principles

These principles restate the binding rules of the sources so that a work unit can cite them; README.md keeps the schema and commands, and the sources win on any detail not repeated here.

### L1. Corpus growth is accumulated mathematical knowledge

The corpus is stored lattice data, computed results, relations, maps and the evidence establishing them. Progress is measured from persisted card and certificate changes over a stated interval, counting newly populated results, existing values established by computation and corrected values separately, together with scheduled-run history. Source coverage is measured by matching source locators to permanent card references and naming the entries still awaiting defining data before proposing further seeding. [AG "Corpus growth"]

### L2. The preamble owns lattice mathematics

`latticedb` consumes the mathematics of `dzack_research.preamble` and defines no determinant, signature, discriminant form, genus, root, isometry, theta series, overlattice or other invariant of its own; a missing operation is repaired at its preamble owner and then consumed. No module under `src/latticedb` imports Sage, PARI/cypari2, python-flint or another engine directly, and a pure-Python reimplementation of a lattice, root, group or polytope algorithm is equally forbidden. The boundary is ownership, not importability: database code may call the preamble wherever orchestration needs mathematics. Coordinate operations belong to the preamble's tensors (`just tensor-boundary`). [AG "The preamble owns lattice mathematics", HO]

### L3. Workflows are independent

Seeding writes a permanent card from a stored source row and derives nothing; authoring writes the same card format without a source row; enrichment writes preamble-returned values without certifying them; certification is a CI phase that computes uncertified values from the card's defining input, replaces disagreeing values and records certificates; verification is read-only and reports disagreements; source-to-card collation is a provenance workflow; the site build reads cards. None of them performs another's job. [AG "Independent workflows", RD "Workflows"]

### L4. One lattice, one record; every computation is stored

A Gram tensor determines its lattice and a lattice has one record: a row or authored presentation whose Gram tensor a record already states joins that record. A presentation with its own evidence is a PostgreSQL row. Authored prose stays in Git. The record is that presentation or, for a lattice about which only a rule is stored, a member of a family in `lattice-families/`, whose record is generated from the rule. A generator of lattices from a rule writes a family record and not one card for each member; a member gains a row when something particular to it is stored. [AG "A constructed lattice is stored as its construction"] The dual lattice is `dual_gram_tensor` on the card of L, and a recorded isometry L→L*(k) is morphism data on that card, never a second card. Every computed invariant, relation, map, group and source transcription lands in the database in the same change, at the place AGENTS.md's storage table names; a result with no place gains one, schema first (a `model.py` field with its validator, its README row, its certificate name and request wiring) before any preamble operation is probed. A script that produced stored data is part of the database. [AG "The database stores every computation"]

### L5. Certification certifies values

An invariant is computable when some procedure produces its value; undecidability of the general problem, non-termination on some cards or slowness are never reasons to call it uncomputable, request it on fewer cards or report a gap. A gap is an invariant for which no procedure produces the value a card would state. A field with no value claims nothing. A value a cited source proves is certified at seeding with the citation as provenance. The CI certification job is the only time bound. [AG "Certification certifies values"]

### L6. A certified computation never runs again

PostgreSQL stores the value, digest and provenance together in one result row. The digest commits to the computation name, the Gram tensor and the stored result. Its transaction must also resolve the current attempt. A matching completed certificate is permanent across implementation changes; changing the Gram tensor or result requires a new computation. A computation that ran a whole job without finishing stays in the attempt history; worker errors enter triage with input, stderr, runtime and CI provenance; open entries quarantine their computation until an explicit, recorded retry. A new certifiable computation gets a certificate name and a step in `latticedb certify` before it stores its first value. [AG "A certified computation never runs again", RD "Certificates", "Manual triage and retry"]

### L7. Source agreement is provenance, not mathematics

Source-intake tests check that an importer copied or transformed its source as intended; agreement with an archived source is never evidence that a mathematical claim is true. Mathematical correctness lives in preamble tests and preamble-backed verification. [AG "The database stores every computation", justfile `test-source-intake`, `test-validation`]

### L8. A recorded mistake becomes a policy

A defect that shows a new class of mistake is recorded in CONTRIBUTING.md as a policy with a category, a stable identifier, the bad contribution and its replacement. [CON]

## Engineering defaults particular to this repository

The global *Constitution defaults* of the shared workflow apply and are not restated here.

- **E1. Tier 1** is `just test` (the model and store suites) and focused tests on small specimens such as A_2 (record `0012`); the full certification computation runs only in CI.
- **E2. Feedback loop.** [specs/000-feedback-loop](../../specs/000-feedback-loop/spec.md) is the one specification of this repository's focused loop, its hooks and their timing.

## Governance

AGENTS.md and README.md remain the detailed sources; a disagreement between one of them and this constitution is a defect to correct in the same change. Amendments follow semantic versioning: a removed or redefined principle is major, a new or materially expanded principle is minor, wording is a patch.

**Version**: 3.0.0 | **Ratified**: 2026-12-12 | **Last Amended**: 2026-12-29
