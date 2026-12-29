"""The corpus: every lattice record and the families of `families.yaml`, read as one database.

A file is YAML front matter, which holds the record of one lattice, and then
prose in Markdown. `load` reads the stored values and checks only that each
file has the shape of its schema. The references between records, families,
retired tags, catalogues and file names are checked by the read-only
verification in `latticedb.checks`, never while reading.

A lattice record is the card `lattices/<TAG>.md` or, without a card, a member of a family of
orthogonal sums in `lattice-families/`, whose record `latticedb.sum_family` generates from the
blocks of the family. Every reader of a lattice record goes through `read_card`, and a writer that
stores a value of such a member writes its card.

A tag is permanent. `retired-tags.yaml` lists each tag whose record the corpus
no longer admits, with the lattice that was there and why it is not a record;
no record takes a retired tag, and `next_tag` counts them.

Each lattice card owns the stored morphisms whose domain is that lattice. Each
morphism names its codomain lattice by tag; incoming morphisms are derived by indexing
the cards.
"""

from __future__ import annotations

import json
import re
import subprocess
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from typing import TYPE_CHECKING, NamedTuple

import frontmatter
import yaml
from frontmatter.default_handlers import YAMLHandler
from pydantic import BaseModel, ConfigDict, TypeAdapter, ValidationError

from latticedb import storage
from latticedb.card_serialization import gram_tensor, record_text
from latticedb.catalogues import (
    ArithmeticGroup,
    CatalogueRecord,
    GeometricMap,
    IntegralLocalSystem,
    LatticeFamily,
    LatticeGenus,
    LatticePolytope,
    LieGroup,
    ModuliProblem,
    PicardFuchsOperator,
    SumFamily,
    ToricVariety,
)
from latticedb.geometric import GeometricFamily, GeometricObject
from latticedb.model import Family, GramTensor, Lattice, Related, Tag, Yaml
from latticedb.sum_family import Member, Sums, tag_at, tag_number

if TYPE_CHECKING:
    from latticedb.graphs import WeightedGraph

_CARD_METADATA = TypeAdapter(dict[str, Yaml])
_LABEL = TypeAdapter(dict[str, str])


class _CardYaml(YAMLHandler):
    """Parse card YAML with LibYAML's safe constructor."""

    def load(self, fm: str, **kwargs: object) -> dict[str, Yaml]:
        return _CARD_METADATA.validate_python(yaml.load(fm, Loader=yaml.CSafeLoader))


_CARD_YAML = _CardYaml()


LATTICES = "lattices"
LATTICE_FAMILIES = "lattice-families"


def card_path(root: Path, tag: str) -> Path:
    """The file that holds the card of `tag`, or would hold it."""
    return root / LATTICES / f"{tag}.md"


def read_card(path: Path) -> frontmatter.Post:
    """The record at `path`, read with the native safe YAML parser; for a member of a family without a card, its generated record."""
    try:
        return frontmatter.load(path, handler=_CARD_YAML)
    except FileNotFoundError:
        found = _member(path)
        if found is None:
            raise
    sums, member = found
    fields, prose = sums.document(path.stem, member)
    return frontmatter.Post(prose, **fields)


def write_card(path: Path, fields: dict[str, Yaml], prose: str) -> bool:
    """Write the card at `path` when its text differs from the record that `read_card` gives there, and answer whether it did."""
    document = read_card(path)
    text = record_text(fields, prose)
    if text == (path.read_text() if path.exists() else record_text(front_matter(document), document.content)):
        return False
    storage.write_text(path, text)
    return True


def _member(path: Path) -> tuple[Sums, Member] | None:
    """The family and the member of the lattice record at `path`, which has no card.

    A card that the family lists, or that Git tracks and the worktree lacks, holds knowledge that
    the generated record does not state, so its absence is an error.
    """
    if path.parent.name != LATTICES:
        return None
    root, tag = path.parent.parent, path.stem
    for sums in sum_families(root):
        member = sums.of_tag(tag)
        if member is None:
            continue
        if tag in sums.cards:
            raise FileNotFoundError(f"{path}: {LATTICE_FAMILIES}/{sums.record.slug}.md lists this card, and there is no such file")
        if tag in absent_cards(root.absolute()):
            raise FileNotFoundError(f"{path}: Git tracks this card, and the worktree does not hold it")
        return sums, member
    return None


