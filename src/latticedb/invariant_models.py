"""Stored invariant blocks of lattice cards, without mathematical recomputation."""

from __future__ import annotations

from fractions import Fraction
from typing import Annotated, Literal, Self, get_args

from pydantic import Field, model_validator
from pydantic_core import PydanticCustomError

from latticedb.record_types import (
    AdeType,
    Cardinality,
    IntegerVector,
    Rational,
    Record,
    Reference,
    RootType,
    Slug,
    Summand,
    VectorList,
)

OrbitGroup = Literal["O", "O+", "SO", "SO+", "Otilde", "Otilde+", "SOtilde", "SOtilde+"]
"""The eight standard subgroups of $O(L)$."""

STANDARD_SUBGROUPS: tuple[str, ...] = get_args(OrbitGroup)
"""The keys of the eight standard subgroups, in the order the schema lists them."""

Subgroup = OrbitGroup | Slug
"""A subgroup of $O(L)$: one of the eight standard keys, or the slug of an arithmetic-group card of the same lattice, such as `gamma-en-2`."""

"""A subgroup $\\Gamma$ of $O(L)$: $S$ is the kernel of the determinant, `+` the kernel of the real spinor norm, and `tilde` the kernel of the action on $A_L$."""


OrbitCount = Annotated[int, Field(ge=0)] | Literal["aleph0"] | None
"""One coefficient: a count, `aleph0` where the owner states that there are countably many orbits, or null where it is not known."""

OrbitCounts = Annotated[tuple[OrbitCount, ...], Field(strict=False)]


class DiscriminantForm(Record):
    """The invariants of the discriminant form $(A_L, q_L)$ that a card stores, computed from the Gram tensor.

    The three are the order of the finite orthogonal group $O(A_L, q_L)$, the number of isotropic classes
    $q_L(x) = 0$, and the number of its orbits on them (theory/discriminant-forms.md).
    """

    orthogonal_group_order: Annotated[int, Field(ge=1)] = Field(
        description=(
            "The order $|O(A_L, q_L)|$ of the orthogonal group of the discriminant form, the group of the "
            "automorphisms $g$ of $A_L$ with $q_L(g x) = q_L(x)$. Computed by `latticedb certify` from the "
            "Gram tensor through the owner's discriminant quadratic form, `orthogonal_group().order()`."
        ),
    )
    isotropic_classes: Annotated[int, Field(ge=1)] = Field(
        description=(
            "The number of classes $x \\in A_L$ with $q_L(x) = 0$ in $\\mathbb{Q}/2\\mathbb{Z}$, the class $0$ "
            "among them; computed by `latticedb certify` from the owner's `isotropic_elements()`."
        ),
    )
    isotropic_orbits: Annotated[int, Field(ge=1)] = Field(
        description=(
            "The number of orbits of $O(A_L, q_L)$ on the isotropic classes. $q_L$ is constant on an orbit, so "
            "they are the orbits of the owner's maintained partition that lie inside `isotropic_elements()`."
        ),
    )
    reference: Reference | None = Field(default=None, description="The source, when a record states the numbers.")

    @model_validator(mode="after")
    def _orbits_fit_the_classes(self) -> Self:
        """The orbits of a set partition it, and every orbit holds at least one class."""
        if self.isotropic_orbits > self.isotropic_classes:
            raise ValueError(f"{self.isotropic_orbits} orbits of {self.isotropic_classes} isotropic classes")
        return self


PolarizationDegree = Annotated[str, Field(pattern=r"^[0-9]+$")]
"""The degree $2d$ of a polarization as a stored mapping keys it: its decimal text, `'2'`, `'4'`, ..."""


class PolarizationRow(Record):
    """Dutour Sikirić–Hulek's Table 4 line for one degree: the counts the table writes `#h` and `#Γ̄_h`.

    The degree is that of a numerical polarization of an Enriques surface, $h^2 = 2d$ for a primitive
    $h$ in $M(1/2) = U \\oplus E_8(-1) = \\operatorname{Num}(S)$ (arXiv:2302.01679, Section 2, p. 6).
    """

    polarizations: Annotated[int, Field(ge=0)] = Field(
        alias="#h",
        description=(
            "The number `#h` of orbits of primitive vectors of this degree in the fundamental domain of the "
            "Weyl group of $U \\oplus E_8(-1)$, which is that lattice's isometry group (arXiv:2302.01679, (8), p. 9): "
            "the polarizations of this degree up to isometry (Table 4, p. 17; Table 3, p. 16, gives a "
            "representative of each). Dutour Sikirić–Hulek state that these numbers agree with the corresponding "
            "list in Ciliberto–Dedieu–Galati–Knutsen, Appendix."
        ),
    )
    groups: Annotated[int, Field(ge=0)] = Field(
        alias="#Γ̄_h",
        description=(
            "The number of conjugacy classes of the modular groups of this degree, which Table 4 of "
            "arXiv:2302.01679, p. 17, prints as `#Γ_h` and defines in (5), p. 7, as the groups "
            "$\\Gamma_h = \\pi_N^{-1}(\\pi_M(O(M, h))) \\subset O(N)$: this is that number, the same as the number of "
            "conjugacy classes of their images $\\bar\\Gamma_h = \\pi_M(O(M, h)) \\subset O^+(\\mathbb{F}_2^{10})$, "
            "because $\\pi_N$ is onto and its kernel lies in every $\\Gamma_h$ (Question 2.1, p. 7). Stored under the "
            "key of the image, `#Γ̄_h`."
        ),
    )
    reference: Reference | None = Field(default=None, description="The source of the two counts, with its table and page.")


class PrimitiveOrbitSeries(Record):
    """The series $F_{L,\\Gamma}(z, w) = c_\\Gamma(0) + \\sum_{n \\geq 1} c_\\Gamma(n) z^n + \\sum_{n \\geq 1} c_\\Gamma(-n) w^n$ in $\\mathbb{Z}[[z, w]]$.

    For $n \\neq 0$, $c_\\Gamma(n)$ is the number of $\\Gamma$-orbits on the primitive vectors $v$ with $b(v, v) = n$.
    $c_\\Gamma(0)$ is the number of $\\Gamma$-orbits of primitive isotropic *lines*, the rank-one isotropic sublattices, which is what a $0$-cusp of the Baily–Borel boundary is: the primitive vectors of a line $\\mathbb{Z}v$ are its two generators $v$ and $-v$ and no others, since $kv$ is imprimitive for $|k| \\geq 2$, so an orbit of vectors and its negative can be one orbit of lines and the two counts are not the same count.
    A coefficient that is not known is null, and a count the owner states to be countably infinite is `aleph0`.
    """

    constant: OrbitCount = Field(
        default=None,
        description=(
            "$c_\\Gamma(0)$, the number of $\\Gamma$-orbits of primitive isotropic lines, not of primitive isotropic vectors, or `aleph0` when the owner states that there are countably many. "
            "The orbits of $v$ and of $-v$ are one line orbit unless $-v = \\gamma v$ for some $\\gamma \\in \\Gamma$, so the line count is at least half the vector count and equals it where every orbit is its own negative, as on a definite lattice, where both are 0."
        ),
    )
    planes: Annotated[int, Field(ge=0)] | None = Field(
        default=None,
        description=(
            "The number of $\\Gamma$-orbits of primitive isotropic planes, the rank-two totally isotropic sublattices: the one-dimensional boundary components of the Baily–Borel compactification. "
            "A lattice of signature $(2, n)$ with $n \\geq 1$ has them; on a definite lattice the count is 0."
        ),
    )
    z: OrbitCounts = Field(
        default=(),
        description="$c_\\Gamma(1), c_\\Gamma(2), \\dots$: the coefficients of $z, z^2, \\dots$",
    )
    w: OrbitCounts = Field(
        default=(),
        description="$c_\\Gamma(-1), c_\\Gamma(-2), \\dots$: the coefficients of $w, w^2, \\dots$",
    )
    orbit_lengths: Annotated[tuple[Annotated[int, Field(ge=1)], ...], Field(strict=False)] | None = Field(
        default=None,
        description=(
            "The sizes of the $\\Gamma$-orbits of primitive isotropic planes, in the order the citation names them, where "
            "a source states the split and not only the count. Their sum is the number of such planes and their number is "
            "the number of orbits, so a row that also states `planes` agrees with one of the two: a source that counts "
            "orbits states the count, and a source that counts 1-cusps states the total."
        ),
    )
    reference: Reference | None = Field(
        default=None,
        description="The source of the coefficients; absent when `latticedb certify` computes them.",
    )

    @model_validator(mode="after")
    def check_orbit_lengths(self) -> Self:
        lengths = self.orbit_lengths
        if lengths is None or self.planes is None:
            return self
        if len(lengths) != self.planes and sum(lengths) != self.planes:
            raise PydanticCustomError(
                "orbit_lengths_total",
                "the orbit lengths {lengths} sum to {total} and number {count}, so they agree with neither reading of planes = {planes}: a row states the number of orbits or the number of planes",
                {"lengths": list(lengths), "total": sum(lengths), "count": len(lengths), "planes": self.planes},
            )
        return self

    def coefficient(self, n: int) -> int | None:
        """$c_\\Gamma(n)$, or None when it is not stated."""
        if n == 0:
            return self.constant
        counts, index = (self.z, n - 1) if n > 0 else (self.w, -n - 1)
        return counts[index] if index < len(counts) else None

    @property
    def degrees(self) -> range:
        """The $n$ for which the series can state $c_\\Gamma(n)$."""
        return range(-len(self.w), len(self.z) + 1)


