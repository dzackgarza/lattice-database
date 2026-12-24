"""Import a corpus of files into an empty store, and export the store as the same files.

One transaction holds the whole import, so an import that stops leaves the store empty and can run again.
The import reads the YAML text itself: it refuses a key that a mapping states twice, two records with one
ordered tensor, a computation that two entries certify or that stands in the wrong file, a citation that no
certificate matches, and a link to a tag that has no record. It names every problem and then stores nothing.

Prose of a person leaves the card for `notes/<TAG>.md`. The sentences in which a generator names the source
of a tensor go into the store.
"""

from __future__ import annotations

import re
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, field
from functools import partial
from hashlib import sha256
from pathlib import Path
from typing import cast

import yaml
from psycopg import Connection, sql
from pydantic import TypeAdapter, ValidationError
from yaml.constructor import ConstructorError

from latticedb import certificates, corpus, exceeded, failures, storage
from latticedb.card_serialization import catalogue_text, gram_tensor, record_text
from latticedb.model import Yaml
from latticedb.store import documents, values

NOTES = "notes"
GROUPS = "arithmetic-groups"

Connect = Callable[[], Connection]
"""Opens a session on the store. Worker processes receive it, so `pickle` must know it by name."""

_BLOCKS = (
    "form",
    "integral",
    "automorphisms",
    "definite",
    "indefinite",
    "root_span",
    "root_sublattice",
    "hyperbolic",
)
_FIELDS = (
    "signature",
    "determinant",
    "definiteness",
    "dual_gram_tensor",
    "orthogonal_group",
    "arithmetic_groups",
)
_GENERATED = re.compile(
    r"Source entry `[^`]+` gives this Gram tensor\."
    r"|The Gram tensor is the integral bilinear form of (the quadratic form at line|form) [^\n]+\."
    r"|The selected Gram tensor is obtained by [^\n]+\."
    r"|Catalogue of Lattices archive entry `[^`]+` names `[^\n]+`\."
    r"|Row \d+ of `sources/jagy_kaplansky_schiemann/regular_ternaries\.txt` gives the coefficients [^\n]+\."
)
"""One paragraph in which a generator names the source of a tensor."""

type Row = tuple[object, ...]


class Refused(Exception):
    """The files state something that the store does not admit."""

    def __init__(self, problems: Sequence[str]) -> None:
        super().__init__("\n".join(problems))
        self.problems = tuple(problems)


class _Unique(yaml.CSafeLoader):
    """The safe loader of LibYAML, which refuses a key that a mapping states twice."""

    def construct_mapping(self, node: yaml.MappingNode, deep: bool = False) -> dict:
        held = set()
        for key_node, _ in node.value:
            key = self.construct_object(key_node, deep=True)
            if key in held:
                raise ConstructorError(
                    "while constructing a mapping",
                    node.start_mark,
                    f"found the key {key!r} twice",
                    key_node.start_mark,
                )
            held.add(key)
        return super().construct_mapping(node, deep=deep)


def read_yaml(path: Path, text: str) -> dict[str, Yaml]:
    """The mapping that a YAML text of the file `path` states."""
    try:
        return cast("dict[str, Yaml]", yaml.load(text, Loader=_Unique) or {})
    except yaml.YAMLError as error:
        raise Refused([f"{path}: {error}"]) from error


def entries[T](path: Path, kind: type[T]) -> T:
    """The entries of a ledger file, in the form of its model."""
    held = read_yaml(path, path.read_text())
    try:
        return TypeAdapter(kind).validate_python(held)
    except ValidationError as error:
        raise Refused(
            [
                f"{path}: {'.'.join(map(str, problem['loc']))}: {problem['msg']}"
                for problem in error.errors()
            ]
        ) from error


def _document(path: Path) -> tuple[dict[str, Yaml], str]:
    _, front, prose = path.read_text().split("---\n", 2)
    return read_yaml(path, front), prose.strip()


@dataclass
class Bucket:
    """The rows of the records whose tags fall in one group of `certificates.group`."""

    problems: list[str] = field(default_factory=list)
    lattices: list[Row] = field(default_factory=list)
    results: list[Row] = field(default_factory=list)
    relations: list[Row] = field(default_factory=list)
    references: list[Row] = field(default_factory=list)
    morphisms: list[Row] = field(default_factory=list)
    computations: list[Row] = field(default_factory=list)
    attempts: list[Row] = field(default_factory=list)
    keys: dict[bytes, str] = field(default_factory=dict)