@lru_cache(maxsize=1)
def absent_cards(root: Path) -> frozenset[str]:
    """The tags whose card Git tracks and the worktree lacks, as in a sparse checkout."""
    if not (root / ".git").exists():
        return frozenset()
    tracked = subprocess.check_output(["git", "-C", str(root), "ls-files", "-z", "--", f":(glob){LATTICES}/*.md"], text=True)
    present = {path.name for path in (root / LATTICES).glob("*.md")}
    return frozenset(Path(name).stem for name in tracked.split("\0") if name and Path(name).name not in present)


def sum_families(root: Path) -> tuple[Sums, ...]:
    """The families of orthogonal sums of the corpus, with the Gram tensors of their blocks."""
    directory = root.absolute() / LATTICE_FAMILIES
    stamps = ((path, path.stat()) for path in sorted(directory.glob("*.md")))
    return _sum_families(root.absolute(), tuple((path, stamp.st_mtime_ns, stamp.st_size) for path, stamp in stamps))


@lru_cache(maxsize=4)
def _sum_families(root: Path, files: tuple[tuple[Path, int, int], ...]) -> tuple[Sums, ...]:
    records = sum_records([path for path, _, _ in files])
    found: list[str] = []
    families: list[Sums] = []
    for entry in records:
        try:
            families.append(Sums(entry.value, _block_grams(root, entry.value.blocks)))
        except (FileNotFoundError, ValueError) as error:
            found.append(f"{entry.path}: {error}")
    if found:
        raise CorpusInvalid(tuple(found))
    return tuple(families)


def sum_records(paths: Iterable[Path]) -> tuple[CatalogueEntry[SumFamily], ...]:
    """The records of the families of orthogonal sums among the files `paths` of `lattice-families/`."""
    found: list[str] = []
    records = _lattice_families(paths, found)[1]
    if found:
        raise CorpusInvalid(tuple(found))
    return records


def _block_grams(root: Path, blocks: tuple[str, ...]) -> tuple[GramTensor, ...]:
    """The Gram tensor of each block, from its card or, where a sparse checkout lacks it, from the index file."""
    stated = {tag: _stated_gram(card_path(root, tag)) for tag in blocks if card_path(root, tag).is_file()}
    index = _read_index(root) if len(stated) != len(blocks) else None
    if index is not None:
        stated.update({tag: key_gram(key) for key, tags in index.grams.items() for tag in tags if tag in blocks and tag not in stated})
    grams = tuple(gram for tag in blocks if (gram := stated.get(tag)) is not None)
    if len(grams) != len(blocks):
        raise ValueError(f"no card states the Gram tensor of the blocks {sorted(tag for tag in blocks if stated.get(tag) is None)}")
    return grams


def sum_family(root: Path, slug: str) -> Sums:
    """The family of orthogonal sums with this slug."""
    held = {sums.record.slug: sums for sums in sum_families(root)}
    if slug not in held:
        raise KeyError(f"{slug} is not a family of orthogonal sums of {LATTICE_FAMILIES}/: {', '.join(held) or 'there is none'}")
    return held[slug]


def member_tags(root: Path) -> frozenset[str]:
    """The tags that a family gives to its members, with or without a card."""
    return frozenset().union(*(sums.tags for sums in sum_families(root)))


def holds(root: Path, tag: str) -> bool:
    """Whether the corpus has a record of `tag`."""
    return card_path(root, tag).is_file() or any(sums.of_tag(tag) is not None for sums in sum_families(root))


def front_matter(document: frontmatter.Post) -> dict[str, Yaml]:
    """The YAML mapping at the head of a record file, validated as YAML data."""
    return TypeAdapter(dict[str, Yaml]).validate_python(document.metadata)


Families = dict[Family, str]
"""Each family that a record may name, with one line of its meaning."""

FAMILIES_FILE = "families.yaml"

Retired = dict[Tag, str]
"""Each tag that no record may take again, with the lattice that was there and why it is not a record."""

RETIRED_FILE = "retired-tags.yaml"

STATED_BY = "; its Gram tensor is stated by lattice card "
"""The end of the entry of a retired tag whose lattice another record states, before the tag of that record."""