class ChamberWall(Record):
    """One wall of a chamber: its vector in the record basis, and the source's name for it."""

    name: Annotated[str, Field(min_length=1)] = Field(
        description=(
            "The wall's name as the source writes it, in TeX: `\\\\alpha_9`, `\\\\bar\\\\alpha_8`. A chamber a computation produced "
            "has no source's names: its walls are `w_1`, ..., `w_n`, in the order the computation returns them."
        ),
    )
    vector: IntegerVector = Field(description="The wall in the record basis.")


class ChamberEdge(Record):
    """One edge of a chamber's Coxeter diagram: two walls, and the order of the product of their reflections."""

    a: Annotated[str, Field(min_length=1)] = Field(description="The name of one wall of the pair.")
    b: Annotated[str, Field(min_length=1)] = Field(description="The name of the other wall.")
    order: Annotated[int, Field(ge=3)] | Literal["inf"] = Field(
        description=(
            "The $m$ with $g_{ab} = \\\\cos(\\\\pi/m)$, where $g_{ab} = b(w_a, w_b)/\\\\sqrt{b(w_a,w_a)\\\\,b(w_b,w_b)}$: "
            "the order of the product of the two reflections, and `inf` when $|g_{ab}| = 1$. "
            "A pair with $b(w_a, w_b) = 0$ is no edge and is not listed."
        ),
    )


class ParabolicOrbit(Record):
    """One orbit of maximal parabolic subdiagrams of a chamber's Coxeter diagram.

    A maximal parabolic subdiagram is a vertex at infinity of the chamber: a subdiagram each of whose
    connected components is an extended Dynkin diagram and whose rank, the number of its vertices minus
    the number of its components, is $n - 1$ (Vinberg 1972; Sterk 1991, (4.3.3), p. 18). A symmetry of
    the diagram carries one to another, and an orbit under the symmetries a source or a computation
    fixes is one class of them.
    """

    subdiagrams: Annotated[tuple[Annotated[tuple[str, ...], Field(strict=False)], ...], Field(strict=False, min_length=1)] = Field(
        description="The subdiagrams of the orbit, each as the names of its walls, in the order the walls are stored.",
    )


class CuspChamber(Record):
    """A fundamental chamber of a reflection group: at one $0$-cusp of an integral lattice of signature $(2, n)$, or of a lattice of signature $(1, n)$.

    Its walls are the source's vectors in the record basis; the Gram matrix, the Coxeter diagram
    and the wall count are computed from the card's Gram tensor (theory/orbits.md#chamber-at-a-cusp).
    A lattice of signature $(1, n)$ has no $0$-cusp of a Baily–Borel boundary, so its row states no
    `cusp`; it states the number of ideal vertices of the polyhedron when the source prints them, or when
    a computation of the chamber produced it, in which case the row states no `statement` either and its
    certificate names the program.
    """

    cusp: IntegerVector | None = Field(
        default=None,
        description=(
            "A primitive isotropic vector spanning the $0$-cusp, in the record basis. Absent for the fundamental polyhedron of a "
            "lattice of signature $(1, n)$, which is not a chamber at a cusp."
        ),
    )
    statement: Annotated[str, Field(min_length=1)] | None = Field(
        default=None,
        description=(
            "The source's numbered statement that prints the walls, such as `4.3.5`. Absent for a chamber that no source prints and that "
            "a computation of the card's Gram tensor produced, whose certificate names the program and its revision."
        ),
    )
    printed_page: Annotated[int, Field(ge=1)] | None = Field(
        default=None,
        description="The page of the source that prints the statement; absent with it.",
    )
    figure: Annotated[int, Field(ge=1)] | None = Field(
        default=None,
        description="The figure of the source that draws the diagram, when the statement has one.",
    )
    walls: Annotated[tuple[ChamberWall, ...], Field(strict=False, min_length=1)] | None = Field(
        default=None,
        description="The walls as the source prints them, each with the source's name for it.",
    )
    wall_count: Annotated[int, Field(ge=1)] | None = Field(
        default=None,
        description="The number of walls, $\\\\#I$: the number of entries of `walls`.",
    )
    gram: Annotated[tuple[Annotated[tuple[Rational, ...], Field(strict=False)], ...], Field(strict=False)] | None = Field(
        default=None,
        description=(
            "The Gram matrix $b(w_i, w_j)$ of the walls, in the order of `walls`, computed from the card's "
            "Gram tensor. Its diagonal is negative: a wall is a vector of negative square."
        ),
    )
    diagram: Annotated[tuple[ChamberEdge, ...], Field(strict=False)] = Field(
        default=(),
        description="The edges of the Coxeter diagram of the chamber, one entry for each pair of walls that meets.",
    )
    ideal_vertices: Annotated[int, Field(ge=0)] | None = Field(
        default=None,
        description=(
            "The number of ideal vertices of the chamber: the vertices of the polyhedron that lie at infinity, on the light cone. "
            "By Vinberg's criterion these are its maximal parabolic subdiagrams of rank $n - 1$, the subdiagrams each of whose "
            "connected components is an extended Dynkin diagram and whose rank, the number of vertices minus the number of "
            "components, is $n - 1$ (Vinberg 1972; Sterk 1991, (4.3.3), p. 18). $0$ is a cocompact chamber. A source that prints "
            "the subdiagrams only modulo the symmetries of the diagram states a count of orbits, and the row states neither."
        ),
    )
    parabolic_orbits: Annotated[tuple[ParabolicOrbit, ...], Field(strict=False, min_length=1)] | None = Field(
        default=None,
        description=(
            "The orbits of maximal parabolic subdiagrams of the chamber, one entry per orbit, each listing the "
            "subdiagrams in it as the names of their walls. A source states them modulo the symmetries of the "
            "diagram, which is a count of classes and not a count of ideal vertices: the vertices of one class "
            "are different vertices of the chamber. Absent where neither a source nor a computation states the "
            "classes, and `ideal_vertices` states the number of the vertices themselves."
        ),
    )
    reference: Reference | None = Field(default=None, description="The source of the statement.")

    @model_validator(mode="after")
    def _chamber(self) -> Self:
        """The count, the Gram matrix and the diagram are of the walls this row states."""
        walls = () if self.walls is None else self.walls
        if (self.walls is None) != (self.wall_count is None) or (self.walls is None) != (self.gram is None):
            raise ValueError("a row states its walls, their count and their Gram matrix together")
        if self.walls is None and self.ideal_vertices is None and self.parabolic_orbits is None:
            raise ValueError("a row states the walls of a chamber or the number of ideal vertices of its polyhedron or the orbits of its maximal parabolic subdiagrams")
        if (self.statement is None) != (self.printed_page is None):
            raise ValueError("a row states the statement that prints it and its page together, or neither")
        count = len(walls)
        if self.wall_count is not None and self.wall_count != count:
            raise ValueError(f"wall_count {self.wall_count} but {count} walls are stated")
        names = [wall.name for wall in walls]
        if len(set(names)) != count:
            raise ValueError("each wall of a chamber has one name")
        gram = () if self.gram is None else self.gram
        if len(gram) != count or any(len(row) != count for row in gram):
            raise ValueError("the Gram matrix of a chamber is square in its walls")
        if any(gram[i][j] != gram[j][i] for i in range(count) for j in range(count)):
            raise ValueError("the Gram matrix of a chamber is symmetric")
        if any(gram[i][i] >= 0 for i in range(count)):
            raise ValueError("a wall of a chamber has negative square")
        if self.cusp is not None and any(len(wall.vector) != len(self.cusp) for wall in walls):
            raise ValueError("the cusp and every wall have one coordinate per basis vector")
        for orbit in self.parabolic_orbits or ():
            for subdiagram in orbit.subdiagrams:
                if not subdiagram or set(subdiagram) - set(names):
                    raise ValueError(f"the subdiagram {tuple(subdiagram)} is not a set of walls of this chamber")
        if self.parabolic_orbits is not None:
            stated = [frozenset(subdiagram) for orbit in self.parabolic_orbits for subdiagram in orbit.subdiagrams]
            if len(set(stated)) != len(stated):
                raise ValueError("a subdiagram of two orbits of a chamber is one subdiagram")
        pairs: set[tuple[str, str]] = set()
        for edge in self.diagram:
            if edge.a == edge.b or {edge.a, edge.b} - set(names):
                raise ValueError(f"the edge {edge.a}-{edge.b} is not a pair of walls of this chamber")
            pair = tuple(sorted((edge.a, edge.b)))
            if pair in pairs:
                raise ValueError(f"the pair {edge.a}-{edge.b} is one edge of the diagram")
            pairs.add(pair)
        return self


