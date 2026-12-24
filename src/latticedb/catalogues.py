"""Typed records for lattice groups, genera, polytopes, and geometric constructions.

The records name mathematical objects and their defining data. Matrices and vectors
are coordinates in the bases named by their parent records. Source claims belong in
the Markdown prose with BibTeX citations.
"""

from collections.abc import Iterator, Mapping, Sequence
from hashlib import sha256
from itertools import count, takewhile
from typing import Annotated, Literal, Self

from pydantic import Field, model_validator
from pydantic_core import PydanticCustomError

from latticedb import presentation
from latticedb.model import (
    GroupData,
    OrbitGroup,
    Rational,
    Record,
    Reference,
    Slug,
    Tag,
)


class CatalogueRecord(Record):
    slug: Slug


class LieGroup(CatalogueRecord):
    """A real or complex Lie group recorded independently of any lattice realization."""

    name: str = Field(min_length=1)
    latex: str = Field(min_length=1)
    base_field: Literal["real", "complex"]
    dimension: Annotated[int, Field(ge=0)]
    real_rank: Annotated[int, Field(ge=0)] | None = None
    connected_components: Annotated[int, Field(gt=0)] | None = None
    lie_algebra: str | None = None
    orthogonal_signature: Annotated[tuple[int, int], Field(strict=False)] | None = None
    maximal_compact_factors: Annotated[tuple[Slug, ...], Field(strict=False)] = ()
    references: Annotated[tuple[Reference, ...], Field(strict=False)] = ()

    @model_validator(mode="after")
    def check_orthogonal_signature(self) -> Self:
        if self.orthogonal_signature is None:
            return self
        p, q = self.orthogonal_signature
        if self.base_field != "real" or p < 0 or q < p:
            raise PydanticCustomError(
                "lie_group_orthogonal_signature",
                "an orthogonal signature records the canonical real form O(p,q) with 0 <= p <= q",
            )
        return self


class ArithmeticGroup(CatalogueRecord):
    """An arithmetic subgroup of the real orthogonal group attached to a lattice."""

    name: str = Field(min_length=1)
    latex: str = Field(min_length=1)
    lattice: Tag
    ambient_lie_group: Slug
    standard_name: OrbitGroup | None = None
    parent_group: Slug | None = None
    data: GroupData = Field(default_factory=GroupData)

    @model_validator(mode="after")
    def check_parent_location(self) -> Self:
        if self.data.parent is not None:
            raise PydanticCustomError(
                "arithmetic_group_parent",
                "an arithmetic-group card names its parent by `parent_group`, not by the lattice-local `data.parent` field",
            )
        return self


class DefLatDBArchive(Record):
    label: str
    revision: Annotated[str, Field(pattern=r"^[0-9a-f]{40}$")]
    sha256: Annotated[str, Field(pattern=r"^[0-9a-f]{64}$")]
    level: Annotated[int, Field(gt=0)]

    @property
    def slug(self) -> str:
        return "deflatdb-" + sha256(self.label.encode()).hexdigest()

    def label_fields(self) -> tuple[int, int, int, int, str]:
        rank, positive, determinant, level, symbol = self.label.split(".", 4)
        numbers = (rank, positive, determinant, level)
        if any(not n.isascii() or not n.isdecimal() or int(n) <= 0 for n in numbers):
            raise ValueError("Invalid numeric components of DefLatDB label")
        if int(rank) != int(positive) or int(level) != self.level or not symbol.startswith("I") or "/" in symbol or "\\" in symbol:
            raise ValueError("Invalid reduced DefLatDB genus label")
        return int(rank), int(positive), int(determinant), int(level), symbol


