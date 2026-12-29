# Implementation Plan: Store recipe-only lattices as one family record

**Branch**: main | **Date**: 2026-12-24 | **Spec**: [spec.md](spec.md)

## Order of #53 and #52

| Step | Issue | Result | Tracked bytes and checkout | Full clone | Site |
| --- | --- | --- | --- | --- |
| 0 | #52, T002 | Contradictory and duplicate records are repaired with their evidence | Unchanged | Unchanged | The pages of `6JRX` and `6JRY` become pages that name the kept record and link to it |
| 1 | #53 | One family record replaces 140,229 cards and 1,177,904 generated links | Smaller | Unchanged | Same pages |
| 2 | #53 | One exact encoding of constructions and matrices | Unchanged | Unchanged | Unchanged |
| 3 | #52 | PostgreSQL holds records, certificates and attempts; Git holds code and sources | Smaller: about 1.89 GB of generated data leaves the tree | Stops growing with each certification push | Same pages, built from the database |
| 4 | #52 | Published history without the generated data | Unchanged | Smaller | Unchanged |

Step 0 comes first, because a move of records that contradict their certificates cannot be verified. #53 comes before the new store for three reasons. It needs no server. It removes data that must not be imported: #52 says that a move of inflated records into another store does not replace #53. Its family record is source material that stays in Git after #52. Step 2 comes before step 3 because the database stores that encoding.

Step 4 rewrites published history. That cannot be undone for existing clones, so it is prepared and measured, and it runs only after the owner's explicit yes.

## Measurements

The checkout columns compare the initial tree and the migration. The last four rows use the published build at `0c5b280115` on 2026-12-29 for the second measurement.

| Quantity | Command | `89582335`, 2026-12-24 | `afb566f0`, after the migration |
| --- | --- | --- | --- |
| Tracked bytes and files | `git ls-tree -r -l HEAD`, summed | 1,954,636,151 bytes, 303,874 files | 1,721,030,499 bytes, 163,658 files |
| `lattices/` | the same, by directory | 1,288,538,726 bytes, 302,506 files | 1,084,987,290 bytes, 162,275 files |
| `certificates/` | | 372,699,782 bytes, 256 files | 372,716,236 bytes, 256 files |
| `failures/` | | 226,633,578 bytes, 256 files | 226,633,578 bytes, 256 files |
| `gram-index.json` | | 41,849,069 bytes | 11,607,078 bytes |
| `sources/` | | 17,880,346 bytes | 17,880,346 bytes |
| Fresh checkout without `.git` | `du -s --block-size=1 --exclude=.git` | 2,691,944,448 bytes | 2,014,695,424 bytes |
| `.git` of a clone with depth 1 | `du -s --block-size=1 .git` | 487,981,056 bytes | 437,465,088 bytes |
| Repository with history, as GitHub reports it | `gh api repos/dzackgarza/lattice-database --jq .size` | 1,448,507 KB | 1,814,134 KB |
| Published site artifact, compressed | `gh api repos/dzackgarza/lattice-database/actions/artifacts?name=github-pages` | 210,975,938 bytes at `fffa5476` | 211,279,422 bytes at `0c5b280115` |
| Published site, uncompressed, without the pages of the weighted graphs | `site.write_cards` for four shards of `site.evenly`, then `site.write_lists`; the bytes of all files, summed | 3,628,637,061 bytes, 302,772 files, of which 302,506 are pages of lattices | 3,631,389,436 bytes, 303,221 files, including 302,504 lattice pages and 451 retired addresses |
| `lattices.json` | the same build | 219,372,562 bytes | 219,375,577 bytes |

The uncompressed site was built from the baseline with the Python packages and the pandoc release that `.github/actions/site-tools` pins. The pages of the weighted graphs need Sage, do not depend on the storage of the lattices, and are left out of both measurements.