def _multiple_of(difference: IntegerVector, base: IntegerVector) -> Fraction | None:
    """The rational $t$ with `difference` $= t$ `base`, or `None` when the entries decide against it."""
    multiplier: Fraction | None = None
    for entry, coordinate in zip(difference, base):
        if coordinate == 0:
            if entry != 0:
                return None
            continue
        ratio = Fraction(entry, coordinate)
        if multiplier is None:
            multiplier = ratio
        elif multiplier != ratio:
            return None
    return multiplier


class RootClassOrbit(Record):
    """One orbit of the root classes of a cusp's boundary lattice, with a representative.

    A *root class* at the cusp $\\mathbb{Z}v$ is the class in $K_J = v^\\perp/\\mathbb{Z}v$ of a root $r$ of $v^\\perp$,
    a vector of square $b(r, r) = -2$; the class has the same square, because $b(v, v) = 0$ and $b(r, v) = 0$.
    Two lifts state one class exactly when their difference is a rational multiple of $v$, so a row states its
    classes unambiguously without naming a basis of $K_J$.
    """

    representative: IntegerVector = Field(
        description=(
            "One class of the orbit, as a lift in the record basis: a root $r \\\\in v^\\\\perp$ of square $-2$ with "
            "$v$'s own coordinates."
        ),
    )
    classes: Annotated[tuple[IntegerVector, ...], Field(strict=False, min_length=1)] = Field(
        description=(
            "Every class of the orbit, as lifts in the record basis, the representative first. Two entries that differ by a "
            "multiple of $v$ are one class and not two."
        ),
    )
    @model_validator(mode="after")
    def _orbit(self) -> Self:
        """The representative is one of the orbit's classes, and they lie in one lattice."""
        if self.classes[0] != self.representative:
            raise ValueError("an orbit states its representative first among its classes")
        if len({len(vector) for vector in (self.representative, *self.classes)}) != 1:
            raise ValueError("the classes of an orbit have one coordinate per basis vector")
        return self


class ChamberSymmetries(Record):
    """The image of the cusp stabilizer in the symmetry group of the chamber's Coxeter diagram.

    Sterk, "Compactifications of the period space of Enriques surfaces, Part I", Math. Z. 207 (1991): for a group $G$
    whose reflection subgroup $W(G)$ has finite index, $G = W(G) \\rtimes S$ with $S$ a subgroup of the symmetries of the
    fundamental polyhedron $P$ of $W(G)$ ((4.3.2), p. 17), and $S$ is identified with a subgroup of the symmetry group
    of the Coxeter diagram $\\Sigma(G)$ ((4.3.3), p. 18). At the cusps (4.3.7)-(4.3.9) Sterk states that the diagram's
    symmetries are realized in $\\Gamma_v$ (pp. 22-24), and prints $G_v = \\{\\pm 1\\} W_v \\rtimes \\mathbf{Z}/2$
    at (4.3.7), p. 22.
    """

    order: Annotated[int, Field(ge=1)] = Field(
        description="The order of $S$, the image of the cusp stabilizer in the symmetry group of the chamber's Coxeter diagram.",
    )
    generators: Annotated[tuple[IntegerVector, ...], Field(strict=False)] = Field(
        description=(
            "Generators of $S$ as permutations of the chamber's walls, in the order the cusp's `cusp_chambers` row lists "
            "them: entry $i$ of a generator is the index, from $0$, of the wall that wall $i$ goes to. Empty when $S$ is "
            "trivial."
        ),
    )

    @model_validator(mode="after")
    def _permutations(self) -> Self:
        """Each generator is a permutation of one wall set."""
        if len({len(generator) for generator in self.generators}) > 1:
            raise ValueError("the generators permute one set of walls")
        for generator in self.generators:
            if sorted(generator) != list(range(len(generator))):
                raise ValueError(f"{generator} is not a permutation of the walls")
        if (self.order == 1) != (not self.generators):
            raise ValueError("a trivial group has no generators, and a nontrivial one has some")
        return self


class CuspRootOrbitRow(Record):
    """The orbits of the root classes of the boundary lattice at one $0$-cusp of a subgroup $\\Gamma \\leq O(L)$.

    The cusp's root classes are those of the roots of $K_J = v^\\perp/\\mathbb{Z}v$ that the chamber at that cusp has a
    wall in (theory/orbits.md#root-classes-at-a-cusp): the walls of square $-4$ are no roots, and a family that mixed
    them would count the walls' orbits as the roots'. The orbits are the $\\Gamma_v$-orbits of them, $\\Gamma_v$ the
    stabilizer of $v$ in $\\Gamma$.
    """

    cusp: IntegerVector = Field(
        description="A primitive isotropic vector spanning the $0$-cusp, in the record basis, as in `cusp_chambers`.",
    )
    statement: Annotated[str, Field(min_length=1)] | None = Field(
        default=None,
        description=(
            "The source's numbered statement that prints the chamber whose root classes these are, such as `4.3.8`. Absent "
            "when no source prints that chamber, as in a `cusp_chambers` row that a computation produced."
        ),
    )
    printed_page: Annotated[int, Field(ge=1)] | None = Field(
        default=None,
        description="The page of the source that prints the statement; absent with it.",
    )
    orbits: Annotated[tuple[RootClassOrbit, ...], Field(strict=False, min_length=1)] = Field(
        description="The orbits of the root classes, one entry per orbit, each with its representative.",
    )
    orbit_count: Annotated[int, Field(ge=1)] = Field(
        description=(
            "The number of $\\\\Gamma_v$-orbits of the cusp's root classes: the number of entries of `orbits`. It is stored "
            "only where a source or the certified generators of $\\\\Gamma_v$ decide it, for a family the certified "
            "generators do not separate has no count here: a singleton orbit is not a proof of inequivalence."
        ),
    )
    chamber_symmetries: ChamberSymmetries | None = Field(
        default=None,
        description=(
            "The image $S$ of the cusp stabilizer in the symmetry group of the chamber's Coxeter diagram (Sterk 1991, "
            "(4.3.2)-(4.3.3), pp. 17-18), computed from the card's Gram tensor as the permutations of the chamber's walls "
            "that keep their Gram matrix, each checked to be an isometry of $K_J$. Stored where a source states that "
            "every diagram symmetry is realized in $\\Gamma_v$; absent elsewhere."
        ),
    )
    reference: Reference | None = Field(default=None, description="The source of the orbits, when a source states them.")

    @model_validator(mode="after")
    def _row(self) -> Self:
        """The count is of the orbits stated, and the classes are classes of this cusp's boundary lattice."""
        if (self.statement is None) != (self.printed_page is None):
            raise ValueError("a row states the statement that prints its chamber and its page together, or neither")
        if self.orbit_count != len(self.orbits):
            raise ValueError(f"orbit_count {self.orbit_count} but {len(self.orbits)} orbits are stated")
        classes = [vector for orbit in self.orbits for vector in orbit.classes]
        if any(len(vector) != len(self.cusp) for vector in classes):
            raise ValueError("the cusp and every class have one coordinate per basis vector")
        if any(_multiple_of(vector, self.cusp) is not None for vector in classes):
            raise ValueError("a root class of K_J is no multiple of the cusp that defines it")
        for index, vector in enumerate(classes):
            for other in classes[:index]:
                if _multiple_of(tuple(entry - rest for entry, rest in zip(vector, other)), self.cusp) is not None:
                    raise ValueError(f"the class {vector} is stated by two orbits of the row at the cusp {self.cusp}")
        return self