@dataclass(frozen=True)
class Entry:
    lattice: Lattice
    prose: str
    path: Path


@dataclass(frozen=True)
class GeometricEntry:
    geometric: GeometricObject
    prose: str
    path: Path


@dataclass(frozen=True)
class GeometricFamilyEntry:
    family: GeometricFamily
    prose: str
    path: Path


@dataclass(frozen=True)
class GraphEntry:
    graph: WeightedGraph
    prose: str
    path: Path


@dataclass(frozen=True)
class CatalogueEntry[Value: CatalogueRecord]:
    value: Value
    prose: str
    path: Path


@dataclass(frozen=True)
class Corpus:
    entries: tuple[Entry, ...]
    families: Families
    retired: Retired
    geometric: tuple[GeometricEntry, ...]
    geometric_families: tuple[GeometricFamilyEntry, ...]
    graphs: tuple[GraphEntry, ...]
    genera: tuple[CatalogueEntry[LatticeGenus], ...]
    polytopes: tuple[CatalogueEntry[LatticePolytope], ...]
    toric_varieties: tuple[CatalogueEntry[ToricVariety], ...]
    geometric_maps: tuple[CatalogueEntry[GeometricMap], ...]
    local_systems: tuple[CatalogueEntry[IntegralLocalSystem], ...]
    operators: tuple[CatalogueEntry[PicardFuchsOperator], ...]
    moduli_problems: tuple[CatalogueEntry[ModuliProblem], ...]
    lattice_families: tuple[CatalogueEntry[LatticeFamily], ...]
    sum_families: tuple[CatalogueEntry[SumFamily], ...]
    lie_groups: tuple[CatalogueEntry[LieGroup], ...]
    arithmetic_groups: tuple[CatalogueEntry[ArithmeticGroup], ...]


Matrix = tuple[tuple[int, ...], ...]
Held = dict[tuple[Tag, Tag], tuple[tuple[Matrix, int], ...]]
"""For each source/target pair, the matrix and scale of each stored morphism."""


def held(corpus: Corpus) -> Held:
    """The matrices and scales of the lattice-card morphisms of `corpus`."""
    grouped: dict[tuple[Tag, Tag], list[tuple[Matrix, int]]] = {}
    for entry in corpus.entries:
        for morphism in entry.lattice.morphisms:
            if morphism.scale is None:
                raise ValueError("morphism scale must be stated before indexing morphisms for verification")
            grouped.setdefault((entry.lattice.tag, morphism.target), []).append((morphism.matrix, morphism.scale))
    return {pair: tuple(values) for pair, values in grouped.items()}


class CorpusInvalid(Exception):
    """Raised with every problem of the corpus, one line each."""

    def __init__(self, problems: tuple[str, ...]) -> None:
        super().__init__("\n".join(problems))
        self.problems = problems


def _record_problems(path: Path, error: ValidationError) -> list[str]:
    return [f"{path}: {'.'.join(str(part) for part in problem['loc']) or 'record'}: {problem['msg']} [{problem['type']}]" for problem in error.errors()]


def _catalogue[Value: CatalogueRecord](root: Path, directory: str, schema: type[Value], found: list[str]) -> tuple[CatalogueEntry[Value], ...]:
    """Every record of `root/directory` that has the shape of `schema`."""
    entries: list[CatalogueEntry[Value]] = []
    for path in sorted((root / directory).glob("*.md")):
        document = read_card(path)
        try:
            value = schema.model_validate(document.metadata)
        except ValidationError as error:
            found.extend(_record_problems(path, error))
            continue
        entries.append(CatalogueEntry(value, document.content, path))
    return tuple(entries)


def _lattice_families(paths: Iterable[Path], found: list[str]) -> tuple[tuple[CatalogueEntry[LatticeFamily], ...], tuple[CatalogueEntry[SumFamily], ...]]:
    """The families of `paths` given by a tensor in one parameter, and those given by sums of blocks."""
    parametric: list[CatalogueEntry[LatticeFamily]] = []
    sums: list[CatalogueEntry[SumFamily]] = []
    for path in paths:
        document = read_card(path)
        try:
            if SumFamily.states(document.metadata):
                sums.append(CatalogueEntry(SumFamily.model_validate(document.metadata), document.content, path))
            else:
                parametric.append(CatalogueEntry(LatticeFamily.model_validate(document.metadata), document.content, path))
        except ValidationError as error:
            found.extend(_record_problems(path, error))
    return tuple(parametric), tuple(sums)


