"""One stored value as JSON, with its matrices taken out and written in the exact encoding of `latticedb.presentation`.

A matrix is a nonempty list of rows of one positive length whose entries are integers or strings `p/q` in
lowest terms with a denominator above 1. In the JSON text `{"matrix": i}` stands for matrix `i`. The JSON
text keeps integers of every size and the order of keys.
"""

from __future__ import annotations

import json
from collections.abc import Sequence
from fractions import Fraction
from itertools import count

from latticedb import presentation
from latticedb.card_serialization import rational
from latticedb.model import Yaml

MARK = "matrix"


def _is_entry(value: Yaml) -> bool:
    if type(value) is str:
        numerator, slash, denominator = value.partition("/")
        return (
            slash == "/"
            and numerator.removeprefix("-").isdecimal()
            and denominator.isdecimal()
            and denominator != "0"
            and rational(Fraction(value)) == value
        )
    return type(value) is int


def _is_matrix(value: Yaml) -> bool:
    return (
        isinstance(value, list)
        and value != []
        and all(
            isinstance(row, list)
            and row != []
            and isinstance(value[0], list)
            and len(row) == len(value[0])
            and all(_is_entry(entry) for entry in row)
            for row in value
        )
    )


def matrix_bytes(rows: Yaml) -> bytes:
    """The encoding of a matrix; a symmetric one is stored by its upper triangle."""
    assert _is_matrix(rows) and isinstance(rows, list), rows
    exact = tuple(tuple(Fraction(entry) for entry in row) for row in rows)
    symmetric = exact == tuple(zip(*exact, strict=True))
    return presentation.encode(
        presentation.Gram(exact) if symmetric else presentation.Rectangular(exact)
    )


def matrix_rows(data: bytes) -> list[Yaml]:
    """The rows of an encoded matrix, as a card writes them."""
    found = presentation.decode(data)
    assert isinstance(found, presentation.Gram | presentation.Rectangular), found
    return [[rational(entry) for entry in row] for row in found.rows]


def pack(value: Yaml) -> tuple[str, list[bytes] | None]:
    """The JSON text of `value` and its matrices."""
    matrices: list[bytes] = []
    numbers = count()

    def reduced(part: Yaml) -> Yaml:
        if _is_matrix(part):
            matrices.append(matrix_bytes(part))
            return {MARK: next(numbers)}
        if isinstance(part, dict):
            if set(part) == {MARK} and type(part[MARK]) is int:
                raise ValueError(f"{part} has the form that stands for a matrix")
            return {key: reduced(item) for key, item in part.items()}
        if isinstance(part, list):
            return [reduced(item) for item in part]
        return part

    text = json.dumps(
        reduced(value), ensure_ascii=False, separators=(",", ":"), allow_nan=False
    )
    return text, matrices or None


def unpack(content: Yaml, matrices: Sequence[bytes] | None) -> Yaml:
    """The value of a parsed JSON text and its matrices."""
    if isinstance(content, dict):
        position = content.get(MARK)
        if len(content) == 1 and type(position) is int:
            assert matrices is not None, content
            return matrix_rows(matrices[position])
        return {key: unpack(item, matrices) for key, item in content.items()}
    if isinstance(content, list):
        return [unpack(item, matrices) for item in content]
    return content
