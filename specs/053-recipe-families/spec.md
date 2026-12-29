# Feature Specification: Store recipe-only lattices as one family record

**Feature Branch**: main | **Created**: 2026-12-24 | **Status**: Ready for implementation

**Authority**: [#53](https://github.com/dzackgarza/lattice-database/issues/53), source revision `89582335`.

**Input**: [#53](https://github.com/dzackgarza/lattice-database/issues/53), which owns the complete requirement and its fixtures. [#52](https://github.com/dzackgarza/lattice-database/issues/52) owns the replacement of the storage engine; its specification is [052](../052-transactional-store/spec.md). The order of the two is stated in [plan.md](plan.md#order-of-53-and-52).

## The measured problem

Measured on commit `89582335` (2026-12-24) with the method in [plan.md](plan.md#measurements).

- The tracked tree has 1,954,636,151 bytes in 303,874 files. `lattices/` has 1,288,538,726 bytes in 302,506 files. A checkout without `.git` takes 2,691,944,448 bytes on disk.
- 141,799 of the 302,506 cards were written by `populate-standard-sums`. 140,302 of them (140,252 sums and 50 scalings) state nothing except a Gram tensor that their recipe determines, generated prose, and generated links.
- The generated links between sums and their summands are 588,952 entries on the sums and 588,952 reciprocal entries on 80 summand cards. Card `0001` holds 58,333 of them.
- All 141,807 stored sums are exactly the unordered sums with repetition, of length at least 2 and rank at most 10, of 80 stored lattices. None is missing, none is extra, and each stored Gram tensor equals the block-diagonal tensor of its summands in the stored order.
- In the enumeration order of the generator, the permanent tags of those sums are 222 runs of consecutive tags. The runs break only where a sum joined a card that already stated its Gram tensor.

One family record with 80 ordered tags, one rank bound and 222 tag runs therefore determines every sum card, its tag, its Gram tensor and all its generated links.

## User Scenarios & Testing

### User Story 1 - A sum of stored lattices costs no file (Priority: P1)

A person or a workflow asks for a tag, a Gram tensor or a page of a lattice whose only stored content is a recipe. The answer is the same as before, and the repository holds no file for that lattice.

**Independent Test**: on the family of all sums of rank at most 4 of the four lattices `0001`, `3ICW`, `0002`, `3ICX`, whose tensors are `[[1]]`, `[[-1]]`, `[[2]]`, `[[-2]]`, compare every record that the family gives with the card that the current generator writes.

**Acceptance Scenarios**:

1. **Given** the 302,506 cards of the baseline, **When** the family replaces the recipe-only sum cards, **Then** every tag of the baseline resolves, and its Gram tensor, name, LaTeX, rank, prose, stored values, certificates, morphisms, references and authored links are equal to those of the baseline.
2. **Given** card `4COM`, the sum of `0001`, `0002`, `0002`, `0002`, `3IFH`, **When** its record is read without a file, **Then** it states that recipe, the block-diagonal Gram tensor in that order, and links to its three distinct summands. The page of `0002` links back to `4COM`.
3. **Given** a sum card that holds a computed value, a citation or an authored link, **When** the family is introduced, **Then** that card stays a card and loses only the generated links that the family gives.
4. **Given** the family of 32 blocks of ranks `1 + (i mod 4)`, exactly 8 blocks and rank at most 16, **When** members are counted and addressed, **Then** the count is 9,888,366, ordinal 4,944,182 is `[1, 16, 17, 18, 24, 29, 29, 29]`, and no other member is constructed. A window of members from any ordinal, and the number and a window of the members that contain a given block, are read without the others, and a member with a repeated block appears once. #53 gives this member the ordinal 4,944,183 in descending lexicographic order. The family uses the ascending order of the generator, which is the reverse, so the ordinal is `9,888,366 - 1 - 4,944,183`.

### User Story 2 - Evidence keeps its permanent name (Priority: P1)

A computation on a family member reads and writes evidence under the member's permanent tag, whichever recipe named the lattice.

**Independent Test**: resolve the tensor `[[2]]` and store a first value for a member without a card. The recipes `Line(2)`, `Root(A,1)` and `Scale(2, I(1,0))` are added to this test with the constructions of User Story 4.

**Acceptance Scenarios**:

1. **Given** the tensor `[[2]]`, or one of its three recipes, **When** it is resolved, **Then** it gives tag `0002` and the stored certificate `affaff1eeafc68eff2de00c941c0cd000391a20a64ced584ebb0221226ad0939`, and no file changes.
2. **Given** a family member without a card, **When** certification first stores a value for it, **Then** a card with that tag is written with the value and its certificate, and the family still gives its generated links.
3. **Given** `I(1,1)` and `Sum(Line(1), Line(-1))`, **When** they are resolved, **Then** both have the ordered tensor `1,0;0,-1` and the same tag. `Sum(Line(-1), Line(1))` has the tensor `-1,0;0,1` and does not share that tag by this rule; an isometry between them is a stored morphism.

### User Story 3 - Generators add rules, not members (Priority: P1)

**Acceptance Scenarios**:

1. **Given** a corpus with the family, **When** `just populate-standard-sums` runs with the same bounds, **Then** it writes nothing.
2. **Given** a larger rank bound or a new block, **When** it runs, **Then** it writes the cards of new blocks and one new family record without tags. No member of the new family gets a card, a tag, a page or a row of `lattices.json`. The record of the present family, its tags and its pages do not change.
3. **Given** a member of a family without tags, **When** a person asks for it by family and block multiplicities, **Then** the answer states its recipe and its exact tensor, and the permanent tag if a record or a tagged family has that tensor. **When** the first evidence for it is stored, **Then** it becomes an ordinary card with the next free tag.

### User Story 4 - Constructions and explicit tensors have one exact encoding (Priority: P2)

A tensor is stored either as a typed construction or as an explicit matrix with one common denominator. [052](../052-transactional-store/spec.md) stores this encoding.

**Independent Test**: encode and decode the fixtures of #53, then every Gram tensor of the corpus, and compare exact components.

**Acceptance Scenarios**:

1. **Given** the entries `2^53+1`, `2^64`, `-(2^64+1)` and a rational with a large denominator, **When** a tensor with them is encoded and decoded, **Then** every component is exactly equal.
2. **Given** `I(p,q)`, `II(p,q)`, `Root(type, rank)`, `Scale(n, L)`, `Sum` and `Line(a)`, **When** each fixture of #53 is expanded, **Then** the ordered tensor equals the tensor that the preamble's construction gives.

### User Story 5 - A family in several parameters is stored once (Priority: P2)

**Independent Test**: resolve the members `d = 1, 2, 3` of the family of polarized K3 lattices and the first members of the three OG6 families.

**Acceptance Scenarios**:

1. **Given** the family `d >= 1 -> Sum(U, U, Scale(-1, E8), Scale(-1, E8), Line(-2d))`, **When** `d = 3` is resolved, **Then** the ordered tensor of rank 21 and signature (2, 19) is exact, and no card is written.
2. **Given** the families `Root(A, r)` for `r >= 1`, `I(p, q)` for `p, q >= 0` with `p + q >= 1`, and `II(p, q)` for `p, q > 0` with `p - q` divisible by 8, **When** a window of bounded rank is listed, **Then** exactly the admissible parameters are given, and a member whose tensor has a card gives that card's tag.
3. **Given** the three OG6 families, **When** they are stated as constructions, **Then** their members for the first ten parameter values equal those of the present templates.

### Edge Cases

- A block multiplicity is a nonnegative integer. Zero copies of a known block have the same effect as omitting the block. Both the API and the command line reject negative counts before expanding any blocks.

- A sum whose tensor was already a card before the generator ran keeps that card's tag; its run has length 1.
- Two recipes with the same ordered tensor resolve to one tag. The family assigns no second tag.
- A block of a family may itself be a scaling. The 50 recipe-only scalings are blocks and stay cards: 50 files do not justify a second rule.
- A retired tag never appears in a run, and `next_tag` counts the tags of the runs.
- A card that Git tracks and the worktree lacks, as in a sparse checkout, is an error and not a member without evidence. The record names the tags of its runs that have a card of their own, so a deleted card is reported and not answered by the family.
- Two certification shards can both write the first card of one member. Both results stay, also when only one of them has generator morphisms.
- A tensor is a member only when its diagonal blocks are blocks of the family in non-decreasing order and its length and rank are within the bounds.
- A tag in a run that also has a card file resolves to the card file, which must state the member's Gram tensor. Verification reports a disagreement.

## Resolved findings

The two open findings of #53 follow from its own text, the constitution and AGENTS.md; no new decision is needed.

- **LDB-053-PRESENTATION-IDENTITY-01.** Identity is decided by the exact ordered Gram tensor. L4 already says that a Gram tensor determines its lattice and a lattice has one card, and the Gram index already maps the exact tensor to the tag. A construction, or an address in a family, is an alias: it is evaluated to its ordered tensor and that tensor is looked up. The permanent tag is the only owner of evidence. Equality of constructions, equality of ordered tensors and isometry stay three separate notions, and only the second one decides the tag. No alias is recorded, because the evaluation gives it again.
- **LDB-053-CERTIFICATE-ADDRESS-02.** A certificate name is `<permanent tag> <field>` and its digest commits to that name. A recipe or an ordinal never enters a name or a digest, so no stored digest changes. A read resolves the alias first, then reads the certificate, and writes nothing. The four fixtures with their digests and buckets are in #53.

## Requirements

- **FR-001**: A sum family record MUST state its ordered block tags, its minimum length, its maximum length when it has one, its maximum rank, and the permanent tag of each member as runs of consecutive tags in the enumeration order.
- **FR-002**: The family MUST give the number of its members, the member at an ordinal, the ordinal of a member, the tag of a member and the member of a tag by counting, without constructing the other members.
- **FR-003**: Reading a tag MUST use its card when one exists and the family otherwise. Every reader of cards goes through this one resolution: certification, verification, the command line, the Sage lookup, the Gram index, tag allocation and the site.
- **FR-004**: The links between a sum and its summands MUST be derived from the family in both directions. No card stores them. Links that are not such links, and all morphisms, stay stored.
- **FR-005**: Every permanent tag, exact Gram tensor and basis order, stored value, citation, certificate, failure attempt and exceeded entry MUST be unchanged by the migration. No certificate is computed again or hashed again.
- **FR-006**: The first evidence of a member MUST be stored on an ordinary card with the member's tag, through the existing write paths.
- **FR-007**: The generator of standard sums MUST write the family and no member. The other generators, whose results are not sums, keep their cards.
- **FR-011**: A lattice family MUST be able to state several integer parameters with their constraints and a construction. The present three families MUST be stated in that form. A family has a stable slug; a member is named by the slug and its parameters or multiplicities, never by an ordinal.
- **FR-013**: One function MUST answer whether an ordered tensor is stored, from the index and the families. Every command that writes a card or reports duplicates MUST use it, so no command writes a second record for a member's tensor.
- **FR-014**: Storing the first evidence of a member without a tag MUST write a card with the next free tag. A run that certifies nothing MUST write no card.
- **FR-012**: The files, the HTML pages and the rows of `lattices.json` MUST NOT grow with the number of members that have neither tag nor evidence. This MUST be measured with two window sizes.
- **FR-008**: The site MUST keep the URL and the content of every page. Its size, its number of files and the size of `lattices.json` MUST be measured before and after.
- **FR-009**: AGENTS.md, README.md, HANDOFF.md and the constitution MUST state the new form in the change that introduces it.
- **FR-010**: A tensor encoding MUST exist for typed constructions and for dense and sparse symmetric matrices with one common denominator, with arbitrary-precision integers, and MUST be deterministic. A rectangular matrix has its own forms and is never encoded as a symmetric one. The byte layout is in [plan.md](plan.md#encoding).

## Ownership

`latticedb` stores and reads the recipe. The block-diagonal expansion of stored blocks is the decoding of a storage form, and the site needs it in a job without Sage. The preamble's `orthogonal_sum` stays the owner of the mathematical operation, and the tests compare the two. No invariant of a sum is derived from its summands here.

## Out of scope

- Independently compressed blocks with a SQLite locator, which #53 names as the packaging to test for records that must exist. [052](../052-transactional-store/spec.md) replaces the store of those records, so a second packaging would be built and thrown away. The point lookup that reads only the needed data is measured there on PostgreSQL's indexes.
- The repair of the records that contradict their certificates or repeat a tensor. [052](../052-transactional-store/tasks.md), T002, repairs them before the migration of this feature.

## Success Criteria

- **SC-001**: The baseline is the parent of the migration commit. The comparison of all its records with the records after the migration reports no difference except the place where a generated link is stored.
- **SC-002**: The repository has no recipe-only sum card. At `89582335` there are 140,252; certification lowers this number until the migration.
- **SC-003**: The tracked bytes, the bytes of a fresh checkout, the size of the repository on GitHub and the size of the site are reported before and after by the same method.
- **SC-004**: Raising the rank bound adds one family record, whatever the number of new members.

## Assumptions

- Certification reaches every member that has a permanent tag, as it does today, so cards of members return as evidence accumulates. That is stored knowledge and L5 forbids asking for fewer members. [052](../052-transactional-store/spec.md) reduces the bytes of that evidence.
- Git history keeps the removed files. This feature does not reduce a full clone. [052](../052-transactional-store/spec.md) states what does.
