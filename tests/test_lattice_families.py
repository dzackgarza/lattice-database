"""Families of lattices in several parameters, and lattices addressed by a construction."""

import json
import shutil
from fractions import Fraction
from hashlib import sha256
from itertools import islice
from pathlib import Path

import frontmatter
import pytest
from pydantic import ValidationError

from latticedb import corpus, presentation
from latticedb.addresses import Addresses, multiplicities
from latticedb.catalogues import LatticeFamily

ROOT = Path(__file__).parents[1]
HELD = ("0001", "0002", "0012", "0015", "0016", "3ICW")
OG6 = ("og6-polarized-split", "og6-polarized-nonsplit-4t-1", "og6-polarized-nonsplit-4t-2")
PARAMETRIC = (*OG6, "k3-polarized", "root-a", "root-b", "root-c", "root-d", "root-e", "odd-unimodular", "even-unimodular")


def _shipped(slug: str) -> LatticeFamily:
    return LatticeFamily.model_validate(frontmatter.load(str(ROOT / corpus.LATTICE_FAMILIES / f"{slug}.md")).metadata)


def _family(**overrides: object) -> dict[str, object]:
    return {
        "slug": "plane-and-line",
        "name": "A twisted plane and a line",
        "parameters": {"m": {"minimum": 1}, "d": {"minimum": 1}},
        "constraints": ["m % 2 == 1"],
        "construction": "Sum(Scale(m, II(1, 1)), Line(-2*d))",
        "rank": 3,
        "signature": [1, 2],
        **overrides,
    }


def _expanded(family: LatticeFamily, values: dict[str, int]) -> presentation.Matrix:
    def stored(tag: str) -> presentation.Matrix:
        raise AssertionError(f"{family.slug} names the record {tag}")

    return presentation.expand(family.member(values), stored)


def _signature(gram: presentation.Matrix) -> tuple[int, int]:
    """The signature by symmetric elimination over the rationals."""
    rows = [list(row) for row in gram]
    signs = [0, 0]
    while rows:
        size = len(rows)
        pivot = next((i for i in range(size) if rows[i][i]), None)
        if pivot is None:
            i, j = next((i, j) for i in range(size) for j in range(size) if rows[i][j])
            rows[i] = [a + b for a, b in zip(rows[i], rows[j], strict=True)]
            for row in rows:
                row[i] += row[j]
            pivot = i
        value = rows[pivot][pivot]
        signs[value < 0] += 1
        head = rows[pivot]
        rows = [[row[j] - row[pivot] * head[j] / value for j in range(size) if j != pivot] for i, row in enumerate(rows) if i != pivot]
    return signs[0], signs[1]


@pytest.fixture
def held(tmp_path: Path) -> Path:
    """A corpus with six lattices, the shipped families in parameters, and one family of sums."""
    (tmp_path / corpus.LATTICES).mkdir()
    for tag in HELD:
        shutil.copy(corpus.card_path(ROOT, tag), corpus.card_path(tmp_path, tag))
    shutil.copy(ROOT / corpus.RETIRED_FILE, tmp_path)
    (tmp_path / corpus.LATTICE_FAMILIES).mkdir()
    for slug in PARAMETRIC:
        shutil.copy(ROOT / corpus.LATTICE_FAMILIES / f"{slug}.md", tmp_path / corpus.LATTICE_FAMILIES)
    corpus.gram_index(tmp_path)
    return tmp_path


def _snapshot(root: Path) -> dict[str, bytes]:
    return {str(path.relative_to(root)): path.read_bytes() for path in root.rglob("*") if path.is_file()}


def _window(root: Path, slug: str, *, containing: str | None = None, start: int = 0, count: int | None = None, maximum_rank: int | None = None) -> list[dict[str, object]]:
    return [dict(found) for found in Addresses(root).window(slug, containing=containing, start=start, count=count, maximum_rank=maximum_rank)]


@pytest.mark.parametrize("slug", PARAMETRIC)
def test_the_first_members_of_a_shipped_family_have_its_rank_and_signature(slug: str) -> None:
    family = _shipped(slug)
    members = list(islice(family.window(), 10))
    assert len(members) == (3 if slug == "root-e" else 10)
    for values in members:
        gram = _expanded(family, values)
        assert len(gram) == presentation.evaluate(family.rank, values)
        assert _signature(gram) == tuple(presentation.evaluate(count, values) for count in family.signature)


