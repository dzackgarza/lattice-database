"""One exact and deterministic encoding of lattice constructions and explicit matrices.

A presentation is a construction or an explicit matrix. `expand` gives the ordered Gram tensor of a
construction. `encode` writes a presentation as deterministic CBOR (RFC 8949, section 4.2): an array whose
first entry is the opcode. A changed meaning takes a new opcode, so the opcode is the version. Two
presentations with one tensor have different encodings, and the tensor alone decides the permanent tag.
"""

from __future__ import annotations

import ast
import operator
from collections.abc import Callable, Iterable, Mapping, Sequence
from dataclasses import dataclass
from enum import IntEnum
from fractions import Fraction
from itertools import groupby
from math import lcm

import cbor2

_COMPARISONS: dict[type[ast.cmpop], Callable[[int, int], bool]] = {
    ast.Eq: operator.eq,
    ast.NotEq: operator.ne,
    ast.Lt: operator.lt,
    ast.LtE: operator.le,
    ast.Gt: operator.gt,
    ast.GtE: operator.ge,
}

type Matrix = tuple[tuple[Fraction, ...], ...]


class Op(IntEnum):
    """The opcodes. A number is never used again for another meaning."""

    ROOT = 0
    ODD = 1
    EVEN = 2
    LINE = 3
    SCALE = 4
    SUM = 5
    STORED = 6
    DENSE_SYMMETRIC = 8
    SPARSE_SYMMETRIC = 9
    DENSE_RECTANGULAR = 10
    SPARSE_RECTANGULAR = 11


@dataclass(frozen=True, slots=True)
class Root:
    """The root lattice of an irreducible type in its simple roots, positive definite.

    The basis and the root lengths are those of the preamble's root lattice, whose form is the negative of
    this one: the form is `D A` with the Cartan matrix `A` and its least positive integral symmetrizer `D`.
    """

    letter: str
    rank: int

    def __post_init__(self) -> None:
        least = {"A": 1, "B": 2, "C": 2, "D": 4, "E": 6, "F": 4, "G": 2}
        greatest = {"E": 8, "F": 4, "G": 2}
        if self.letter not in least or not least[self.letter] <= self.rank <= greatest.get(self.letter, self.rank):
            raise ValueError(f"there is no irreducible root system {self.letter}{self.rank} in this list")


@dataclass(frozen=True, slots=True)
class Odd:
    """`I(p, q)`: the diagonal form with p entries 1 and then q entries -1."""

    p: int
    q: int

    def __post_init__(self) -> None:
        if self.p < 0 or self.q < 0 or self.p + self.q == 0:
            raise ValueError(f"I({self.p}, {self.q}) needs p, q >= 0 and p + q >= 1")


@dataclass(frozen=True, slots=True)
class Even:
    """`II(p, q)`: min(p, q) copies of the hyperbolic plane, then |p - q|/8 copies of `E8`, scaled by -1 when q > p."""

    p: int
    q: int

    def __post_init__(self) -> None:
        if self.p < 1 or self.q < 1 or (self.p - self.q) % 8:
            raise ValueError(f"II({self.p}, {self.q}) needs p, q >= 1 and p - q divisible by 8")


@dataclass(frozen=True, slots=True)
class Line:
    """`Line(a)`: the form of rank 1 with the value a on its basis vector."""

    value: Fraction


@dataclass(frozen=True, slots=True)
class Scale:
    """`Scale(n, L)`: the form of L multiplied by n, in the same basis."""

    factor: int
    lattice: Construction


@dataclass(frozen=True, slots=True)
class Sum:
    """`Sum(L, (M, m), ...)`: the ordered orthogonal sum, where equal neighbours are one term with their multiplicity."""

    terms: tuple[tuple[Construction, int], ...]

    def __post_init__(self) -> None:
        if not self.terms or any(copies < 1 for _, copies in self.terms):
            raise ValueError("a sum has a term, and each multiplicity is positive")
        joined = tuple((lattice, sum(copies for _, copies in group)) for lattice, group in groupby(self.terms, key=lambda term: term[0]))
        object.__setattr__(self, "terms", joined)


@dataclass(frozen=True, slots=True)
class Stored:
    """The stored presentation of the record with this permanent tag."""

    tag: str


@dataclass(frozen=True, slots=True)
class Gram:
    """`Gram([[a, b], [b, c]])`: an explicit symmetric matrix."""

    rows: Matrix

    def __post_init__(self) -> None:
        if any(len(row) != len(self.rows) for row in self.rows) or self.rows != tuple(zip(*self.rows, strict=True)):
            raise ValueError("a Gram tensor is a symmetric square matrix")


