"""One repeatable view of the stored records and the authored catalogues."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import replace
from functools import cached_property
from itertools import batched
from pathlib import Path

from psycopg import Connection, sql

from latticedb import corpus
from latticedb.catalogues import ArithmeticGroup
from latticedb.model import Lattice, Yaml
from latticedb.store import documents, records as stored
from latticedb.sum_family import Sums


class Snapshot:
    """The caller owns a fresh connection for the duration of a read."""

    def __init__(self, connection: Connection, root: Path, snapshot: str | None = None):
        self.connection = connection
        self.root = root
        connection.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY")
        if snapshot is not None:
            connection.execute(
                sql.SQL("SET TRANSACTION SNAPSHOT {}").format(sql.Literal(snapshot))
            )

    @cached_property
    def sums(self) -> tuple[Sums, ...]:
        return documents.sum_families(self.connection, self.root)

    @cached_property
    def tags(self) -> frozenset[str]:
        tags = frozenset(
            tag for (tag,) in self.connection.execute("SELECT tag FROM lattice")
        )
        return tags.union(*(family.tags for family in self.sums))

    @cached_property
    def retired(self) -> dict[str, str]:
        return {
            tag: reason if kept is None else f"{reason}{corpus.STATED_BY}{kept}"
            for tag, reason, kept in self.connection.execute(
                "SELECT tag, reason, replaced_by FROM retired ORDER BY tag"
            )
        }

    @cached_property
    def sources(self) -> dict[str, tuple[str, ...]]:
        rows = self.connection.execute(
            "SELECT target, array_agg(DISTINCT source ORDER BY source) FROM morphism WHERE source <> target GROUP BY target"
        )
        return {tag: tuple(sources) for tag, sources in rows}

    @cached_property
    def catalogues(self) -> corpus.Catalogues:
        authored = corpus.catalogues(self.root)
        groups = authored.arithmetic_groups
        values = documents.group_values(
            self.connection, sorted({entry.value.lattice for entry in groups})
        )

        def stated(
            entry: corpus.CatalogueEntry[ArithmeticGroup],
        ) -> corpus.CatalogueEntry[ArithmeticGroup]:
            fields = entry.value.model_dump(mode="json", exclude_none=True)
            fields.setdefault("data", {}).update(values.get(entry.value.slug, {}))
            return replace(entry, value=ArithmeticGroup.model_validate(fields))

        return replace(
            authored, arithmetic_groups=tuple(stated(entry) for entry in groups)
        )

    def generated(self, tag: str) -> tuple[dict[str, Yaml], str]:
        for family in self.sums:
            if (member := family.of_tag(tag)) is not None:
                return family.document(tag, member)
        raise KeyError(tag)

    def labels(self, tags: Iterable[str]) -> dict[str, corpus.Label]:
        chosen = set(tags) & self.tags
        labels = {
            tag: corpus.Label(tag, latex)
            for tag, latex in self.connection.execute(
                "SELECT tag, latex FROM lattice WHERE tag = ANY(%s)", [list(chosen)]
            )
        }
        for tag in chosen - labels.keys():
            labels[tag] = corpus.Label(tag, Sums.latex(tag))
        return labels

    def entries(self, tags: Iterable[str]) -> tuple[corpus.Entry, ...]:
        result = []
        for batch in batched(sorted(set(tags)), 512):
            cards = documents.cards(self.connection, batch)
            origins = documents.origins(self.connection, batch)
            for tag in batch:
                if tag in cards:
                    fields = cards[tag]
                    prose = stored.prose(self.root, tag, origins.get(tag, ""))
                else:
                    fields, prose = self.generated(tag)
                result.append(
                    corpus.Entry(
                        Lattice.model_validate(fields),
                        prose,
                        corpus.card_path(self.root, tag),
                    )
                )
        return tuple(result)

    def load(self, tags: Iterable[str]) -> corpus.Corpus:
        loaded = corpus.assemble(
            self.root, self.entries(tags), self.catalogues.families, self.retired, []
        )
        return replace(loaded, arithmetic_groups=self.catalogues.arithmetic_groups)

    def closure(self, tags: Iterable[str]) -> set[str]:
        from latticedb.checks import CATALOGUE_DIRECTORIES, referenced_tags

        reached = set(tags)
        for directory in CATALOGUE_DIRECTORIES:
            for path in sorted((self.root / directory).glob("*.md")):
                fields = corpus.front_matter(corpus.read_card(path))
                if "blocks" in fields:
                    fields = {"blocks": fields["blocks"]}
                reached.update(referenced_tags(fields, self.tags))
        frontier = reached.copy()
        while frontier:
            following = set()
            for batch in batched(sorted(frontier), 512):
                for fields in documents.cards(self.connection, batch).values():
                    following.update(referenced_tags(fields, self.tags))
            frontier = following - reached
            reached.update(frontier)
        return reached & self.tags

    def verify(self, shard: tuple[int, int]) -> tuple[int, list[str]]:
        from latticedb import genus
        from latticedb.checks import catalogues, records, relations

        chosen = documents.selected_tags(self.connection, None, shard)
        selected = frozenset(chosen).union(
            tag for sums in self.sums for tag in sums.tags if genus.in_shard(tag, shard)
        )
        loaded = self.load(self.closure(selected))
        found = []
        indexed = {entry.lattice.tag: entry for entry in loaded.entries}
        for batch in batched(sorted(selected), 512):
            stated = documents.cards(self.connection, batch)
            for tag in set(batch) - stated.keys():
                stated[tag] = self.generated(tag)[0]
            held = documents.ledger(self.connection, batch)
            focused = replace(
                loaded,
                entries=tuple(indexed[tag] for tag in batch),
            )
            found.extend(
                records.checked_values(
                    focused, held, None, lambda entry, stated=stated: stated[entry.lattice.tag]
                )
            )
        for entry in loaded.entries:
            lattice = entry.lattice
            if lattice.tag in selected:
                for family in self.sums:
                    member = family.of_tag(lattice.tag)
                    if member is not None and lattice.gram_tensor != family.gram(
                        member
                    ):
                        found.append(
                            f"{lattice.tag} disagrees with {family.record.slug}"
                        )
                    if (
                        lattice.gram_tensor is not None
                        and (address := family.of_gram(lattice.gram_tensor)) is not None
                    ):
                        other = family.tag(address)
                        if other is not None and other != lattice.tag:
                            found.extend(
                                records.duplicate_gram_messages([[lattice.tag, other]])
                            )
        found.extend(relations.problems(loaded, self.root, selected, self.tags))
        found.extend(catalogues.problems(loaded))
        return len(selected), found