def _lattices(paths: Iterable[Path], found: list[str]) -> tuple[Entry, ...]:
    """Every record of `paths` that has the shape of `Lattice`."""
    entries: list[Entry] = []
    for path in paths:
        try:
            document = read_card(path)
            entries.append(Entry(Lattice.model_validate(document.metadata), document.content, path))
        except FileNotFoundError as error:
            found.append(str(error))
        except ValidationError as error:
            found.extend(_record_problems(path, error))
    return tuple(entries)


def _families(root: Path, found: list[str]) -> Families:
    path = root / FAMILIES_FILE
    try:
        return TypeAdapter(Families).validate_python(yaml.safe_load(path.read_text()))
    except ValidationError as error:
        found.extend(_record_problems(path, error))
        return {}


def _geometric(root: Path, found: list[str]) -> tuple[GeometricEntry, ...]:
    entries: list[GeometricEntry] = []
    adapter = TypeAdapter(GeometricObject)
    for path in sorted((root / "geometric-objects").glob("*.md")):
        document = read_card(path)
        try:
            entries.append(GeometricEntry(adapter.validate_python(document.metadata), document.content, path))
        except ValidationError as error:
            found.extend(_record_problems(path, error))
    return tuple(entries)


def _geometric_families(root: Path, found: list[str]) -> tuple[GeometricFamilyEntry, ...]:
    entries: list[GeometricFamilyEntry] = []
    for path in sorted((root / "geometric-families").glob("*.md")):
        document = read_card(path)
        try:
            entries.append(GeometricFamilyEntry(GeometricFamily.model_validate(document.metadata), document.content, path))
        except ValidationError as error:
            found.extend(_record_problems(path, error))
    return tuple(entries)


def tags(root: Path) -> tuple[str, ...]:
    """Every tag that has a record, in order, without reading a card: a certification shard selects its own."""
    return tuple(sorted({path.stem for path in (root / LATTICES).glob("*.md")} | member_tags(root)))


def cards(root: Path, tags: Iterable[str]) -> Corpus:
    """The cards of `tags` alone, as `load` would give them, without reading the rest of the corpus.

    A per-tag request needs one card's Gram tensor and what the preamble makes of it; reading the
    other 302,503 cards costs 7.3 GiB and is killed on a 15 GiB runner before the first computation
    (#30). The arithmetic-group cards of those lattices are read, because a certification request
    computes their `data.index_in_orthogonal_group` and generator names from that Gram tensor; a
    card of another lattice is skipped before it is validated. The families, the retired tags and
    the other catalogues are empty here, because a computation neither reads nor writes them; a
    workflow that checks references uses `load`.
    """
    found: list[str] = []
    named = set(tags)
    held = sorted(tag for tag in named if holds(root, tag))
    found.extend(f"{card_path(root, tag)}: no card for the requested tag {tag}" for tag in sorted(named.difference(held)))
    entries = _lattices((card_path(root, tag) for tag in held), found)
    groups: list[CatalogueEntry[ArithmeticGroup]] = []
    directory = root / "arithmetic-groups"
    if directory.is_dir():
        for path in sorted(directory.glob("*.md")):
            document = read_card(path)
            if document.metadata.get("lattice") not in named:
                continue
            try:
                groups.append(CatalogueEntry(ArithmeticGroup.model_validate(document.metadata), document.content, path))
            except ValidationError as error:
                found.extend(_record_problems(path, error))
    if found:
        raise CorpusInvalid(tuple(found))
    empty: tuple[()] = ()
    return Corpus(entries, {}, {}, *(empty for _ in range(13)), tuple(groups))


