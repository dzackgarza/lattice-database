"""Records, certificates and attempts of the corpus are the same after an import into the store and an export (#52)."""

import multiprocessing
import signal
import time
from functools import partial
from pathlib import Path
from shutil import copytree

import psycopg
import pytest
from psycopg import Connection
from psycopg.conninfo import make_conninfo

from latticedb import certificates, corpus, exceeded, failures, storage
from latticedb.card_serialization import record_text
from latticedb.store import documents, files

REPOSITORY = Path(__file__).parents[2]

CHOSEN = ("0001", "0002", "0012", "0016", "0026", "0110", "0125", "6JRW", "0029")
"""The cards of spec.md; 0125, whose arithmetic subgroups have certified values; 6JRW, whose attempt has a triage note; and 0029, a sum with evidence."""

MEMBER = "3IDL"
"""The orthogonal sum of `0001` and `0012`, a member of `standard-sums` without a card."""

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


def _of(tags: set[str], entries: dict) -> dict:
    return {
        name: entry for name, entry in entries.items() if name.split(" ", 1)[0] in tags
    }


@pytest.fixture(scope="module")
def selection(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """A corpus of the cards `CHOSEN` with all their evidence. The cards they link to and the blocks of the families state only their tensor."""
    root = tmp_path_factory.mktemp("selection")
    (root / corpus.LATTICES).mkdir()
    (root / files.GROUPS).mkdir()
    copytree(REPOSITORY / corpus.LATTICE_FAMILIES, root / corpus.LATTICE_FAMILIES)
    needed = {
        block
        for sums in corpus.sum_families(REPOSITORY)
        for block in sums.record.blocks
    }
    for tag in CHOSEN:
        path = corpus.card_path(REPOSITORY, tag)
        storage.write_text(corpus.card_path(root, tag), path.read_text())
        card = corpus.front_matter(corpus.read_card(path))
        needed |= {link["tag"] for link in card.get("related", [])} | {
            morphism["target"] for morphism in card.get("morphisms", [])
        }
    for tag in needed - set(CHOSEN):
        path = corpus.card_path(REPOSITORY, tag)
        if path.exists():
            card = corpus.front_matter(corpus.read_card(path))
            storage.write_text(
                corpus.card_path(root, tag),
                record_text(
                    {
                        key: card[key]
                        for key in ("tag", "name", "latex", "families", "gram_tensor")
                        if key in card
                    },
                    "",
                ),
            )
    path = corpus.card_path(root, "0012")
    document = corpus.read_card(path)
    card = corpus.front_matter(document)
    card["related"] = [
        *card["related"],
        {"tag": MEMBER, "relation": "orthogonal summand"},
    ]
    card["morphisms"] = [
        *card["morphisms"],
        {
            "target": MEMBER,
            "name": "Second summand",
            "matrix": [[0, 0], [1, 0], [0, 1]],
        },
    ]
    storage.write_text(path, record_text(card, document.content))
    chosen = set(CHOSEN)
    certificates.save(root, _of(chosen, certificates.load(REPOSITORY, CHOSEN)))
    shards = {
        REPOSITORY / failures.DIRECTORY / f"{certificates.group(tag)}.yaml"
        for tag in CHOSEN
    }
    failures.save(
        root,
        {
            name: entry
            for path in shards
            if path.exists()
            for name, entry in _of(
                chosen, files.entries(path, failures.Failures)
            ).items()
        },
    )
    exceeded.save(root, _of(chosen, exceeded.load(REPOSITORY)))
    storage.write_text(
        root / corpus.RETIRED_FILE, (REPOSITORY / corpus.RETIRED_FILE).read_text()
    )
    for path in (REPOSITORY / files.GROUPS).glob("*.md"):
        if corpus.front_matter(corpus.read_card(path))["lattice"] in chosen:
            storage.write_text(root / files.GROUPS / path.name, path.read_text())
    return root


@pytest.fixture
def store(postgresql: Connection) -> Connection:
    documents.create(postgresql)
    postgresql.commit()
    return postgresql


def sessions(connection: Connection) -> files.Connect:
    """Opens further sessions on the database of `connection`."""
    parameters = connection.info.get_parameters()
    return partial(psycopg.connect, **parameters, password=connection.info.password)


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
    files.export(sessions(store), tmp_path / files.NOTES, exported)
    assert files.differences(selection, exported) == []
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
    files.export(sessions(store), tmp_path / files.NOTES, exported)
    group = certificates.group("0012")
    changes = {
        "lattices/0012.md": ("\nrank: 2\n", "\nrank: 3\n"),
        f"certificates/{group}.yaml": ("0012 derive:", "0012 derived:"),
        "exceeded.yaml": ("seconds: ", "seconds: 1"),
        "retired-tags.yaml": ("6JRX:", "6JRZ:"),
    }
    for file, (old, new) in changes.items():
        text = (exported / file).read_text()
        assert old in text
        (exported / file).write_text(text.replace(old, new, 1))
    corpus.card_path(exported, "0110").unlink()
    assert files.differences(selection, exported) == [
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
    held = documents.group_values(store)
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
            lambda _: (
                (corpus.card_path(REPOSITORY, "0110"))
                .read_text()
                .replace("tag: '0110'", "tag: ZZZZ")
            ),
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