def _is_generated(prose: str) -> bool:
    return all(_GENERATED.fullmatch(paragraph) for paragraph in prose.split("\n\n"))


def _certified(root: Path, group: str, bucket: Bucket) -> dict[str, tuple[bytes, str]]:
    path = root / certificates.CERTIFICATES_DIR / f"{group}.yaml"
    if not path.exists():
        return {}
    held = entries(path, certificates.Certificates)
    bucket.problems += [
        f"{path}: {name} belongs to the group {certificates.group(name.split(' ', 1)[0])}"
        for name in held
        if certificates.group(name.split(" ", 1)[0]) != group
    ]
    return {
        name: (bytes.fromhex(certificate.hash), certificate.by)
        for name, certificate in held.items()
    }


def _triaged(root: Path, group: str, bucket: Bucket) -> None:
    path = root / failures.DIRECTORY / f"{group}.yaml"
    if not path.exists():
        return
    for computation, entry in entries(path, failures.Failures).items():
        tag, name = computation.split(" ", 1)
        if certificates.group(tag) != group:
            bucket.problems.append(
                f"{path}: {computation} belongs to the group {certificates.group(tag)}"
            )
        bucket.computations.append((tag, name, entry.disposition, entry.notes))
        for attempt in entry.attempts:
            bucket.attempts.append((
                tag, name, bytes.fromhex(attempt.hash), attempt.seconds, False, None, None, None,
                values.matrix_bytes(attempt.gram_tensor), attempt.reason, attempt.stderr, attempt.recorded_at,
                attempt.run_url, attempt.database_revision, attempt.research_revision,
            ))  # fmt: skip


def _record(
    path: Path,
    held: Mapping[str, tuple[bytes, str]],
    stated: Mapping[str, Yaml],
    bucket: Bucket,
) -> tuple[str, str] | None:
    """Add the rows of one card and return its tag and its hand-written prose, where it has any."""
    card, prose = _document(path)
    tag = path.stem
    if card.get("tag") != tag:
        bucket.problems.append(f"{path}: the card states the tag {card.get('tag')}")
    gram = card.pop("gram_tensor", None)
    key = (
        None
        if gram is None
        else sha256(corpus.gram_key(gram_tensor(gram)).encode()).digest()
    )
    if key is not None:
        if key in bucket.keys:
            bucket.problems.append(
                f"{path}: {bucket.keys[key]} states the same ordered Gram tensor"
            )
        bucket.keys[key] = tag
    generated = prose != "" and _is_generated(prose)
    bucket.lattices.append((
        card.pop("tag", tag), card.pop("name"), card.pop("latex"), card.pop("aliases", []), card.pop("families", []), card.pop("rank", None),
        None if gram is None else values.matrix_bytes(gram), key, prose if generated else None,
    ))  # fmt: skip
    for position, link in enumerate(
        cast("list[dict[str, str]]", card.pop("related", []))
    ):
        bucket.relations.append((tag, position, link["tag"], link["relation"]))
    for position, source in enumerate(
        cast("list[dict[str, str]]", card.pop("references", []))
    ):
        bucket.references.append((tag, position, source["citation"], source.get("url")))
    for position, morphism in enumerate(
        cast("list[dict[str, Yaml]]", card.pop("morphisms", []))
    ):
        bucket.morphisms.append((
            tag, position, morphism.pop("target"), morphism.pop("name"), morphism.pop("description", None), values.matrix_bytes(morphism.pop("matrix")),
            morphism.pop("scale", None), morphism.pop("row_subdivisions", []), morphism.pop("column_subdivisions", []),
        ))  # fmt: skip
        if morphism:
            bucket.problems.append(
                f"{path}: morphism {position} states {sorted(morphism)}, which has no column"
            )
    cited = cast("dict[str, str]", card.pop("certifications", {}))
    results: dict[str, Yaml] = {
        name: card.pop(name) for name in _FIELDS if name in card
    }
    for block in _BLOCKS:
        results.update(
            {
                f"{block}.{name}": value
                for name, value in cast("dict[str, Yaml]", card.pop(block, {})).items()
            }
        )
    results.update(
        {
            name.split(" ", 1)[1]: value
            for name, value in stated.items()
            if name.split(" ", 1)[0] == tag
        }
    )
    if card:
        bucket.problems.append(f"{path}: {sorted(card)} has no column")
    for name in cited.keys() | results.keys():
        digest, provenance = held.get(f"{tag} {name}", (None, None))
        if cited.get(name) != (None if digest is None else digest.hex()):
            bucket.problems.append(
                f"{path}: the citation of {name} and its certificate differ"
            )
        content, matrices = (
            values.pack(results[name]) if name in results else (None, None)
        )
        bucket.results.append((tag, name, content, matrices, digest, provenance))
    return None if generated or not prose else (tag, prose)


