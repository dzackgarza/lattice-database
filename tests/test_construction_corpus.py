"""Known lattice constructions become individual cards keyed by their Gram tensors."""

import json
from itertools import combinations_with_replacement
from pathlib import Path

import pytest
import yaml

from sage_extensions.categories.lattices import Lattices
from sage_extensions.rings import ZZ

from latticedb import cli, construction_corpus, corpus, records
from latticedb.card_serialization import catalogue_text
from latticedb.model import Lattice



def _snapshot(root: Path) -> dict[str, bytes]:
    return {str(path.relative_to(root)): path.read_bytes() for path in root.rglob("*") if path.is_file()}


def _members(root: Path, capsys: pytest.CaptureFixture[str], *arguments: str, **options: str | int) -> list[dict[str, object]]:
    capsys.readouterr()
    cli.member(*arguments, **options, root=root)
    return [json.loads(line) for line in capsys.readouterr().out.splitlines()]


def test_the_standard_sums_are_one_family_record_with_the_tensors_of_the_preamble(tmp_path: Path) -> None:
    (tmp_path / "lattices").mkdir()
    (tmp_path / corpus.RETIRED_FILE).write_text(yaml.safe_dump({}))
    category = Lattices(ZZ)
    seeds = tuple(category.Untwisted().Indecomposable().known_objects(max_rank=2))

    result = construction_corpus.populate_standard_sums(tmp_path, seeds, max_rank=3, max_content=2)

    (sums,) = corpus.sum_families(tmp_path)
    assert result.new_family == sums.record.slug
    assert sums.record.tags is None
    assert {path.stem for path in (tmp_path / "lattices").glob("*.md")} == set(sums.record.blocks)
    lattices = {tag: category([[int(value) for value in row] for row in gram]) for tag, gram in zip(sums.record.blocks, sums.grams, strict=True)}
    stated = {sums.gram(member) for member in sums.rule.window()}
    expected = {
        records.gram_tensor(construction_corpus._gram_rows(category.orthogonal_sum(tuple(lattices[tag] for tag in parts))))
        for length in (2, 3)
        for parts in combinations_with_replacement(sums.record.blocks, length)
        if sum(int(lattices[tag].module_rank()) for tag in parts) <= 3
    }
    assert stated == expected
    assert len(stated) == sums.rule.count

    before = _snapshot(tmp_path)
    again = construction_corpus.populate_standard_sums(tmp_path, seeds, max_rank=3, max_content=2)
    assert (again.new_cards, again.new_family) == (0, None)
    assert _snapshot(tmp_path) == before


