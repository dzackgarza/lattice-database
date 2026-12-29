"""Verification checks stated claims without requiring enrichment to finish."""

from __future__ import annotations

import examples
from pathlib import Path

import pytest

from latticedb import certificates, checks, corpus, records
from latticedb.cli import app
from latticedb.model import Lattice, Yaml


def write_card(root: Path, fields: dict[str, Yaml]) -> Path:
    (root / "lattices").mkdir()
    (root / corpus.FAMILIES_FILE).write_text("{}\n")
    path = root / "lattices" / "0001.md"
    examples.put(records.record_text({"tag": "0001", "name": "Sparse card", "latex": "S", **fields}, "A source claim."))
    return path


@pytest.mark.parametrize(
    "fields",
    [
        {},
        {"gram_tensor": [[2]]},
        {"rank": 1, "integral": {"parity": "even"}},
        {"rank": 1, "gram_tensor": [[2]], "integral": {"parity": "even"}},
    ],
)
def test_unknown_fields_do_not_make_a_valid_card_a_verification_error(empty_database, tmp_path: Path, fields: dict[str, Yaml]) -> None:
    write_card(tmp_path, fields)
    assert checks.report(tmp_path) == ()


def test_partial_cards_still_have_their_completed_certificates_checked(empty_database, tmp_path: Path) -> None:
    path = write_card(tmp_path, {"gram_tensor": [[2]], "integral": {"parity": "even", "genus_class_count": 1}})
    document = corpus.read_card(path)
    metadata = corpus.front_matter(document)
    lattice = Lattice.model_validate(metadata)
    digest = certificates.certification_hash("0001 integral.genus_class_count", lattice, 1)
    metadata["certifications"] = {"integral.genus_class_count": digest}
    examples.put(records.record_text(metadata, document.content))
    assert checks.report(tmp_path) == ()

    metadata["integral"] = {"parity": "even", "genus_class_count": 2}
    examples.put(records.record_text(metadata, document.content))
    assert any("contradicts its completed computation certificate" in problem for problem in checks.report(tmp_path))


def test_a_certificate_without_its_defining_gram_tensor_is_an_error(empty_database, tmp_path: Path) -> None:
    write_card(tmp_path, {"certifications": {"integral.genus_class_count": "0" * 64}})
    assert any("certificate" in problem.lower() and "Gram tensor" in problem for problem in checks.report(tmp_path))


def test_a_shard_states_the_cards_it_verified_with_its_peak(empty_database, tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """#6: a shard's peak line names the shard and its card count, before any problem refuses the run."""
    write_card(tmp_path, {})
    mine = certificates.tag_hash("0001") % 2
    app(["verify", "--shard", f"{mine}/2", "--root", str(tmp_path)], result_action="return_value")
    assert f"for 1 cards in shard {mine}/2" in capsys.readouterr().out


def test_a_shard_on_a_runner_annotates_the_peak_a_log_alone_would_not_expose(
    empty_database, tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    """#6: under Actions the peak line is also an annotation, which reads back where a job log does not."""
    write_card(tmp_path, {})
    mine = certificates.tag_hash("0001") % 2
    arguments = ["verify", "--shard", f"{mine}/2", "--root", str(tmp_path)]
    monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
    app(arguments, result_action="return_value")
    plain = capsys.readouterr().out
    assert "::notice" not in plain
    assert "memory: " in plain and f"for 1 cards in shard {mine}/2" in plain
    monkeypatch.setenv("GITHUB_ACTIONS", "true")
    app(arguments, result_action="return_value")
    annotated = capsys.readouterr().out
    assert f"::notice title=shard {mine}/2::memory: " in annotated
    assert f"for 1 cards in shard {mine}/2" in annotated


def test_a_shard_reports_the_problems_of_its_own_cards_only(empty_database, tmp_path: Path) -> None:
    """#6: the shards partition the cards, and each run checks the cards of its own shard."""
    path = write_card(tmp_path, {"gram_tensor": [[2]], "rank": 1})
    document = corpus.read_card(path)
    metadata = corpus.front_matter(document)
    metadata["certifications"] = {"integral.genus_class_count": "0" * 64}
    examples.put(records.record_text(metadata, document.content))
    mine = certificates.tag_hash("0001") % 2
    assert any("contradicts its completed computation certificate" in problem for problem in checks.run(tmp_path, (mine, 2))[1])
    assert checks.run(tmp_path, (1 - mine, 2))[1] == []
    assert checks.run(tmp_path, (mine, 2))[0] == 1


def write_named_card(root: Path, tag: str, fields: dict[str, Yaml]) -> Path:
    """A card of `tag`, in a corpus that already has `families.yaml` and `retired-tags.yaml`."""
    (root / "lattices").mkdir(exist_ok=True)
    (root / corpus.FAMILIES_FILE).write_text("{}\n") if not (root / corpus.FAMILIES_FILE).exists() else None
    path = root / "lattices" / f"{tag}.md"
    examples.put(records.record_text({"tag": tag, "name": f"Card {tag}", "latex": tag, **fields}, "A source claim."))
    return path


SHARDING = (0, 2)
"""Two shards, so that a fixture can put a card and the card it names on different sides."""


def in_shard(tag: str, shard: tuple[int, int]) -> bool:
    from latticedb import genus

    return genus.in_shard(tag, shard)


def test_a_shard_reads_the_cards_its_own_cards_name(empty_database, tmp_path: Path) -> None:
    """#6: the narrowed read is closed under naming, so a reference is never read as an absent card."""
    plain = {"rank": 1, "gram_tensor": [[2]], "integral": {"parity": "even"}}
    write_named_card(
        tmp_path, "0001", {**plain, "morphisms": [{"target": "0002", "name": "scaling", "scale": 2, "matrix": [[1]]}]}
    )
    write_named_card(tmp_path, "0002", {**plain, "gram_tensor": [[4]]})
    shard = next(s for s in (SHARDING, (1, 2)) if in_shard("0001", s))
    closure = examples.closure(tmp_path, ("0001",))
    assert "0002" in closure, closure
    loaded = corpus.load(tmp_path, closure)
    assert {entry.lattice.tag for entry in loaded.entries} == set(closure)
    problems = checks.one_shard(tmp_path, shard)[1]
    assert not any("is not in the corpus" in problem for problem in problems), problems


def test_a_related_tag_outside_the_read_is_read_from_the_cards_on_disk(empty_database, tmp_path: Path) -> None:
    """A card may be related to thousands, so a related tag is checked against the corpus, not against the read."""
    plain = {"rank": 1, "gram_tensor": [[2]], "integral": {"parity": "even"}}
    write_named_card(tmp_path, "0001", {**plain, "related": [{"tag": "0002", "relation": "the same form at scale two"}]})
    write_named_card(tmp_path, "0002", {**plain, "gram_tensor": [[4]]})
    closure = examples.closure(tmp_path, ("0001",))
    assert "0002" not in closure, "a related tag is not read for its model"
    shard = next(s for s in (SHARDING, (1, 2)) if in_shard("0001", s))
    problems = checks.one_shard(tmp_path, shard)[1]
    assert not any("related tag 0002 is not in the corpus" in problem for problem in problems), problems
    empty_database.execute("DELETE FROM result WHERE tag = '0002'")
    empty_database.execute("DELETE FROM lattice WHERE tag = '0002'")
    empty_database.commit()
    problems = checks.one_shard(tmp_path, shard)[1]
    assert any("related tag 0002 is not in the corpus" in problem for problem in problems), problems