class LatticeGenus(CatalogueRecord):
    """A genus of integral quadratic lattices; member tags name isometry classes."""

    signature: Annotated[tuple[int, int], Field(strict=False)]
    determinant: int
    parity: Literal["even", "odd"]
    symbol: str = Field(min_length=1)
    representative_tags: list[Tag]
    class_number: Annotated[int, Field(gt=0)] | None = None
    representatives_complete: bool = False
    mass: Rational | None = None
    source: DefLatDBArchive | None = None

    @model_validator(mode="after")
    def check_genus(self) -> Self:
        if len(set(self.representative_tags)) != len(self.representative_tags):
            raise PydanticCustomError(
                "genus_members",
                "a genus lists each representative tag at most once",
            )
        if self.source is not None:
            rank, positive, determinant, _, symbol = self.source.label_fields()
            if (self.slug != self.source.slug or self.signature != (positive, rank - positive)
                or self.determinant != determinant or self.symbol != symbol
                or self.parity != ("even" if symbol.startswith("II") else "odd")
                or self.representative_tags or not self.representatives_complete
                or self.class_number is None or self.mass is None or self.mass <= 0):
                raise ValueError("A source-backed complete genus must agree with its archive label and hold a positive class number and mass")
        elif self.representatives_complete and self.class_number != len(self.representative_tags):
            raise PydanticCustomError("genus_complete", "a complete list has exactly its stated class number")
        return self


class Bounds(Record):
    """The integers that a parameter of a family takes: from `minimum` on, up to `maximum` when there is one."""

    minimum: int
    maximum: int | None = None


class LatticeFamily(CatalogueRecord):
    """A family of lattices given by one construction whose integers are arithmetic in named parameters.

    A member is named by the slug and its parameters. It has no tag and no card of its own: its tensor
    decides which record it is, if there is one. `rank` and `signature` can be arithmetic in the
    parameters too, and `rank` does not fall when a parameter grows.
    """

    name: str = Field(min_length=1)
    parameters: Annotated[dict[str, Bounds], Field(min_length=1)]
    constraints: Annotated[tuple[str, ...], Field(strict=False)] = ()
    construction: str
    rank: int | str
    signature: Annotated[tuple[int | str, int | str], Field(strict=False)]

    @model_validator(mode="after")
    def check_expressions(self) -> Self:
        if not all(name.isidentifier() for name in self.parameters):
            raise PydanticCustomError("family_parameter", "a parameter is an identifier")
        expressions = (self.construction, self.rank, *self.signature, *self.constraints)
        try:
            unknown = set().union(*map(presentation.names, expressions)) - set(self.parameters)
            least = {name: bounds.minimum for name, bounds in self.parameters.items()}
            for text in (self.rank, *self.signature):
                presentation.evaluate(text, dict.fromkeys(unknown, 0) | least)
            admitted = [presentation.holds(text, dict.fromkeys(unknown, 0) | least) for text in self.constraints]
            if not unknown and all(admitted):
                presentation.parse(self.construction, least)
        except ValueError as error:
            raise PydanticCustomError("family_expression", "{error}", {"error": str(error)}) from None
        if unknown:
            raise PydanticCustomError("family_parameter", "{names} is not a parameter of the family", {"names": ", ".join(sorted(unknown))})
        if presentation.names(self.construction) != set(self.parameters):
            raise PydanticCustomError("family_parameter", "each parameter occurs in the construction")
        return self

    def refusal(self, values: Mapping[str, int]) -> str | None:
        """Why `values` name no member, or `None` when they name one."""
        if set(values) != set(self.parameters):
            return f"{self.slug} has the parameters {', '.join(self.parameters)}"
        for name, bounds in self.parameters.items():
            if values[name] < bounds.minimum or (bounds.maximum is not None and values[name] > bounds.maximum):
                return f"{name} = {values[name]} is out of the bounds of {self.slug}"
        return next((f"{self.slug} needs {text}" for text in self.constraints if not presentation.holds(text, values)), None)

    def member(self, values: Mapping[str, int]) -> presentation.Construction:
        """The construction of the member with these parameters."""
        refusal = self.refusal(values)
        if refusal is not None:
            raise ValueError(refusal)
        return presentation.parse(self.construction, values)

    def window(self, maximum_rank: int | None = None) -> Iterator[dict[str, int]]:
        """The parameters of the members, those with the least sum of parameters first; with `maximum_rank`, of rank at most that."""
        least = {name: bounds.minimum for name, bounds in self.parameters.items()}
        spans = [None if bounds.maximum is None else bounds.maximum - bounds.minimum for bounds in self.parameters.values()]
        if maximum_rank is not None:
            spans = [self._span(name, span, least, maximum_rank) for name, span in zip(least, spans, strict=True)]
        if -1 in spans:
            return
        bounded = [span for span in spans if span is not None]
        totals = count() if len(bounded) < len(spans) else range(sum(bounded) + 1)
        for total in totals:
            for steps in _compositions(total, spans):
                values = {name: value + step for (name, value), step in zip(least.items(), steps, strict=True)}
                if self.refusal(values) is None and (maximum_rank is None or presentation.evaluate(self.rank, values) <= maximum_rank):
                    yield values

    def _span(self, name: str, span: int | None, least: Mapping[str, int], maximum_rank: int) -> int:
        """How far `name` can grow above its minimum while the rank is at most `maximum_rank` and the others are least; -1 when no value fits."""
        ranks = (presentation.evaluate(self.rank, {**least, name: least[name] + step}) for step in count())
        if span is None and next(ranks) == next(ranks):
            raise ValueError(f"the rank does not bound the parameter {name} of {self.slug}")
        steps = count() if span is None else range(span + 1)
        return sum(1 for _ in takewhile(lambda step: presentation.evaluate(self.rank, {**least, name: least[name] + step}) <= maximum_rank, steps)) - 1


