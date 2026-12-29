"""The unordered orthogonal sums of an ordered list of blocks, addressed without listing them.

A `SumFamily` record states ordered block tags and bounds on the length and the rank. Its members are
the nondecreasing sequences of blocks within the bounds. `Rule` orders them as the generator of the
standard sums writes them: a member comes before its extensions, and the extensions run through the
blocks from the last one of the member onward. It converts between a member and its ordinal by a
table of counts, whose size does not depend on the number of members. `Sums` joins a rule to the
Gram tensors of its blocks and to the permanent tags of a published family.

An ordinal is local to one rule. The permanent names of a member are its tag, where the record states
tags, and otherwise the family with the multiplicities of the blocks.
"""

from __future__ import annotations

from bisect import bisect_right
from collections.abc import Iterator, Mapping, Sequence
from dataclasses import dataclass
from fractions import Fraction
from functools import cached_property
from itertools import accumulate, groupby

from latticedb.card_serialization import rational
from latticedb.catalogues import SumFamily
from latticedb.model import GramTensor, Yaml

TAG_ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

Member = tuple[int, ...]
"""The positions of the blocks of a sum in the block list of its family, in nondecreasing order."""


def tag_number(tag: str) -> int:
    return int(tag, len(TAG_ALPHABET))


def tag_at(value: int) -> str:
    digits = []
    while value:
        value, digit = divmod(value, len(TAG_ALPHABET))
        digits.append(TAG_ALPHABET[digit])
    return "".join(reversed(digits)).zfill(4)


@dataclass(frozen=True)
class Rule:
    """The nondecreasing sequences of positions of `ranks` with bounded length and bounded total rank."""

    ranks: tuple[int, ...]
    minimum_length: int
    maximum_length: int
    maximum_rank: int

    @cached_property
    def _extensions(self) -> list[list[list[int]]]:
        """`[i][l][r]`: the members that extend a prefix of length `l` by positions from `i` with total rank at most `r`."""
        lengths, bounds = range(self.maximum_length + 1), range(self.maximum_rank + 1)
        table = [[[0 for _ in bounds] for _ in lengths]]
        for rank in reversed(self.ranks):
            later = table[-1]
            here = [list(row) for row in later]
            for length in reversed(range(self.maximum_length)):
                for bound in range(rank, self.maximum_rank + 1):
                    here[length][bound] += self._admits(length + 1) + here[length + 1][bound - rank]
            table.append(here)
        table.reverse()
        return table

    def _admits(self, length: int) -> bool:
        return self.minimum_length <= length <= self.maximum_length

    @property
    def count(self) -> int:
        if self.maximum_length < 0 or self.maximum_rank < 0:
            return 0
        return self._admits(0) + self._extensions[0][0][self.maximum_rank]

    def _branch(self, position: int, length: int, bound: int) -> int:
        """The members that go on from a prefix of `length` positions with `position`."""
        rank = self.ranks[position]
        return self._admits(length + 1) + self._extensions[position][length + 1][bound - rank] if rank <= bound else 0

    def member(self, ordinal: int) -> Member:
        if not 0 <= ordinal < self.count:
            raise IndexError(f"{ordinal} is not an ordinal of a rule with {self.count} members")
        found: list[int] = []
        position, bound = 0, self.maximum_rank
        while True:
            if self._admits(len(found)):
                if ordinal == 0:
                    return tuple(found)
                ordinal -= 1
            while ordinal >= (branch := self._branch(position, len(found), bound)):
                ordinal -= branch
                position += 1
            bound -= self.ranks[position]
            found.append(position)

    def ordinal(self, member: Member) -> int:
        if member not in self:
            raise ValueError(f"{member} is not a member of the rule")
        before, start, bound = 0, 0, self.maximum_rank
        for length, position in enumerate(member):
            before += self._admits(length) + sum(self._branch(skipped, length, bound) for skipped in range(start, position))
            start, bound = position, bound - self.ranks[position]
        return before

    def __contains__(self, member: Member) -> bool:
        return (
            self._admits(len(member))
            and list(member) == sorted(member)
            and all(0 <= position < len(self.ranks) for position in member)
            and sum(self.ranks[position] for position in member) <= self.maximum_rank
        )

    def window(self, start: int = 0, count: int | None = None) -> Iterator[Member]:
        """The members from the ordinal `start` onward."""
        for ordinal in range(start, self.count if count is None else min(start + count, self.count)):
            yield self.member(ordinal)

    def containing(self, position: int) -> Rule:
        """The rule of the members that hold `position`, with one copy of it taken out."""
        return Rule(self.ranks, max(self.minimum_length - 1, 0), self.maximum_length - 1, self.maximum_rank - self.ranks[position])

    def holding(self, position: int, start: int = 0, count: int | None = None) -> Iterator[Member]:
        """The members that hold `position`, each once, from the ordinal `start` of the reduced rule onward."""
        rest = self.containing(position)
        for ordinal in range(start, rest.count if count is None else min(start + count, rest.count)):
            yield tuple(sorted((*rest.member(ordinal), position)))


def _diagonal_blocks(rows: Sequence[Sequence[Fraction]]) -> list[GramTensor]:
    """The finest decomposition of an ordered tensor into consecutive diagonal blocks."""
    blocks: list[GramTensor] = []
    start = reach = 0
    for index, row in enumerate(rows):
        reach = max([reach, index, *(column for column in range(index, len(row)) if row[column] != 0)])
        if reach == index:
            blocks.append(tuple(tuple(line[start : index + 1]) for line in rows[start : index + 1]))
            start = reach = index + 1
    return blocks


