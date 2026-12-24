# Tasks for [Store recipe-only lattices as one family record](https://github.com/dzackgarza/lattice-database/issues/53)

Specification: [spec.md](spec.md). Plan, order with #52 and measurements: [plan.md](plan.md).

<!-- itree-task-document:v1:start -->

## Milestone v1.1: standard sums are one family record

Deliverable: `lattice-families/standard-sums.md` gives every recipe-only sum card, its tag, tensor and links, and no such card is a file on main.
Inspect: Run `just verify --shard 0/16`, read tag `4COM`, open the page of `0002` in the built site, and compare the sizes in plan.md with a fresh clone.
Acceptance: `just test-file tests/test_sum_family.py`

### Unit 1: T001

Paths: specs/053-recipe-families/plan.md
Budget: 2h

- [x] T001 id = "T001"
    order = 0
    prerequisites = []
    requirements = ["FR-008"]
    evidence = {"file": "specs/053-recipe-families/plan.md, section Measurements"}
    goals = []
    description = "Build the site from the baseline commit with `latticedb.publish` and add its uncompressed bytes, number of files and the bytes of `lattices.json` to the table of plan.md."
    acceptance = "plan.md states the three numbers with the commit and the command that gave them."

### Unit 2: T002, T003

Paths: src/latticedb/catalogues.py, src/latticedb/sum_family.py, src/latticedb/corpus.py, src/latticedb/genus.py, src/latticedb/cli.py, src/latticedb/deflatdb.py, src/latticedb/summands.py, src/latticedb/seed.py, src/latticedb/card_merge.py, src/latticedb/checks/, src/latticedb/construction_corpus.py, lookup.sage, .github/workflows/pages.yml, README.md, tests/test_sum_family.py, tests/test_catalogue_schemas.py, tests/test_persist.py
Budget: 4h

- [x] T002 id = "T002"
    order = 1
    prerequisites = []
    requirements = ["FR-001", "FR-002"]
    evidence = {"file": "specs/053-recipe-families/plan.md, section Result of the migration"}
    goals = []
    description = "Add the `SumFamily` record beside `LatticeFamily` in `lattice-families/`, with ordered blocks, minimum and optional maximum length, maximum rank and tag runs, and the module that counts members and converts between ordinal, multiplicities and tag without constructing other members."
    acceptance = "For the sums of rank at most 4 of the four lattices `0001`, `3ICW`, `0002` and `3ICX`, count, order and both conversions equal a direct enumeration, and so do each window and the members that contain a given block. The fixture of 32 blocks gives 9,888,366 members and ordinal 4,944,182 is `[1, 16, 17, 18, 24, 29, 29, 29]`. A record whose runs do not cover its members, repeat a tag, or whose block is decomposable as an ordered matrix is refused."

- [x] T003 id = "T003"
    order = 2
    prerequisites = ["T002"]
    requirements = ["FR-003", "FR-004", "FR-006", "FR-013", "FR-014"]
    evidence = {"file": "specs/053-recipe-families/plan.md, section Result of the migration"}
    goals = []
    description = "Resolve a tag from its card or, without a card, from the family, in `corpus.read_card`, `tags`, `cards`, `load`, `lattices`, `label`, `stated_targets`, `next_tag`, `gram_index` and `stored_gram_index`; look a tensor up through the index and then the family; change the remaining direct uses of card files in genus.py, cli.py, deflatdb.py, summands.py, seed.py, checks, lookup.sage and the cache key of pages.yml to that resolution. Leave every tag of the family out of the Gram index. Use one tensor lookup in `latticedb new`, `duplicates`, the seeds, deflatdb.py, the card writer and checks. Let `card_merge` read an empty base as a card without fields, as plan.md says for morphisms, and let `genus.certify` write a card only when its document changed."
    acceptance = "On a corpus with the cards of the blocks and no card of a sum, every reader gives the document that the present generator writes, without its generated links. `genus.store` for a member writes one card with its tag, reading it again gives that value, and the Gram index stays valid and unchanged. A member's tensor resolves to its tag and `[[2]]` to `0002` with its certificate digest of #53, and no file changes. In `tests/test_persist.py`, two shards that store different fields as the first evidence of one member both land, in both orders, and the generator morphisms of one of them stay. `latticedb new` refuses a member's tensor and names its tag. Verification reports a card outside the family with a member's tensor, a card in a run with a wrong tensor, a listed card without its file, and a tracked card that a sparse worktree lacks."

### Unit 3: T004, T005