def _compositions(total: int, spans: Sequence[int | None]) -> Iterator[tuple[int, ...]]:
    """The tuples of nonnegative integers within `spans` with the sum `total`, in descending lexicographic order."""
    first, *later = spans
    greatest = total if first is None else min(total, first)
    if not later:
        if greatest == total:
            yield (total,)
        return
    for step in range(greatest, -1, -1):
        for rest in _compositions(total - step, later):
            yield (step, *rest)


class SumFamily(CatalogueRecord):
    """The orthogonal sums of an ordered list of indecomposable lattices, stated once instead of one card each.

    A member is a nondecreasing sequence of `blocks` whose length and rank are within the bounds; its
    Gram tensor is the block-diagonal one in that order. The slug names this rule, so its blocks,
    bounds and order never change. `tags` gives the members in the order of `latticedb.sum_family`
    their permanent tags, as runs of consecutive tags; a family without it has members without tags.
    `cards` names the tags of the runs that had a card of their own when the record was written.
    """

    name: str = Field(min_length=1)
    blocks: Annotated[tuple[Tag, ...], Field(strict=False, min_length=1)]
    minimum_length: Annotated[int, Field(ge=1)]
    maximum_length: Annotated[int, Field(ge=1)] | None = None
    maximum_rank: Annotated[int, Field(gt=0)]
    tags: Annotated[tuple[Annotated[tuple[Tag, Annotated[int, Field(gt=0)]], Field(strict=False)], ...], Field(strict=False)] | None = None
    cards: Annotated[tuple[Tag, ...], Field(strict=False)] = ()

    @staticmethod
    def states(fields: Mapping[str, object]) -> bool:
        """Whether a record of `lattice-families/` with these fields is a family of sums, not one with parameters."""
        return "blocks" in fields

    @model_validator(mode="after")
    def check_blocks(self) -> Self:
        if len(set(self.blocks)) != len(self.blocks):
            raise PydanticCustomError("family_blocks", "each block is stated once")
        if self.maximum_length is not None and self.maximum_length < self.minimum_length:
            raise PydanticCustomError("family_length", "maximum_length is at least minimum_length")
        return self


class LatticePolytope(CatalogueRecord):
    """A lattice polytope in a based free abelian group, separate from a quadratic lattice."""

    ambient_rank: Annotated[int, Field(gt=0)]
    vertices: list[list[int]] = Field(min_length=1)
    polar: Slug | None = None
    reflexive: bool | None = None
    lattice_point_count: Annotated[int, Field(gt=0)] | None = None
    source_identifier: str | None = None
    metric_lattice: Tag | None = None
    delaunay_center: list[Rational] | None = None
    delaunay_radius_squared: Rational | None = None

    @model_validator(mode="after")
    def check_vertices(self) -> Self:
        coordinates = [tuple(row) for row in self.vertices]
        if any(len(row) != self.ambient_rank for row in coordinates) or len(set(coordinates)) != len(coordinates):
            raise PydanticCustomError(
                "polytope_vertices",
                "polytope vertices must be distinct points of the ambient lattice",
            )
        if (self.delaunay_center is None) != (self.delaunay_radius_squared is None) or (self.delaunay_center is not None and self.metric_lattice is None):
            raise PydanticCustomError(
                "delaunay_datum",
                "a Delaunay sphere needs its metric lattice, center and squared radius",
            )
        if self.delaunay_center is not None and len(self.delaunay_center) != self.ambient_rank:
            raise PydanticCustomError(
                "delaunay_center",
                "a Delaunay center has one coordinate per ambient dimension",
            )
        return self