def _bucket(
    root: Path, stated: Mapping[str, Yaml], chosen: tuple[str, Sequence[Path]]
) -> tuple[Bucket, dict[str, str]]:
    group, paths = chosen
    bucket, notes = Bucket(), {}
    try:
        held = _certified(root, group, bucket)
        _triaged(root, group, bucket)
    except Refused as error:
        bucket.problems += error.problems
        return bucket, notes
    refused = set()
    for path in paths:
        try:
            note = _record(path, held, stated, bucket)
        except Refused as error:
            bucket.problems += error.problems
            refused.add(path.stem)
            continue
        if note is not None:
            notes[note[0]] = note[1]
    tags = {path.stem for path in paths}
    names = {
        f"{tag} {name}"
        for tag, name, _, _, digest, _ in bucket.results
        if digest is not None
    }
    bucket.problems += [
        f"{certificates.CERTIFICATES_DIR}/{group}.yaml: no card cites {name}"
        for name in held.keys() - names
        if name.split(" ", 1)[0] not in refused
    ]
    bucket.problems += [
        f"{failures.DIRECTORY}/{group}.yaml: {row[0]} {row[1]} has no card"
        for row in bucket.computations
        if row[0] not in tags
    ]
    return bucket, notes


class _Names:
    """The identifiers of texts that a table holds once."""

    def __init__(self, connection: Connection, table: str, column: str) -> None:
        self._connection, self._insert, self._held = (
            connection,
            f"INSERT INTO {table} ({column}) VALUES (%s) RETURNING id",
            {},
        )

    def __getitem__(self, text: str) -> int:
        if text not in self._held:
            found = self._connection.execute(self._insert, [text]).fetchone()
            assert found is not None
            self._held[text] = found[0]
        return self._held[text]


def _copy(
    connection: Connection, table: str, columns: str, rows: Iterable[Row]
) -> None:
    with connection.cursor().copy(f"COPY {table} ({columns}) FROM STDIN") as copy:
        for row in rows:
            copy.write_row(row)


ATTEMPT = "tag, field, input, seconds, lost, killed_by, peak_bytes, limit_bytes, gram, reason, trace, recorded_at, run_url, database_revision, research_revision"


def _group_statements(root: Path) -> dict[str, Yaml]:
    """The certified values that the records of arithmetic subgroups state, by the name of their computation."""
    held: dict[str, Yaml] = {}
    for path in sorted((root / GROUPS).glob("*.md")):
        record, _ = _document(path)
        cited = (root / corpus.LATTICES / f"{record['lattice']}.md").read_text()
        for name, value in cast("dict[str, Yaml]", record["data"]).items():
            computation = f"{documents.GROUP}{path.stem}.{name}"
            if f"\n  {computation}: " in cited:
                held[f"{record['lattice']} {computation}"] = value
    return held


