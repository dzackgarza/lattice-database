"""The encoding of constructions and explicit matrices is exact and deterministic."""

from fractions import Fraction
from typing import TYPE_CHECKING

import pytest

from latticedb.presentation import (
    Construction,
    Even,
    Gram,
    Line,
    Matrix,
    Odd,
    Rectangular,
    Root,
    Scale,
    Stored,
    Sum,
    decode,
    encode,
    expand,
    parse,
)

if TYPE_CHECKING:
    from sage_extensions.categories.lattices import Lattices

E8 = Root("E", 8)
TYPES = [*(("A", r) for r in range(1, 9)), *(("B", r) for r in range(2, 9)), *(("C", r) for r in range(2, 9)), *(("D", r) for r in range(4, 9)), ("E", 6), ("E", 7), ("E", 8), ("F", 4), ("G", 2)]


def preamble_rows(lattice: Lattices.ParentMethods) -> list[list[int]]:
    gram, size = lattice.gram_tensor(), range(int(lattice.module_rank()))
    return [[int(gram[i, j]) for j in size] for i in size]


def exact(*rows: list[int | str]) -> Matrix:
    return tuple(tuple(Fraction(value) for value in row) for row in rows)


def tensor(lattice: Construction) -> Matrix:
    return expand(lattice, {"0002": exact([2])}.__getitem__)


@pytest.mark.parametrize(
    "stated",
    [
        *(Root(letter, rank) for letter, rank in TYPES),
        Odd(3, 0),
        Odd(1, 2),
        Even(1, 1),
        Even(3, 19),
        Line(Fraction(-(2**64) - 1)),
        Line(Fraction(1, 10**40 + 1)),
        Scale(-1, E8),
        Sum(((Even(1, 1), 2), (Scale(-1, E8), 2), (Line(Fraction(-6)), 1))),
        Stored("0002"),
        Gram(exact([0, 0, 0], [0, 0, 0], [0, 0, 0])),
        Gram(exact([2**53 + 1, 2**64], [2**64, -(2**64) - 1])),
        Gram(exact(["2/3", "1/3"], ["1/3", f"5/{10**30 + 57}"])),
        Gram(expand(Even(3, 19), dict[str, Matrix]().__getitem__)),
        Rectangular(exact([1, 0, 2], [0, -1, 0])),
        Rectangular(exact([1, 2], [3, 4])),
        Rectangular(exact([0] * 9, [0] * 8 + [7])),
    ],
    ids=str,
)
def test_a_presentation_returns_from_its_encoding(stated: Construction | Rectangular) -> None:
    assert decode(encode(stated)) == stated


def test_the_encodings_have_the_stated_bytes() -> None:
    assert encode(Even(3, 19)).hex() == "83020313"
    assert encode(Gram(exact([0, 0, 0], [0, 0, 0], [0, 0, 0]))).hex() == "8409030180"
    assert encode(Gram(exact([2, 1], [1, 2]))).hex() == "840802018302" + "0102"
    assert encode(Gram(exact([0, 0, 0], [0, 0, 1], [0, 1, 0]))).hex() == "84090301820401"
    assert encode(Rectangular(exact([1, 2], [3, 4]))).hex() == "850a0202018401020304"


def test_equal_neighbours_of_a_sum_are_one_term() -> None:
    plane = Even(1, 1)
    assert Sum(((plane, 1), (plane, 1), (E8, 1), (plane, 1))) == Sum(((plane, 2), (E8, 1), (plane, 1)))


@pytest.mark.parametrize("data", ["841802031301", "83021803" + "13", "8409030280", "820001", "8306", "8408020183020102f6", "8501"])
def test_other_bytes_are_refused(data: str) -> None:
    with pytest.raises(ValueError):
        decode(bytes.fromhex(data))


def test_the_constructions_give_their_ordered_tensors() -> None:
    assert tensor(parse("Line(2)")) == tensor(parse("Root(A, 1)")) == tensor(parse("Scale(2, I(1, 0))")) == tensor(parse("Tag('0002')")) == exact([2])
    assert len({encode(parse(text)) for text in ("Line(2)", "Root(A, 1)", "Scale(2, I(1, 0))")}) == 3
    assert tensor(parse("I(1, 1)")) == tensor(parse("Sum(Line(1), Line(-1))")) == exact([1, 0], [0, -1])
    assert tensor(parse("Sum(Line(-1), Line(1))")) == exact([-1, 0], [0, 1])
    assert tensor(parse("Sum((II(1, 1), 2), Gram([[-2, 1], [1, -2*t]]))", {"t": 3})) == exact(
        [0, 1, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 0, -2, 1], [0, 0, 0, 0, 1, -6]
    )
    assert tensor(Even(3, 19)) == tensor(parse("Sum((II(1, 1), 3), (Scale(-1, Root(E, 8)), 2))"))
    assert tensor(Even(9, 1)) == tensor(parse("Sum(II(1, 1), Root(E, 8))"))


@pytest.mark.parametrize("text", ["II(2, 3)", "I(0, 0)", "Root(D, 3)", "Root(H, 3)", "Line(x)", "Sum()", "Sum((I(1, 0), 0))", "open('a')", "Line(2", "Gram([[1, 2], [3, 4]])"])
def test_an_inadmissible_construction_is_refused(text: str) -> None:
    with pytest.raises(ValueError):
        parse(text)


@pytest.mark.parametrize("letter, rank", TYPES)
def test_a_root_lattice_is_the_negative_of_the_preambles(letter: str, rank: int) -> None:
    from sage_extensions.categories.lattices import Lattices

    assert tensor(Root(letter, rank)) == exact(*([-value for value in row] for row in preamble_rows(Lattices.root_lattice(letter, rank))))


@pytest.mark.parametrize("p, q", [(1, 1), (2, 10), (10, 2), (3, 19)])
def test_the_unimodular_lattices_are_those_of_the_preamble(p: int, q: int) -> None:
    from sage_extensions.categories.lattices import Lattices

    assert tensor(Even(p, q)) == exact(*preamble_rows(Lattices.IIPQ(p, q)))
    assert tensor(Odd(p, q)) == exact(*preamble_rows(Lattices.IPQ(p, q)))