class StabilizedObject(Record):
    """The object a subgroup of $O(L)$ fixes, named by a card's slug."""

    kind: Literal["vector_orbit", "chamber", "geometric_object", "geometric_family", "embedding"]
    identifier: str = Field(min_length=1)


class ChamberData(Record):
    """A chamber in the real hyperbolic lattice: a fundamental domain of a reflection subgroup."""

    interior_vector: IntegerVector = Field(description="An interior point of the chamber, in the record basis.")
    wall_normals: tuple[IntegerVector, ...] = Field(
        strict=False,
        description="One inward normal for each wall of the chamber, in the record basis.",
    )


class OrbitRepresentatives(Record):
    """Orbit representatives of the primitive vectors of one norm: one vector per $\\Gamma$-orbit, in the record basis."""

    square: int = Field(description="The norm $n = b(v, v)$ of each representative in this group.")
    representatives: VectorList = Field(
        strict=False,
        description="One primitive vector of norm $n$ for each $\\Gamma$-orbit, in the record basis.",
    )


class GroupData(Record):
    """A subgroup $\\Gamma \\leq O(L)$: its structure, its relation to $O(L)$, and the primitive-vector orbits it defines.
    $O$, $SO$, $O^+$, $SO^+$, $\\widetilde{O}$, $\\widetilde{SO}$, $\\widetilde{O}^+$ and $\\widetilde{SO}^+$ carry their series
    in `integral.primitive_orbits`; a key here names either one of those, extending it with generators, relators or representatives, or a further
    named subgroup such as $\\Gamma_{\\mathrm{En},2}$.
    """

    cardinality: Cardinality = Field(
        default=None,
        description=(
            "The cardinality $|\\Gamma|$ of $\\Gamma$: a positive integer $n$ when $\\Gamma$ is finite, or `aleph0` when it is "
            "countably infinite. A subgroup of $\\mathrm{GL}_n(\\mathbb{Z})$ is countable, so its cardinality is $n$ or $\\aleph_0$. "
            "A lattice of signature $(2, n)$ has a countably infinite $O(L)$, by the Eichler transvections "
            "$t(c, a) = v \\mapsto v - (a, v) c$ for a primitive isotropic $c$; its subgroups of finite index are infinite too."
        ),
    )

    index_in_orthogonal_group: Annotated[int, Field(gt=0)] | None = Field(default=None, description="The index $[O(L) : \\Gamma]$.")
    parent: str | None = Field(
        default=None,
        description="The key of a containing subgroup of the same lattice.",
    )
    generator_morphisms: Annotated[tuple[str, ...], Field(strict=False)] | None = Field(
        default=None,
        description="Names of self-isometries in this lattice card's `morphisms` field that generate $\\Gamma$.",
    )
    defining_relators: tuple[Annotated[tuple[int, ...], Field(strict=False)], ...] | None = Field(
        default=None,
        strict=False,
        description="Words in the signed generators above, one generator index per entry, that present $\\Gamma$.",
    )
    abstract_structure: str | None = Field(default=None, description="The abstract group $\\Gamma$, as plain text.")
    stabilized: StabilizedObject | None = Field(
        default=None,
        description="A vector orbit, chamber, geometric object, family or embedding that $\\Gamma$ fixes.",
    )
    chamber: ChamberData | None = Field(
        default=None,
        description="A chamber of the real hyperbolic lattice that $\\Gamma$ reflects in, when $\\Gamma$ is a reflection subgroup.",
    )
    orbits: tuple[OrbitRepresentatives, ...] | None = Field(
        default=None,
        strict=False,
        description=(
            "Orbit representatives of the primitive vectors, grouped by the norm $n$: one vector for each $\\Gamma$-orbit, "
            "in the record basis. A group states a set of representatives, not necessarily all of them."
        ),
    )
    line_orbits: Annotated[int, Field(ge=0)] | None = Field(
        default=None,
        description=(
            "The number of $\\Gamma$-orbits of primitive isotropic lines, the rank-one isotropic sublattices: the $0$-cusps of the Baily–Borel boundary, "
            "as `integral.primitive_orbits[\\Gamma].constant` states them on the lattice card, when a source or a computation counts them for this subgroup."
        ),
    )
    plane_orbits: Annotated[int, Field(ge=0)] | None = Field(
        default=None,
        description=(
            "The number of $\\Gamma$-orbits of primitive isotropic planes, the rank-two totally isotropic sublattices: the $1$-cusps, as "
            "`integral.primitive_orbits[\\Gamma].planes` states them on the lattice card."
        ),
    )
    flag_orbits: Annotated[int, Field(ge=0)] | None = Field(
        default=None,
        description="The number of $\\Gamma$-orbits of isotropic flags, a primitive isotropic line contained in a primitive isotropic plane: the incidence of the two strata.",
    )
    reference: Reference | None = Field(default=None, description="The source of the structure and the representatives.")

    @model_validator(mode="after")
    def _orbit_counts(self) -> Self:
        """A flag count is made of the two strata it joins, so it requires both counts."""
        if self.flag_orbits is not None and (self.line_orbits is None or self.plane_orbits is None):
            raise ValueError("a flag count requires the line and plane counts whose incidence it counts")
        return self


class DiscriminantSequenceData(Record):
    """A finite discriminant action, its kernel order, and its pointed coset quotient."""

    discriminant_factors: list[int]
    discriminant_basis_lifts: list[list[str]]
    discriminant_quadratic_gram: list[list[str]]
    discriminant_group_order: int = Field(gt=0)
    discriminant_generators: list[list[list[int]]]
    image_generators: list[list[list[int]]]
    image_order: int = Field(gt=0)
    kernel_order: Annotated[int, Field(gt=0)] | None = None
    coset_representatives: list[list[list[int]]]
    mm_trivial: bool
    image_normal: bool
    quotient_generator_cosets: list[int] | None = None
    quotient_multiplication: list[list[int]] | None = None
    quotient_invariant_factors: list[Annotated[int, Field(gt=1)]] | None = None
    mm_f2_dimension: Annotated[int, Field(ge=0)] | None = None

    @model_validator(mode="after")
    def _sequence(self) -> Self:
        size = len(self.discriminant_factors)
        matrices = [
            *self.discriminant_generators,
            *self.image_generators,
            *self.coset_representatives,
        ]
        if any(len(rows) != size or any(len(row) != size for row in rows) for rows in matrices):
            raise ValueError("discriminant isometry matrices must be square in the stated basis")
        if len(self.discriminant_basis_lifts) != size or len(self.discriminant_quadratic_gram) != size:
            raise ValueError("the discriminant basis and quadratic Gram matrix must match the invariant factors")
        if self.image_normal != (self.quotient_multiplication is not None and self.quotient_generator_cosets is not None):
            raise ValueError("quotient group data are present exactly when the image is normal")
        if self.quotient_multiplication is not None:
            count = len(self.coset_representatives)
            if len(self.quotient_multiplication) != count or any(len(row) != count for row in self.quotient_multiplication):
                raise ValueError("the quotient multiplication table must index the cosets")
            if any(value < 0 or value >= count for row in self.quotient_multiplication for value in row):
                raise ValueError("quotient products must index the stated cosets")
        if self.quotient_invariant_factors is not None and self.quotient_multiplication is None:
            raise ValueError("quotient invariant factors require stored quotient-group data")
        if self.mm_f2_dimension is not None and self.quotient_multiplication is None:
            raise ValueError("the F2 dimension requires stored quotient-group data")
        return self