def load(connection: Connection, root: Path) -> dict[str, str]:
    """Import the corpus at `root` into the empty store, and return the prose of persons by tag."""
    grouped: dict[str, list[Path]] = {}
    for path in sorted((root / corpus.LATTICES).glob("*.md")):
        grouped.setdefault(certificates.group(path.stem), []).append(path)
    for directory in (certificates.CERTIFICATES_DIR, failures.DIRECTORY):
        for path in (root / directory).glob("*.yaml"):
            grouped.setdefault(path.stem, [])
    families = corpus.sum_families(root)
    stated = _group_statements(root)
    interrupted = entries(root / exceeded.EXCEEDED_FILE, exceeded.Interruptions)
    retired = entries(root / corpus.RETIRED_FILE, dict[str, str])
    problems: list[str] = []
    notes: dict[str, str] = {}
    keys: dict[bytes, str] = {}
    linked: dict[str, str] = {}
    with connection.transaction(), ProcessPoolExecutor() as workers:
        fields, provenance = (
            _Names(connection, "field", "name"),
            _Names(connection, "provenance", "statement"),
        )
        traces = _Names(connection, "trace", "content")
        for bucket, prose in workers.map(
            partial(_bucket, root, stated), sorted(grouped.items())
        ):
            problems += bucket.problems
            problems += [
                f"{tag} and {keys[key]} state the same ordered Gram tensor"
                for key, tag in bucket.keys.items()
                if key in keys
            ]
            keys.update(bucket.keys)
            notes.update(prose)
            linked.update(
                {
                    str(row[2]): str(row[0])
                    for row in (*bucket.relations, *bucket.morphisms)
                }
            )
            if problems:
                continue
            results = [
                (
                    tag,
                    fields[name],
                    content,
                    matrices,
                    digest,
                    None if by is None else provenance[by],
                )
                for tag, name, content, matrices, digest, by in bucket.results
            ]
            computations = [
                (tag, fields[name], disposition, held)
                for tag, name, disposition, held in bucket.computations
            ]
            attempts = [
                (row[0], fields[row[1]], *row[2:10], traces[row[10]], *row[11:])
                for row in bucket.attempts
            ]
            _copy(
                connection,
                "lattice",
                "tag, name, latex, aliases, families, rank, gram, gram_digest, origin",
                bucket.lattices,
            )
            _copy(
                connection,
                "result",
                "tag, field, content, matrices, digest, provenance",
                results,
            )
            _copy(
                connection,
                "relation",
                "tag, position, related, sentence",
                bucket.relations,
            )
            _copy(
                connection,
                "reference",
                "tag, position, citation, url",
                bucket.references,
            )
            _copy(
                connection,
                "morphism",
                "source, position, target, name, description, matrix, scale, row_subdivisions, column_subdivisions",
                bucket.morphisms,
            )
            _copy(
                connection,
                "computation",
                "tag, field, disposition, notes",
                computations,
            )
            _copy(connection, "attempt", ATTEMPT, attempts)
        tags = set(keys.values()) | {
            path.stem for paths in grouped.values() for path in paths
        }
        members = frozenset().union(*(sums.tags for sums in families))
        problems += [
            f"{tag} links to {target}, which has no record"
            for target, tag in linked.items()
            if target not in tags and target not in members
        ]
        problems += [
            f"{corpus.RETIRED_FILE}: {tag} has a record"
            for tag in retired
            if tag in tags or tag in members
        ]
        problems += [
            f"{exceeded.EXCEEDED_FILE}: {name} has no card"
            for name in interrupted
            if name.split(" ", 1)[0] not in tags
        ]
        if problems:
            raise Refused(sorted(problems))
        _copy(
            connection,
            "retired",
            "tag, reason, replaced_by",
            (
                (tag, *([*entry.rsplit(corpus.STATED_BY, 1), None][:2]))
                for tag, entry in retired.items()
            ),
        )
        for name, entry in interrupted.items():
            tag, step = name.split(" ", 1)
            row = (
                tag,
                fields[step],
                bytes.fromhex(entry.hash),
                entry.seconds,
                entry.lost,
                entry.killed_by,
                entry.peak_bytes,
                entry.limit_bytes,
            )
            connection.execute(
                "INSERT INTO attempt (tag, field, input, seconds, lost, killed_by, peak_bytes, limit_bytes) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
                row,
            )
    return notes


def write_notes(root: Path, notes: Mapping[str, str]) -> None:
    """Write the prose of persons beside the code."""
    (root / NOTES).mkdir(exist_ok=True)
    for tag, prose in notes.items():
        storage.write_text(root / NOTES / f"{tag}.md", prose + "\n")


def card_texts(
    connection: Connection, notes: Path, tags: Sequence[str]
) -> Iterator[tuple[str, str]]:
    """The text of the card of each tag, with the prose of `notes`."""
    origins = documents.origins(connection, tags)
    for tag, card in documents.cards(connection, tags).items():
        note = notes / f"{tag}.md"
        yield (
            tag,
            record_text(
                card,
                note.read_text().removesuffix("\n")
                if note.exists()
                else origins.get(tag, ""),
            ),
        )


def _export_group(
    connect: Connect, snapshot: str, notes: Path, root: Path, tags: Sequence[str]
) -> None:
    with connect() as connection:
        connection.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY")
        connection.execute(
            sql.SQL("SET TRANSACTION SNAPSHOT {}").format(sql.Literal(snapshot))
        )
        for tag, text in card_texts(connection, notes, tags):
            corpus.card_path(root, tag).write_text(text)
        certificates.save(root, documents.ledger(connection, tags), tags)


