"""The same database owns tag allocation, tensor lookup and the retry decision."""

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest
from psycopg import Connection
from selected_corpus import MEMBER, sessions

from latticedb.card_serialization import gram_tensor
from latticedb.store import files, records


def test_tags_and_tensor_ownership_across_sessions(
    store: Connection, tmp_path: Path
) -> None:
    connect = sessions(store)

    def allocate(value: int) -> str:
        with connect() as connection:
            return records.allocate(
                connection,
                tmp_path,
                {
                    "name": str(value),
                    "latex": str(value),
                    "rank": 1,
                    "gram_tensor": [[value]],
                },
            )

    with ThreadPoolExecutor(max_workers=2) as workers:
        tags = list(workers.map(allocate, [1, 2]))
    assert set(tags) == {"0001", "0002"}
    for tag, value in zip(tags, [1, 2], strict=True):
        card, prose = records.read(store, tmp_path, tag)
        assert prose == ""
        assert card["gram_tensor"] == [[value]]
        assert records.owner(store, (), gram_tensor([[value]])) == tag
    with pytest.raises(ValueError, match="already states"):
        allocate(1)
    store.execute("INSERT INTO retired(tag, reason) VALUES ('0003', 'reserved')")
    with pytest.raises(ValueError, match="reserved"):
        records.allocate(store, tmp_path, {"name": "A", "tag": "0003", "latex": "A"})


def test_the_tensor_of_a_family_member_is_reserved(
    store: Connection, selection: Path
) -> None:
    files.load(store, selection)
    card, _ = records.read(store, selection, MEMBER)
    assert card["tag"] == MEMBER
    with pytest.raises(ValueError, match=MEMBER):
        records.allocate(store, selection, {**card, "tag": "ZZZZ"})


def test_identification_moves_an_unknown_record_and_preserves_evidence(
    store: Connection, tmp_path: Path
) -> None:
    from latticedb.store import documents

    records.allocate(
        store,
        tmp_path,
        {"name": "Known", "latex": "K", "gram_tensor": [[2]], "rank": 1},
    )
    records.allocate(
        store,
        tmp_path,
        {
            "name": "Unknown",
            "latex": "U",
            "rank": 1,
            "references": [{"citation": "Example"}],
        },
    )
    records.allocate(
        store,
        tmp_path,
        {"name": "Third", "latex": "T", "gram_tensor": [[3]], "rank": 1},
    )
    before = documents.cards(store, ["0003"])["0003"]
    documents.change(
        store,
        before,
        {**before, "determinant": 3},
        {"determinant": "ab" * 32},
        "fixture",
    )
    held = documents.ledger(store, ["0003"])
    assert held
    assert records.identify(store, tmp_path, "0002", [[2]]) == "0001"
    assert documents.ledger(store, ["0003"]) == held
    assert store.execute("SELECT tag, replaced_by FROM retired").fetchall() == [
        ("0002", "0001")
    ]
    joined = documents.cards(store, ["0001", "0002"])
    assert list(joined) == ["0001"]
    assert joined["0001"]["aliases"] == ["Unknown"]
    assert joined["0001"]["references"] == [{"citation": "Example"}]


def test_authored_notes_stay_in_git_and_repeated_sources_join_once(
    store: Connection, tmp_path: Path
) -> None:
    from latticedb.store import documents

    fields = {"name": "Known", "latex": "K", "gram_tensor": [[2]], "rank": 1}
    tag = records.author(store, tmp_path, fields, "Authored note")
    assert documents.origins(store, [tag]) == {}
    assert (tmp_path / "notes" / f"{tag}.md").read_text() == "Authored note\n"
    source = {**fields, "references": [{"citation": "Source"}]}
    for _ in range(2):
        assert records.attach(store, tmp_path, source, "Source row") == (tag, False)
    assert documents.origins(store, [tag]) == {tag: "Source row"}
    card, prose = records.read(store, tmp_path, tag)
    assert card["references"] == source["references"]
    assert prose == "Authored note\n\nSource row"


def test_cited_ternary_value_is_stored_with_its_provenance(
    store: Connection, tmp_path: Path
) -> None:
    from latticedb import regular_ternaries
    from latticedb.store import documents

    entry = regular_ternaries.entries()[0]
    tag, created = records.attach(store, tmp_path, *regular_ternaries.record(entry))
    assert created
    for field, reference in entry.certified.items():
        records.cite(store, tmp_path, tag, field, entry.proved, reference)
    card, _ = records.read(store, tmp_path, tag)
    ledger = documents.ledger(store, [tag])
    assert len(ledger) == len(entry.certified)
    for key, digest in card["certifications"].items():
        assert ledger[f"{tag} {key}"].hash == digest
        assert (
            ledger[f"{tag} {key}"].by == entry.certified[key.split(".")[-1]]["citation"]
        )
