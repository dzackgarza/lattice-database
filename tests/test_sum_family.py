"""A family of orthogonal sums stands for its members: their tags, tensors, records and links follow from one rule."""

import json
import subprocess
from fractions import Fraction
from itertools import combinations_with_replacement
from pathlib import Path

import frontmatter
import pytest
import yaml

from latticedb import corpus
from latticedb.card_serialization import record_text
from latticedb.catalogues import SumFamily
from latticedb.model import GramTensor, Yaml
from latticedb.sum_family import Rule, Sums, tag_at, tag_number

BLOCKS: dict[str, list[list[int]]] = {
    "0001": [[1]],
    "0002": [[-1]],
    "0003": [[2, 1], [1, 2]],
    "0004": [[0, 1], [1, 0]],
    "0005": [[-2, 1, 0], [1, -2, 1], [0, 1, -2]],
}
"""<1>, the twist <-1> of it by a negative factor, A2, the indefinite plane U, and the twist A3(-1)."""

RUNS = [["00ZX", 7], ["0010", 9], ["0200", 100]]
"""Runs of tags whose order is not the order of the tags, as a corpus that grew in several steps has them."""


def listed(ranks: tuple[int, ...], minimum: int, maximum: int, bound: int) -> list[tuple[int, ...]]:
    """The members of a rule in its order: a prefix precedes its extensions, which is the order of tuples."""
    return sorted(
        member
        for length in range(minimum, maximum + 1)
        for member in combinations_with_replacement(range(len(ranks)), length)
        if sum(ranks[position] for position in member) <= bound
    )


@pytest.mark.parametrize("ranks", [(1,), (2, 1), (1, 1, 2, 3)])
@pytest.mark.parametrize(("minimum", "maximum", "bound"), [(0, 3, 5), (2, 6, 6), (1, 2, 9), (3, 3, 2)])
def test_a_rule_numbers_the_members_that_a_direct_listing_gives(ranks: tuple[int, ...], minimum: int, maximum: int, bound: int) -> None:
    rule = Rule(ranks, minimum, maximum, bound)
    members = listed(ranks, minimum, maximum, bound)
    assert rule.count == len(members)
    assert [rule.member(ordinal) for ordinal in range(rule.count)] == members
    assert [rule.ordinal(member) for member in members] == list(range(rule.count))
    for position in range(len(ranks)):
        holding = list(rule.holding(position))
        assert sorted(holding) == [member for member in members if position in member]
        assert list(rule.holding(position, 1, 2)) == holding[1:3]
    with pytest.raises(IndexError):
        rule.member(rule.count)


def test_a_member_of_a_rule_with_millions_of_members_is_found_without_listing_them() -> None:
    """32 blocks of rank 1 to 4, sums of 8 of them of rank at most 16: 9,888,366 members (#53)."""
    rule = Rule(tuple(1 + index % 4 for index in range(32)), 8, 8, 16)
    assert rule.count == 9_888_366
    assert rule.member(4_944_182) == (1, 16, 17, 18, 24, 29, 29, 29)
    assert rule.ordinal((1, 16, 17, 18, 24, 29, 29, 29)) == 4_944_182


def tensor(rows: list[list[int]]) -> GramTensor:
    return tuple(tuple(Fraction(value) for value in row) for row in rows)


def record(**changes: object) -> dict[str, object]:
    fields: dict[str, object] = {"name": "Sums of five blocks", "slug": "sums-of-five-blocks", "blocks": list(BLOCKS), "minimum_length": 2, "maximum_rank": 6}
    return {**fields, **changes}


def sums(**changes: object) -> Sums:
    return Sums(SumFamily.model_validate(record(**changes)), tuple(map(tensor, BLOCKS.values())))


def runs(count: int) -> list[list[object]]:
    """`RUNS` cut to `count` tags."""
    found: list[list[object]] = []
    for first, length in RUNS:
        found.append([first, min(length, count)])
        count -= min(length, count)
    assert count == 0
    return found


def direct_sum(blocks: list[list[list[int]]]) -> list[list[int]]:
    rows: list[list[int]] = []
    rank = sum(len(block) for block in blocks)
    for block in blocks:
        start = len(rows)
        rows.extend([0] * start + row + [0] * (rank - start - len(block)) for row in block)
    return rows