QSeriesPrefix = Annotated[tuple[Rational, ...], Field(strict=False)]
"""Entry $k$ is the coefficient of $q^k$, for $k = 0, 1, 2, \\dots$ in order: the first terms of a power series in $q$."""


def series_bound(rank: int) -> int:
    """The exponent $N$ through which a card stores the series of a lattice of this rank.

    $N$ is 12, 8, 6 or 4 for rank at most 4, at most 8, at most 12, or greater: the number of
    vectors of norm at most $N$ grows like $N^{n/2}$ in rank $n$.
    """
    match rank:
        case _ if rank <= 4:
            return 12
        case _ if rank <= 8:
            return 8
        case _ if rank <= 12:
            return 6
        case _:
            return 4


class LocalDensities(Record):
    """The local densities $\\beta_p(L, m)$ of $L$ at one prime $p$."""

    prime: Annotated[int, Field(ge=2)] = Field(description="The prime $p$; it divides $2 \\det L$.")
    densities: QSeriesPrefix = Field(
        description=(
            "Entry $m - 1$ is $\\beta_p(L, m) = \\lim_{k \\to \\infty} p^{k(1-n)} \\#\\{x \\in L/p^k L : b(x, x) \\equiv m \\pmod{p^k}\\}$ "
            "for $m = 1, \\dots, N$ in order, where $n$ is the rank and $N$ is the bound of `theta_series`: "
            "12, 8, 6 or 4 for rank at most 4, at most 8, at most 12, or greater. "
            "Values are integers or strings `p/q`."
        )
    )


class SquareClassRepresentation(Record):
    """Which elements of one square class of $\\mathbb{Q}_p^\\times$ the local lattice $L \\otimes \\mathbb{Z}_p$ represents."""

    representative: Annotated[int, Field(gt=0)] = Field(
        description=(
            "The representative of the class: for $p = 2$ one of 1, 3, 5, 7, 2, 6, 10, 14; for odd $p$ one of $1$, $\\nu$, $p$, $p\\nu$, "
            "where $\\nu$ is the least positive quadratic nonresidue modulo $p$."
        )
    )
    least_valuation: Annotated[int, Field(ge=0)] = Field(
        description=(
            "The least $v$ such that $L \\otimes \\mathbb{Z}_p$ represents the elements of the class of valuation $v$. "
            "It then represents every element of the class of valuation $v + 2j$, $j \\geq 0$, and no other element of the class; "
            "$v$ has the parity of the valuation of the representative."
        )
    )


class LocalRepresentation(Record):
    """The nonzero $p$-adic integers that $L \\otimes \\mathbb{Z}_p$ represents, at a prime where it does not represent all of them."""

    prime: Annotated[int, Field(ge=2)] = Field(description="The prime $p$.")
    classes: Annotated[tuple[SquareClassRepresentation, ...], Field(strict=False)] = Field(
        description=(
            "One entry for each square class of $\\mathbb{Q}_p^\\times$ of which $L \\otimes \\mathbb{Z}_p$ represents some element, "
            "in the order the representatives are listed; it represents no element of a class that is not listed. "
            "There are eight square classes for $p = 2$ and four for odd $p$."
        )
    )


class FormData(Record):
    """Stored predicates of the lattice's bilinear form, including negative answers."""

    integer_valued: bool | None = Field(default=None, description="Whether the bilinear form takes values in the integers; null means unknown.")


