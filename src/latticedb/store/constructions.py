"""Write a construction and its links under a single allocation lock."""

from collections import defaultdict
from pathlib import Path

import psycopg

from latticedb.card_serialization import gram_tensor
from latticedb.model import Lattice, Yaml
from latticedb.store import documents, records


class CardWriter:
    def __init__(self, root: Path) -> None:
        self.root = root
        self.connection = psycopg.connect()
        self.connection.execute(
            "SELECT pg_advisory_xact_lock(hashtextextended('latticedb.allocate', 0))"
        )
        self.families = documents.sum_families(self.connection, root)
        self.new_cards = 0
        self.existing_cards = 0
        self.pending_relations: dict[str, set[tuple[str, str]]] = defaultdict(set)
        self.pending_morphisms: dict[str, list[dict[str, Yaml]]] = defaultdict(list)

    def add(self, lattice, operation: str, parents: tuple[str, ...] = ()) -> str:
        from latticedb.construction_corpus import _gram_rows

        rows = _gram_rows(lattice)
        gram = gram_tensor(rows)
        construction = f"{operation} of {', '.join(parents)}" if parents else operation
        tag = records.owner(self.connection, self.families, gram)
        if tag is None:
            tag = records.next_tag(self.connection, self.families)
            fields = {
                "tag": tag,
                "name": f"Constructed lattice {tag}",
                "latex": rf"L_{{\mathrm{{{tag}}}}}",
                "rank": int(lattice.module_rank()),
                "gram_tensor": rows,
            }
            Lattice.model_validate(fields)
            documents.add(
                self.connection,
                fields,
                f"The selected Gram tensor is obtained by {construction}.",
            )
            self.new_cards += 1
        else:
            self.existing_cards += 1
            for family in self.families:
                if (member := family.of_tag(tag)) is not None and family.construction(
                    member
                ) == construction:
                    return tag
        for parent in set(parents) - {tag}:
            self.pending_relations[tag].add(
                (parent, f"This presentation is obtained by {construction}.")
            )
            self.pending_relations[parent].add(
                (tag, f"This presentation contributes to {tag} by {construction}.")
            )
        return tag

    def flush(self) -> None:
        with self.connection as connection:
            for tag in sorted(
                self.pending_relations.keys() | self.pending_morphisms.keys()
            ):
                before = records.locked(connection, self.root, tag)
                related = list(before.get("related", []))
                for target, relation in sorted(self.pending_relations.get(tag, ())):
                    link = {"tag": target, "relation": relation}
                    if link not in related:
                        related.append(link)
                morphisms = list(before.get("morphisms", []))
                for morphism in self.pending_morphisms.get(tag, ()):
                    if not any(
                        m["target"] == morphism["target"]
                        and m["matrix"] == morphism["matrix"]
                        for m in morphisms
                    ):
                        morphisms.append(morphism)
                after = {**before, "related": related, "morphisms": morphisms}
                Lattice.model_validate(after)
                documents.change(connection, before, after)