def load(root: Path, chosen: Iterable[str] | None = None) -> Corpus:
    """The families, the retired tags, every lattice record in tag order, and every catalogue record.

    `chosen` reads only the lattice records of those tags and leaves the catalogues, the families and the retired tags whole, so that
    a shard of `latticedb verify` costs the cards it checks rather than the corpus (#6). It is the caller's business
    to read every card those cards and those catalogues name: a card that is absent is a reference problem, and
    `checks.shard_closure` is the closure that makes one shard's read closed under naming.

    Raises `CorpusInvalid` with all problems when a file does not have the shape of its schema.
    """
    found: list[str] = []
    families = _families(root, found)
    retired: Retired = {}
    retired_path = root / RETIRED_FILE
    try:
        retired = TypeAdapter(Retired).validate_python(yaml.safe_load(retired_path.read_text()) or {})
    except ValidationError as error:
        found.extend(_record_problems(retired_path, error))
    directory = root / LATTICES
    every = tags(root)
    selected = every
    if chosen is not None:
        named = frozenset(chosen)
        selected = tuple(tag for tag in every if tag in named)
        if sorted(named.difference(selected)):
            found.append(f"{directory}: no card of {sorted(named.difference(selected))}")
    elif not every:
        found.append(f"{directory}: no records")
    entries = _lattices((card_path(root, tag) for tag in selected), found)
    return assemble(root, entries, families, retired, found)


def assemble(root: Path, entries: tuple[Entry, ...], families: Families, retired: Retired, found: list[str]) -> Corpus:
    """Combine the selected records with the catalogues and their validation results."""
    from latticedb.graphs import WeightedGraph

    geometric = _geometric(root, found)
    geometric_families = _geometric_families(root, found)
    graphs: list[GraphEntry] = []
    for path in sorted((root / "graphs").glob("*.md")):
        document = read_card(path)
        try:
            graphs.append(
                GraphEntry(
                    WeightedGraph.model_validate(document.metadata),
                    document.content,
                    path,
                )
            )
        except ValidationError as error:
            found.extend(_record_problems(path, error))
    from latticedb import deflatdb

    explicit_genera = _catalogue(root, "genera", LatticeGenus, found)
    source_genera = tuple(CatalogueEntry(value, "", root / deflatdb.MANIFEST) for value in deflatdb.genera(root)) if (root / deflatdb.MANIFEST).is_file() else ()
    loaded = Corpus(
        entries,
        families,
        retired,
        geometric,
        geometric_families,
        tuple(graphs),
        explicit_genera + source_genera,
        _catalogue(root, "lattice-polytopes", LatticePolytope, found),
        _catalogue(root, "toric-varieties", ToricVariety, found),
        _catalogue(root, "geometric-maps", GeometricMap, found),
        _catalogue(root, "integral-local-systems", IntegralLocalSystem, found),
        _catalogue(root, "picard-fuchs-operators", PicardFuchsOperator, found),
        _catalogue(root, "moduli-problems", ModuliProblem, found),
        *_lattice_families(sorted((root / LATTICE_FAMILIES).glob("*.md")), found),
        _catalogue(root, "lie-groups", LieGroup, found),
        _catalogue(root, "arithmetic-groups", ArithmeticGroup, found),
    )
    if found:
        raise CorpusInvalid(tuple(found))
    return loaded


@dataclass(frozen=True)
class Catalogues:
    """The catalogues that the lattice pages quote. Reading them needs neither the lattice cards nor the preamble."""

    families: Families
    geometric: tuple[GeometricEntry, ...]
    geometric_families: tuple[GeometricFamilyEntry, ...]
    lie_groups: tuple[CatalogueEntry[LieGroup], ...]
    arithmetic_groups: tuple[CatalogueEntry[ArithmeticGroup], ...]


def catalogues(root: Path) -> Catalogues:
    """The catalogues that the lattice pages quote, as `load` gives them."""
    found: list[str] = []
    loaded = Catalogues(
        _families(root, found),
        _geometric(root, found),
        _geometric_families(root, found),
        _catalogue(root, "lie-groups", LieGroup, found),
        _catalogue(root, "arithmetic-groups", ArithmeticGroup, found),
    )
    if found:
        raise CorpusInvalid(tuple(found))
    return loaded


def lattices(root: Path, tags: Iterable[str]) -> tuple[Entry, ...]:
    """The lattice cards of `tags` alone, in tag order. Raises `CorpusInvalid` with all their problems."""
    found: list[str] = []
    entries = _lattices((card_path(root, tag) for tag in sorted(set(tags))), found)
    if found:
        raise CorpusInvalid(tuple(found))
    return entries