@pytest.mark.parametrize("slug", OG6)
def test_an_og6_family_keeps_the_tensors_of_its_former_template(slug: str) -> None:
    plane = ((0, 1, 0, 0, 0, 0, 0), (1, 0, 0, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0, 0), (0, 0, 1, 0, 0, 0, 0))
    family = _shipped(slug)
    (name,) = family.parameters
    for value in range(1, 11):
        tail = {
            "og6-polarized-split": ((-2, 0, 0), (0, -2, 0), (0, 0, -2 * value)),
            "og6-polarized-nonsplit-4t-1": ((-2, 0, 0), (0, -2, 1), (0, 1, -2 * value)),
            "og6-polarized-nonsplit-4t-2": ((-2, 0, 1), (0, -2, 1), (1, 1, -2 * value)),
        }[slug]
        assert _expanded(family, {name: value}) == (*plane, *((0, 0, 0, 0, *row) for row in tail))


def test_the_polarized_k3_lattice_of_degree_six_has_its_exact_tensor() -> None:
    gram = _expanded(_shipped("k3-polarized"), {"d": 3})
    planes = {(0, 1): 1, (2, 3): 1}
    diagonal = {(i, i): -2 for i in range(4, 20)} | {(20, 20): -6}
    chains = {(start + i, start + i + 1): 1 for start in (4, 12) for i in range(6)}
    branches = {(start + 2, start + 7): 1 for start in (4, 12)}
    upper = planes | diagonal | chains | branches
    assert gram == tuple(tuple(Fraction(upper.get((min(i, j), max(i, j)), 0)) for j in range(21)) for i in range(21))


def test_inadmissible_parameters_are_refused_by_name() -> None:
    even = _shipped("even-unimodular")
    with pytest.raises(ValueError, match=r"even-unimodular needs \(p - q\) % 8 == 0"):
        even.member({"p": 2, "q": 3})
    with pytest.raises(ValueError, match="q = 0 is out of the bounds of even-unimodular"):
        even.member({"p": 8, "q": 0})
    with pytest.raises(ValueError, match="has the parameters p, q"):
        even.member({"p": 1})
    with pytest.raises(ValueError, match="r = 9 is out of the bounds of root-e"):
        _shipped("root-e").member({"r": 9})


@pytest.mark.parametrize(
    ("overrides", "message"),
    [
        ({"parameters": {"2d": {"minimum": 1}}}, "identifier"),
        ({"construction": "Sum(Scale(m, II(1, 1)), Line(-2*e))"}, "e is not a parameter"),
        ({"construction": "Sum(Scale(m, II(1, 1)), Line(-2))"}, "each parameter occurs"),
        ({"construction": "Sum(Scale(m, II(1, 1)), Line(2**d))"}, "integer arithmetic"),
        ({"construction": "Sum(Scale(m, II(1, 1)), Line(d + True))"}, "integer arithmetic"),
        ({"construction": "Sum(Scale(m, II(1, 1)), Line(d + 1.5))"}, "integer arithmetic"),
        ({"construction": "Sum(Scale(m, Twist(1, 1)), Line(-2*d))"}, "is not Root"),
        ({"construction": "Sum(Scale(m, II(1, 1)), Line(-2*d)"}, "is not an expression"),
        ({"constraints": ["m % 2"]}, "is not a comparison"),
        ({"rank": "n"}, "n is not a parameter"),
        ({"parameters": {}}, "at least 1 item"),
    ],
)
def test_a_malformed_family_is_refused(overrides: dict[str, object], message: str) -> None:
    LatticeFamily.model_validate(_family())
    with pytest.raises(ValidationError, match=message):
        LatticeFamily.model_validate(_family(**overrides))


def test_a_window_lists_the_admissible_members_by_the_sum_of_their_parameters() -> None:
    family = LatticeFamily.model_validate(_family())
    assert list(islice(family.window(), 6)) == [{"m": 1, "d": 1}, {"m": 1, "d": 2}, {"m": 3, "d": 1}, {"m": 1, "d": 3}, {"m": 3, "d": 2}, {"m": 1, "d": 4}]