@dataclass(frozen=True, slots=True)
class Rectangular:
    """An explicit matrix with no symmetry, such as the matrix of a morphism."""

    rows: Matrix

    def __post_init__(self) -> None:
        if len({len(row) for row in self.rows}) > 1:
            raise ValueError("the rows of a matrix have one length")


type Construction = Root | Odd | Even | Line | Scale | Sum | Stored | Gram


def _symmetric(diagonal: Sequence[int], bonds: Mapping[tuple[int, int], int]) -> Matrix:
    size = range(len(diagonal))
    return tuple(tuple(Fraction(diagonal[i] if i == j else bonds.get((min(i, j), max(i, j)), 0)) for j in size) for i in size)


def _root(letter: str, rank: int) -> Matrix:
    path = {(i, i + 1): -1 for i in range(rank - 1)}
    last = rank - 1
    match letter:
        case "A":
            return _symmetric([2] * rank, path)
        case "B":
            return _symmetric([4] * last + [2], {bond: -2 for bond in path})
        case "C":
            return _symmetric([2] * last + [4], path | {(last - 1, last): -2})
        case "D":
            return _symmetric([2] * rank, {(i, i + 1): -1 for i in range(rank - 2)} | {(rank - 3, last): -1})
        case "E":
            return _symmetric([2] * rank, {(i, i + 1): -1 for i in range(rank - 2)} | {(2, last): -1})
        case "F":
            return _symmetric([4, 4, 2, 2], {(0, 1): -2, (1, 2): -2, (2, 3): -1})
        case _:
            return _symmetric([2, 6], {(0, 1): -3})


def orthogonal_sum(blocks: Sequence[Matrix]) -> Matrix:
    """The block-diagonal matrix of `blocks` in this order."""
    size, start, rows = sum(len(block) for block in blocks), 0, []
    for block in blocks:
        after = size - start - len(block)
        rows += [(Fraction(0),) * start + tuple(row) + (Fraction(0),) * after for row in block]
        start += len(block)
    return tuple(rows)


