"""Reconstruct the import fixture to compare the database with the historical documents."""

from __future__ import annotations

from collections.abc import Iterator, Sequence
from functools import partial
from pathlib import Path
from typing import cast

import frontmatter
import yaml
from psycopg import Connection, sql
from latticedb import certificates, corpus, exceeded, failures, storage
from latticedb.card_serialization import catalogue_text, record_text
from latticedb.model import Yaml
from latticedb.store import documents
from latticedb.store.documents import BLOCKS
from latticedb.store.files import GROUPS, Connect, _groups, entries


def _save(path, rows):
    path.parent.mkdir(exist_ok=True)
    path.write_text(yaml.dump({key: value.model_dump() for key, value in rows.items()}, Dumper=yaml.CSafeDumper))


def _groups_of_entries(root, directory, entries):
    grouped = {}
    for name, entry in entries.items():
        grouped.setdefault(certificates.group(name.split()[0]), {})[name] = entry
    for group, rows in grouped.items():
        _save(root / directory / f"{group}.yaml", rows)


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
        _groups_of_entries(root, certificates.CERTIFICATES_DIR, documents.ledger(connection, tags))


def export(connect: Connect, notes: Path, root: Path) -> None:
    """Write the records, the certificates, the triage, the interruptions and the retired tags of the store as files under `root`.

    Every worker reads the same snapshot of the store, so the files are one state of it while other sessions write.
    """
    (root / corpus.LATTICES).mkdir(parents=True)
    with connect() as connection:
        connection.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY")
        ((snapshot,),) = connection.execute("SELECT pg_export_snapshot()")
        tags = [
            tag
            for (tag,) in connection.execute(
                "SELECT tag FROM lattice UNION SELECT tag FROM attempt ORDER BY tag"
            )
        ]
        grouped: dict[str, list[str]] = {}
        for tag in tags:
            grouped.setdefault(certificates.group(tag), []).append(tag)
        written = partial(_export_group, connect, snapshot, notes, root)
        batches = [tags] if len(tags) < 1000 else grouped.values()
        for _ in _groups(written, batches, len(tags)):
            pass
        _groups_of_entries(root, failures.DIRECTORY, documents.triage(connection, tags))
        _save(root / exceeded.EXCEEDED_FILE, documents.interruptions(connection, tags))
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
        for slug, stated in documents.group_values(connection, tags).items():
            storage.write_text(
                root / GROUPS / f"{slug}.yaml", catalogue_text(stated, "")
            )


def _statement(root: Path, tag: str) -> tuple[dict[str, str], str]:
    """Each stored field of a card and its prose.

    A field is compared with the order of the maps inside it. The order of the fields of a card and of a
    morphism is one of the writer, and an absent list or block and an empty one state the same.
    """
    document = frontmatter.load(corpus.card_path(root, tag), handler=corpus._CARD_YAML)
    stated: dict[str, str] = {}
    for key, value in corpus.front_matter(document).items():
        if key in (*BLOCKS, "certifications"):
            block = cast("dict[str, Yaml]", value)
            stated.update({f"{key}.{name}": repr(part) for name, part in block.items()})
        elif key == "morphisms" and value:
            stated[key] = repr(
                [
                    sorted(
                        (name, part) for name, part in morphism.items() if part != []
                    )
                    for morphism in cast("list[dict[str, Yaml]]", value)
                ]
            )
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
    for problems in _groups(
        partial(_group_differences, root, exported), grouped.items(), len(held)
    ):
        found += problems
    if entries(root / exceeded.EXCEEDED_FILE, exceeded.Interruptions) != entries(exported / exceeded.EXCEEDED_FILE, exceeded.Interruptions):
        found.append(exceeded.EXCEEDED_FILE)
    if entries(root / corpus.RETIRED_FILE, dict[str, str]) != entries(exported / corpus.RETIRED_FILE, dict[str, str]):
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