_MORPHISMS = re.compile(r"^morphisms:\n((?:[ -].*\n)+)", re.MULTILINE)
_MORPHISM_TARGET = re.compile(r"^(?:- |  )target: *[\"']?([0-9A-Z]+)", re.MULTILINE)


def stated_targets(path: Path) -> tuple[str, ...]:
    """The codomain of each morphism of a card, read as text, as `_stated_gram` reads the Gram tensor.

    The generated record of a member of a family states no morphism.
    """
    if not path.exists() and _member(path) is not None:
        return ()
    block = _MORPHISMS.search(path.read_text())
    return tuple(_MORPHISM_TARGET.findall(block.group(1))) if block else ()


_LATEX = re.compile(r"^latex:.*\n(?: .*\n)*", re.MULTILINE)


class Label(NamedTuple):
    """What a page quotes of a lattice that it links to."""

    tag: str
    latex: str


def label(root: Path, tag: str) -> Label:
    """The label of a card, with the YAML of `latex` alone parsed.

    The page of a genus with 58,000 stated classes quotes the label of each, so a complete parse of
    every quoted card would cost more than the page.
    """
    path = card_path(root, tag)
    if not path.exists():
        if _member(path) is None:
            raise FileNotFoundError(path)
        return Label(tag, Sums.latex(tag))
    stated = _LATEX.search(path.read_text())
    assert stated is not None, f"lattices/{tag}.md: no `latex`"
    return Label(tag, _LABEL.validate_python(yaml.load(stated.group(), Loader=yaml.CSafeLoader))["latex"])


def related(root: Path, lattice: Lattice) -> tuple[Related, ...]:
    """The related lattices of a record: those that its card states, then the ones that the families give, in tag order.

    A family of orthogonal sums relates each member with a tag to its distinct summands, and each block to the members
    that contain it. No card stores these relations.
    """
    return related_to(sum_families(root), lattice)


def related_to(families: tuple[Sums, ...], lattice: Lattice) -> tuple[Related, ...]:
    """Combine recorded and generated relations in presentation order."""
    derived: list[Related] = []
    for sums in families:
        if (member := sums.of_tag(lattice.tag)) is not None:
            relation = f"This presentation is obtained by {sums.construction(member)}."
            derived.extend(Related(tag=parent, relation=relation) for parent in set(sums.parents(member)))
        if sums.record.tags is not None and (position := sums.block_position.get(lattice.tag)) is not None:
            for member in sums.rule.holding(position):
                tag = sums.tag(member)
                assert tag is not None, f"{sums.record.slug}: a member of a family with tags has no tag"
                derived.append(Related(tag=tag, relation=f"This presentation contributes to {tag} by {sums.construction(member)}."))
    return (*lattice.related, *sorted(derived, key=lambda link: link.tag))


def morphism_sources(root: Path) -> dict[str, tuple[str, ...]]:
    """Tag -> the tags of the other cards that store a morphism to it, in tag order."""
    sources: dict[str, dict[str, None]] = {}
    for path in sorted((root / LATTICES).glob("*.md")):
        for target in stated_targets(path):
            if target != path.stem:
                sources.setdefault(target, {})[path.stem] = None
    return {target: tuple(found) for target, found in sources.items()}


def retired_tags(root: Path) -> Retired:
    path = root / RETIRED_FILE
    return TypeAdapter(Retired).validate_python(yaml.safe_load(path.read_text()) or {}) if path.exists() else {}


def successors(root: Path) -> dict[str, tuple[str, str]]:
    """The retired tags whose lattice another record states: the name each had, and the tag of that record."""
    return replacements(retired_tags(root))


def replacements(retired: Retired) -> dict[str, tuple[str, str]]:
    """Resolve chains of retired tags to their surviving records."""
    entries = {tag: entry.rsplit(STATED_BY, 1) for tag, entry in retired.items() if STATED_BY in entry}
    found = {}
    for tag, (name, kept) in entries.items():
        while kept in entries:
            kept = entries[kept][1]
        found[tag] = (name, kept)
    return found


def next_tag(root: Path) -> str:
    """The tag after the greatest tag of a record or retired tag."""
    return tag_at(max((tag_number(tag) for tag in (*tags(root), *retired_tags(root))), default=0) + 1)