class IntegralData(Record):
    """Stored invariants of an integer-valued lattice, when available."""

    @model_validator(mode="after")
    def _polarization_degrees(self) -> Self:
        """A key is the decimal text of a degree $2d$: an even integer, written canonically, at least 2."""
        for degree in (self.polarization_counts or {}):
            value = int(degree)
            if value < 2 or value % 2:
                raise ValueError(f"{degree} is not a degree 2d of a polarization")
            if str(value) != degree:
                raise ValueError(f"{degree} is not the canonical decimal text of {value}")
        return self

    elementary_primes: Annotated[tuple[Annotated[int, Field(ge=2)], ...], Field(strict=False, max_length=1)] | None = Field(
        default=None,
        description="The singleton [p] when the nontrivial discriminant group is elementary abelian of prime exponent p; [] when it is not; null means unknown.",
    )
    parity: Literal["even", "odd"] = Field(description="`even` when $b(x, x)$ is even for every $x$, `odd` otherwise.")
    level: Annotated[int, Field(gt=0)] | None = Field(
        default=None,
        description="Least positive $k$ for which $k b(x,x)$ is even for every $x$ in the dual lattice. Requires nonzero determinant.",
    )
    modular_scale: Literal[False] | Annotated[int, Field(gt=0)] | None = Field(
        default=None,
        description=(
            "The $k > 0$ with $L\\cong L^*(k)$, or `false` when there is no such $k$; "
            "an explicit chosen isometry, when stored, belongs to this card's morphisms rather than a separate object."
        ),
    )
    discriminant_group: Annotated[tuple[int, ...], Field(strict=False)] | None = Field(
        default=None,
        description=(
            "Invariant factors $d_1 \\mid d_2 \\mid \\dots$, each greater than 1, of the cokernel of the correlation $L \\to \\operatorname{Hom}(L, \\mathbb{Z})$. "
            "The empty list is the trivial group."
        ),
    )
    discriminant_sequence: DiscriminantSequenceData | None = Field(
        default=None,
        description=(
            "For a nondegenerate even lattice, generators of $O(A_L,q_L)$, the image of the discriminant action in the stated basis, "
            "and representatives of the pointed coset set; full generators of $O(L)$ are named self-isometry morphisms when available. "
            "$MM(L)=O(A_L,q_L)/\\operatorname{im}\\rho_L$. A multiplication table and generator cosets are present when the image is normal."
        ),
    )
    overlattice_count: int | None = Field(
        default=None,
        description=(
            "The number of integral lattices $M$ with $L \\subseteq M \\subseteq L^*$, with $M = L$ counted: the number of subgroups $H$ of the discriminant group "
            "$A_L = L^*/L$ with $b_{A_L}(H, H) = 0$, for the form $b_{A_L}(x + L, y + L) = b(x, y) + \\mathbb{Z}$ with values in $\\mathbb{Q}/\\mathbb{Z}$. "
            "Subgroups are counted, not their orbits under the isometries of $L$. An even $L$ can have odd lattices among the $M$. "
            "When certified, this exact invariant was computed by the certification phase."
        ),
    )
    delta: Literal[0, 1] | None = Field(
        default=None,
        description=(
            "Nikulin's invariant $\\delta$ of an even lattice with $2 A_L = 0$: "
            "0 when $b(x, x)$ is an integer for every $x$ in the dual lattice $L^*$, and 1 otherwise. "
            "With the rank $r$ and $A_L \\cong (\\mathbb{Z}/2)^a$ it gives $(r, a, \\delta)$. "
            "This field is meaningful for an even nondegenerate 2-elementary lattice."
        ),
    )
    bad_reduction_primes: Annotated[tuple[int, ...], Field(strict=False)] | None = Field(
        default=None,
        description=(
            "The primes that divide $2 \\det L$, in increasing order: the primes $p$ at which $Q(x) = b(x, x)$ is degenerate modulo $p$. "
            "Outside them and the primes that divide $n$, the scheme $Q(x) = n$ over $\\mathbb{Z}$ has good reduction."
        ),
    )
    quadratic_character: int | None = Field(
        default=None,
        description=(
            "For rank $2m$: the discriminant $d$ of the field $\\mathbb{Q}(\\sqrt{D})$ with $D = (-1)^m \\det L$, and 1 when $D$ is a square. "
            "For $p \\nmid 2 \\det L$ the Kronecker symbol $\\chi_D(p) = (d / p)$ is 1 exactly when $Q$ modulo $p$ is a sum of $m$ hyperbolic planes, "
            "and it determines the number of points of $Q(x) = n$ over $\\mathbb{F}_{p^k}$. "
            "This field is meaningful for even rank and nonzero determinant."
        ),
    )
    genus_symbol: str | None = Field(
        default=None,
        description=(
            "`I` (odd) or `II` (even) with the signature, such as `II_{1,9}`. When the determinant is not 1 or -1, the local symbol at each prime "
            "that divides twice the determinant follows in parentheses, in the notation that SageMath prints. Requires a nonzero determinant."
        ),
    )
    genus_class_count: int | None = Field(
        default=None,
        gt=0,
        description=(
            "The class number of the genus of $L$: the number of isometry classes of lattices in the genus, $L$ counted. "
            "Computed by CI from the preamble operation `L.genus_class_number()`. "
            "Requires a nonzero determinant; absent when it is not computed."
        ),
    )
    spinor_genus_count: int | None = Field(
        default=None,
        gt=0,
        description=(
            "The number of spinor genera in the genus of $L$, a power of 2 (Conway and Sloane, SPLAG, Chapter 15, Section 9.1): "
            "the order of the quotient of the spinor operators by the spinor kernel of Theorems 16 and 17 there, enlarged by the spinor operator of one improper "
            "isometry, so that a spinor genus is a union of isometry classes. "
            "Computed by CI from the preamble operation `L.spinor_genus_count()`. Requires a nonzero determinant and rank at least 3."
        ),
    )
    spinor_genera: Annotated[tuple[int, ...], Field(strict=False)] | None = Field(
        default=None,
        description=(
            "The number of isometry classes in each spinor genus of the genus of $L$: first in the spinor genus of $L$, then in the others in decreasing order. "
            "The first entry is the class number of the spinor genus of $L$, and the sum is the class number of the genus. "
            "Computed by CI from the preamble operation `L.spinor_genus_class_numbers()`. Requires a nonzero determinant and rank at least 3."
        ),
    )
    hyperbolic_index: int | None = Field(
        default=None,
        ge=0,
        description=(
            "The largest $n$ with $L \\cong U^n \\oplus L'$ for a lattice $L'$, where $U$ is the hyperbolic plane. "
            "For an integral $L$ this is the largest $n$ with an embedding $U^n \\hookrightarrow L$, because a unimodular sublattice $M$ of $L$ "
            "satisfies $L = M \\oplus M^{\\perp}$. "
            "Computed by `latticedb certify`: $L \\cong U^n \\oplus L'$ holds exactly when the genus of $L$ is the sum of the genus of $U^n$ and a genus of "
            "signature $(n_+ - n, n_- - n)$, since a lattice $U \\oplus L'$ of rank at least 3 is alone in its genus "
            "(Nikulin 1980, Theorem 1.13.1*). Requires a nonzero determinant; absent when it is not computed."
        ),
    )
    primitive_orbits: dict[Subgroup, PrimitiveOrbitSeries] | None = Field(
        default=None,
        description=(
            "For a group $\\Gamma \\subseteq O(L)$, the series $F_{L,\\Gamma}(z, w)$ whose coefficient $c_\\Gamma(n)$ is the number of $\\Gamma$-orbits of primitive "
            "vectors $v$ with $b(v, v) = n$ for $n \\neq 0$, whose constant term $c_\\Gamma(0)$ is the number of $\\Gamma$-orbits of primitive isotropic *lines*, "
            "the rank-one isotropic sublattices, for an indefinite lattice (theory/orbits.md), and whose `planes` counts their primitive isotropic planes. "
            "The keys are `O`, `SO`, `O+`, `SO+`, `Otilde`, `SOtilde`, `Otilde+` and `SOtilde+`, and the slug of an arithmetic-group card of the same lattice for a named subgroup: $S$ is the kernel of the determinant, "
            "$+$ the kernel of the real spinor norm, and $\\widetilde{O}(L)$ the kernel of $O(L) \\to O(A_L)$. "
            "Computed by `latticedb certify` from the preamble's `primitive_orbit_series`, which enumerates the vectors of a definite lattice "
            "and returns the coefficients it owns for an indefinite one; the certificate binds the constant term and the first four $z$- and $w$-coefficients. "
            "A coefficient that the operation does not return is stated with a reference. Requires a nonzero determinant."
        ),
    )
    discriminant_form: DiscriminantForm | None = Field(
        default=None,
        description=(
            "The invariants of the discriminant form $(A_L, q_L)$: $|O(A_L, q_L)|$, the number of isotropic "
            "classes, and the number of $O(A_L, q_L)$-orbits on them (theory/discriminant-forms.md). Computed by "
            "`latticedb certify` from the Gram tensor, and requested where the classes of $A_L$ are few enough to "
            "partition, $|A_L| = |\\det L| \\leq 4096$."
        ),
    )
    polarization_counts: dict[PolarizationDegree, PolarizationRow] | None = Field(
        default=None,
        description=(
            "Dutour Sikirić–Hulek's Table 4 (arXiv:2302.01679, p. 17), keyed by the degree $2d$ of a numerical "
            "polarization of an Enriques surface, written as its decimal text (`'2'`, `'4'`, ..., `'72'`) because a "
            "stored mapping has string keys (`corpus.front_matter`): for each degree, `#h` is the number of orbits "
            "of primitive vectors of that degree in $U \\oplus E_8(-1) = \\operatorname{Num}(S)$, and `#Γ̄_h` the "
            "number of conjugacy classes of the modular groups $\\bar\\Gamma_h$ those polarizations define. The "
            "table's two cumulative columns are not stored: each is the sum of these rows up to its degree. "
            "Certified by the table's citation, so `latticedb certify` never recomputes it."
        ),
    )
    cusp_chambers: dict[Subgroup, Annotated[tuple[CuspChamber, ...], Field(strict=False)]] | None = Field(
        default=None,
        description=(
            "For a group $\\Gamma \\subseteq O(L)$ and a $0$-cusp $\\mathbb{Z}v$ of its Baily–Borel boundary, the chamber of the reflection "
            "subgroup of the stabilizer of $v$ in the hyperbolic lattice $v^\\perp/\\mathbb{Z}v$: its walls as the source prints them, their Gram "
            "matrix, the Coxeter diagram and the wall count (theory/orbits.md#chamber-at-a-cusp). A lattice of signature $(1, n)$ has no such cusp: "
            "its row is the fundamental polyhedron of the reflection group of $L$ itself, and states the number of its ideal vertices when the source "
            "prints them, and the walls when the source prints those. "
            "The keys are `O`, `SO`, `O+`, `SO+`, `Otilde`, `SOtilde`, `Otilde+` and `SOtilde+`, and the slug of an arithmetic-group card of the "
            "same lattice for a named subgroup such as `gamma-en-2`, as in `primitive_orbits`. "
            "Certified by the citation of the statement that prints the walls together with the program that computed the Gram matrix, the "
            "diagram and the count from the card's Gram tensor, so `latticedb certify` never recomputes it and never asks a Vinberg search for it. "
            "A row that states only the ideal-vertex count is certified by the citation alone: that count is printed, not computed."
        ),
    )
    cusp_root_orbits: dict[Subgroup, Annotated[tuple[CuspRootOrbitRow, ...], Field(strict=False)]] | None = Field(
        default=None,
        description=(
            "For a group $\\\\Gamma \\\\subseteq O(L)$ and a $0$-cusp $\\\\mathbb{Z}v$, the orbits of the cusp's root classes "
            "in the boundary lattice $K_J = v^\\\\perp/\\\\mathbb{Z}v$ under the cusp stabilizer $\\\\Gamma_v$: the orbit count, "
            "one representative per orbit, and the symmetries of the cusp's chamber that the stabilizer realizes "
            "(theory/orbits.md#root-classes-at-a-cusp). A root class is a class of square $-2$, and the class is a root "
            "exactly when its lift is: the walls of the chamber at the cusp that are not roots are no part of the family. "
            "The keys are `O`, `SO`, `O+`, `SO+`, `Otilde`, `SOtilde`, `Otilde+` and `SOtilde+`, and the slug of an "
            "arithmetic-group card of the same lattice for a named subgroup such as `gamma-en-2`, as in "
            "`cusp_chambers`: $S$ is the kernel of the determinant, $+$ the kernel of the real spinor norm, and "
            "$\\\\widetilde{O}(L)$ the kernel of $O(L) \\\\to O(A_L)$. "
            "A count is stated only where the certified generators of $\\\\Gamma_v$ or a source decide it: a family that those "
            "generators do not separate has no count here, because a singleton orbit is not a proof of inequivalence, and "
            "`latticedb certify` never requests the field."
        ),
    )
    discriminant_orbits: dict[OrbitGroup, PrimitiveOrbitSeries] | None = Field(
        default=None,
        description=(
            "For a group $\\Gamma \\subseteq O(L)$, the series whose coefficient $c_\\Gamma(n)$ is the number of $\\Gamma$-orbits on the elements $\\alpha \\in A_L$ with "
            "$q_L(\\alpha) = n / \\operatorname{ord}(\\alpha)^2$, keyed by the same eight groups. This is a function of the discriminant form $(A_L, q_L)$, not of $L$: it is "
            "requested by `latticedb certify` on every card with an `integral` block and computed by the preamble from $(A_L, q_L)$. It equals $F_{L,\\Gamma}$ for an even "
            "$L$ containing two orthogonal hyperbolic planes (Eichler; theory/orbits.md), and it is defined for every nondegenerate $L$."
        ),
    )
    anisotropic_primes: Annotated[tuple[int, ...], Field(strict=False)] | None = Field(
        default=None,
        description=(
            "The primes $p$ dividing $2 \\det L$, in increasing order, at which $L \\otimes \\mathbb{Q}_p$ is anisotropic: $b(x, x) \\neq 0$ for every nonzero $x$. "
            "The real place is not listed; the signature decides it. "
            "At a prime $p$ not dividing $2 \\det L$ the rank and the determinant decide it: a form of rank 1 is anisotropic, "
            "one of rank 2 is anisotropic exactly when $-\\det L$ is not a square modulo $p$, and one of rank at least 3 is isotropic. "
            "Requires a nonzero determinant."
        ),
    )
    local_representations: Annotated[tuple[LocalRepresentation, ...], Field(strict=False)] | None = Field(
        default=None,
        description=(
            "The values $b(x, x)$ of the localizations of $L$, as conditions on square classes: "
            "for each prime $p$ dividing $2 \\det L$ at which $L \\otimes \\mathbb{Z}_p$ does not represent every nonzero $p$-adic integer, in increasing order, "
            "the least valuation at which it represents each square class of $\\mathbb{Q}_p^\\times$. "
            "At a prime $p$ not dividing $2 \\det L$ the rank and the determinant decide the conditions: "
            "a form $\\langle d \\rangle$ of rank 1 represents exactly the class of $d$, from valuation 0; "
            "a form of rank 2 represents every nonzero $p$-adic integer when $-\\det L$ is a square modulo $p$, "
            "and otherwise exactly the elements of even valuation, the classes $1$ and $\\nu$ from valuation 0; "
            "a form of rank at least 3 represents every nonzero $p$-adic integer. "
            "A nonzero integer $m$ is represented by $L \\otimes \\mathbb{Z}_p$ for every prime $p$ exactly when, at each prime, "
            "the valuation of $m$ is at least the least valuation of its class, and the signature decides the real place. "
            "Requires a nonzero determinant."
        ),
    )
    local_densities: Annotated[tuple[LocalDensities, ...], Field(strict=False)] | None = Field(
        default=None,
        description=("The local densities $\\beta_p(L, m)$ at each prime $p$ that divides $2 \\det L$, in increasing order of $p$. Requires a nonzero determinant."),
    )


