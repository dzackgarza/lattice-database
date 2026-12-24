"""The corpus: every `lattices/<TAG>.md` and the families of `families.yaml`, read as one database.

A file is YAML front matter, which holds the record of one lattice, and then
prose in Markdown. `load` reads the stored values and checks only that each
file has the shape of its schema. The references between records, families,
retired tags, catalogues and file names are checked by the read-only
verification in `latticedb.checks`, never while reading.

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
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING, NamedTuple

import frontmatter
import yaml
from frontmatter.default_handlers import YAMLHandler
from pydantic import BaseModel, ConfigDict, TypeAdapter, ValidationError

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
    ToricVariety,
)
from latticedb.geometric import GeometricFamily, GeometricObject
from latticedb.model import Family, GramTensor, Lattice, Tag, Yaml

if TYPE_CHECKING:
    from latticedb.graphs import WeightedGraph

_CARD_METADATA = TypeAdapter(dict[str, Yaml])
_LABEL = TypeAdapter(dict[str, str])


class _CardYaml(YAMLHandler):
    """Parse card YAML with LibYAML's safe constructor."""

    def load(self, fm: str, **kwargs: object) -> dict[str, Yaml]:
        return _CARD_METADATA.validate_python(yaml.load(fm, Loader=yaml.CSafeLoader))


_CARD_YAML = _CardYaml()


def read_card(path: Path) -> frontmatter.Post:
    """Read a stored card using the native safe YAML parser."""
    return frontmatter.load(path, handler=_CARD_YAML)


TAG_ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def front_matter(document: frontmatter.Post) -> dict[str, Yaml]:
    """The YAML mapping at the head of a record file, validated as YAML data."""
    return TypeAdapter(dict[str, Yaml]).validate_python(document.metadata)


Families = dict[Family, str]
"""Each family that a record may name, with one line of its meaning."""

FAMILIES_FILE = "families.yaml"

Retired = dict[Tag, str]
"""Each tag that no record may take again, with the lattice that was there and why it is not a record."""

RETIRED_FILE = "retired-tags.yaml"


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


def _lattices(paths: Iterable[Path], found: list[str]) -> tuple[Entry, ...]:
    """Every record of `paths` that has the shape of `Lattice`."""
    entries: list[Entry] = []
    for path in paths:
        document = read_card(path)
        try:
            entries.append(Entry(Lattice.model_validate(document.metadata), document.content, path))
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
    """Every stored tag, in order, without reading a card: a certification shard selects its own."""
    return tuple(path.stem for path in sorted((root / "lattices").glob("*.md")))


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
    entries: list[Entry] = []
    found: list[str] = []
    named = set(tags)
    for tag in sorted(named):
        path = root / "lattices" / f"{tag}.md"
        if not path.is_file():
            found.append(f"{path}: no card for the requested tag {tag}")
            continue
        document = read_card(path)
        try:
            entries.append(Entry(Lattice.model_validate(document.metadata), document.content, path))
        except ValidationError as error:
            found.extend(_record_problems(path, error))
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
    return Corpus(tuple(entries), {}, {}, *(empty for _ in range(12)), tuple(groups))


def load(root: Path, tags: Iterable[str] | None = None) -> Corpus:
    """The families, the retired tags, every entry of `root/lattices` in tag order, and every catalogue record.

    `tags` reads only those lattice cards and leaves the catalogues, the families and the retired tags whole, so that
    a shard of `latticedb verify` costs the cards it checks rather than the corpus (#6). It is the caller's business
    to read every card those cards and those catalogues name: a card that is absent is a reference problem, and
    `checks.shard_closure` is the closure that makes one shard's read closed under naming.

    Raises `CorpusInvalid` with all problems when a file does not have the shape of its schema.
    """
    from latticedb.graphs import WeightedGraph

    found: list[str] = []
    families = _families(root, found)
    retired: Retired = {}
    retired_path = root / RETIRED_FILE
    try:
        retired = TypeAdapter(Retired).validate_python(yaml.safe_load(retired_path.read_text()) or {})
    except ValidationError as error:
        found.extend(_record_problems(retired_path, error))
    directory = root / "lattices"
    paths = sorted(directory.glob("*.md"))
    if tags is not None:
        chosen = frozenset(tags)
        paths = [path for path in paths if path.stem in chosen]
        if sorted(chosen - {path.stem for path in paths}):
            found.append(f"{directory}: no card of {sorted(chosen - {path.stem for path in paths})}")
    elif not paths:
        found.append(f"{directory}: no records")
    entries = _lattices(paths, found)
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
        _catalogue(root, "lattice-families", LatticeFamily, found),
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
    entries = _lattices((root / "lattices" / f"{tag}.md" for tag in sorted(set(tags))), found)
    if found:
        raise CorpusInvalid(tuple(found))
    return entries


