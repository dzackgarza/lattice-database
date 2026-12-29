"""Records, certificates and attempts of the corpus are the same after an import into the store and an export (#52)."""

import multiprocessing
import signal
import time
from pathlib import Path
from shutil import copytree

import psycopg
import pytest
from psycopg import Connection
from psycopg.conninfo import make_conninfo
import reference_export
from selected_corpus import CHOSEN, MEMBER, sessions

from latticedb import certificates, corpus
from latticedb.store import documents, files

TABLES = (
    "lattice",
    "result",
    "relation",
    "reference",
    "morphism",
    "retired",
    "computation",
    "attempt",
)


def contents(connection: Connection) -> dict[str, int]:
    return {
        table: connection.execute(f"SELECT count(*) FROM {table}").fetchone()[0]
        for table in TABLES
    }


def cards(root: Path) -> list[str]:
    return sorted(path.stem for path in (root / corpus.LATTICES).glob("*.md"))


def test_every_chosen_record_is_the_same_after_an_import_and_an_export(
    store: Connection, selection: Path, tmp_path: Path
) -> None:
    notes = files.load(store, selection)
    store.commit()
    files.write_notes(tmp_path, notes)
    exported = tmp_path / "export"
    reference_export.export(sessions(store), tmp_path / files.NOTES, exported)
    assert reference_export.differences(selection, exported) == []
    tags = cards(selection)
    assert cards(exported) == tags
    assert {"0012", "0016"} <= notes.keys()
    assert not notes.keys() & documents.origins(store, tags).keys()
    assert MEMBER not in tags
    linked = store.execute(
        "SELECT 'relation', tag FROM relation WHERE related = %(tag)s UNION ALL SELECT 'morphism', source FROM morphism WHERE target = %(tag)s",
        {"tag": MEMBER},
    )
    assert linked.fetchall() == [("relation", "0012"), ("morphism", "0012")]


def test_each_kind_of_difference_is_named(
    store: Connection, selection: Path, tmp_path: Path
) -> None:
    files.write_notes(tmp_path, files.load(store, selection))
    store.commit()
    exported = tmp_path / "export"
    reference_export.export(sessions(store), tmp_path / files.NOTES, exported)
    group = certificates.group("0012")
    path = corpus.card_path(exported, "0011")
    assert "morphisms:" not in path.read_text()
    path.write_text(path.read_text().replace("---\n", "---\nmorphisms: []\n", 1))
    assert reference_export._statement(selection, "0011") == reference_export._statement(exported, "0011")
    changes = {
        "lattices/0012.md": ("\nrank: 2\n", "\nrank: 3\n"),
        f"certificates/{group}.yaml": ("0012 derive:", "0012 derived:"),
        "exceeded.yaml": ("seconds: ", "seconds: 1"),
        "retired-tags.yaml": ("6JRX:", "ZZZZ:"),
    }
    for file, (old, new) in changes.items():
        text = (exported / file).read_text()
        assert old in text
        (exported / file).write_text(text.replace(old, new, 1))
    corpus.card_path(exported, "0110").unlink()
    assert reference_export.differences(selection, exported) == [
        f"certificates/{group}.yaml: 0012 derive",
        f"certificates/{group}.yaml: 0012 derived",
        "exceeded.yaml",
        "lattices/0012.md",
        "lattices/0110.md",
        "retired-tags.yaml",
    ]


def test_the_values_of_an_arithmetic_subgroup_are_results_of_its_lattice(
    store: Connection, selection: Path
) -> None:
    files.load(store, selection)
    held = documents.group_values(store, CHOSEN)
    assert held
    for slug, values in held.items():
        record = corpus.front_matter(
            corpus.read_card(selection / files.GROUPS / f"{slug}.md")
        )
        assert {name: record["data"][name] for name in values} == values


@pytest.mark.parametrize(
    ("file", "change", "problem"),
    [
        (
            "lattices/0012.md",
            lambda text: text.replace("\nname: ", "\nname: A2\nname: ", 1),
            "found the key 'name' twice",
        ),
        (
            "lattices/0012.md",
            lambda text: text.replace(
                "integral.modular_scale: 2", "integral.modular_scale: 3", 1
            ),
            "0012.md: the citation of integral.modular_scale and its certificate differ",
        ),
        (
            "lattices/0026.md",
            lambda text: text.replace(
                "\nrelated: []\n", "\nrelated: [{tag: ZZZZZZ, relation: none}]\n", 1
            ),
            "0026 links to ZZZZZZ, which has no record",
        ),
        (
            "lattices/ZZZZ.md",
            lambda text: text.replace("tag: '0110'", "tag: ZZZZ"),
            "state the same ordered Gram tensor",
        ),
        (
            "certificates/00.yaml",
            lambda text: (
                text + "0012 integral.scale:\n  hash: " + 64 * "a" + "\n  by: none\n"
            ),
            "0012 integral.scale belongs to the group",
        ),
    ],
    ids=[
        "a duplicate key",
        "a citation with another digest",
        "a link to no record",
        "a second record with one tensor",
        "a certificate in the wrong file",
    ],
)
def test_a_contradiction_is_refused_by_name_and_nothing_is_stored(
    store: Connection, selection: Path, tmp_path: Path, file: str, change, problem: str
) -> None:
    root = tmp_path / "changed"
    copytree(selection, root)
    path = root / file
    if file == "lattices/ZZZZ.md":
        path.write_text(corpus.card_path(selection, "0110").read_text())
    before = path.read_text() if path.exists() else ""
    path.write_text(change(before))
    assert path.read_text() != before
    with pytest.raises(files.Refused, match=problem):
        files.load(store, root)
    assert set(contents(store).values()) == {0}


def _import(server: str, root: Path) -> None:
    with psycopg.connect(server) as connection:
        files.load(connection, root)


def test_an_import_that_is_killed_leaves_nothing_and_runs_again(
    store: Connection, selection: Path
) -> None:
    """The lock of another session holds the import just before its last table, when it is killed."""
    server = make_conninfo(**store.info.get_parameters(), password=store.info.password)
    process = multiprocessing.get_context("spawn").Process(
        target=_import, args=(server, selection)
    )
    with psycopg.connect(server) as blocker:
        blocker.execute("LOCK TABLE retired")
        process.start()
        while not blocker.execute(
            "SELECT count(*) FROM pg_locks WHERE NOT granted AND relation = 'retired'::regclass"
        ).fetchone()[0]:
            assert process.is_alive()
            time.sleep(0.1)
        process.kill()
        process.join()
    assert process.exitcode == -signal.SIGKILL
    assert set(contents(store).values()) == {0}
    store.commit()
    files.load(store, selection)
    first = contents(store)
    assert all(first.values())