def test_the_windows_of_bounded_rank_have_exactly_the_admissible_members(held: Path) -> None:
    before = _snapshot(held)
    ranks = {"root-a": range(1, 9), "root-b": range(2, 9), "root-c": range(2, 9), "root-d": range(4, 9), "root-e": range(6, 9)}
    for slug, admissible in ranks.items():
        assert [found["parameters"] for found in _window(held, slug, maximum_rank=8)] == [{"r": rank} for rank in admissible]
    odd = [found["parameters"] for found in _window(held, "odd-unimodular", maximum_rank=8)]
    expected = [{"p": p, "q": q} for p in range(9) for q in range(9) if 1 <= p + q <= 8]
    assert sorted(map(repr, odd)) == sorted(map(repr, expected))
    even = [found["parameters"] for found in _window(held, "even-unimodular", maximum_rank=8)]
    assert even == [{"p": p, "q": p} for p in range(1, 5)]
    assert {"p": 9, "q": 1} in [found["parameters"] for found in _window(held, "even-unimodular", maximum_rank=10)]
    assert [found["tag"] for found in _window(held, "root-a", maximum_rank=3)] == ["0002", "0012", None]
    for slug in ("k3-polarized", *OG6):
        (name,) = _shipped(slug).parameters
        assert [found["parameters"] for found in _window(held, slug, count=10)] == [{name: value} for value in range(1, 11)]
        assert _window(held, slug, start=7, count=2) == _window(held, slug, count=10)[7:9]
    with pytest.raises(ValueError, match="the rank does not bound the parameter d of k3-polarized"):
        _window(held, "k3-polarized", maximum_rank=30)
    with pytest.raises(ValueError, match="k3-polarized has no last member"):
        _window(held, "k3-polarized")
    assert _snapshot(held) == before


def test_constructions_with_one_tensor_share_a_tag_and_its_certificates(held: Path) -> None:
    before = _snapshot(held)
    addresses = Addresses(held)
    found = [addresses.construction(text) for text in ("Line(2)", "Root(A, 1)", "Scale(2, I(1, 0))")]
    assert {entry["tag"] for entry in found} == {"0002"}
    assert len({entry["encoding"] for entry in found}) == 3
    digest = "affaff1eeafc68eff2de00c941c0cd000391a20a64ced584ebb0221226ad0939"
    assert [entry["certifications"]["definite.automorphism_group_order"] for entry in found] == [digest] * 3
    assert all(presentation.encode(presentation.parse(entry["construction"])).hex() == entry["encoding"] for entry in found)

    assert [addresses.construction(text)["tag"] for text in ("I(1, 1)", "Sum(Line(1), Line(-1))", "Gram([[1, 0], [0, -1]])")] == ["0015"] * 3
    assert addresses.construction("Sum(Line(-1), Line(1))")["tag"] is None
    assert addresses.construction("Sum(Tag('0002'), Tag('0016'))")["gram_tensor"] == [[2, 0, 0], [0, 0, 1], [0, 1, 0]]
    with pytest.raises(KeyError, match="ZZZZ is not the tag of a lattice"):
        addresses.construction("Tag('ZZZZ')")
    assert _snapshot(held) == before


def test_evidence_stored_at_one_address_is_read_at_an_equal_one(held: Path) -> None:
    path = corpus.card_path(held, "0015")
    card = corpus.read_card(path)
    digest = sha256(b"a certified value").hexdigest()
    fields = corpus.front_matter(card)
    fields["certifications"] = {"form.integer_valued": digest}
    corpus.write_card(path, fields, card.content)
    addresses = Addresses(held)
    assert addresses.construction("I(1, 1)")["certifications"] == {"form.integer_valued": digest}
    assert addresses.member("odd-unimodular", {"p": 1, "q": 1})["certifications"] == {"form.integer_valued": digest}


def test_a_member_of_a_family_of_sums_is_a_construction_of_stored_blocks(held: Path) -> None:
    record = {"slug": "small-sums", "name": "Small sums", "blocks": ["0002", "3ICW"], "minimum_length": 2, "maximum_rank": 3}
    (held / corpus.LATTICE_FAMILIES / "small-sums.md").write_text("---\n" + json.dumps(record) + "\n---\n")
    addresses = Addresses(held)
    member = addresses.member("small-sums", multiplicities(["3ICW=1", "0002=2"]))
    assert member == {"family": "small-sums", "blocks": {"0002": 2, "3ICW": 1}, "tag": None, "gram_tensor": [[2, 0, 0], [0, 2, 0], [0, 0, -1]]}
    assert addresses.construction("Sum((Tag('0002'), 2), Tag('3ICW'))")["gram_tensor"] == member["gram_tensor"]
    assert len(_window(held, "small-sums")) == 7
    with pytest.raises(ValueError, match="is stated twice"):
        multiplicities(["d=1", "d=2"])
    with pytest.raises(KeyError, match="absent is not a family of lattice-families/"):
        addresses.member("absent", {})