def duplicate_grams(entries: tuple[Entry, ...]) -> dict[GramTensor, list[str]]:
    """Each Gram tensor held by more than one record, with its tags in corpus order.

    The tensor is already canonical — every component a `Fraction` — so
    dictionary equality is Gram equality. Records without a Gram tensor
    (sparse cards) are skipped.
    """
    tags: dict[GramTensor, list[str]] = {}
    for entry in entries:
        gram = entry.lattice.gram_tensor
        if gram is not None:
            tags.setdefault(gram, []).append(entry.lattice.tag)
    return {gram: found for gram, found in tags.items() if len(found) > 1}


_GRAM_HEAD = re.compile(r"^gram_tensor:\s*$")
_GRAM_ROW = re.compile(r"^\s*-\s*\[(.*)\]\s*$")
_GRAM_TOKEN = re.compile(r"\"([^\"]+)\"|(-?\d+(?:/\d+)?)")


def _stated_gram(path: Path) -> GramTensor | None:
    """The Gram tensor stated by a card, read as text; `None` when absent.

    Only the `gram_tensor` block is read — the file is never parsed as YAML,
    so shells of minimal vectors and other large fields cost nothing. Each row
    is one `- [...]` line of integers or `p/q` strings, as `record_text`
    writes them; anything else falls back to the record reader.
    """
    rows: list[Yaml] = []
    started = False
    with path.open() as handle:
        for line in handle:
            if not started:
                if _GRAM_HEAD.match(line):
                    started = True
                continue
            if not line.startswith(("-", " ")):
                break
            match = _GRAM_ROW.match(line)
            row = match.group(1) if match else ""
            tokens = _GRAM_TOKEN.findall(row)
            covered = "".join(first or second for first, second in tokens)
            if covered != re.sub(r"[\s,]", "", row) or not tokens:
                value = TypeAdapter(Yaml).validate_python(read_card(path).metadata.get("gram_tensor"))
                return gram_tensor(value)
            rows.append([int(token) if "/" not in token else token for token in (first or second for first, second in tokens)])
    if not started or not rows or any(not isinstance(row, list) or len(row) != len(rows) for row in rows):
        return None
    return gram_tensor(rows)


GRAM_INDEX_FILE = "gram-index.json"
"""Each Gram tensor stated by a card, keyed canonically, with the tags stating it.

The members of a family of orthogonal sums are left out, with or without a card: `Tensors` finds them.
"""


def gram_key(gram: GramTensor) -> str:
    """The canonical string of a Gram tensor: each component as `n` or `p/q`."""
    return ";".join(",".join(str(value) for value in row) for row in gram)


def key_gram(key: str) -> GramTensor:
    """The Gram tensor of a canonical string."""
    return tuple(tuple(Fraction(value) for value in row.split(",")) for row in key.split(";"))


class GramIndex(BaseModel):
    """The stored tensor-to-tags map and the tags without a stored tensor."""

    model_config = ConfigDict(strict=True, extra="allow")

    grams: dict[str, list[str]]
    without: list[str]


def _read_index(root: Path) -> GramIndex | None:
    """The stored index, or `None` when it is missing or malformed.

    The file holds two maps: `grams`, Gram key -> tags stating it, and
    `without`, the tags of cards stating no Gram tensor (sparse cards).
    """
    path = root / GRAM_INDEX_FILE
    if not path.exists():
        return None
    try:
        return GramIndex.model_validate_json(path.read_text())
    except ValidationError:
        return None


def save_index(root: Path, index: GramIndex) -> None:
    """Write the index, preserving its existing layout when only keys are added."""
    path = root / GRAM_INDEX_FILE
    if path.exists():
        previous_text = path.read_text()
        try:
            previous = GramIndex.model_validate_json(previous_text)
        except ValidationError:
            previous = None
        if previous is not None and previous.without == index.without and previous.model_extra == index.model_extra and all(
            index.grams.get(key) == tags for key, tags in previous.grams.items()
        ):
            added = [(key, tags) for key, tags in index.grams.items() if key not in previous.grams]
            if not added:
                return
            marker = '\n  },\n  "without":'
            if previous.grams and marker in previous_text:
                before, after = previous_text.split(marker, 1)
                lines = [f"    {json.dumps(key)}: {json.dumps(tags)}" for key, tags in added]
                path.write_text(before + ",\n" + ",\n".join(lines) + marker + after)
                return
    path.write_text(json.dumps(index.model_dump(), indent=2) + "\n")