[Pages run 52451509842](https://github.com/dzackgarza/lattice-database/actions/runs/52451509842) took 887 seconds from the first build job starting to assembly finishing, and 999 seconds including queueing and deployment. Sum regular file sizes in `artifact.tar` from the `github-pages` artifact, excluding `graphs/` and `graphs.html` to match the baseline. Including them gives 3,631,409,152 bytes in 303,227 files. The published pages for `0002` and `4COM` link to each other. The pages for `6JRX` and `6JRY` link to `0289` and `028A` respectively.

On rack in the Sage container at `0c5b280115`, the first call in the process to `corpus.read_card` for `4COM` took 3.386 seconds. Loading `corpus.tensors` took 5.113 seconds. Its `tags` lookup of that ordered tensor took 0.000485 seconds and returned only `4COM`. These are single wall-clock observations with `time.perf_counter`. At `603797da1c`, the tracked tree held 1,739,191,449 bytes in 163,703 files, including 1,093,221,204 bytes in 162,310 cards. The history still contains the earlier files.

Every explicit matrix of the records that the migration leaves was written in three forms, each decoded from the encoding and compared with the record. Bytes are those of the matrix alone, without its key.

| Field | Matrices | YAML of the card | Compact JSON | Exact encoding |
| --- | --- | --- | --- | --- |
| All | 2,549,742 | 252,856,869 | 202,706,115 | 115,917,768 |
| `integral.discriminant_sequence`, `quotient_multiplication` | 113,143 | 156,619,756 | 125,202,175 | 82,349,032 |
| Matrices of morphisms | 330,788 | 25,897,366 | | 6,369,090 |
| `dual_gram_tensor` | 126,700 | 15,055,157 | | 2,760,438 |
| `coset_representatives` | 671,780 | 14,225,687 | | 7,961,502 |
| `gram_tensor` | 162,186 | 12,344,056 | | 2,811,729 |
| `minimal_vectors` | 125,311 | 7,007,237 | | 1,848,784 |

Of the Gram tensors and the dual Gram tensors, 126,575 have a denominator above 1. One common denominator per tensor takes 2,754,199 bytes for them, and a pair of numerator and denominator per entry takes 5,653,093. Pairs are shorter for 379 tensors, by 856 bytes in total. The files keep the readable form of the matrices; the encoding is what the store of 052 holds, and a construction in a family record is the readable form of a recipe.

A corpus of 289 cards, which is the closure of the first 32 blocks of the family `standard-sums` under their links, was given one more family: the sums of those 32 blocks with at least 2 terms and no tags. Its rank bound was 8 in one copy and 16 in the other.

| Quantity | Bound 8 | Bound 16 |
| --- | --- | --- |
| Members | 22,497 | 12,413,547 |
| Bytes of the records | 6,550,164 | 6,550,165 |
| HTML pages of lattices | 289 | 289 |
| Files of the site | 326 | 326 |
| Bytes of the site | 22,455,019 | 22,455,019 |
| Bytes of `lattices.json` | 231,161 | 231,161 |
| Seconds to load the family | 0.067 | 0.066 |
| Seconds from a name to its tensor and tag | 0.0006 | 0.0006 |
| Seconds from a tensor to its member | 0.00002 | 0.00005 |

The two sites are equal byte for byte. The one byte between the records is the second digit of the bound.

## Design

### The family record

`lattice-families/standard-sums.md` holds the record. `catalogues.py` gains `SumFamily` beside `LatticeFamily`, and the directory admits both. #53 asks for the existing family model to be generalized; the two shapes share the directory, the slug rule and the loader, and a template in one integer parameter is not forced into a rule over blocks.

- `blocks`: the 80 permanent tags in the order in which the generator visits them. This order is the one that the stored bases already have.
- `minimum_length: 2` and `maximum_rank: 10`.
- `cards`: the tags of the runs whose members have a card of their own when the record is written. Certification does not change this list. A listed tag without its file is an error, and so is a tag whose path is in Git's index and not in the worktree.
- `tags`: 222 pairs of a first tag and a length. Their lengths add up to the number of members. A family whose members have no permanent tags omits this field.

The slug names one fixed rule: its blocks, bounds and order never change. The generator with other bounds or blocks writes another record without `tags`. Only the present family has tags, because its members were published with them.

The enumeration is the generator's: a member of length at least 2 comes before its extensions, and extensions run through the blocks from the last chosen one onward. Counting uses the recurrence of #53 in this order. Let `N(i, R, l)` be the number of members that extend a prefix of `l` blocks by blocks from `i` onward of total rank at most `R`. Then `N(i, R, l) = N(i+1, R, l)` when `r_i > R`, and otherwise `N(i, R, l) = N(i+1, R, l) + e(l+1) + N(i, R - r_i, l+1)`, where `e(m)` is 1 when `m` is an admitted length and 0 otherwise. `N` is 0 when `i` is past the last block or `l` equals the maximum length. The integers have arbitrary size. The members that contain block `j` correspond to the members of the rule with one copy of `j` reserved: length and rank bounds fall by one and by `r_j`, a member of the reduced rule is sorted together with `j`, and no member appears twice. Both directions between ordinal and multiplicities, and between ordinal and tag, follow from the count table and a binary search in the runs.

### Resolution

`corpus.read_card(path)` is already the only parser of cards, and every writer reads a card before it writes it back. It gains the fallback: when the file does not exist and the family holds the tag, it returns the generated document. `genus.store` compares its result with the text of the file; it compares with the document that it read instead, so the first value of a member writes the card. `corpus.tags`, `cards`, `load`, `lattices`, `next_tag`, `label`, `stated_targets`, `gram_index` and `stored_gram_index` use the same resolution in place of directory listings, and so do the direct uses of card files in `cli.py`, `genus.py`, `deflatdb.py`, `summands.py`, `seed.py`, `site.py`, `publish.py`, `checks/`, `lookup.sage` and the cache key of `pages.yml`.

`gram-index.json` leaves out every tag of the family, with or without a card, so storing first evidence does not change the index. The index covers the corpus when its tags and the family's tags together are the tags of the corpus. `lookup.sage` gives a card without the family's links; its function for related records asks the family as the site does. The lookup of a tensor is one function, used by `latticedb new`, `duplicates`, the seeds, `deflatdb`, the card writer of the generators and `checks`. It tries the index and then the family, by splitting the tensor into its diagonal blocks. All 80 blocks are indecomposable as ordered matrices, so this split is unique; loading the family checks that property.

Rejected: a cache of generated cards on disk, which is the present state under another name; a generated-file step before each command, which would put 140,252 files back into every checkout that runs a command.

### Links

The site and any other reader of links ask the family for the summands of a member and for the members that contain a block. The relation sentences are the ones that the generator writes today. The page of a lattice lists authored links first and then the derived ones in tag order.

### Migration

A one-time program, run from a commit and deleted in the next one, reads each sum card and removes it when its document equals the generated one after the generated links are taken out. A card of which a computation has an attempt in `failures/` or `exceeded.yaml` stays too, because its triage is about that card. On every other card it removes only the entries that the family gives. The comparison program reads the baseline commit through `git cat-file` and the new tree through `corpus`, and compares each field of each record. It runs first on the members of rank at most 2, then of rank at most 4, then on everything.

Certification runs of up to sixteen shards push to main every half hour from checkouts that still hold the removed cards. `persist.sh` leaves out a card that main retired but pushes its certificate, so a run that stores a value on a removed card and crosses the migration would lose the value. Such a run has to compute a field of a card that the migration removes, and it logs that computation in `exceeded.yaml` when it starts. Before the push, none of the 126,675 cards that certification changed since 2026-12-21 and no entry of `exceeded.yaml` was one of the 140,229 removed cards, and the eight running shards were at long orbit rows of kept cards. The migration was therefore pushed as one fast-forward with the workflows enabled, and shards that start later check out the migrated main. After [run 51566847376](https://github.com/dzackgarza/lattice-database/actions/runs/51566847376) finished, the complete ledger at `0c5b280115` contained 2,921,695 entries for 126,710 tags. Every one had a physical card with a matching citation. In the reverse direction, 45 cards cited 195 missing entries. Commit `603797da1c` restored all 195 from their original ledger blobs with the cited digests and provenance. The record and member checks found no discrepancies on those cards. See DATA001 for the checkpoint rule.

After the migration two workflows can write the first evidence of the same member. Neither side has a base version, and `card_merge` refuses the empty base that Git's protocol passes in that case. It then reads an empty base as a card without fields, which merges the two cards key by key. `genus.store` always writes `morphisms`, also when it has none, so a merge without a base must not let an empty list replace a filled one: an absent list and an empty list are the same thing for the merge, and two filled lists of morphisms are joined by target, name and matrix.

The migration program and the comparison program are in `scripts/recipe-migration/` of the commit `afb566f0` and are deleted in the next one.

### Result of the migration

At `603797da1c` the [project tests](https://github.com/dzackgarza/lattice-database/actions/runs/52501901751), [all sixteen verification shards](https://github.com/dzackgarza/lattice-database/actions/runs/52501897914) and [site check](https://github.com/dzackgarza/lattice-database/actions/runs/52501879224) passed. The earlier full Pages and certification runs below also used the family representation.

- In run 51611863742, parts 1 to 11 and 13 to 16 passed. In part 12, `test_independent_benchmark` expected no page for a retired tag whose tensor another record states. The site now writes that page, and the test expects it since `afb566f0`.
- The comparison program compared every record with the parent commit and reported no difference in tags, tensors, values, citations, morphisms, prose, certificates, failure attempts and exceeded entries. It reported each error that was planted for a test.
- Comparing `79f0acd900` with its child `afb566f0b4` accounts for all 302,504 tags. The 160,617 cards outside the family and its blocks were byte-identical. For the 141,807 members and 80 blocks, the stored fields and prose plus 1,177,904 links generated by the family reproduced the parent records, including link multiplicities. The migration removed 140,229 files and left 162,275 cards. Commit `c8b14c3c50` deleted the migration programs.
- At `603797da1c`, looking up all 302,438 ordered tensors of `79f0acd900` returned exactly one tag each, the same tag as before. The same 66 records lacked a tensor. All 35 family members that gained cards since the migration have certificates. The record and member checks passed for them, the two joined records and the twelve cards repaired before the migration.
- A second scan at `603797da1c` matched all 2,921,890 ledger entries on 126,718 tags to physical cards by tag, field and digest. Every citation on the 162,310 cards also matched a ledger entry.
- 407 sampled pages are equal to the pages of the baseline, apart from the order of the entries of the list of related lattices.
- The nightly certification asks for the same work. For shard 8/16, `genus.requests` gave 25,372 requests over 18,852 records on the baseline and on the migrated main. The migrated main asks for 102 fields fewer, all on `3YIH`, `4B1A`, `4EX5`, `4EXN` and `4GG2`, whose lost certificates the migration restored, and for no other field. Reading the shard and making its queue took 188 s and 1,348 MB on the baseline and 162 s and 1,302 MB on the migrated main, in one container that ran other work at the same time, so the times show no regression and no speedup. This compares the queue; it runs no computation. Shards 0 to 7 of run 51566847376 checked out the old storage, and shards 8 to 15 start on the new one.
- [The report on the two joins](../052-transactional-store/plan.md#t002-record-joins-and-certificates) records the recovery of 127 certificates on twelve cards and the transfer of values from `6JRX` and `6JRY` to `0289` and `028A`.
- [Certification run 52288234889](https://github.com/dzackgarza/lattice-database/actions/runs/52288234889) passed on the migrated tree at `55057eab24`. [Shard 15](https://github.com/dzackgarza/lattice-database/actions/runs/52288234889/job/161705088344) computed values for `6E4U` and `6EKN`. [Commit c1ec9d88c8](https://github.com/dzackgarza/lattice-database/commit/c1ec9d88c891b9e3ffc9cbd6b35cb5c1257db0fe) added their first cards.

### Encoding

`latticedb.presentation` holds the typed constructions and the explicit forms, and `cbor2`, an established codec, writes them in the deterministic encoding of RFC 8949, section 4.2, with bignums. An encoding is an array whose first entry is the opcode. The opcodes are fixed; a changed meaning takes a new opcode, so the opcode is the version.

| Opcode | Form | Arguments |
| --- | --- | --- |
| 0 | `Root` | type letter, rank |
| 1 | `I` | p, q |
| 2 | `II` | p, q |
| 3 | `Line` | numerator, or numerator and denominator |
| 4 | `Scale` | n, construction |
| 5 | `Sum` | alternating construction and positive multiplicity, in order; equal neighbours are joined |
| 6 | Permanent tag | tag; a construction on the stored presentation of that record |
| 8 | Dense symmetric | rank, denominator, upper triangle by rows with the diagonal |
| 9 | Sparse symmetric | rank, denominator, flat list of gap and nonzero numerator |
| 10 | Dense rectangular | rows, columns, denominator, entries by rows |
| 11 | Sparse rectangular | rows, columns, denominator, flat list of gap and nonzero numerator |

The denominator is the least positive common one, and 1 for integers. Positions are numbered from 0 in the order of the dense form. A gap is the number of zero positions between a nonzero entry and the previous one, or the start, so the first gap is the position of the first nonzero entry. The writer stores the shorter of the dense and the sparse form and the dense one when they are equally long. #53 names rational pairs per entry as an alternative. The measurement above finds them shorter for 379 of 126,575 tensors with a denominator, by 856 bytes in total, so they get no opcode.

`Root` uses the simple roots and the root lengths of the preamble's root lattice, in its order. For `E` that order is the chain and then the simple root joined to its third member, not the order of Bourbaki. The preamble's root lattices are negative definite, and `Root` is the positive definite form, so it is the preamble's times -1; `Scale(-1, Root(E, 8))` is the preamble's `E8`. The tests compare every type of rank at most 8. `I(p, q)` is diagonal with p entries 1 and then q entries -1. `II(p, q)` is min(p, q) copies of `U = [[0,1],[1,0]]` and then |p - q|/8 copies of `E8`, scaled by -1 when q > p. An address in a family or a construction is evaluated to its ordered tensor; the encoding never takes part in the hash of a certificate.

### Parametric families

`LatticeFamily` gets `parameters`, a map from names to their minimum and an optional maximum, `constraints`, a list of congruences and inequalities between integer polynomials in them, and `construction`, a construction whose integer arguments may be such polynomials. The parser that admits the entries of `gram_template` today admits these polynomials. `rank` and `signature` become such polynomials too: `Root(A, r)` has rank r, and `I(p, q)` has rank p + q. An explicit matrix is one form of a construction, so the block `[[-2,1],[1,-2t]]` of the OG6 families is an explicit matrix with polynomial entries. `latticedb member FAMILY NAME=VALUE...` prints the recipe, the exact tensor and the tag if there is one; for a sum family it takes `TAG=MULTIPLICITY` terms, and a first argument with a parenthesis is a construction; `--from`, `--count` and `--maximum-rank` list a window, those members with the least sum of parameters first, and `--containing TAG` restricts it. The site gets no page for a member without a tag.

### Result of the constructions and the families

- The focused tests of the constructions, the families, the catalogue schemas, the sum families and the certification process passed in the Sage container on the migrated corpus: run 51621569458.
- Every one of the 2,549,742 matrices of the records decodes to its stored components.
- The three OG6 families state constructions, and eight families of root lattices, unimodular lattices and polarized K3 lattices join them. No card, tag or certificate changed.

### Packaging

#53 names compressed blocks with a SQLite locator as the baseline for records that must exist. #52 decides the store of those records, so this packaging is not built. The compressed export of 052 is measured in its place.

## Constitution Check

- **L2**: no invariant is computed. The expansion of stored blocks is decoding; tests compare it with the preamble's `orthogonal_sum`.
- **L4** says one lattice, one card, and AGENTS.md says that a relation is a `related` entry of each record. Both change for family members. The constitution goes to version 2.0.0, because a principle is redefined.
- **L5, L6**: certification still reaches every member, and evidence keeps its name.
- **E1, E2**: the tests use rank at most 4 and the counting fixture of #53. The complete comparison runs once, on the real corpus.

## Verification

`just test-file tests/test_sum_family.py` for counting, windows, order, tags, resolution, first evidence and links on a small corpus; `tests/test_construction_corpus.py` for the generator against the preamble; `just verify` and the site build on the migrated corpus in CI; the comparison program on all records.