def test_every_member_goes_to_its_tensor_and_its_tag_and_back() -> None:
    count = sums().rule.count
    family = sums(tags=runs(count))
    seen = {}
    for ordinal, member in enumerate(listed((1, 1, 2, 2, 3), 2, 6, 6)):
        gram = family.gram(member)
        assert gram == tensor(direct_sum([list(BLOCKS.values())[position] for position in member]))
        assert family.of_gram(gram) == member
        tag = family.tag(member)
        assert tag is not None and family.of_tag(tag) == member
        seen[tag] = ordinal
    assert len(seen) == count
    assert family.tags == set(seen)
    assert list(seen)[:8] == ["00ZX", "00ZY", "00ZZ", "0100", "0101", "0102", "0103", "0010"]
    assert list(seen)[15:18] == ["0018", "0200", "0201"]


def test_a_tag_or_a_tensor_outside_the_family_has_no_member() -> None:
    family = sums(tags=runs(sums().rule.count))
    assert [family.of_tag(tag) for tag in ("000F", "0019", "00ZW", "0104", "ZZZZ", "00010")] == [None] * 6
    assert family.of_gram(tensor([[1]])) is None, "one block is not a sum of two"
    assert family.of_gram(tensor([[-1, 0], [0, 1]])) is None, "the blocks of a member keep the order of the record"
    assert family.of_gram(tensor([[1, 0], [0, 7]])) is None, "<7> is not a block"
    assert family.of_gram(tensor([[2, 1, 0], [1, 2, 1], [0, 1, 2]])) is None, "A3 is indecomposable and not a block"


def test_a_family_refuses_a_record_whose_members_are_not_unique() -> None:
    count = sums().rule.count
    with pytest.raises(ValueError, match="give 3 tags"):
        sums(tags=[["00ZX", 3]])
    with pytest.raises(ValueError, match="in two runs"):
        sums(tags=[["0010", 5], ["0012", count - 5]])
    with pytest.raises(ValueError, match="same tensor"):
        Sums(SumFamily.model_validate(record(blocks=["0001", "0002"])), (tensor([[1]]), tensor([[1]])))
    with pytest.raises(ValueError, match="itself an orthogonal sum"):
        Sums(SumFamily.model_validate(record(blocks=["0001", "0002"])), (tensor([[1]]), tensor([[1, 0], [0, 1]])))


def test_the_tags_of_the_runs_count_in_base_36() -> None:
    assert [tag_at(tag_number("00ZX") + index) for index in range(5)] == ["00ZX", "00ZY", "00ZZ", "0100", "0101"]


@pytest.fixture
def root(tmp_path: Path) -> Path:
    """A corpus with the five blocks as cards and every other lattice a member of the family."""
    (tmp_path / "lattices").mkdir()
    (tmp_path / "lattice-families").mkdir()
    (tmp_path / "families.yaml").write_text("{}\n")
    (tmp_path / "retired-tags.yaml").write_text("{}\n")
    for tag, rows in BLOCKS.items():
        fields: dict[str, Yaml] = {"tag": tag, "name": f"block {tag}", "latex": f"B_{{{int(tag)}}}", "rank": len(rows), "gram_tensor": [[*row] for row in rows]}
        (tmp_path / "lattices" / f"{tag}.md").write_text(record_text(fields, "A block."))
    write_family(tmp_path)
    corpus.gram_index(tmp_path)
    return tmp_path


def write_family(root: Path, **changes: object) -> None:
    fields = record(tags=runs(sums().rule.count), **changes)
    (root / "lattice-families" / "sums-of-five-blocks.md").write_text("---\n" + yaml.safe_dump(fields, sort_keys=False) + "---\n")


def test_a_negative_count_cannot_resolve_to_another_member(root: Path, capsys: pytest.CaptureFixture[str]) -> None:
    from latticedb.cli import app

    family = corpus.sum_family(root, "sums-of-five-blocks")
    assert family.member({"0001": 2, "0002": 0}) == family.member({"0001": 2})
    args = ["member", family.record.slug, "0001=2"]
    app([*args, "--root", str(root)], result_action="return_value")
    assert json.loads(capsys.readouterr().out)["tag"] == "00ZX"
    with pytest.raises(SystemExit) as refused:
        app([*args, "0002=-1", "--root", str(root)], result_action="return_value")
    assert refused.value.code == 1
    output = capsys.readouterr()
    assert not output.out and "0002" in output.err
    with pytest.raises(ValueError, match="0002"):
        family.member({"0001": 2, "0002": -1})