def append_index(root: Path, tag: str, gram: GramTensor) -> None:
    """Record a newly written card in the index file."""
    data = _read_index(root)
    if data is None:
        gram_index(root)
        data = _read_index(root)
        assert data is not None
    data.grams.setdefault(gram_key(gram), []).append(tag)
    save_index(root, data)


def indexed_paths(root: Path) -> dict[str, Path]:
    """The card of each tag that the index states: every card but those of the members of a family."""
    members = member_tags(root)
    return {path.stem: path for path in (root / LATTICES).glob("*.md") if path.stem not in members}


def stored_gram_index(root: Path) -> dict[str, list[str]] | None:
    """Gram key -> tags, from the durable index file, or ``None`` when it does not cover the corpus.

    `gram_index` promotes a card that gained a tensor and rebuilds the file when the card set has changed, which a
    read-only check may not do: verification reports and never writes (`checks`). This reads the same file and answers
    ``None`` for a file that no longer describes the cards on disk, so the caller falls back to the cards it holds.
    """
    paths = set(indexed_paths(root))
    data = _read_index(root)
    if data is None:
        return None
    if ({tag for tags in data.grams.values() for tag in tags} | set(data.without)) != paths:
        return None
    return data.grams


def gram_index(root: Path) -> dict[str, list[str]]:
    """Gram key -> tags stating it, from the durable index file.

    The file is built once by scanning the cards. A load re-reads only the
    gram-less cards (tens of files); a card that gained a Gram tensor since
    promotes into the map. Any other change of the card set rebuilds it.
    Each lookup and each append is O(1) in the corpus.
    """
    paths = indexed_paths(root)
    data = _read_index(root)
    if data is not None and ({tag for tags in data.grams.values() for tag in tags} | set(data.without)) == set(paths):
        changed = False
        for tag in list(data.without):
            gram = _stated_gram(paths[tag])
            if gram is not None:
                data.grams.setdefault(gram_key(gram), []).append(tag)
                data.without.remove(tag)
                changed = True
        if changed:
            save_index(root, data)
        return data.grams
    grams: dict[str, list[str]] = {}
    without: list[str] = []
    for stem in sorted(paths):
        gram = _stated_gram(paths[stem])
        if gram is None:
            without.append(stem)
        else:
            grams.setdefault(gram_key(gram), []).append(stem)
    data = GramIndex(grams=grams, without=without)
    save_index(root, data)
    return grams


class Tensors:
    """Which records state a Gram tensor: the cards of an index and the members of the families."""

    def __init__(self, root: Path, grams: dict[str, list[str]]) -> None:
        self.root = root
        self.grams = grams
        self._sums = sum_families(root)

    def members(self, gram: GramTensor) -> list[tuple[Sums, Member]]:
        """The members of the families with this tensor, with or without a tag."""
        return [(sums, member) for sums in self._sums if (member := sums.of_gram(gram)) is not None]

    def tags(self, gram: GramTensor) -> list[str]:
        """The tags of the records that state `gram`."""
        named = [tag for sums, member in self.members(gram) if (tag := sums.tag(member)) is not None]
        return [*named, *self.grams.get(gram_key(gram), [])]

    def append(self, tag: str, gram: GramTensor) -> None:
        """Record a newly written card here and in the index file."""
        append_index(self.root, tag, gram)
        stated = self.grams.setdefault(gram_key(gram), [])
        if tag not in stated:
            stated.append(tag)

    def items(self) -> Iterator[tuple[str, list[str]]]:
        """The canonical string and the tags of every stated tensor, in the index first and then in the families."""
        yield from self.grams.items()
        for sums in self._sums:
            for tag in sorted(sums.tags):
                member = sums.of_tag(tag)
                assert member is not None
                yield gram_key(sums.gram(member)), [tag]

    def repeated(self) -> list[list[str]]:
        """The tags of each tensor that more than one record states."""
        stated = ((self.tags(key_gram(key)) if self._sums else tags) for key, tags in self.grams.items())
        return [tags for tags in stated if len(tags) > 1]


def tensors(root: Path) -> Tensors:
    """The tensors of the corpus, from the durable index file, which is written when it does not cover the cards."""
    return Tensors(root, gram_index(root))