def export(connect: Connect, notes: Path, root: Path) -> None:
    """Write the records, the certificates, the triage, the interruptions and the retired tags of the store as files under `root`.

    Every worker reads the same snapshot of the store, so the files are one state of it while other sessions write.
    """
    (root / corpus.LATTICES).mkdir(parents=True)
    with connect() as connection, ProcessPoolExecutor() as workers:
        connection.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY")
        ((snapshot,),) = connection.execute("SELECT pg_export_snapshot()")
        grouped: dict[str, list[str]] = {}
        for (tag,) in connection.execute("SELECT tag FROM lattice ORDER BY tag"):
            grouped.setdefault(certificates.group(tag), []).append(tag)
        written = partial(_export_group, connect, snapshot, notes, root)
        for _ in workers.map(written, grouped.values()):
            pass
        failures.save(root, documents.triage(connection))
        exceeded.save(root, documents.interruptions(connection))
        gone = {
            tag: reason if kept is None else f"{reason}{corpus.STATED_BY}{kept}"
            for tag, reason, kept in connection.execute(
                "SELECT * FROM retired ORDER BY tag"
            )
        }
        storage.write_text(
            root / corpus.RETIRED_FILE,
            yaml.dump(
                gone,
                Dumper=yaml.CSafeDumper,
                allow_unicode=True,
                sort_keys=True,
                width=100000,
            ),
        )
        (root / GROUPS).mkdir()
        for slug, stated in documents.group_values(connection).items():
            storage.write_text(
                root / GROUPS / f"{slug}.yaml", catalogue_text(stated, "")
            )


def _statement(root: Path, tag: str) -> tuple[dict[str, str], str]:
    """Each stored field of a card and its prose.

    A field is compared with the order of the maps inside it. The order of the fields is one of the writer,
    and an absent list or block and an empty one state the same.
    """
    document = corpus.read_card(corpus.card_path(root, tag))
    stated: dict[str, str] = {}
    for key, value in corpus.front_matter(document).items():
        if key in (*_BLOCKS, "certifications"):
            block = cast("dict[str, Yaml]", value)
            stated.update({f"{key}.{name}": repr(part) for name, part in block.items()})
        elif value != []:
            stated[key] = repr(value)
    return stated, document.content


def _group_differences(
    root: Path, exported: Path, chosen: tuple[str, Sequence[str]]
) -> list[str]:
    group, tags = chosen
    found = [
        f"{corpus.LATTICES}/{tag}.md"
        for tag in tags
        if _statement(root, tag) != _statement(exported, tag)
    ]
    for directory, schema in (
        (certificates.CERTIFICATES_DIR, certificates.Certificates),
        (failures.DIRECTORY, failures.Failures),
    ):
        held, other = (
            entries(place / directory / f"{group}.yaml", schema)
            if (place / directory / f"{group}.yaml").exists()
            else {}
            for place in (root, exported)
        )
        found += [
            f"{directory}/{group}.yaml: {name}"
            for name in held.keys() | other.keys()
            if held.get(name) != other.get(name)
        ]
    return found


def differences(root: Path, exported: Path) -> list[str]:
    """Every record and every entry of a ledger that the files under `root` and those of an export state differently."""
    grouped: dict[str, list[str]] = {f"{number:02x}": [] for number in range(256)}
    held, other = (
        {path.stem for path in (place / corpus.LATTICES).glob("*.md")}
        for place in (root, exported)
    )
    found = [f"{corpus.LATTICES}/{tag}.md" for tag in held ^ other]
    for tag in held & other:
        grouped[certificates.group(tag)].append(tag)
    with ProcessPoolExecutor() as workers:
        for problems in workers.map(
            partial(_group_differences, root, exported), grouped.items()
        ):
            found += problems
    if exceeded.load(root) != exceeded.load(exported):
        found.append(exceeded.EXCEEDED_FILE)
    if corpus.retired_tags(root) != corpus.retired_tags(exported):
        found.append(corpus.RETIRED_FILE)
    for path in sorted((exported / GROUPS).glob("*.yaml")):
        stated = corpus.front_matter(
            corpus.read_card(root / GROUPS / f"{path.stem}.md")
        )
        data = cast("dict[str, Yaml]", stated["data"])
        exact = corpus.front_matter(corpus.read_card(path))
        found += [
            f"{GROUPS}/{path.stem}.md: {name}"
            for name, value in exact.items()
            if data.get(name) != value
        ]
    return sorted(found)
