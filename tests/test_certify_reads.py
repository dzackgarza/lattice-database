"""The command must filter tags and shards before loading records or certificates."""

import pytest

import examples
from latticedb import genus
from latticedb.cli import app
from latticedb.store import documents

CARDS = ("0012", "0016", "0026")


@pytest.mark.parametrize("tags,shard", [
    (("0012",), (0, 1)), (("0012", "0016"), (0, 1)), ((), (0, 1)),
    ((), (0, 2)), (CARDS, (2, 4)), (CARDS, (0, 1)),
])
def test_only_the_selected_records_reach_certification(empty_database, tmp_path, monkeypatch, tags, shard):
    for tag in CARDS:
        examples.copy_tag(tag)
    seen = []
    ledgers = []
    read = documents.cards
    ledger = documents.ledger

    def cards(connection, selected):
        seen.extend(selected)
        return read(connection, selected)

    def evidence(connection, selected):
        ledgers.extend(selected)
        return ledger(connection, selected)

    monkeypatch.setattr(documents, "cards", cards)
    monkeypatch.setattr(documents, "ledger", evidence)
    monkeypatch.setattr(genus, "computed", lambda *args: (yield from ()))
    args = [item for tag in tags for item in ("--tag", tag)]
    app(["certify", "--root", str(tmp_path), "--minutes", "1", "--shard", "%d/%d" % shard, *args], result_action="return_value")
    expected = {tag for tag in tags or CARDS if genus.in_shard(tag, shard)}
    assert set(seen) == set(ledgers) == expected