def test_a_larger_rank_bound_adds_one_record_and_its_members_are_found_by_name(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    (tmp_path / "lattices").mkdir()
    (tmp_path / corpus.RETIRED_FILE).write_text(yaml.safe_dump({}))
    seeds = tuple(Lattices(ZZ).Untwisted().Indecomposable().known_objects(max_rank=1))
    small = construction_corpus.populate_standard_sums(tmp_path, seeds, max_rank=2, max_content=2).new_family
    before = _snapshot(tmp_path)

    large = construction_corpus.populate_standard_sums(tmp_path, seeds, max_rank=3, max_content=2).new_family

    added = _snapshot(tmp_path)
    assert {name for name in added if before.get(name) != added[name]} == {f"lattice-families/{large}.md"}
    assert corpus.sum_family(tmp_path, str(small)).rule.count == 10
    assert len(_members(tmp_path, capsys, str(large))) == corpus.sum_family(tmp_path, str(large)).rule.count == 30
    one, minus, two, _ = corpus.sum_family(tmp_path, str(large)).record.blocks
    (found,) = _members(tmp_path, capsys, str(large), f"{two}=1", f"{one}=2")
    assert found == {"family": large, "blocks": {one: 2, two: 1}, "tag": None, "gram_tensor": [[1, 0, 0], [0, 1, 0], [0, 0, 2]]}
    holding = _members(tmp_path, capsys, str(large), containing=minus)
    assert all(minus in entry["blocks"] for entry in holding)
    assert len(holding) == 14
    assert _members(tmp_path, capsys, str(large), containing=minus, start=3, count=2) == holding[3:5]
    with pytest.raises(SystemExit):
        cli.member(str(large), f"{one}=4", root=tmp_path)
    assert _snapshot(tmp_path) == added

    free = corpus.next_tag(tmp_path)
    cli.new(gram=json.dumps(found["gram_tensor"]), name="A sum", latex="S", root=tmp_path)
    assert _members(tmp_path, capsys, str(large), f"{one}=2", f"{two}=1")[0]["tag"] == free
    assert corpus.card_path(tmp_path, free).exists()
    with pytest.raises(SystemExit):
        cli.new(gram=json.dumps(found["gram_tensor"]), name="A sum", latex="S", root=tmp_path)


def test_a_generated_lattice_joins_the_member_with_its_tensor(tmp_path: Path) -> None:
    (tmp_path / "lattices").mkdir()
    (tmp_path / corpus.RETIRED_FILE).write_text(yaml.safe_dump({}))
    category = Lattices(ZZ)
    plane = category("U")
    construction_corpus.populate_standard_sums(tmp_path, (plane,), max_rank=4, max_content=2)
    (sums,) = corpus.sum_families(tmp_path)
    slug, first = sums.record.slug, corpus.next_tag(tmp_path)
    path = tmp_path / "lattice-families" / f"{slug}.md"
    document = corpus.read_card(path)
    path.write_text(catalogue_text({**corpus.front_matter(document), "tags": [[first, sums.rule.count]]}, document.content))
    (sums,) = corpus.sum_families(tmp_path)
    square = str(sums.tag(sums.member({sums.record.blocks[0]: 2})))
    before = _snapshot(tmp_path)

    writer = construction_corpus._CardWriter(tmp_path)
    assert writer.add(category.orthogonal_sum((plane, plane)), "orthogonal sum", (sums.record.blocks[0],) * 2) == square
    writer.flush()
    assert _snapshot(tmp_path) == before

    assert writer.add(category.orthogonal_sum((plane, plane)), "taking a proper integral overlattice", (sums.record.blocks[1],)) == square
    writer.flush()
    assert writer.new_cards == 0
    card = corpus.read_card(corpus.card_path(tmp_path, square))
    assert corpus.card_path(tmp_path, square).exists()
    assert card.metadata["related"] == [{"tag": sums.record.blocks[1], "relation": f"This presentation is obtained by taking a proper integral overlattice of {sums.record.blocks[1]}."}]


def test_construction_prefix_stores_each_eligible_expression(tmp_path: Path) -> None:
    (tmp_path / "lattices").mkdir()
    (tmp_path / corpus.RETIRED_FILE).write_text(yaml.safe_dump({}))
    category = Lattices(ZZ)
    plane = category("U")

    construction_corpus.populate_construction_prefix(
        tmp_path, (plane,), max_expressions=5, max_rank=4, max_content=2
    )

    expected = (
        plane,
        category.orthogonal_sum((plane, plane)),
        category.tensor_product((plane, plane)),
        plane.twist(2),
        plane.twist(-2),
    )
    grams = corpus.gram_index(tmp_path)
    for lattice in expected:
        assert corpus.gram_key(construction_corpus.records.gram_tensor(construction_corpus._gram_rows(lattice))) in grams
    cards = [Lattice.model_validate(corpus.front_matter(corpus.read_card(path))) for path in (tmp_path / "lattices").glob("*.md")]
    assert all(card.rank <= 4 for card in cards)
    assert construction_corpus.populate_construction_prefix(
        tmp_path, (plane,), max_expressions=5, max_rank=4, max_content=2
    ).new_cards == 0


def test_construction_prefix_stores_proper_gluing_inclusions(tmp_path: Path) -> None:
    (tmp_path / "lattices").mkdir()
    (tmp_path / corpus.RETIRED_FILE).write_text(yaml.safe_dump({}))
    plane = Lattices(ZZ)("U").twist(2)

    construction_corpus.populate_construction_prefix(
        tmp_path, (plane,), max_expressions=4, max_rank=2, max_content=2
    )

    cards = {
        path.stem: Lattice.model_validate(corpus.front_matter(corpus.read_card(path)))
        for path in (tmp_path / "lattices").glob("*.md")
    }
    assert all(card.rank == 2 for card in cards.values())
    assert sum(len(card.morphisms) for card in cards.values()) == 3
    assert all(morphism.scale == 1 and morphism.target in cards for card in cards.values() for morphism in card.morphisms)
    assert all(
        records.morphism_problems(morphism, card, cards[morphism.target]) == []
        for card in cards.values()
        for morphism in card.morphisms
    )
    assert all(
        any(back.tag == tag for back in cards[link.tag].related)
        for tag, card in cards.items()
        for link in card.related
    )


def test_standard_products_visit_tensor_and_gluing_families(tmp_path: Path) -> None:
    (tmp_path / "lattices").mkdir()
    (tmp_path / corpus.RETIRED_FILE).write_text(yaml.safe_dump({}))
    category = Lattices(ZZ)
    plane = category("U")

    construction_corpus.populate_standard_products(
        tmp_path, (plane,), max_rank=4, max_content=2,
        max_inclusions_per_source=4,
    )

    cards = {
        path.stem: Lattice.model_validate(corpus.front_matter(corpus.read_card(path)))
        for path in (tmp_path / "lattices").glob("*.md")
    }
    product = category.tensor_product((plane, plane))
    product_rows = tuple(
        tuple(int(product.gram_tensor()[i, j]) for j in range(4))
        for i in range(4)
    )
    assert any(card.gram_tensor == product_rows for card in cards.values())
    assert sum(len(card.morphisms) for card in cards.values()) >= 3
    assert all(
        records.morphism_problems(morphism, card, cards[morphism.target]) == []
        for card in cards.values()
        for morphism in card.morphisms
    )


def test_overlattice_sweep_uses_stored_sum_card(tmp_path: Path) -> None:
    (tmp_path / "lattices").mkdir()
    (tmp_path / corpus.RETIRED_FILE).write_text(yaml.safe_dump({}))
    plane = Lattices(ZZ)("U")
    construction_corpus.populate_standard_sums(
        tmp_path, (plane,), max_rank=2, max_content=2
    )
    cards = {
        path.stem: Lattice.model_validate(corpus.front_matter(corpus.read_card(path)))
        for path in (tmp_path / "lattices").glob("*.md")
    }
    scaled_gram = ((0, 2), (2, 0))
    source_tag = next(tag for tag, card in cards.items() if card.gram_tensor == scaled_gram)

    construction_corpus.populate_overlattices_of_cards(
        tmp_path, (source_tag,), max_rank=2, max_content=2
    )

    updated = {
        path.stem: Lattice.model_validate(corpus.front_matter(corpus.read_card(path)))
        for path in (tmp_path / "lattices").glob("*.md")
    }
    assert len(updated[source_tag].morphisms) == 3
    assert all(
        records.morphism_problems(morphism, updated[source_tag], updated[morphism.target]) == []
        for morphism in updated[source_tag].morphisms
    )


def test_standard_products_keep_both_tensor_presentations(tmp_path: Path) -> None:
    (tmp_path / "lattices").mkdir()
    (tmp_path / corpus.RETIRED_FILE).write_text(yaml.safe_dump({}))
    category = Lattices(ZZ)
    plane, a2 = category("U"), category("A2")

    construction_corpus.populate_standard_products(
        tmp_path, (plane, a2), max_rank=4, max_content=1,
        max_inclusions_per_source=0,
    )

    grams = corpus.gram_index(tmp_path)
    left = category.tensor_product((plane, a2))
    right = category.tensor_product((a2, plane))
    left_key = corpus.gram_key(records.gram_tensor(construction_corpus._gram_rows(left)))
    right_key = corpus.gram_key(records.gram_tensor(construction_corpus._gram_rows(right)))
    assert left_key != right_key
    assert left_key in grams and right_key in grams