class RootSystemComponent(Record):
    """An irreducible component of the root system $\\Phi(L)$ of a definite lattice, with a base."""

    type: RootType = Field(
        description=(
            "Type of the component: `A1`, `B2`, `C3`, `D4`, `E6`, `E7`, `E8`, `F4`, `G2`, and the higher ranks of `A` to `D`. "
            "`B_n` has $2n$ short roots, and `C_n` has $2n$ long roots."
        )
    )
    scale: Rational = Field(
        description=(
            "The $k \\neq 0$ with $b(r, r) = 2k$ for each short root $r$ of the component. "
            "The simple roots have $b(\\alpha_i, \\alpha_j) = k\\,(\\alpha_i, \\alpha_j)$, "
            "where $(\\alpha_i, \\alpha_j)$ is the entry of the symmetrized Cartan matrix of the type, normalized so that $(r, r) = 2$ for a short root $r$. "
            "$k$ is negative on a negative definite lattice."
        )
    )
    simple_roots: Annotated[tuple[IntegerVector, ...], Field(strict=False)] = Field(
        description=(
            "Row $i$ lists the coordinates of the simple root $\\alpha_i$ in the chosen basis $e_1, \\dots, e_n$. "
            "The simple roots are numbered as SageMath's `CartanMatrix` numbers them. "
            "The rows of all components are a basis of $\\mathbb{Z}\\Phi(L)$: "
            "they are the matrix of the embedding into $L$ of the orthogonal sum of the root lattices of the components."
        )
    )

    @property
    def rank(self) -> int:
        return int(self.type[1:])


class Automorphisms(Record):
    r"""The isometry group of a lattice whose `definite` block does not state it, with its order.

    An indefinite lattice's $O(L)$ may be finite or infinite — $|O(U)| = 4$, and $|O(U \oplus U(2))| = \aleph_0$ —
    so the order is a field of this block, and the group is presented by the generators it stores, each an
    isometry $L \to L$ of this card's Gram tensor. A definite lattice states the order with its generators
    in `definite`.
    """

    automorphism_group_order: OrbitCount = Field(
        default=None,
        description=(
            "Order of $O(L)$, computed by CI from the preamble operation `L.orthogonal_group()`: an integer where the group is finite, "
            "and `aleph0` where the owner states a countably infinite group. $O(L)$ is a subgroup of $GL_n(\\mathbb{Z})$, so it is never uncountable."
        ),
    )
    automorphism_group_generator_morphisms: Annotated[tuple[str, ...], Field(strict=False)] | None = Field(
        default=None,
        description=(
            "Names of self-isometries in this card's `morphisms` field that generate $O(L)$, computed by CI from the preamble operation `L.orthogonal_group()`. "
            "Each name is a morphism entry whose `target` is this card's tag and whose `scale` is 1."
        ),
    )


