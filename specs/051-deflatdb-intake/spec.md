# Feature Specification: DefLatDB intake

**Feature Branch**: `main`

**Created**: 2026-12-11

**Status**: Draft

**Input**: Integrate the complete pinned DefLatDB source into lattice-database, preserve exact source provenance, collate existing isometry classes through the preamble, support rescaling, and benchmark owner computations without expanding millions of records. The separate construction-family storage issue #53 remains open.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Query the complete source catalogue (Priority: P1)

The researcher can query the genera and exact representatives of the published definite integral lattice census, without creating a card per source row.

**Why this priority**: The source is a complete catalogue of 16,017,165 representatives in 8,676 genera, not an assortment of isolated examples.

**Independent Test**: Compare the complete pinned archive inventory and row counts with the manifest; inspect a nontrivial genus and an arbitrary bounded window directly from its archive.

**Acceptance Scenarios**:

1. **Given** a checkout containing the source manifest but no archive directory, **When** the user runs `latticedb deflatdb genera --rank 3 --determinant 10`, **Then** it returns the complete matching genus metadata without a download, per-representative allocation or other database build.
2. **Given** the pinned source ZIP directory, **When** the user runs `latticedb deflatdb member LABEL ORDINAL --source PATH`, **Then** it returns the exact symmetric Gram matrix, group order, one-based source locator, citation, and any existing exact-Gram tag. `members LABEL --start 1 --limit 20` returns the requested contiguous window, truncated at the end.
3. **Given** no source directory, **When** the user runs `latticedb deflatdb fetch`, **Then** it retrieves the pinned source into the default ignored archive directory. Existing archives matching the manifest need not be downloaded again. A user with the ZIPs already present can supply their directory directly to member operations.
4. **Given** a missing or modified archive, an unknown label or an ordinal outside the genus, **When** a read is requested, **Then** it reports the actual error and does not return a substitute lattice.

### User Story 2 - Materialize and identify selected records (Priority: P2)

The researcher can turn any selected source representative into an ordinary permanent card and establish its identity with an existing presentation.

**Why this priority**: Existing tags, bases, citations, morphisms and certificates must survive, and isometry cannot be inferred from equality of coarse invariants.

**Independent Test**: Materialize a new row twice, then collate a known different-basis presentation and an exact-Gram match.

**Acceptance Scenarios**:

1. **Given** a source row with an existing exact Gram tensor, **When** `latticedb deflatdb materialize LABEL ORDINAL` runs, **Then** it returns the existing permanent tag and appends its source claim/citation without changing the basis or certificates. Repeating the command does not create another record.
2. **Given** a selected row with no exact-Gram card, **When** the user materializes it, **Then** it creates one ordinary permanent tag/card, updates the Gram index and records the row's exact metadata and citation. A bounded window can be materialized with the same operation; an unselected row receives no tag.
3. **Given** a legacy lattice with a different basis from an isometric source representative, **When** the user runs `latticedb deflatdb collate TAG`, **Then** the preamble identifies the genus and representative, materializes the source presentation at the legacy scale, and stores the actual integral isometry as a scale-1 morphism from the legacy card to that presentation. Its columns are the images of the source basis in the target basis. The original basis and certificates remain unchanged.
4. **Given** an exhaustive, decided search with no match, **When** collation completes, **Then** it reports no match. An undecided operation or failed search is an error, not a non-isometry claim.
5. **Given** the 806 exact presentation matches measured against the starting Gram index, **When** the bulk exact-join operation is run, **Then** each existing match gains its exact source locator and provenance without creating a new card. The operation can be repeated against the current index. Collation can be applied to a selected set of existing tags, not just a fixture.

### User Story 3 - Retrieve scaled definite genera (Priority: P2)

The researcher can use any definite rational-valued integral-module lattice to retrieve the corresponding reduced source genus and its rescaled representatives.

**Why this priority**: DefLatDB stores one positive primitive integral genus rather than independently storing every twist.

**Independent Test**: Retrieve the determinant-10 rank-three genus at scale 1 and at scale -3/2; compare the exact matrices and preamble genus of the reduced lattice.

**Acceptance Scenarios**:

