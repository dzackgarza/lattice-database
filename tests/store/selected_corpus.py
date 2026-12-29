"""A small corpus of cards with all their evidence, for the tests of the store."""

from functools import partial
from pathlib import Path
from shutil import copytree

import psycopg
from psycopg import Connection

from latticedb import certificates, corpus, exceeded, failures, storage
from latticedb.card_serialization import catalogue_text, record_text
from latticedb.store import files

REPOSITORY = Path(__file__).parents[2]

CHOSEN = ("0001", "0002", "0012", "0016", "0026", "0110", "0125", "6JRW", "0029")
"""The cards of spec.md; 0125, whose arithmetic subgroups have certified values; 6JRW, whose attempt has a triage note; and 0029, a sum with evidence."""

MEMBER = "3IDL"
"""The orthogonal sum of `0001` and `0012`, a member of `standard-sums` without a card."""


def _of(tags: set[str], entries: dict) -> dict:
    return {
        name: entry for name, entry in entries.items() if name.split(" ", 1)[0] in tags
    }


def reserve_selected_cards(root: Path) -> None:
    """The small corpus has its own set of physical cards in the shared tag runs."""
    path = root / corpus.LATTICE_FAMILIES / "standard-sums.md"
    family = corpus.read_card(path)
    family["cards"] = [
        tag for tag in family["cards"] if corpus.card_path(root, tag).is_file()
    ]
    storage.write_text(
        path, catalogue_text(corpus.front_matter(family), family.content)
    )


def write(root: Path) -> None:
    """Write a corpus of the cards `CHOSEN` with all their evidence. The cards they link to and the blocks of the families state only their tensor."""
    (root / corpus.LATTICES).mkdir()
    (root / files.GROUPS).mkdir()
    storage.write_text(
        root / corpus.FAMILIES_FILE, (REPOSITORY / corpus.FAMILIES_FILE).read_text()
    )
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
    reserve_selected_cards(root)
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


def sessions(connection: Connection) -> files.Connect:
    """Opens further sessions on the database of `connection`."""
    parameters = connection.info.get_parameters()
    return partial(psycopg.connect, **parameters, password=connection.info.password)


if __name__ == "__main__":
    import sys

    destination = Path(sys.argv[1])
    destination.mkdir()
    write(destination)