class DefiniteData(Record):
    """Invariants of a definite lattice. They are stated for a positive definite form; on a negative definite lattice they are the invariants of $-b$."""

    genus_mass: Annotated[Rational, Field(gt=0)] | None = Field(
        default=None,
        description="Smith–Minkowski–Siegel mass of the integral definite genus, computed by the preamble.",
    )
    minimum: Rational | None = Field(
        default=None,
        description="Optional cached least value of $b(x,x)$ over nonzero $x$.",
    )
    kissing_number: int | None = Field(
        default=None,
        description="Optional cached number of vectors attaining the minimum.",
    )
    automorphism_group_order: int | None = Field(
        default=None,
        description="Order of $O(L)$, computed by CI from the preamble operation `L.orthogonal_group()`.",
    )
    automorphism_group_generator_morphisms: Annotated[tuple[str, ...], Field(strict=False)] | None = Field(
        default=None,
        description="Names of self-isometries in this card's `morphisms` field that generate $O(L)$, computed by CI from the preamble operation `L.orthogonal_group()`.",
    )
    minimal_vectors: list[list[int]] | None = Field(
        default=None,
        description="A complete minimal shell in the record basis; its size equals `kissing_number`.",
    )
    perfect: bool | None = Field(
        default=None,
        description="Whether the rank-one tensors $v v^T$ of minimal vectors span $\\operatorname{Sym}^2(\\mathbb Q^n)$.",
    )
    regular: bool | Literal["true under GRH"] | None = Field(
        default=None,
        description=(
            "For a definite integral lattice: every value $b(x, x)$ represented by some lattice of its genus is represented by this lattice. "
            "`true under GRH` when it is proved under the generalized Riemann hypothesis; `references` names the proof."
        ),
    )
    spinor_regular: bool | Literal["true under GRH"] | None = Field(
        default=None,
        description=(
            "For a definite integral lattice of rank at least 3: every value $b(x, x)$ represented by some lattice of its spinor genus is represented by this lattice. "
            "`true under GRH` when it is proved under the generalized Riemann hypothesis; `references` names the proof."
        ),
    )
    theta_series: Annotated[tuple[int, ...], Field(strict=False)] | None = Field(
        default=None,
        description=(
            "Entry $k$ is the number of $x$ with $b(x, x) = k$, for $k = 0, 1, 2, \\dots$. "
            "The entries run through $k = \\max(\\mu, N)$ at least, "
            "where $\\mu$ is the minimum and $N$ is 12, 8, 6 or 4 for rank at most 4, at most 8, at most 12, or greater."
        ),
    )
    genus_theta_series: QSeriesPrefix | None = Field(
        default=None,
        description=(
            "The theta series of the genus of an integral $L$: $\\theta_{\\operatorname{gen}(L)} = \\sum_i \\theta_{L_i} / |O(L_i)| \\big/ \\sum_i 1 / |O(L_i)|$, "
            "over representatives $L_i$ of the isometry classes of the genus, with the exponent $b(x, x)$ of `theta_series`. "
            "Entry $k$ is the coefficient of $q^k$, for $k = 0, \\dots, N$ with $N$ as for `theta_series`: "
            "12, 8, 6 or 4 for rank at most 4, at most 8, at most 12, or greater. "
            "Values are integers or strings `p/q`, and entry 0 is 1. "
            "By the Siegel–Weil formula it is the Eisenstein component of $\\theta_L$."
        ),
    )
    theta_series_cuspidal_component: QSeriesPrefix | None = Field(
        default=None,
        description=(
            "$\\theta_L - \\theta_{\\operatorname{gen}(L)}$ for an integral $L$, the cuspidal component of $\\theta_L$: "
            "entry $k$ is the coefficient of $q^k$ for $k = 0, \\dots, N$ as in `genus_theta_series`, "
            "values are integers or strings `p/q`, and entry 0 is 0. It is zero when the genus has one class."
        ),
    )
    cusp_form_coordinates: QSeriesPrefix | None = Field(
        default=None,
        description=(
            "For an integral $L$ of even rank $n$: the coordinates of `theta_series_cuspidal_component` in the basis of "
            "$S_{n/2}(\\Gamma_0(N), \\chi)$ whose $q$-expansions are in reduced row echelon form, in the order of that basis. "
            "With the exponent $b(x, x)$, $\\theta_L$ is the theta series of $L(2)$ in the usual normalization, so $N = 2\\,\\ell$ for the level $\\ell$ of $L$, "
            "and $\\chi$ is the Kronecker character of `quadratic_character`. The space has a basis of forms with rational $q$-expansions, "
            "and the reduced echelon basis of their span is unique, so the coordinates do not depend on a choice."
        ),
    )
    siegel_eisenstein_coefficients: QSeriesPrefix | None = Field(
        default=None,
        description=(
            "For an integral $L$: entry $m - 1$ is the coefficient of $q^m$, $m = 1, 2, \\dots$, of the Eisenstein series of the Siegel–Weil formula, "
            "computed as the Siegel product of the real density and the local densities $\\beta_p(L, m)$ over every prime. "
            "By the Siegel–Weil formula it equals entry $m$ of `genus_theta_series`; the two are independent computations of one number."
        ),
    )
    root_system: Annotated[tuple[AdeType, ...], Field(strict=False)] | None = Field(
        default=None,
        description=(
            "ADE type of $\\Phi_{\\{2\\}}(L) = \\{r \\in L : b(r, r) = 2\\}$, as irreducible components in any order: `[E8]`, `[A1, A1]`, or `[]` "
            "when it is empty. "
            "By Witt's theorem (Conway and Sloane, *Sphere Packings, Lattices and Groups*, 3rd edition, Chapter 4, §3), "
            "$\\mathbb{Z}\\Phi_{\\{2\\}}(L)$ is the orthogonal sum of the root lattices of the components. "
            "Optional cached root-system data; when present it is a preamble-computed or source-stated value."
        ),
    )
    roots: Annotated[tuple[RootSystemComponent, ...], Field(strict=False)] | None = Field(
        default=None,
        description="Optional cached root system $\\Phi(L)$ as irreducible components, each with a base; `[]` when it is known to have no roots.",
    )


class IndefiniteData(Record):
    """Invariants of a lattice on which $b(x, x)$ takes both signs."""

    isotropic: bool = Field(description="Whether $b(x, x) = 0$ for some nonzero $x$.")


class HyperbolicData(Record):
    """Invariants of a nondegenerate lattice of rank at least 2 whose signature is $(1, n)$ or $(n, 1)$."""

    reflective: bool = Field(description="Whether the subgroup generated by reflections has finite index in the isometry group.")


class RootSpan(Record):
    """$\\mathbb{Z}\\Phi(L)$ for a lattice that is not definite. Present only when $b$ is not definite."""

    roots: Annotated[tuple[IntegerVector, ...], Field(strict=False)] = Field(
        description=(
            "Roots of $L$ that generate $\\mathbb{Z}\\Phi(L)$: each row lists the coordinates of one root in the chosen basis $e_1, \\dots, e_n$. "
            "`[]` when $L$ has no roots. "
            "When the rows generate $L$, that proves $L = \\mathbb{Z}\\Phi(L)$. "
            "When they do not, the notes of the record prove that each root of $L$ is in the sublattice that the rows generate."
        )
    )
    norms: Annotated[tuple[Rational, ...], Field(strict=False)] = Field(description="Entry $i$ is $b(r_i, r_i)$ for the root $r_i$ in row $i$ of `roots`.")
    summands: Annotated[tuple[Summand, ...], Field(strict=False)] | None = Field(
        default=None,
        description=(
            "Lattices $M_1(k_1), M_2(k_2), \\dots$, each a record with a scale, "
            "with $\\mathbb{Z}\\Phi(L) \\cong M_1(k_1) \\oplus M_2(k_2) \\oplus \\cdots$, an orthogonal sum. "
            "Present exactly when `embedding` is present. Absent when $L = \\mathbb{Z}\\Phi(L)$."
        ),
    )
    embedding: Annotated[tuple[IntegerVector, ...], Field(strict=False)] | None = Field(
        default=None,
        description=(
            "Matrix of an isometric embedding $M_1 \\oplus M_2 \\oplus \\cdots \\to L$ with image $\\mathbb{Z}\\Phi(L)$: "
            "the rows list the coordinates of the images of the chosen basis vectors of $M_1$, then of $M_2$, and so on."
        ),
    )


class RootSublattice(Record):
    """The root sublattice $R(L) = \\mathbb{Z}\\Phi(L)$ as a sublattice of $L$. Present when $L$ is definite or has a `root_span` block."""

    invariant_factors: Annotated[tuple[int, ...], Field(strict=False)] = Field(
        description=(
            "The invariant factors $d_1 \\mid d_2 \\mid \\dots$ of $R(L)$ in $L$. Their number is the rank of $R(L)$. "
            "With $M'$ the primitive sublattice $L \\cap (R(L) \\otimes \\mathbb{Q})$, "
            "$M' / R(L) \\cong \\mathbb{Z}/d_1 \\oplus \\mathbb{Z}/d_2 \\oplus \\cdots$."
        )
    )
    norms: Annotated[tuple[Rational, ...], Field(strict=False)] | None = Field(
        default=None,
        description=(
            "For a root lattice, a set $S$ with $L = \\mathbb{Z}\\Phi_S(L)$: among the sets of values $b(r, r)$ of generating roots, "
            "one with the fewest elements, and then the least absolute values. Present exactly when $L = R(L)$."
        ),
    )