class ToricVariety(CatalogueRecord):
    """The toric variety of the normal fan of a lattice polytope."""

    name: str = Field(min_length=1)
    polytope: Slug
    fan: Literal["normal_fan"] = "normal_fan"
    subdivision_rays: list[list[int]] | None = None


class GeometricReference(Record):
    kind: Literal["object", "family", "toric_variety"]
    slug: Slug


class GeometricMap(CatalogueRecord):
    """A map of geometric objects or families, including fibrations."""

    kind: Literal["fibration", "embedding", "construction"]
    source: GeometricReference
    target: GeometricReference
    generic_fiber: GeometricReference | None = None
    singular_locus: str | None = None

    @model_validator(mode="after")
    def check_fibration(self) -> Self:
        if self.kind == "fibration" and self.generic_fiber is None:
            raise PydanticCustomError("fibration_fiber", "a fibration must name its generic fiber")
        return self


class ModuliProblem(CatalogueRecord):
    """A specified moduli problem, distinct from local deformations of one variety."""

    name: str = Field(min_length=1)
    geometric_family: Slug
    dimension: Annotated[int, Field(ge=0)]
    polarization_orbit: Slug | None = None
    arithmetic_subgroup: Slug | None = Field(
        default=None,
        description="The arithmetic-group card of the group acting on the period domain.",
    )


class MonodromyGenerator(Record):
    loop: str = Field(min_length=1)
    matrix: list[list[int]]


class IntegralLocalSystem(CatalogueRecord):
    """An integral local system on the smooth base of a geometric family."""

    family: Slug
    degree: Annotated[int, Field(ge=0)]
    rank: Annotated[int, Field(gt=0)]
    fibration: Slug
    fiber_lattice: Tag | None = None
    monodromy_generators: list[MonodromyGenerator] = Field(default_factory=list)
    monodromy_group_structure: str | None = None

    @model_validator(mode="after")
    def check_monodromy(self) -> Self:
        if any(len(g.matrix) != self.rank or any(len(row) != self.rank for row in g.matrix) for g in self.monodromy_generators):
            raise PydanticCustomError("monodromy_matrix", "monodromy matrices act on the stated rank")
        if len({g.loop for g in self.monodromy_generators}) != len(self.monodromy_generators):
            raise PydanticCustomError("monodromy_loop", "each named loop has one monodromy matrix")
        return self


class OperatorSingularity(Record):
    coordinate: str = Field(min_length=1)
    exponents: list[Rational]


class OperatorRealization(Record):
    family: Slug
    cohomology_degree: Annotated[int, Field(ge=0)]
    period: str = Field(min_length=1)
    local_system: Slug | None = None
    relation: Literal["picard_fuchs", "factor"]


class PicardFuchsOperator(CatalogueRecord):
    """An operator sum a_i(x) theta^i over Q[x], theta = x d/dx."""

    coordinate: str = Field(min_length=1)
    normalization: str = Field(min_length=1)
    order: Annotated[int, Field(gt=0)]
    coefficients: list[list[Rational]]
    singularities: list[OperatorSingularity] = Field(default_factory=list)
    realizations: list[OperatorRealization] = Field(default_factory=list)

    @model_validator(mode="after")
    def check_order(self) -> Self:
        if len(self.coefficients) != self.order + 1 or not self.coefficients[-1] or all(c == 0 for c in self.coefficients[-1]):
            raise PydanticCustomError(
                "operator_order",
                "the highest theta coefficient is a nonzero polynomial of the stated order",
            )
        if any(not polynomial for polynomial in self.coefficients):
            raise PydanticCustomError(
                "operator_polynomial",
                "each polynomial has at least its constant coefficient",
            )
        return self
