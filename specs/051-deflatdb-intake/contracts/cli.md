# CLI and Sage contract

The existing CLI has a `deflatdb` group. All commands accept the existing root option; archive-reading commands accept --source PATH, default sources/deflatdb/archives.

| Action | Result |
|---|---|
| fetch | Obtain pinned ZIPs, verify against manifest, reuse existing matching source files. |
| genera [--rank N] [--determinant D] [--parity even/odd] [--label LABEL] [--symbol SYMBOL] | JSON genus metadata from manifest. |
| member LABEL ORDINAL | JSON source locator, exact symmetric Gram, group order and exact existing tag if present. |
| members LABEL --start N --limit K | Contiguous bounded window, same fields as member. |
| materialize LABEL ORDINAL [--limit K] | Ordinary card tags and source claims, no duplicate exact Gram. |
| lookup [TAG] [--gram JSON] [--start N] [--limit K] | Unique reduced source genus, signed rational scale, exact scaled Gram window; absence distinct from computation failure. |
| collate TAG [TAG ...] | Source row locator, legacy and selected presentation tags, persisted actual scale-1 morphism when bases differ; explicit absence or error. |
| exact-join | Stream all source archives, attach provenance at existing exact Gram matches and report counts. |
| benchmark LABEL [--ordinal N] | Independent computed/source values, exact class correspondence when comparing full genus, ordinary cards and certificates. |
| verify-source | Check all pinned archives, digests, counts and reciprocal sums against manifest. |

Sage helpers alongside card(tag)/lattice(tag) expose source member and scaled genus lookup. Read-only commands do not mutate cards. Exact integer and rational values survive JSON and YAML; rational Gram components use the existing integer or p/q format.
