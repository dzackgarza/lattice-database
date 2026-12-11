# Implementation Plan: DefLatDB intake

**Branch**: main | **Date**: 2026-12-11 | **Spec**: [spec.md](spec.md)

## Summary

Expose the complete pinned source through the existing genus catalogue and selectively materialize and identify representatives. Read the source ZIPs directly; no second database or virtual tag allocation. The preamble owns every mathematical calculation. Use the existing certificate machinery for independent genus and automorphism computations.

## Technical Context

Python 3.14, existing Pydantic, Cyclopts, pytest and Sage container, standard-library gzip, zipfile, hashlib and tarfile. The pinned source has 8,676 genera and 16,017,165 rows. Only the manifest and selected ordinary cards are tracked; no new service or dependency. Existing source ZIPs are sufficient for reads. No invented runtime timing target.

## Constitution Check

Keep permanent tags, exact Gram presentations and certificate hashes. Preserve explicit genus schema semantics. All actual lattice, scale, mass and isometry operations are owned by sage-extensions/research preamble. Source reads and joins are source provenance, not independent verification. Use the existing storage and certificate modules. No new process machinery. Deliver the schema for the computed mass with its certificate/request wiring before the benchmark consumes it.

## Project Structure

- `src/latticedb/catalogues.py`, `corpus.py`, `checks/catalogues.py`: typed source reference and manifest-backed genus records, with existing explicit record validation.
- `src/latticedb/deflatdb.py`: archive, manifest, member access, selective source attachment, collation and benchmark orchestration.
- `src/latticedb/cli.py`, `lookup.sage`, `justfile`: subgroup and Sage access.
- `src/latticedb/invariant_models.py`, `genus.py`, `sage_genus.py`, `README.md`: existing certificate dispatch extended to exact independently computed genus mass.
- `sources/deflatdb/genera.jsonl.gz`, `LICENSE.md`: deterministic manifest and upstream license; ignore only raw ZIP cache.
- `tests/source_intake/test_deflatdb.py`, `test_deflatdb_mass.py` and `tests/source_intake/fixtures/deflatdb/`: exact real source fixture, corruption, schema and native operations; tests exercise CLI/library and persisted cards. Use the existing focused `just test-file` mechanism.

## Implementation

1. Add the optional exact mass field and normal owner-operation certification wiring. This is a schema checkpoint, not a substitute mathematical calculation.
2. Integrate the source reader, complete manifest, catalogue and commands. A source member carries the upper triangle and positive order; expand the symmetric tensor only on a requested row. Source joins compare exact Gram keys and filter out conflicting values before using seed.attach, preserving existing values on conflict, retaining source claims in citations. Materialization writes one ordinary card and updates the existing index. For bulk exact joins index only the existing integral Gram upper triangles, stream each archive once and attach references only at matching cards. On a full checkout use corpus.gram_index; the isolated sparse delivery checkout must first hydrate the baseline matching cards and use the full tracked index without rebuilding it from a sparse subset, compare its tag coverage against git ls-files lattices/*.md, and verify every matched on-disk Gram before attaching. Existing tag allocation is not used to author new cards on an incomplete checkout.
3. For signed rational lookup use the existing rational formed-module construction and integral scale-clearing operation in records.py, the integral lattice's form_content, untwisted_form, signature and twist. Filter manifest by rank/determinant/parity and compare owned genera. Scale source forms through the owner; do not compare source and native genus symbol strings. Collation persists actual preamble isometry witnesses with scale 1 in the selected legacy basis and records precise source provenance. For independent benchmark, compare owner mass, class number, group order, genus and enumeration with exact isometry; use normal certification entry points for values, and materialize only computed evidence. Persist isometry correspondences as standard morphisms, not a competing registry. Do not treat a missing witness or failed operation as a negative result.
4. Generate the actual complete manifest from the pinned archive directory, independently compare its label/hash/count/mass with the retained census, and execute the exact-join against the baseline matching cards. Focused Sage tests cover the determinant-10 genus, negative rational scale, non-isometry, cross-basis witness, new and repeated source attachment, and refusal of corrupt data. Check existing explicit genus tests; verify tracked results and publication with no bulk per-representative expansion.

## References and contracts

See [research.md](research.md), [data-model.md](data-model.md), [CLI contract](contracts/cli.md) and [quickstart.md](quickstart.md). They record concrete source and consumer interfaces, not additional authorization gates. The existing issue #53 stays open.