def test_a_member_reads_as_a_record_and_takes_a_card_with_its_first_change(root: Path) -> None:
    path = corpus.card_path(root, "00ZX")
    assert not path.exists() and corpus.holds(root, "00ZX")
    document = corpus.read_card(path)
    assert document.metadata == {
        "tag": "00ZX",
        "name": "Constructed lattice 00ZX",
        "latex": r"L_{\mathrm{00ZX}}",
        "rank": 2,
        "gram_tensor": [[1, 0], [0, 1]],
    }
    assert document.content == "The selected Gram tensor is obtained by orthogonal sum of 0001, 0001."
    assert not corpus.write_card(path, corpus.front_matter(document), document.content)
    assert not path.exists(), "a record that states nothing beyond the rule stays without a card"
    assert corpus.write_card(path, {**corpus.front_matter(document), "definiteness": "positive_definite"}, document.content)
    assert frontmatter.load(str(path)).metadata["definiteness"] == "positive_definite"
    with pytest.raises(FileNotFoundError):
        corpus.read_card(corpus.card_path(root, "0009"))


def test_the_corpus_counts_loads_and_numbers_the_members(root: Path) -> None:
    count = sums().rule.count
    assert corpus.tags(root) == tuple(sorted(corpus.member_tags(root) | set(BLOCKS)))
    assert len(corpus.tags(root)) == count + 5
    assert {entry.lattice.tag for entry in corpus.lattices(root, corpus.tags(root))} == set(corpus.tags(root))
    assert corpus.next_tag(root) == tag_at(max(map(tag_number, corpus.tags(root))) + 1)


def test_the_tensor_lookup_finds_a_member_and_refuses_it_a_second_card(root: Path) -> None:
    tensors = corpus.tensors(root)
    assert tensors.tags(tensor([[1, 0], [0, 1]])) == ["00ZX"]
    assert tensors.tags(tensor([[1]])) == ["0001"]
    assert tensors.tags(tensor([[7]])) == []
    assert tensors.repeated() == []
    assert len(dict(tensors.items())) == len(corpus.tags(root))


def test_a_sparse_checkout_reads_a_member_from_the_index_of_tensors(root: Path) -> None:
    for tag in BLOCKS:
        corpus.card_path(root, tag).unlink()
    touched = root / "lattice-families" / "sums-of-five-blocks.md"
    touched.write_text(touched.read_text() + "\n")
    assert corpus.read_card(corpus.card_path(root, "00ZX")).metadata["gram_tensor"] == [[1, 0], [0, 1]]


def test_a_card_that_the_record_lists_and_the_corpus_lacks_is_an_error(root: Path) -> None:
    write_family(root, cards=["00ZX"])
    with pytest.raises(FileNotFoundError):
        corpus.read_card(corpus.card_path(root, "00ZX"))


def test_a_card_that_git_tracks_and_the_checkout_lacks_is_not_generated_anew(root: Path) -> None:
    path = corpus.card_path(root, "00ZX")
    document = corpus.read_card(path)
    corpus.write_card(path, {**corpus.front_matter(document), "definiteness": "positive_definite"}, document.content)
    subprocess.run(["git", "init", "-q"], cwd=root, check=True)
    subprocess.run(["git", "add", "."], cwd=root, check=True)
    path.unlink()
    corpus.absent_cards.cache_clear()
    with pytest.raises(FileNotFoundError):
        corpus.read_card(path)


def test_a_sum_and_its_summands_are_related_without_a_stored_link(root: Path) -> None:
    [member] = corpus.lattices(root, ["0010"])
    parents = sums(tags=runs(sums().rule.count))
    position = parents.of_tag("0010")
    assert position is not None
    construction = ", ".join(parents.parents(position))
    assert [(link.tag, link.relation) for link in corpus.related(root, member.lattice)] == [
        (tag, f"This presentation is obtained by orthogonal sum of {construction}.") for tag in sorted(set(parents.parents(position)))
    ]
    [block] = corpus.lattices(root, ["0003"])
    links = corpus.related(root, block.lattice)
    containing = [member for member in listed((1, 1, 2, 2, 3), 2, 6, 6) if 2 in member]
    assert [link.tag for link in links] == sorted(tag for member in containing if (tag := parents.tag(member)) is not None)
    assert links[0].relation.startswith(f"This presentation contributes to {links[0].tag} by orthogonal sum of ")


@pytest.mark.parametrize("style", [True, False])
def test_the_index_states_a_tensor_in_either_style_of_a_yaml_list(tmp_path: Path, style: bool) -> None:
    (tmp_path / "lattices").mkdir()
    rows = [[2, 1], [1, 2]]
    block = yaml.dump({"gram_tensor": rows}, default_flow_style=None if style else False)
    (tmp_path / "lattices/0003.md").write_text(f"---\ntag: '0003'\n{block}---\n")
    assert corpus.gram_index(tmp_path) == {"2,1;1,2": ["0003"]}
