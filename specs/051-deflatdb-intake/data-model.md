# Data model

`LatticeGenus.source` is an optional typed archive reference containing label, revision, SHA-256 and level. Source-backed genus slug is deflatdb- followed by SHA-256 of the UTF-8 label; the signature, determinant, parity, symbol, class_number, representatives_complete and mass use the existing fields. The complete set is the ordered archive, not representative_tags. Explicit complete lists retain their existing equality check. A manifest entry has an empty permanent tag list; its archive locator is authoritative. The manifest contains deterministic JSON lines, compressed with gzip mtime zero, in lexicographic label order.

A source row has ordinal (one based, nonempty lines), upper triangle of rank*(rank+1)/2 integers, positive integral automorphism order. The archive is verified by hash before reading. A card's references record precise source revision, label, ordinal and source-stated invariants; card fields carry compatible source claims. Conflicting claims remain visible as citation provenance. Scaled forms use exact rational components.

Independent mass is a positive exact rational `definite.genus_mass`, certified by the existing computation name and exact Gram digest; the manifest mass remains the source claim. Computed group orders, class numbers, genus symbols and standard morphisms use their existing fields.