def expand(lattice: Construction, stored: Callable[[str], Matrix]) -> Matrix:
    """The ordered Gram tensor of `lattice`; `stored` gives that of the record with a tag."""
    match lattice:
        case Root(letter, rank):
            return _root(letter, rank)
        case Odd(p, q):
            return _symmetric([1] * p + [-1] * q, {})
        case Even(p, q):
            sign = Scale(-1 if q > p else 1, Root("E", 8))
            return orthogonal_sum([_symmetric([0, 0], {(0, 1): 1})] * min(p, q) + [expand(sign, stored)] * (abs(p - q) // 8))
        case Line(value):
            return ((value,),)
        case Scale(factor, inner):
            return tuple(tuple(factor * value for value in row) for row in expand(inner, stored))
        case Sum(terms):
            return orthogonal_sum([block for inner, copies in terms for block in [expand(inner, stored)] * copies])
        case Stored(tag):
            return stored(tag)
        case Gram(rows):
            return rows


def _shorter(dense: Op, sparse: Op, shape: list[int], entries: Sequence[Fraction]) -> list[object]:
    """The entries over their least common denominator, dense or as gaps and nonzero numerators, whichever has fewer bytes."""
    denominator = lcm(*(value.denominator for value in entries))
    numerators = [int(value * denominator) for value in entries]
    pairs, previous = [], -1
    for position, value in enumerate(numerators):
        if value:
            pairs += [position - previous - 1, value]
            previous = position
    forms: list[list[object]] = [[dense, *shape, denominator, numerators], [sparse, *shape, denominator, pairs]]
    return min(forms, key=lambda form: len(_bytes(form)))


def _entries(sparse: bool, count: int, denominator: int, stream: Sequence[int]) -> list[Fraction]:
    numerators = [0] * count if sparse else list(stream)
    if sparse:
        position = -1
        for gap, value in zip(stream[::2], stream[1::2], strict=True):
            position += gap + 1
            numerators[position] = value
    if len(numerators) != count:
        raise ValueError(f"{len(numerators)} entries are not the {count} entries of this shape")
    return [Fraction(value, denominator) for value in numerators]


def _upper(rank: int) -> list[tuple[int, int]]:
    """The positions of the upper triangle with the diagonal, by rows."""
    return [(i, j) for i in range(rank) for j in range(i, rank)]


def _items(presentation: Construction | Rectangular) -> list[object]:
    match presentation:
        case Root(letter, rank):
            return [Op.ROOT, letter, rank]
        case Odd(p, q):
            return [Op.ODD, p, q]
        case Even(p, q):
            return [Op.EVEN, p, q]
        case Line(value):
            return [Op.LINE, value.numerator, *([value.denominator] if value.denominator > 1 else [])]
        case Scale(factor, inner):
            return [Op.SCALE, factor, _items(inner)]
        case Sum(terms):
            return [Op.SUM, *(item for inner, copies in terms for item in (_items(inner), copies))]
        case Stored(tag):
            return [Op.STORED, tag]
        case Gram(rows):
            return _shorter(Op.DENSE_SYMMETRIC, Op.SPARSE_SYMMETRIC, [len(rows)], [rows[i][j] for i, j in _upper(len(rows))])
        case Rectangular(rows):
            return _shorter(Op.DENSE_RECTANGULAR, Op.SPARSE_RECTANGULAR, [len(rows), len(rows[0]) if rows else 0], [value for row in rows for value in row])


def _presentation(items: object) -> Construction | Rectangular:
    match items:
        case [Op.ROOT, str(letter), int(rank)]:
            return Root(letter, rank)
        case [Op.ODD, int(p), int(q)]:
            return Odd(p, q)
        case [Op.EVEN, int(p), int(q)]:
            return Even(p, q)
        case [Op.LINE, int(numerator)]:
            return Line(Fraction(numerator))
        case [Op.LINE, int(numerator), int(denominator)]:
            return Line(Fraction(numerator, denominator))
        case [Op.SCALE, int(factor), inner]:
            return Scale(factor, _construction(inner))
        case [Op.SUM, *terms]:
            return Sum(tuple((_construction(inner), copies) for inner, copies in zip(terms[::2], terms[1::2], strict=True)))
        case [Op.STORED, str(tag)]:
            return Stored(tag)
        case [Op.DENSE_SYMMETRIC | Op.SPARSE_SYMMETRIC as op, int(rank), int(denominator), list(stream)]:
            upper = _upper(rank)
            found = dict(zip(upper, _entries(op == Op.SPARSE_SYMMETRIC, len(upper), denominator, stream), strict=True))
            return Gram(tuple(tuple(found[min(i, j), max(i, j)] for j in range(rank)) for i in range(rank)))
        case [Op.DENSE_RECTANGULAR | Op.SPARSE_RECTANGULAR as op, int(rows), int(columns), int(denominator), list(stream)]:
            entries = _entries(op == Op.SPARSE_RECTANGULAR, rows * columns, denominator, stream)
            return Rectangular(tuple(tuple(entries[start : start + columns]) for start in range(0, rows * columns, columns)))
    raise ValueError(f"{items!r} is not the encoding of a presentation")


def _construction(items: object) -> Construction:
    match _presentation(items):
        case Rectangular():
            raise ValueError("a matrix without symmetry is not a lattice")
        case found:
            return found


def _bytes(items: object) -> bytes:
    return cbor2.dumps(items, canonical=True)


def encode(presentation: Construction | Rectangular) -> bytes:
    """The deterministic encoding of `presentation`."""
    return _bytes(_items(presentation))


def decode(data: bytes) -> Construction | Rectangular:
    """The presentation that `data` encodes. Bytes that `encode` does not write are refused."""
    try:
        items = cbor2.loads(data)
    except cbor2.CBORDecodeError as error:
        raise ValueError(f"{data.hex()} is not CBOR: {error}") from error
    found = _presentation(items)
    if encode(found) != data:
        raise ValueError(f"{data.hex()} is not the deterministic encoding of {found}")
    return found


def integer(node: ast.expr, parameters: Mapping[str, int]) -> int:
    """The value of integer arithmetic in `parameters`."""
    match node:
        case ast.Constant(value=int() as value) if not isinstance(value, bool):
            return value
        case ast.Name(id=name) if name in parameters:
            return parameters[name]
        case ast.UnaryOp(op=ast.USub(), operand=operand):
            return -integer(operand, parameters)
        case ast.UnaryOp(op=ast.UAdd(), operand=operand):
            return integer(operand, parameters)
        case ast.BinOp(left=left, op=ast.Add(), right=right):
            return integer(left, parameters) + integer(right, parameters)
        case ast.BinOp(left=left, op=ast.Sub(), right=right):
            return integer(left, parameters) - integer(right, parameters)
        case ast.BinOp(left=left, op=ast.Mult(), right=right):
            return integer(left, parameters) * integer(right, parameters)
        case ast.BinOp(left=left, op=ast.Mod(), right=right):
            return integer(left, parameters) % integer(right, parameters)
    raise ValueError(f"{ast.unparse(node)} is not an integer or integer arithmetic in {', '.join(parameters) or 'integers'}")


def _rational(node: ast.expr, parameters: Mapping[str, int]) -> Fraction:
    match node:
        case ast.BinOp(left=left, op=ast.Div(), right=right):
            return Fraction(integer(left, parameters), integer(right, parameters))
    return Fraction(integer(node, parameters))


def _lattice(node: ast.expr, parameters: Mapping[str, int]) -> Construction:
    match node:
        case ast.Call(func=ast.Name(id="Root"), args=[ast.Name(id=letter), rank], keywords=[]):
            return Root(letter, integer(rank, parameters))
        case ast.Call(func=ast.Name(id="I"), args=[p, q], keywords=[]):
            return Odd(integer(p, parameters), integer(q, parameters))
        case ast.Call(func=ast.Name(id="II"), args=[p, q], keywords=[]):
            return Even(integer(p, parameters), integer(q, parameters))
        case ast.Call(func=ast.Name(id="Line"), args=[value], keywords=[]):
            return Line(_rational(value, parameters))
        case ast.Call(func=ast.Name(id="Scale"), args=[factor, inner], keywords=[]):
            return Scale(integer(factor, parameters), _lattice(inner, parameters))
        case ast.Call(func=ast.Name(id="Sum"), args=terms, keywords=[]):
            return Sum(tuple(_terms(terms, parameters)))
        case ast.Call(func=ast.Name(id="Tag"), args=[ast.Constant(value=str(tag))], keywords=[]):
            return Stored(tag)
        case ast.Call(func=ast.Name(id="Gram"), args=[ast.List(elts=rows)], keywords=[]) if all(isinstance(row, ast.List) for row in rows):
            return Gram(tuple(tuple(_rational(value, parameters) for value in row.elts) for row in rows if isinstance(row, ast.List)))
    raise ValueError(f"{ast.unparse(node)} is not Root(A, r), I(p, q), II(p, q), Line(a), Scale(n, L), Sum(L, ...), Tag('0002') or Gram([[...]])")


def _terms(nodes: Iterable[ast.expr], parameters: Mapping[str, int]) -> Iterable[tuple[Construction, int]]:
    for node in nodes:
        match node:
            case ast.Tuple(elts=[inner, copies]):
                yield _lattice(inner, parameters), integer(copies, parameters)
            case _:
                yield _lattice(node, parameters), 1


def text(lattice: Construction) -> str:
    """The text that `parse` reads as `lattice`."""
    match lattice:
        case Root(letter, rank):
            return f"Root({letter}, {rank})"
        case Odd(p, q):
            return f"I({p}, {q})"
        case Even(p, q):
            return f"II({p}, {q})"
        case Line(value):
            return f"Line({value})"
        case Scale(factor, inner):
            return f"Scale({factor}, {text(inner)})"
        case Sum(terms):
            return f"Sum({', '.join(f'({text(inner)}, {copies})' if copies > 1 else text(inner) for inner, copies in terms)})"
        case Stored(tag):
            return f"Tag({tag!r})"
        case Gram(rows):
            return f"Gram([{', '.join(f'[{", ".join(map(str, row))}]' for row in rows)}])"


def _tree(text: str) -> ast.expr:
    try:
        return ast.parse(text.strip(), mode="eval").body
    except SyntaxError as error:
        raise ValueError(f"{text} is not an expression: {error.msg}") from error


def parse(text: str, parameters: Mapping[str, int] | None = None) -> Construction:
    """The construction that `text` states, such as `Sum((II(1, 1), 2), Scale(-1, Root(E, 8)), Line(-2*d))`.

    The integers are arithmetic in `parameters`. A pair in a sum is a term with its multiplicity.
    """
    return _lattice(_tree(text), parameters or {})


def evaluate(text: int | str, parameters: Mapping[str, int]) -> int:
    """The value of an integer, or of a text that states integer arithmetic in `parameters`."""
    return text if isinstance(text, int) else integer(_tree(text), parameters)


def holds(text: str, parameters: Mapping[str, int]) -> bool:
    """Whether the comparison `text` of integer arithmetic in `parameters`, such as `(p - q) % 8 == 0`, is true."""
    match _tree(text):
        case ast.Compare(left=left, ops=[sign], comparators=[right]) if type(sign) in _COMPARISONS:
            return _COMPARISONS[type(sign)](integer(left, parameters), integer(right, parameters))
    raise ValueError(f"{text} is not a comparison of integer arithmetic")


def names(text: int | str) -> set[str]:
    """The names in `text` that are not constructions or types of root systems."""
    if isinstance(text, int):
        return set()
    tree = _tree(text)
    called = {id(node.func) for node in ast.walk(tree) if isinstance(node, ast.Call)}
    letters = {id(node.args[0]) for node in ast.walk(tree) if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "Root" and node.args}
    return {node.id for node in ast.walk(tree) if isinstance(node, ast.Name) and id(node) not in called | letters}
