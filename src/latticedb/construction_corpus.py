"""Author cards for Gram presentations constructed from known lattice specimens.

The preamble supplies every lattice construction and the resulting Gram tensor.
This module assigns cards, joins repeated tensors, and records construction links. The orthogonal
sums of the standard lattices are the exception: one family record in `lattice-families/` states
their rule, and `latticedb.sum_family` gives the members.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from itertools import chain, count, islice
from pathlib import Path
from shutil import disk_usage
from typing import Iterable

from sage_extensions.categories.lattices import Lattices
from sage_extensions.categories.lattice_morphisms import LatticeEmbeddingMethods
from sage_extensions.rings import ZZ

from latticedb import corpus, records, storage
from latticedb.card_serialization import catalogue_text
from latticedb.model import GramTensor, Yaml
from latticedb.sum_family import tag_number


_MIN_FREE_BYTES = 2 * 1024**3

SHORTEST_SUM = 2
"""An orthogonal sum has at least two summands."""


@dataclass(frozen=True)
class PopulationResult:
    """Numbers of newly authored and already held Gram presentations, and the family record that a run wrote."""

    new_cards: int
    existing_cards: int
    new_family: str | None = None


def _gram_rows(lattice: Lattices.ParentMethods) -> list[list[int]]:
    rank = int(lattice.module_rank())
    gram = lattice.gram_tensor()
    return [[int(gram[row, column]) for column in range(rank)] for row in range(rank)]


class _CardWriter:
    def __init__(self, root: Path) -> None:
        self.root = root
        self.tensors = corpus.tensors(root)
        self.index = corpus._read_index(root)
        assert self.index is not None
        self.next_number = corpus.tag_number(corpus.next_tag(root))
        self.new_cards = 0
        self.existing_cards = 0
        self.pending_relations: dict[str, set[tuple[str, str]]] = defaultdict(set)
        self.pending_morphisms: dict[str, list[dict[str, Yaml]]] = defaultdict(list)

    def add(self, lattice: Lattices.ParentMethods, operation: str, parents: tuple[str, ...] = ()) -> str:
        rows = _gram_rows(lattice)
        gram = records.gram_tensor(rows)
        key = corpus.gram_key(gram)
        construction = f"{operation} of {', '.join(parents)}" if parents else operation
        held = self.tensors.tags(gram)
        if held:
            tag = held[0]
            self.existing_cards += 1
            if tag in self._sums_of(gram, construction):
                return tag
            for parent in set(parents):
                if parent != tag:
                    self.pending_relations[tag].add((parent, f"This presentation is obtained by {construction}."))
                    self.pending_relations[parent].add((tag, f"This presentation contributes to {tag} by {construction}."))
            return tag

        if self.new_cards % 128 == 0 and disk_usage(self.root).free < _MIN_FREE_BYTES:
            raise OSError("construction corpus stopped before the filesystem fell below 2 GiB free")
        tag = corpus.tag_at(self.next_number)
        self.next_number += 1
        distinct_parents = tuple(dict.fromkeys(parent for parent in parents if parent != tag))
        related: list[dict[str, str]] = [
            {"tag": parent, "relation": f"This presentation is obtained by {construction}."}
            for parent in distinct_parents
        ]
        metadata: dict[str, Yaml] = {
            "tag": tag,
            "name": f"Constructed lattice {tag}",
            "latex": rf"L_{{\mathrm{{{tag}}}}}",
            "rank": int(lattice.module_rank()),
            "gram_tensor": rows,
            "related": related,
        }
        prose = f"The selected Gram tensor is obtained by {construction}."
        path = corpus.card_path(self.root, tag)
        with path.open("x") as output:
            output.write(records.record_text(metadata, prose))
        self.tensors.grams[key] = [tag]
        self.index.grams[key] = [tag]
        self.new_cards += 1
        for parent in distinct_parents:
            self.pending_relations[parent].add((tag, f"This presentation contributes to {tag} by {construction}."))
        if self.new_cards % 1000 == 0:
            corpus.save_index(self.root, self.index)
            print(f"{self.new_cards} construction cards authored", flush=True)
        return tag

    def _sums_of(self, gram: GramTensor, construction: str) -> set[str | None]:
        """The tags of the members with this tensor whose family gives the links of this very construction."""
        return {sums.tag(member) for sums, member in self.tensors.members(gram) if sums.construction(member) == construction}

    def flush(self) -> None:
        for tag in self.pending_relations.keys() | self.pending_morphisms.keys():
            path = corpus.card_path(self.root, tag)
            document = corpus.read_card(path)
            metadata = corpus.front_matter(document)
            related = list(metadata.get("related", []))
            held = {(entry["tag"], entry["relation"]) for entry in related}
            for target, relation in sorted(self.pending_relations.get(tag, ())):
                if (target, relation) not in held:
                    related.append({"tag": target, "relation": relation})
            metadata["related"] = related
            morphisms = list(metadata.get("morphisms", []))
            existing_maps = {(entry["target"], tuple(tuple(row) for row in entry["matrix"])) for entry in morphisms}
            for morphism in self.pending_morphisms.get(tag, ()):
                key = (morphism["target"], tuple(tuple(row) for row in morphism["matrix"]))
                if key not in existing_maps:
                    morphisms.append(morphism)
                    existing_maps.add(key)
            if morphisms:
                metadata["morphisms"] = morphisms
            corpus.write_card(path, metadata, document.content)
        self.pending_relations.clear()
        self.pending_morphisms.clear()
        corpus.save_index(self.root, self.index)


def _store_inclusion(writer: _CardWriter, source: str, target: str, inclusion: LatticeEmbeddingMethods) -> None:
    domain = inclusion.domain()
    codomain = inclusion.codomain()
    assert int(inclusion.index()) > 1
    assert int(domain.module_rank()) == int(codomain.module_rank())
    columns = tuple(
        inclusion(domain.module_generator(label)).to_vector()
        for label in domain.module_generating_set()
    )
    writer.pending_morphisms[source].append({
        "target": target,
        "name": f"Integral overlattice inclusion of index {int(inclusion.index())}",
        "matrix": [
            [int(ZZ(column(label))) for column in columns]
            for label in codomain.module_generating_set()
        ],
        "scale": 1,
    })


def _standard_variants(
    writer: _CardWriter,
    seeds: Iterable[Lattices.ParentMethods],
    max_rank: int,
    max_content: int,
) -> list[tuple[Lattices.ParentMethods, str]]:
    category = Lattices(ZZ)
    unique: dict[str, Lattices.ParentMethods] = {}
    for lattice in seeds:
        assert lattice in category.Untwisted().Indecomposable()
        if int(lattice.module_rank()) > max_rank:
            continue
        key = corpus.gram_key(records.gram_tensor(_gram_rows(lattice)))
        unique.setdefault(key, lattice)

    variants: list[tuple[Lattices.ParentMethods, str]] = []
    seen: set[str] = set()
    for base in unique.values():
        base_tag = writer.add(base, "the named standard construction")
        for scale in (1, -1, 2, -2):
            if abs(scale) > max_content:
                continue
            lattice = base if scale == 1 else base.twist(scale)
            if int(lattice.form_content()) > max_content:
                continue
            key = corpus.gram_key(records.gram_tensor(_gram_rows(lattice)))
            if key in seen:
                continue
            seen.add(key)
            tag = base_tag if scale == 1 else writer.add(lattice, f"scaling the form by {scale}", (base_tag,))
            variants.append((lattice, tag))
    return variants


def populate_construction_prefix(
    root: Path,
    seeds: Iterable[Lattices.ParentMethods],
    *,
    max_expressions: int,
    max_rank: int,
    max_content: int,
) -> PopulationResult:
    """Store an initial segment of the preamble's unbounded construction enumeration.

    ``max_expressions`` bounds this database run, not the mathematical iterator.
    Each eligible expression retains its construction links. Proper overlattice
    inclusions also become stored morphisms on their source cards.
    """
    if max_expressions < 0 or max_rank < 1 or max_content < 1:
        raise ValueError("max_expressions must be nonnegative and rank/content positive")
    category = Lattices(ZZ)
    writer = _CardWriter(root)
    tags: dict[int, str] = {}
    try:
        for expression in islice(category.construction_enumeration(seeds), max_expressions):
            lattice = expression.lattice
            if int(lattice.module_rank()) > max_rank or int(lattice.form_content()) > max_content:
                continue
            parents = tuple(tags[id(factor)] for factor in expression.factors if id(factor) in tags)
            if len(parents) != len(expression.factors):
                continue
            tag = writer.add(lattice, expression.operation, parents)
            tags[id(expression)] = tag
            if expression.operation == "overlattice":
                inclusion = expression.witness
                assert inclusion is not None
                _store_inclusion(writer, parents[0], tag, inclusion)
    finally:
        writer.flush()
    return PopulationResult(writer.new_cards, writer.existing_cards)


def populate_standard_sums(
    root: Path,
    seeds: Iterable[Lattices.ParentMethods],
    *,
    max_rank: int,
    max_content: int,
) -> PopulationResult:
    """Store the twists of known untwisted indecomposables, and the family record of their unordered orthogonal sums.

    The supplied seed family is the preamble's known objects of the property
    category. The caller chooses a finite rank and content; this does not claim
    to enumerate every object of that category. A completed run is idempotent.
    A family record states one fixed rule, so other bounds or blocks give a new
    record, whose members have no tags.
    """
    if max_rank < 1 or max_content < 1:
        raise ValueError("max_rank and max_content must be positive")
    writer = _CardWriter(root)
    try:
        variants = _standard_variants(writer, seeds, max_rank, max_content)
    finally:
        writer.flush()
    blocks = tuple(tag for _, tag in variants)
    held = [sums.record for sums in corpus.sum_families(root)]
    rule = (blocks, SHORTEST_SUM, None, max_rank)
    if not blocks or rule in [(record.blocks, record.minimum_length, record.maximum_length, record.maximum_rank) for record in held]:
        return PopulationResult(writer.new_cards, writer.existing_cards)
    slug = _free_slug(root, f"standard-sums-rank-{max_rank}-content-{max_content}")
    record: dict[str, Yaml] = {
        "slug": slug,
        "name": f"Orthogonal sums of {len(blocks)} standard lattices of rank at most {max_rank}",
        "blocks": list(blocks),
        "minimum_length": SHORTEST_SUM,
        "maximum_rank": max_rank,
    }
    prose = (
        "Each member is the orthogonal sum of at least two of the blocks, with repetition and in the order of the list, "
        f"of total rank at most {max_rank}, and its Gram tensor is the block-diagonal one in that order. "
        f"The blocks are the standard indecomposable lattices of the preamble and their small twists, of form content at most {max_content}."
    )
    (root / corpus.LATTICE_FAMILIES).mkdir(exist_ok=True)
    storage.write_text(root / corpus.LATTICE_FAMILIES / f"{slug}.md", catalogue_text(record, prose))
    return PopulationResult(writer.new_cards, writer.existing_cards, slug)


def _free_slug(root: Path, name: str) -> str:
    """The name, or the name with the least number that no family record has taken."""
    taken = {path.stem for path in (root / corpus.LATTICE_FAMILIES).glob("*.md")}
    return next(slug for slug in chain([name], (f"{name}-{number}" for number in count(2))) if slug not in taken)


def populate_standard_products(
    root: Path,
    seeds: Iterable[Lattices.ParentMethods],
    *,
    max_rank: int,
    max_content: int,
    max_inclusions_per_source: int | None = None,
) -> PopulationResult:
    """Store tensor products of all known small twists and their proper overlattices.

    The optional inclusion count is a database-run budget. With no count, every
    inclusion supplied by the preamble is visited for each source.
    """
    if max_rank < 1 or max_content < 1:
        raise ValueError("max_rank and max_content must be positive")
    if max_inclusions_per_source is not None and max_inclusions_per_source < 0:
        raise ValueError("max_inclusions_per_source must be nonnegative")
    category = Lattices(ZZ)
    writer = _CardWriter(root)
    try:
        variants = _standard_variants(writer, seeds, max_rank, max_content)
        sources: dict[str, tuple[Lattices.ParentMethods, str]] = {
            corpus.gram_key(records.gram_tensor(_gram_rows(lattice))): (lattice, tag)
            for lattice, tag in variants
        }
        for left, left_tag in variants:
            for right, right_tag in variants:
                if int(left.module_rank()) * int(right.module_rank()) > max_rank:
                    continue
                product = category.tensor_product((left, right))
                if int(product.form_content()) > max_content:
                    continue
                tag = writer.add(product, "tensor product", (left_tag, right_tag))
                key = corpus.gram_key(records.gram_tensor(_gram_rows(product)))
                sources.setdefault(key, (product, tag))
        for lattice, source_tag in sources.values():
            if max_inclusions_per_source == 0:
                continue
            if lattice.is_nondegenerate() is not True:
                continue
            inclusions = lattice.integral_overlattice_inclusions()
            if max_inclusions_per_source is not None:
                inclusions = islice(inclusions, max_inclusions_per_source)
            for inclusion in inclusions:
                if int(inclusion.index()) == 1:
                    continue
                target = inclusion.codomain()
                if int(target.form_content()) > max_content:
                    continue
                target_tag = writer.add(target, "taking a proper integral overlattice", (source_tag,))
                _store_inclusion(writer, source_tag, target_tag, inclusion)
    finally:
        writer.flush()
    return PopulationResult(writer.new_cards, writer.existing_cards)


def populate_overlattices_of_cards(
    root: Path,
    tags: Iterable[str],
    *,
    max_rank: int,
    max_content: int,
    max_sources: int | None = None,
    max_inclusions_per_source: int | None = None,
) -> PopulationResult:
    """Store preamble-supplied proper integral overlattices of selected cards."""
    if max_rank < 1 or max_content < 1:
        raise ValueError("max_rank and max_content must be positive")
    if max_sources is not None and max_sources < 0:
        raise ValueError("max_sources must be nonnegative")
    if max_inclusions_per_source is not None and max_inclusions_per_source < 0:
        raise ValueError("max_inclusions_per_source must be nonnegative")
    category = Lattices(ZZ)
    selected: list[tuple[int, str, list[list[int]]]] = []
    for tag in set(tags):
        metadata = corpus.front_matter(corpus.read_card(corpus.card_path(root, tag)))
        gram = metadata.get("gram_tensor")
        if gram is None:
            continue
        rank = len(gram)
        if rank <= max_rank:
            selected.append((rank, tag, gram))
    selected.sort(key=lambda entry: (entry[0], tag_number(entry[1])))
    if max_sources is not None:
        selected = selected[:max_sources]

    writer = _CardWriter(root)
    try:
        for _, source_tag, gram in selected:
            if max_inclusions_per_source == 0:
                continue
            lattice = category(gram)
            if int(lattice.form_content()) > max_content or lattice.is_nondegenerate() is not True:
                continue
            inclusions = lattice.integral_overlattice_inclusions()
            if max_inclusions_per_source is not None:
                inclusions = islice(inclusions, max_inclusions_per_source)
            for inclusion in inclusions:
                if int(inclusion.index()) == 1:
                    continue
                target = inclusion.codomain()
                if int(target.form_content()) > max_content:
                    continue
                target_tag = writer.add(target, "taking a proper integral overlattice", (source_tag,))
                _store_inclusion(writer, source_tag, target_tag, inclusion)
    finally:
        writer.flush()
    return PopulationResult(writer.new_cards, writer.existing_cards)