1. **Given** a definite card tag or an exact Gram tensor, **When** `latticedb deflatdb lookup TAG` or `lookup --gram JSON` runs, **Then** it reports the unique matching reduced source genus and exact nonzero rational scale, class count and mass, and requested scaled representative window. The same behavior is available in a Sage helper taking an owned definite lattice.
2. **Given** a negative or nonintegrally rescaled lattice, **When** lookup returns its representatives, **Then** the Gram tensors are those of the source representatives multiplied by the recovered signed rational factor, with the actual signature and determinant of the scaled lattice. Automorphism orders and class count remain unchanged.
3. **Given** an indefinite or degenerate input or a failed owner operation, **When** lookup is requested, **Then** it reports the actual domain or computation error. A definite genus not held by the source is reported absent, not falsely identified by determinant or a string comparison.

### User Story 4 - Independently compare the preamble with source claims (Priority: P2)

The researcher can benchmark the preamble on source representatives and entire small selected genera, and inspect the mathematical results and their persistent evidence.

**Why this priority**: The source supplies independently obtained class lists, orders and masses against which the owned computations can be checked.

**Independent Test**: For the pinned rank-three genus with label `3.3.10.10.I[{1}^{-2}{2}^{1}]_{3}{5}^{-1}`, compare both representatives, orders 8 and 16, class number 2, mass 3/16, and non-isometry; compare the preamble's enumerated representatives by isometry rather than Gram equality.

**Acceptance Scenarios**:

1. **Given** a selected source genus and its ZIP, **When** the user runs `latticedb deflatdb benchmark LABEL` with an optional member selection, **Then** it compares preamble genus membership, orthogonal group orders, exact mass and class number, and enumeration/isometry correspondence with the source. It returns actual computed and expected values and reports discrepancies rather than using the source as its computation.
2. **Given** newly produced evidence, **When** a benchmark finishes or produces a completed computation, **Then** its selected representatives have ordinary cards and its computed field values, certificates and actual isometry witnesses are persisted through their existing owners. Source claims remain distinguishable from independently computed values; a mismatch is not certified as agreement. A matching completed certificate is reused rather than recomputed. Larger certification work uses the existing CI mechanism.

### Edge Cases

- All labels and ordinals retain the exact pinned spelling and nonempty-row order. Big integers and rational quantities are exact, never binary floating point. A file has exactly one member named by its label, and a row has the stated number of upper triangular entries and a positive integral group order. Invalid shape, absent files, digest mismatch and count mismatch are errors.
- Source class completeness and the reciprocal-order sum describe the published list, not an independently verified mass formula or an assertion that every listed order has been recomputed.
- Existing tags may name different basis presentations of isometric lattices. Equality of the exact Gram tensor joins records; a different basis requires an owned isometry witness and does not renumber or transport existing basis-dependent evidence.
- When a source claim disagrees with an existing stored field, expose the disagreement, retain both claims with their provenance and do not overwrite a certified value during source intake.
- Source operations do not make a new site UI or cause the ordinary site build to emit a page or search row per unmaterialized representative.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Store one complete, deterministic, compressed manifest for revision `971d6880923b203f73bb164a478ce4074b13becd` of Brandhorst–Muller DefLatDB, including every label, archive SHA-256, rank/signature, determinant, source parity, Hecke level and symbol, class count, and exact sum of reciprocal group orders. Preserve the upstream MIT notice.
- **FR-002**: Read original per-genus ZIPs directly using the pinned manifest, and permit obtaining the pinned data or using an existing directory. Validate the selected archive hash and source format; validate the entire inventory and counts in full source verification. Do not mirror the raw archives into Git or create an obligatory secondary database.
- **FR-003**: Expose source-backed complete genera through the ordinary LatticeGenus catalogue, using one manifest as their storage owner. A source-backed record has a typed archive reference and a deterministic unique slug derived from the full label; its complete representative list is defined by archive rows rather than tag count. Preserve the explicit-tag completeness rule for ordinary genera and the existing checks of their named cards. A manifest entry must not be treated as an individual Markdown file.
- **FR-004**: The source reader supports metadata filtering by rank, determinant, parity and exact label/symbol, direct member lookup and bounded windows. All rows have the locator (pinned revision, label, one-based ordinal); no reserved or virtual permanent tags. Output exact integers/rationals, provenance, and existing exact-Gram tag if held.
- **FR-005**: Selective materialization uses the existing card schema, tag allocation, source-attachment and Gram-index conventions. Store source rank, signature, determinant, parity, class count and order with the citation. Keep Hecke-level/symbol conventions under the source reference rather than mislabelling them as native Sage invariants. No source-only values receive a computational certificate.
- **FR-006**: Reduced lookup normalizes a definite lattice to a primitive positive integral lattice using existing owner operations on its scale and signature. It compares actual owned genera of the first source representatives of the eligible rank/determinant/parity group; string equality of Hecke and Sage symbols is not the test. Return exact signed scale and scaled representatives through the owner. Do not conflate source absence with an undecided computation.
- **FR-007**: Collation joins exact Gram matches and performs exact preamble isometry comparisons in the appropriate reduced genus. Persist source citations and witnesses as standard scale-1 morphisms in the legacy scale. A cross-basis match preserves both presentations and their evidence; no duplicate physical card for the same exact Gram tensor.
- **FR-008**: Provide an operation to join every exact Gram match of the current corpus against the source inventory; record actual counts and locators. Support repeated isometry collation over explicit tags to cover further classes. Do not claim a full isometry census on the basis of exact-Gram joins.
- **FR-009**: Benchmark independent preamble genus, mass, class number, group order and isometry/enumeration computations against source claims. Persist completed values and witnesses at the ordinary record/certificate owners; reuse valid completed certificates. A complete-list comparison uses actual isometry classes, not matching matrices only. Record mismatches and unavailable computations without a false certificate.
- **FR-010**: Use the established CLI with a `deflatdb` subgroup (fetch, genera, members, member, materialize, lookup, collate, exact-join, benchmark and source verification), a corresponding just recipe and a Sage lookup helper. Read-only operations leave the corpus unchanged. Mutating operations use the normal single-writer repository workflow. No separate service, alternate tag namespace, or new site UI.

