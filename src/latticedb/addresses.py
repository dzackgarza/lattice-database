"""Lattices addressed by a construction or by a member of a family, with or without a record of their own.

An address is evaluated to its ordered Gram tensor, and the tensor alone decides the permanent tag. Nothing
here writes a file.
"""

from __future__ import annotations

from collections.abc import Iterable, Iterator, Mapping
from itertools import islice
from pathlib import Path

from latticedb import corpus, presentation
from latticedb.card_serialization import gram_tensor, rational
from latticedb.catalogues import LatticeFamily, SumFamily
from latticedb.model import GramTensor, Yaml
from latticedb.sum_family import Member, Sums


class Addresses:
    """The addresses of a corpus, read once."""

    def __init__(self, root: Path) -> None:
        self.root = root
        self.tensors = corpus.tensors(root)

    def stored(self, tag: str) -> GramTensor:
        """The Gram tensor of the record with this tag."""
        if not corpus.holds(self.root, tag):
            raise KeyError(f"{tag} is not the tag of a lattice of {corpus.LATTICES}/")
        return gram_tensor(corpus.read_card(corpus.card_path(self.root, tag)).metadata["gram_tensor"])

    def construction(self, text: str) -> dict[str, Yaml]:
        """The lattice that the construction `text` gives, with its encoding."""
        return self._record({}, presentation.parse(text), certified=True)

    def member(self, slug: str, values: Mapping[str, int]) -> dict[str, Yaml]:
        """The member of a family with these multiplicities or parameters."""
        family = self._family(slug)
        if isinstance(family, Sums):
            return self._sum(family, family.member(dict(values)), certified=True)
        return self._parametric(family, values, certified=True)

    def window(self, slug: str, *, containing: str | None, start: int, count: int | None, maximum_rank: int | None) -> Iterator[dict[str, Yaml]]:
        """Members of a family in its order: `count` of them after the first `start`."""
        family = self._family(slug)
        if isinstance(family, Sums):
            if maximum_rank is not None:
                raise ValueError(f"the rank of {slug} is at most {family.record.maximum_rank} by its record")
            members = family.rule.window(start, count) if containing is None else family.rule.holding(family.position(containing), start, count)
            return (self._sum(family, member) for member in members)
        if containing is not None:
            raise ValueError(f"{slug} is not a family of orthogonal sums of blocks")
        if count is None and maximum_rank is None:
            raise ValueError(f"{slug} has no last member: bound the list by a rank or by a number of members")
        values = islice(family.window(maximum_rank), start, None if count is None else start + count)
        return (self._parametric(family, member) for member in values)

    def _family(self, slug: str) -> Sums | LatticeFamily:
        path = self.root / corpus.LATTICE_FAMILIES / f"{slug}.md"
        if not path.is_file():
            held = ", ".join(sorted(entry.stem for entry in path.parent.glob("*.md")))
            raise KeyError(f"{slug} is not a family of {corpus.LATTICE_FAMILIES}/: {held or 'there is none'}")
        fields = corpus.read_card(path).metadata
        return corpus.sum_family(self.root, slug) if SumFamily.states(fields) else LatticeFamily.model_validate(fields)

    def _sum(self, sums: Sums, member: Member, *, certified: bool = False) -> dict[str, Yaml]:
        return self._tensor({"family": sums.record.slug, "blocks": dict(sums.multiplicities(member))}, sums.gram(member), certified=certified)

    def _parametric(self, family: LatticeFamily, values: Mapping[str, int], *, certified: bool = False) -> dict[str, Yaml]:
        return self._record({"family": family.slug, "parameters": dict(values)}, family.member(values), certified=certified)

    def _record(self, address: dict[str, Yaml], lattice: presentation.Construction, *, certified: bool) -> dict[str, Yaml]:
        named = {**address, "construction": presentation.text(lattice), "encoding": presentation.encode(lattice).hex()}
        return self._tensor(named, presentation.expand(lattice, self.stored), certified=certified)

    def _tensor(self, address: dict[str, Yaml], gram: GramTensor, *, certified: bool) -> dict[str, Yaml]:
        tags = self.tensors.tags(gram)
        found: dict[str, Yaml] = {**address, "tag": tags[0] if tags else None, "gram_tensor": [[rational(value) for value in row] for row in gram]}
        if certified and tags:
            found["certifications"] = corpus.read_card(corpus.card_path(self.root, tags[0])).metadata.get("certifications", {})
        return found


def multiplicities(arguments: Iterable[str]) -> dict[str, int]:
    """The integers that `0002=3` or `d=3` state, by name."""
    found: dict[str, int] = {}
    for argument in arguments:
        name, _, value = argument.partition("=")
        if name in found:
            raise ValueError(f"{name} is stated twice")
        found[name] = int(value)
    return found
