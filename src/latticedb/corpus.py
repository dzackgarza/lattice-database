"""Read lattice presentations from PostgreSQL and authored catalogues from the checkout."""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import TYPE_CHECKING, NamedTuple

import psycopg
import frontmatter
import yaml
from frontmatter.default_handlers import YAMLHandler
from pydantic import TypeAdapter, ValidationError

from latticedb.card_serialization import gram_tensor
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
from latticedb.sum_family import Member, Sums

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
    """Read an authored catalogue or the document of a permanent lattice address."""
    if path.parent.name != LATTICES:
        return frontmatter.load(path, handler=_CARD_YAML)
    from latticedb.store.records import read

    with psycopg.connect() as connection:
        connection.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY")
        fields, prose = read(connection, path.parent.parent, path.stem)
    return frontmatter.Post(prose, **fields)


def write_card(path: Path, fields: dict[str, Yaml], prose: str) -> bool:
    """Update one presentation while protecting certified fields and the address."""
    from latticedb.store import documents, records

    if path.parent.name != LATTICES or fields["tag"] != path.stem:
        raise ValueError(path)
    with psycopg.connect() as connection:
        root = path.parent.parent
        before, original_prose = records.read(connection, root, path.stem)
        if before == fields and original_prose == prose:
            return False
        before = records.locked(connection, root, path.stem)
        if fields.get("gram_tensor") != before.get("gram_tensor"):
            raise ValueError("Use deduplicate to identify a presentation")
        if records.read(connection, root, path.stem)[1] != prose:
            raise ValueError("Edit the authored note directly")
        if before == fields:
            return False
        Lattice.model_validate(fields)
        documents.change(connection, before, fields)
    return True


def sum_families(root: Path) -> tuple[Sums, ...]:
    from latticedb.store import documents

    with psycopg.connect() as connection:
        return documents.sum_families(connection, root)


def sum_records(paths: Iterable[Path]) -> tuple[CatalogueEntry[SumFamily], ...]:
    """The records of the families of orthogonal sums among the files `paths` of `lattice-families/`."""
    found: list[str] = []
    records = _lattice_families(paths, found)[1]
    if found:
        raise CorpusInvalid(tuple(found))
    return records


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
    with psycopg.connect() as connection:
        if connection.execute("SELECT 1 FROM lattice WHERE tag = %s", [tag]).fetchone():
            return True
    return any(sums.of_tag(tag) is not None for sums in sum_families(root))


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
    from latticedb.store.snapshot import Snapshot

    with psycopg.connect() as connection:
        return tuple(sorted(Snapshot(connection, root).tags))


def cards(root: Path, tags: Iterable[str]) -> Corpus:
    from latticedb.store.certify import Sources

    with psycopg.connect() as connection:
        connection.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY")
        return Sources.read(connection, root).state(connection, list(tags)).loaded


def load(root: Path, chosen: Iterable[str] | None = None) -> Corpus:
    from latticedb.store.snapshot import Snapshot

    with psycopg.connect() as connection:
        snapshot = Snapshot(connection, root)
        return snapshot.load(snapshot.tags if chosen is None else chosen)


def assemble(root: Path, entries: tuple[Entry, ...], families: Families, retired: Retired, found: list[str], groups: tuple[CatalogueEntry[ArithmeticGroup], ...]) -> Corpus:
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
        groups,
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


def catalogues(root: Path, groups: tuple[CatalogueEntry[ArithmeticGroup], ...]) -> Catalogues:
    """The catalogues that the lattice pages quote, as `load` gives them."""
    found: list[str] = []
    loaded = Catalogues(
        _families(root, found),
        _geometric(root, found),
        _geometric_families(root, found),
        _catalogue(root, "lie-groups", LieGroup, found),
        groups,
    )
    if found:
        raise CorpusInvalid(tuple(found))
    return loaded


def lattices(root: Path, tags: Iterable[str]) -> tuple[Entry, ...]:
    from latticedb.store.snapshot import Snapshot

    with psycopg.connect() as connection:
        return Snapshot(connection, root).entries(tags)


class Label(NamedTuple):
    """What a page quotes of a lattice that it links to."""

    tag: str
    latex: str


def label(root: Path, tag: str) -> Label:
    from latticedb.store.snapshot import Snapshot

    with psycopg.connect() as connection:
        return Snapshot(connection, root).labels([tag])[tag]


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
    from latticedb.store.snapshot import Snapshot

    with psycopg.connect() as connection:
        return Snapshot(connection, root).sources


def retired_tags(root: Path) -> Retired:
    from latticedb.store.snapshot import Snapshot

    with psycopg.connect() as connection:
        return Snapshot(connection, root).retired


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
    from latticedb.store import documents, records

    with psycopg.connect() as connection:
        return records.next_tag(connection, documents.sum_families(connection, root))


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


def gram_key(gram: GramTensor) -> str:
    """The canonical string of a Gram tensor: each component as `n` or `p/q`."""
    return ";".join(",".join(str(value) for value in row) for row in gram)


def key_gram(key: str) -> GramTensor:
    """The Gram tensor of a canonical string."""
    return tuple(tuple(Fraction(value) for value in row.split(",")) for row in key.split(";"))


class Tensors:
    """Indexed ordered tensors together with the generators of family members."""

    def __init__(self, root: Path) -> None:
        self._sums = sum_families(root)

    def members(self, gram: GramTensor) -> list[tuple[Sums, Member]]:
        return [(sums, member) for sums in self._sums if (member := sums.of_gram(gram)) is not None]

    def tags(self, gram: GramTensor) -> list[str]:
        from latticedb.store.records import owner

        with psycopg.connect() as connection:
            tag = owner(connection, self._sums, gram)
        return [tag] if tag else []

    def items(self) -> Iterator[tuple[str, list[str]]]:
        from latticedb.store.values import matrix_rows

        with psycopg.connect() as connection, connection.cursor(name="tensors") as cursor:
            cursor.execute("SELECT tag, gram FROM lattice WHERE gram IS NOT NULL ORDER BY tag")
            for tag, data in cursor:
                yield gram_key(gram_tensor(matrix_rows(data))), [tag]
        for sums in self._sums:
            with psycopg.connect() as connection:
                existing = {tag for (tag,) in connection.execute("SELECT tag FROM lattice WHERE gram IS NOT NULL")}
            for tag in sorted(sums.tags - existing):
                member = sums.of_tag(tag)
                assert member is not None
                yield gram_key(sums.gram(member)), [tag]

    def repeated(self) -> list[list[str]]:
        from latticedb.store.values import matrix_rows

        found = []
        with psycopg.connect() as connection, connection.cursor(name="collisions") as cursor:
            cursor.execute("SELECT tag, gram FROM lattice WHERE gram IS NOT NULL ORDER BY tag")
            for tag, data in cursor:
                for sums, member in self.members(gram_tensor(matrix_rows(data))):
                    if (other := sums.tag(member)) is not None and other != tag:
                        found.append(sorted([tag, other]))
        return found


def tensors(root: Path) -> Tensors:
    return Tensors(root)
