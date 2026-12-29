"""One repeatable snapshot supplies lattice pages, lookups and certificates."""

from pathlib import Path

from psycopg import Connection
from selected_corpus import sessions

from latticedb import corpus, site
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
    expected = tmp_path / "expected"
    actual = tmp_path / "actual"
    (expected / "tag").mkdir(parents=True)
    every = corpus.tags(selection)
    sources = corpus.morphism_sources(selection)
    requests = []
    for tag in sorted(tags):
        i = every.index(tag)
        requests.append(
            (
                every[i - 1] if i else None,
                tag,
                every[i + 1] if i + 1 < len(every) else None,
            )
        )
    listing, problems = site._write_cards(
        site.CardRequest(selection, expected, tuple(requests), sources, len(every))
    )
    assert not problems
    with sessions(store)() as connection:
        snapshot = Snapshot(connection, tmp_path)
        assert snapshot.tags == set(every)
        assert snapshot.sources == sources
        assert snapshot.retired == corpus.retired_tags(selection)
        assert pages.cards(snapshot, actual, tags) == listing
    for tag in tags:
        page = Path("tag") / f"{tag}.html"
        assert (actual / page).read_bytes() == (expected / page).read_bytes()
