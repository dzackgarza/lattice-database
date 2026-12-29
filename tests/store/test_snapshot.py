"""One repeatable snapshot supplies lattice pages, lookups and certificates."""

from hashlib import sha256
from pathlib import Path

from psycopg import Connection
from selected_corpus import sessions

from latticedb import corpus
from latticedb.publish import _LISTING
from latticedb.store import files, pages
from latticedb.store.snapshot import Snapshot


def test_published_cards_and_index_rows_match(
    store: Connection, selection: Path, tmp_path: Path
) -> None:
    notes = files.load(store, selection)
    store.commit()
    files.write_notes(tmp_path, notes)
    for directory in ("arithmetic-groups", "lattice-families"):
        (tmp_path / directory).symlink_to(
            selection / directory, target_is_directory=True
        )
    (tmp_path / corpus.FAMILIES_FILE).symlink_to(selection / corpus.FAMILIES_FILE)
    tags = ["0012", "4COM", "0029", "0125"]
    actual = tmp_path / "actual"
    every = corpus.tags(selection)
    sources = corpus.morphism_sources(selection)
    with sessions(store)() as connection:
        snapshot = Snapshot(connection, tmp_path)
        assert snapshot.tags == set(every)
        assert snapshot.sources == sources
        assert snapshot.retired == corpus.retired_tags(selection)
        listing = pages.cards(snapshot, actual, tags)
    (actual / "listing.json").write_bytes(_LISTING.dump_json(listing))
    expected = {
        "listing.json": "0f6b50f4c6a7f63970fd1ab0fcb9e12ed2ec5d980f751884ec35bab222a05afe",
        "tag/0012.html": "3a8f59f32ff0cfaadc4d86c6139c49b4a5d6539df32201deddf27335f079cfdc",
        "tag/0029.html": "ff6e74b63720c42b2e57c328a1994857480a625962fd8d644cf9b045bc38e7db",
        "tag/0125.html": "936c2766bb701b2efd168e392979c0c6321b01deaae499bfc69110232c059c17",
        "tag/4COM.html": "fc62e96de5395a36167c72605b5c9f9276d5c6531cf950e2e70d73a272f9150a",
    }
    assert {
        str(path.relative_to(actual)): sha256(path.read_bytes()).hexdigest()
        for path in actual.rglob("*")
        if path.is_file()
    } == expected