### Key Entities

- **Source genus**: existing LatticeGenus metadata plus typed archive reference (label, revision, SHA-256, Hecke level). One manifest entry per label; slug is `deflatdb-` plus full SHA-256 of the UTF-8 label. The ordered rows are its complete list of representatives, independent of how many have physical cards.
- **Source representative**: exact symmetric integral Gram matrix and positive automorphism order, addressed by source revision, label and ordinal.
- **Lattice card**: permanent tag, selected Gram presentation, optional source claims and computational evidence. A card is not a new tag for an unmaterialized source locator.
- **Scaled genus lookup**: source genus and nonzero rational multiplier; representatives are obtained on demand in the actual scale.
- **Isometry correspondence**: an existing source-card reference or an explicit standard morphism with orientation and target, not a separate witness ledger.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Account for all 8,676 pinned genera and 16,017,165 source representatives; validate exact inventory, digest, row counts and mass sums against the source. Query any row without allocating millions of files, tags or search rows.
- **SC-002**: All 806 baseline exact-Gram matches have durable source provenance when the complete baseline corpus is used. Repeated selected and bulk joins leave permanent tags and certificates intact.
- **SC-003**: The selected cross-basis case yields a stored correct isometry; scaled lookup retrieves the same reduced genus at -3/2 and exact rescaled data.
- **SC-004**: The independent rank-three benchmark reproduces class count 2, orders 8 and 16, mass 3/16 and distinct classes; persists real evidence; and detects a changed source claim rather than certifying agreement.
- **SC-005**: Existing explicit-card catalogue, verification, tag allocation and publication contracts remain intact. The source is not duplicated in the tracked corpus.

## Assumptions

- Source: S. Brandhorst and S. Muller, [DefLatDB](https://github.com/StevellM/DefLatDB/tree/971d6880923b203f73bb164a478ce4074b13becd), README and src/database.jl. Its archives name reduced positive primitive integral genera by rank, positive index, determinant, level and Hecke symbol. Each contains lines `[g11,g12,...,gnn]|o` in row-major upper-triangle order. The source revision is immutable. The exact mass sum is a derived arithmetic summary of the source orders.
- The current catalogue already stores ordinary cards under permanent tags and uses the Gram index for presentation equality. Its LatticeGenus and certification machinery remain the owner of the corresponding records. The preamble remains the mathematical owner. Access is the existing local repository command and authenticated Git workflow; no new network service, account or user roles are introduced.
- Accepted design rationale: direct ZIP reads were measured in the independent design review (median 1.10 ms, p99 25.63 ms, largest archive 1.144 s to scan), making a second compressed database and 16 million reserved tags unjustified. The original data and exact source references remain recoverable. The default source directory is ignored; a supplied directory is read directly. The accepted design's single manifest and selective materialization do not independently solve the broader virtual construction-family issue #53.
- The complete census and exact-Gram comparison at `fbfbf1474bb0ceddb29984c1943a77aea56cb356` establish the stated baseline numbers, not a cross-basis isometry census. Collation reports completed evidence and actual undecided cases. CI and preamble ownership rules for mathematical computation continue to apply.