Paths: src/latticedb/site.py, src/latticedb/publish.py, src/latticedb/checks/, src/latticedb/cli.py, src/latticedb/construction_corpus.py, README.md, tests/test_construction_corpus.py, tests/test_sum_family.py
Budget: 4h

- [x] T004 id = "T004"
    order = 3
    prerequisites = ["T003"]
    requirements = ["FR-004", "FR-008"]
    evidence = {"file": "specs/053-recipe-families/plan.md, section Result of the migration"}
    goals = []
    description = "Give the pages and the shard selection the family's links and members. Authored links come first and derived links follow in tag order."
    acceptance = "The pages of `0001`, `0002`, `0012`, `4COM` and of the first and last member are equal to the pages built from the baseline cards, apart from the order of the entries of the list of related lattices."

- [x] T005 id = "T005"
    order = 4
    prerequisites = ["T003"]
    requirements = ["FR-007", "FR-012", "FR-014"]
    evidence = {"file": "specs/053-recipe-families/plan.md, section Result of the migration"}
    goals = []
    description = "Make `populate_standard_sums` write the family record: it orders the variants as today, leaves a record with the same bounds and blocks unchanged, and writes another bound or block list as a new record without tags. The other generators keep their cards, take members of the family as parents and join a result to a member with its tensor. Add `latticedb member` with block multiplicities, `--from`, `--count` and `--containing`, and let `latticedb new` give a member without a tag its card."
    acceptance = "Two runs with the same bounds change nothing after the first. With a fixed list of blocks, raising the rank bound from 2 to 3 adds one record and no card, tag, index entry or page, and `latticedb member` gives the recipe and tensor of a new member. That member becomes a card with the next free tag when it is added, and an overlattice whose tensor is a member's joins it. Each member's tensor equals the tensor of the preamble's `orthogonal_sum`."

### Unit 4: T006, T007

Paths: lattices/, lattice-families/standard-sums.md, gram-index.json, scripts/recipe-migration/, tests/, AGENTS.md, README.md, HANDOFF.md, .specify/memory/constitution.md, tests/
Budget: 4h

- [x] T006 id = "T006"
    order = 5
    prerequisites = ["T004", "T005"]
    requirements = ["FR-005"]
    evidence = {"file": "specs/053-recipe-families/plan.md, section Result of the migration"}
    goals = []
    description = "Write the family record from the corpus, remove each recipe-only sum card and each generated link, and compare every field of every record with the baseline commit: first members of rank at most 2, then at most 4, then all records."
    acceptance = "The comparison reports no difference except the place of generated links, for tags, tensors, values, citations, morphisms, prose, certificates, failure attempts and exceeded entries."

- [ ] T007 id = "T007"
    order = 6
    prerequisites = ["T006", "dzackgarza/lattice-database#52:T002"]
    requirements = ["FR-006", "FR-009"]
    evidence = {"pending": "The search for a certificate without a record after the last shard of the old checkout"}
    goals = []
    description = "Check that no active certification computes a field of a card that the migration removes. Run T006 on that main, amend AGENTS.md, README.md, HANDOFF.md and the constitution (version 2.0.0) to the family form in the same commit, push it, and delete `scripts/recipe-migration/` in the next commit."
    acceptance = "No active certification computes a field of a removed card while the migration lands, the comparison with the parent commit reports no difference, every certificate on main has its record when the last run of the old checkout has ended, and main has no migration program."

### Unit 5: T008

Paths: specs/053-recipe-families/plan.md, src/latticedb/, tests/, .github/workflows/
Budget: 2h

- [ ] T008 id = "T008"
    order = 7
    prerequisites = ["T007"]
    requirements = ["FR-008"]
    evidence = {"pending": "Sizes after the migration and the runs of verify, tests, site and certification"}
    goals = []
    description = "Read the results of verification, tests, site build and one certification run on the migrated main to their end, correct what they show, and add the sizes after the migration, the time to read one tag and one tensor, and the time of the site build to plan.md by the same commands."
    acceptance = "None of the four runs on a commit that contains the migration has a failure that the parent commit lacks, verification and the site pass, the certification run stores the first evidence of a member without a card if its queue reaches one, and plan.md states each size before and after."

## Milestone v1.2: constructions and explicit tensors have one exact encoding

Deliverable: `latticedb.presentation` encodes and decodes every Gram tensor of the corpus exactly.
Inspect: Run the focused test and read the size table of the slice in plan.md.
Acceptance: `just test-file tests/test_presentation.py`

### Unit 6: T009, T010, T011

Paths: src/latticedb/presentation.py, src/latticedb/cli.py, tests/test_presentation.py, pyproject.toml, .github/actions/site-tools/requirements.txt, specs/053-recipe-families/plan.md
Budget: 4h