class Sums:
    """A family of orthogonal sums with the Gram tensors of its blocks and the tags of its members."""

    def __init__(self, record: SumFamily, grams: tuple[GramTensor, ...]) -> None:
        self.record = record
        self.grams = grams
        ranks = tuple(len(gram) for gram in grams)
        self.rule = Rule(ranks, record.minimum_length, record.maximum_length or record.maximum_rank // min(ranks), record.maximum_rank)
        for tag, gram in zip(record.blocks, grams, strict=True):
            if len(_diagonal_blocks(gram)) != 1:
                raise ValueError(f"{record.slug}: the ordered tensor of the block {tag} is itself an orthogonal sum")
        self._position = {gram: index for index, gram in enumerate(grams)}
        if len(self._position) != len(grams):
            raise ValueError(f"{record.slug}: two blocks have the same tensor")
        self.block_position = {tag: index for index, tag in enumerate(record.blocks)}
        runs = record.tags or ()
        if record.tags is not None and sum(length for _, length in runs) != self.rule.count:
            raise ValueError(f"{record.slug}: the runs give {sum(length for _, length in runs)} tags to {self.rule.count} members")
        self._starts = [0, *accumulate(length for _, length in runs)]
        self._by_tag = sorted((tag_number(first), length, start) for (first, length), start in zip(runs, self._starts))
        for (first, length, _), (following, _, _) in zip(self._by_tag, self._by_tag[1:]):
            if first + length > following:
                raise ValueError(f"{record.slug}: the tag {tag_at(following)} is in two runs")

    @cached_property
    def tags(self) -> frozenset[str]:
        """The permanent tags of the members."""
        return frozenset(tag_at(value) for first, length, _ in self._by_tag for value in range(first, first + length))

    @cached_property
    def cards(self) -> frozenset[str]:
        """The tags whose card a checkout of the record must hold."""
        return frozenset(self.record.cards)

    def tag(self, member: Member) -> str | None:
        if self.record.tags is None:
            return None
        ordinal = self.rule.ordinal(member)
        run = bisect_right(self._starts, ordinal) - 1
        return tag_at(tag_number(self.record.tags[run][0]) + ordinal - self._starts[run])

    def of_tag(self, tag: str) -> Member | None:
        value = tag_number(tag)
        run = bisect_right(self._by_tag, value, key=lambda entry: entry[0]) - 1
        if run < 0:
            return None
        first, length, start = self._by_tag[run]
        return self.rule.member(start + value - first) if value < first + length and tag == tag_at(value) else None

    def of_gram(self, gram: GramTensor) -> Member | None:
        found = tuple(self._position.get(block, -1) for block in _diagonal_blocks(gram))
        return found if found in self.rule else None

    def gram(self, member: Member) -> GramTensor:
        rank = sum(self.rule.ranks[position] for position in member)
        rows = [[Fraction(0)] * rank for _ in range(rank)]
        start = 0
        for position in member:
            for index, row in enumerate(self.grams[position]):
                rows[start + index][start : start + len(row)] = row
            start += self.rule.ranks[position]
        return tuple(tuple(row) for row in rows)

    def parents(self, member: Member) -> tuple[str, ...]:
        """The tags of the summands, in order and with repetition."""
        return tuple(self.record.blocks[position] for position in member)

    def construction(self, member: Member) -> str:
        """The operation that gives the member, as the cards and their links state it."""
        return f"orthogonal sum of {', '.join(self.parents(member))}"

    @staticmethod
    def latex(tag: str) -> str:
        """The label of a generated member depends only on its permanent tag."""
        return rf"L_{{\mathrm{{{tag}}}}}"

    def document(self, tag: str, member: Member) -> tuple[dict[str, Yaml], str]:
        """The fields and the prose of the record `tag` of a member that has no card."""
        gram: list[Yaml] = [[rational(value) for value in row] for row in self.gram(member)]
        fields: dict[str, Yaml] = {
            "tag": tag,
            "name": f"Constructed lattice {tag}",
            "latex": self.latex(tag),
            "rank": len(gram),
            "gram_tensor": gram,
        }
        return fields, f"The selected Gram tensor is obtained by {self.construction(member)}."

    def member(self, copies: Mapping[str, int]) -> Member:
        """The member with these multiplicities of the blocks."""
        for tag, number in copies.items():
            if number < 0:
                raise ValueError(f"{self.record.slug}: negative multiplicity {number} for block {tag}")
        if sum(copies.values()) > self.rule.maximum_length:
            raise ValueError(f"{self.record.slug}: {dict(copies)} is outside the bounds of the family")
        member = tuple(sorted(position for tag, number in copies.items() for position in [self.position(tag)] * number))
        if member not in self.rule:
            raise ValueError(f"{self.record.slug}: {dict(copies)} is outside the bounds of the family")
        return member

    def position(self, tag: str) -> int:
        """The position of a block."""
        if tag not in self.block_position:
            raise ValueError(f"{self.record.slug}: {tag} is not a block of the family")
        return self.block_position[tag]

    def multiplicities(self, member: Member) -> tuple[tuple[str, int], ...]:
        return tuple((self.record.blocks[position], len(tuple(copies))) for position, copies in groupby(member))