_MORPHISMS = re.compile(r"^morphisms:\n((?:[ -].*\n)+)", re.MULTILINE)
_MORPHISM_TARGET = re.compile(r"^(?:- |  )target: *[\"']?([0-9A-Z]+)", re.MULTILINE)


def stated_targets(path: Path) -> tuple[str, ...]:
    """The codomain of each morphism of a card, read as text, as `_stated_gram` reads the Gram tensor."""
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
    stated = _LATEX.search((root / "lattices" / f"{tag}.md").read_text())
    assert stated is not None, f"lattices/{tag}.md: no `latex`"
    return Label(tag, _LABEL.validate_python(yaml.load(stated.group(), Loader=yaml.CSafeLoader))["latex"])


def morphism_sources(root: Path) -> dict[str, tuple[str, ...]]:
    """Tag -> the tags of the other cards that store a morphism to it, in tag order."""
    sources: dict[str, dict[str, None]] = {}
    for tag in tags(root):
        for target in stated_targets(root / "lattices" / f"{tag}.md"):
            if target != tag:
                sources.setdefault(target, {})[tag] = None
    return {target: tuple(found) for target, found in sources.items()}


def next_tag(root: Path) -> str:
    """The tag after the greatest card filename or retired tag."""
    tags = [path.stem for path in (root / "lattices").glob("*.md")]
    retired = yaml.safe_load((root / RETIRED_FILE).read_text()) or {}
    value = max((int(tag, len(TAG_ALPHABET)) for tag in (*tags, *retired)), default=0) + 1
    digits = []
    while value:
        value, digit = divmod(value, len(TAG_ALPHABET))
        digits.append(TAG_ALPHABET[digit])
    return "".join(reversed(digits)).zfill(4)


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
    from latticedb import records

    rows: list[Yaml] = []
    started = False
    with path.open() as handle:
        for line in handle:
            if not started:
                if _GRAM_HEAD.match(line):
                    started = True
                continue
            match = _GRAM_ROW.match(line)
            if match is None:
                break
            tokens = _GRAM_TOKEN.findall(match.group(1))
            covered = "".join(first or second for first, second in tokens)
            if covered != re.sub(r"[\s,]", "", match.group(1)) or not tokens:
                value = TypeAdapter(Yaml).validate_python(read_card(path).metadata.get("gram_tensor"))
                return records.gram_tensor(value)
            rows.append([int(token) if "/" not in token else token for token in (first or second for first, second in tokens)])
    if not started or not rows or any(not isinstance(row, list) or len(row) != len(rows) for row in rows):
        return None
    return records.gram_tensor(rows)


GRAM_INDEX_FILE = "gram-index.json"
"""Each Gram tensor stated by a card, keyed canonically, with the tags stating it."""


def gram_key(gram: GramTensor) -> str:
    """The canonical string of a Gram tensor: each component as `n` or `p/q`."""
    return ";".join(",".join(str(value) for value in row) for row in gram)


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


def stored_gram_index(root: Path) -> dict[str, list[str]] | None:
    """Gram key -> tags, from the durable index file, or ``None`` when it does not cover the corpus.

    `gram_index` promotes a card that gained a tensor and rebuilds the file when the card set has changed, which a
    read-only check may not do: verification reports and never writes (`checks`). This reads the same file and answers
    ``None`` for a file that no longer describes the cards on disk, so the caller falls back to the cards it holds.
    """
    paths = {path.stem for path in (root / "lattices").glob("*.md")}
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
    paths = {path.stem: path for path in (root / "lattices").glob("*.md")}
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