- [x] T009 id = "T009"
    order = 8
    prerequisites = ["T008"]
    requirements = ["FR-010"]
    evidence = {"file": "specs/053-recipe-families/plan.md, section Result of the constructions and the families"}
    goals = []
    description = "Add the typed constructions and the symmetric and rectangular forms of plan.md with their expansion to ordered tensors, written by `cbor2` in its deterministic mode."
    acceptance = "All fixtures of #53 round trip exactly, including `2^53+1`, `2^64`, `-(2^64+1)`, a rational with a large denominator, a zero form of rank 3 and a rectangular matrix; `II(3, 19)` has 4 bytes; and each construction's tensor equals that of the preamble."

- [x] T010 id = "T010"
    order = 9
    prerequisites = ["T009"]
    requirements = ["FR-003", "FR-010"]
    evidence = {"file": "specs/053-recipe-families/plan.md, section Result of the constructions and the families"}
    goals = []
    description = "Let `latticedb member` accept a construction, evaluate it to its ordered tensor and give the permanent tag."
    acceptance = "`Line(2)`, `Root(A,1)` and `Scale(2, I(1,0))` give `0002` and digest `affaff1eeafc68eff2de00c941c0cd000391a20a64ced584ebb0221226ad0939`, keep three different encodings, and no file changes. `I(1,1)` and `Sum(Line(1), Line(-1))` give the tag of the tensor `[[1,0],[0,-1]]` and the tensor `[[-1,0],[0,1]]`, which no record states, gives no tag. Evidence stored through one of two equal addresses is read through the other."

- [x] T011 id = "T011"
    order = 10
    prerequisites = ["T009"]
    requirements = ["FR-010"]
    evidence = {"file": "specs/053-recipe-families/plan.md, section Measurements"}
    goals = []
    description = "Encode every Gram tensor and every matrix field of the corpus, first for the cards named in T002 and T004 and then for all, compare the decoded components with the stored ones, and add the bytes before and after to plan.md."
    acceptance = "Every component is equal, and plan.md states the encoded bytes for tensors and for matrix fields."

## Milestone v1.3: families in several parameters

Deliverable: The families of root, unimodular and polarized K3 lattices are records, and a member resolves from its parameters.
Inspect: Run `latticedb member` for the K3 family with `d=3`, and read the sizes for the two windows in plan.md.
Acceptance: `just test-file tests/test_lattice_families.py`

### Unit 7: T012, T013

Paths: src/latticedb/catalogues.py, src/latticedb/cli.py, lattice-families/, README.md, AGENTS.md, tests/test_lattice_families.py, tests/test_catalogue_schemas.py
Budget: 4h

- [x] T012 id = "T012"
    order = 11
    prerequisites = ["T010"]
    requirements = ["FR-011"]
    evidence = {"file": "specs/053-recipe-families/plan.md, section Result of the constructions and the families"}
    goals = []
    description = "Give `LatticeFamily` named parameters with constraints and a construction, state the three OG6 families in that form, and add the families `Root` by type, `I(p,q)`, `II(p,q)` and polarized K3."
    acceptance = "The first ten members of each OG6 family equal those of the present templates. The K3 member `d = 3` has the exact ordered tensor of rank 21 and signature (2, 19). Inadmissible parameters are refused by name."

- [x] T013 id = "T013"
    order = 12
    prerequisites = ["T012"]
    requirements = ["FR-003", "FR-011"]
    evidence = {"file": "specs/053-recipe-families/plan.md, section Result of the constructions and the families"}
    goals = []
    description = "List a window of a family by bounded rank or parameters and give the tag of each member that has a record."
    acceptance = "The windows of rank at most 8 of `Root`, `I` and `II` and the windows of the first ten parameters of K3 and the OG6 families have exactly the admissible members, `Root(A,1)` gives `0002`, and no file changes."

### Unit 8: T014

Paths: specs/053-recipe-families/plan.md
Budget: 2h

- [x] T014 id = "T014"
    order = 13
    prerequisites = ["T013"]
    requirements = ["FR-012"]
    evidence = {"file": "specs/053-recipe-families/plan.md, section Measurements"}
    goals = []
    description = "Build the site of a small corpus with an untagged sum family of 32 blocks at two rank bounds, and add the tracked bytes, the number of HTML pages, the bytes of `lattices.json` and the lookup time to plan.md."
    acceptance = "The three sizes are equal at both bounds apart from the digits of the bound, and the lookup reads one member of more than nine million without the others."

<!-- itree-task-document:v1:end -->
