"""Build the static site from the corpus.

The site has one page for each lattice (`tag/<TAG>.html`), whose tables and
sections come from the record and whose prose comes from the Markdown body;
a database page that filters and sorts `lattices.json`, the union of all
records; an index of tags; one page for each collection in `pages/`; one page for each
part of the theory in `theory/`, which the other pages link to; and a
reference page for the fields, generated from the schema. Builds may use a subset
of the corpus: related tags absent from the subset are not linked, while
checks.relations.problems reports absent targets against the full corpus.
"""

import json
import multiprocessing
import re
import shutil
import subprocess
from bisect import bisect_left
from collections import Counter
from collections.abc import Iterable, Iterator, Mapping, Sequence
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, field
from importlib.resources import files
from itertools import accumulate
from pathlib import Path
from urllib.parse import urlencode

from jinja2 import Environment, PackageLoader, StrictUndefined, select_autoescape
from markdown_it import MarkdownIt
from markupsafe import Markup, escape
from pydantic import BaseModel, Field, TypeAdapter

from latticedb import corpus as catalogue
from latticedb.catalogues import ArithmeticGroup, LieGroup
from latticedb.collection_query import Cell as Cell
from latticedb.collection_query import Collection as Collection
from latticedb.collection_query import Row as Row
from latticedb.collection_query import matches_collection
from latticedb.corpus import CorpusInvalid, card_path, holds, label, load, morphism_sources, read_card, related, stated_targets, successors
from latticedb.corpus import catalogues as catalogues_of
from latticedb.corpus import lattices as lattices_of
from latticedb.corpus import tags as tags_of
from latticedb.geometric import HermitianSymmetricSpace, ProjectiveComplexVariety, RiemannianSymmetricSpace
from latticedb.model import (
    Automorphisms,
    CuspChamber,
    CuspRootOrbitRow,
    DefiniteData,
    FormData,
    HyperbolicData,
    IndefiniteData,
    IntegralData,
    Lattice,
    Morphism,
    PrimitiveOrbitSeries,
    Record,
    Reference,
    Related,
    RootSpan,
    RootSystemComponent,
)
from latticedb.site_formatting import (
    ORBIT_GROUP_KEYS as ORBIT_GROUP_KEYS,
)
from latticedb.site_formatting import (
    block_tex as block_tex,
)
from latticedb.site_formatting import (
    cardinality_tex as cardinality_tex,
)
from latticedb.site_formatting import (
    combination_tex as combination_tex,
)
from latticedb.site_formatting import (
    cone_zeta_tex as cone_zeta_tex,
)
from latticedb.site_formatting import (
    genus_tex as genus_tex,
)
from latticedb.site_formatting import (
    group_tex as group_tex,
)
from latticedb.site_formatting import (
    group_text as group_text,
)
from latticedb.site_formatting import (
    matrix_tex as matrix_tex,
)
from latticedb.site_formatting import (
    matrix_text as matrix_text,
)
from latticedb.site_formatting import (
    nonzero_zeta_tex as nonzero_zeta_tex,
)
from latticedb.site_formatting import (
    orbit_group_tex as orbit_group_tex,
)
from latticedb.site_formatting import (
    orbit_series_tex as orbit_series_tex,
)
from latticedb.site_formatting import (
    rational_tex as rational_tex,
)
from latticedb.site_formatting import (
    root_span_tex as root_span_tex,
)
from latticedb.site_formatting import (
    root_span_text as root_span_text,
)
from latticedb.site_formatting import (
    root_system_tex as root_system_tex,
)
from latticedb.site_formatting import (
    set_tex as set_tex,
)
from latticedb.site_formatting import (
    span_summands as span_summands,
)
from latticedb.site_formatting import (
    subgroup_tex as subgroup_tex,
)
from latticedb.site_formatting import (
    summand_images as summand_images,
)
from latticedb.site_formatting import (
    summand_name as summand_name,
)
from latticedb.site_formatting import (
    theta_tex as theta_tex,
)

DEFINITENESS_LABEL = {
    "positive_definite": "positive definite",
    "negative_definite": "negative definite",
    "indefinite": "indefinite",
    "positive_semidefinite": "positive semidefinite",
    "negative_semidefinite": "negative semidefinite",
    "zero": "zero",
}
PANES = {
    "rank": "rank",
    "definiteness": "definiteness",
    "property": "properties",
    "family": "families",
}
"""Query parameter of the database page -> the row key whose filter pane it selects."""


class Article(Record):
    """A page of `theory/`: the one place where the site explains a part of the theory, which the other pages link to."""

    title: str = Field(description="Title of the page. Dollar signs mark TeX.")
    summary: str = Field(description="One sentence that says what the page explains. Dollar signs mark TeX.")
    order: int = Field(description="Position of the page in the list of theory pages.")


@dataclass(frozen=True)
class ArticlePage:
    slug: str
    article: Article
    prose: str


@dataclass(frozen=True)
class CollectionPage:
    slug: str
    collection: Collection
    prose: str
    members: tuple[Row, ...]


def inline_markup(text: str) -> Markup:
    """HTML for one line of copy, in which backticks mark code and dollar signs mark TeX."""
    code = re.sub(r"`([^`]+)`", r"<code>\1</code>", str(escape(text)))
    return Markup(re.sub(r"\$([^$]+)\$", r"\\(\1\\)", code))


PROPERTY_MEANINGS = {
    "integral": ("lattices", "integral", "$L$ is integral."),
    "not integral": ("lattices", "integral", "$L$ is not integral."),
    "even": ("lattices", "integral", "$L$ is integral and even."),
    "odd": ("lattices", "integral", "$L$ is integral and odd."),
    "unimodular": ("discriminant-forms", "unimodular", "$L$ is unimodular."),
    "p-elementary": (
        "discriminant-forms",
        "two-elementary",
        "$A_L \\cong (\\mathbb{Z}/p)^a$ for a prime $p$ and $a \\geq 1$; the label states the prime, as in `2-elementary`.",
    ),
    "root lattice": ("roots", "roots", "$L = \\mathbb{Z}\\Phi(L)$."),
    "not a root lattice": ("roots", "roots", "$L \\neq \\mathbb{Z}\\Phi(L)$."),
    "degenerate": ("lattices", "degenerate", "$L$ is degenerate."),
    "hyperbolic": ("indefinite-lattices", "hyperbolic", "$L$ is hyperbolic."),
    "isotropic": (
        "indefinite-lattices",
        "isotropic",
        "$L$ is indefinite and isotropic.",
    ),
    "anisotropic": (
        "indefinite-lattices",
        "isotropic",
        "$L$ is indefinite and not isotropic.",
    ),
    "reflective": ("indefinite-lattices", "reflective", "$L$ is reflective."),
    "not reflective": (
        "indefinite-lattices",
        "reflective",
        "$L$ is hyperbolic and not reflective.",
    ),
}
"""Property label of the database -> (theory page, anchor of the definition, the condition). `p-elementary` stands for the labels that state a prime."""


def properties(lattice: Lattice) -> list[str]:
    """Property labels explicitly supported by stored card fields."""
    found = []
    if lattice.form is not None and lattice.form.integer_valued is False:
        found.append("not integral")
    if lattice.integral is not None:
        found.extend(f"{prime}-elementary" for prime in lattice.integral.elementary_primes or ())
        found.extend(["integral", lattice.integral.parity])
    if lattice.root_sublattice is not None and lattice.root_sublattice.norms is not None:
        found.append("root lattice")
    if lattice.hyperbolic is not None:
        found.append("hyperbolic")
    if lattice.indefinite is not None and lattice.indefinite.isotropic is not None:
        found.append("isotropic" if lattice.indefinite.isotropic else "anisotropic")
    if lattice.hyperbolic is not None and lattice.hyperbolic.reflective is not None:
        found.append("reflective" if lattice.hyperbolic.reflective else "not reflective")
    return found


def root_span_name(lattice: Lattice, lattices: dict[str, Lattice]) -> tuple[str, str] | None:
    """A lattice isometric to $\\mathbb{Z}\\Phi(L)$, as text and as TeX; `None` when the record does not state one.

    Definite lattice: the orthogonal sum of the root lattices of the components
    of `definite.roots`. Other lattice: the orthogonal sum of the records of
    `root_span.summands`, `0` when the lattice has no roots, and `L` when the
    rows of `root_span.roots` generate `L`.
    """
    if lattice.definite is not None and lattice.definite.roots is not None:
        return root_span_text(lattice.definite.roots), root_span_tex(lattice.definite.roots)
    span = lattice.root_span
    if span is None:
        return None
    if span.summands is not None:
        names = [summand_name(lattices[summand.tag], summand.scale) for summand in span.summands]
        return " + ".join(text for text, _ in names), " \\oplus ".join(tex for _, tex in names)
    if not span.roots:
        return "0", "0"
    return None


def row(lattice: Lattice, lattices: dict[str, Lattice]) -> Row:
    """The row of a lattice in `lattices.json`. `lattices` maps each tag of the corpus to its lattice."""
    integral, definite = lattice.integral, lattice.definite
    group = integral.discriminant_group if integral else None
    order = definite.automorphism_group_order if definite else None
    phi = tuple(component.type for component in definite.roots) if definite and definite.roots is not None else None
    span_name = root_span_name(lattice, lattices)
    return {
        "tag": lattice.tag,
        "url": f"tag/{lattice.tag}.html",
        "name": lattice.name,
        "latex": lattice.latex,
        "aliases": list(lattice.aliases),
        "rank": lattice.rank,
        "n_plus": lattice.signature[0] if lattice.signature else None,
        "n_minus": lattice.signature[1] if lattice.signature else None,
        "signature": f"({lattice.signature[0]}, {lattice.signature[1]})" if lattice.signature else None,
        "determinant": str(lattice.determinant) if lattice.determinant is not None else None,
        "determinant_value": float(lattice.determinant) if lattice.determinant is not None else None,
        "definiteness": DEFINITENESS_LABEL[lattice.definiteness] if lattice.definiteness else None,
        "properties": properties(lattice),
        "discriminant_group": group_text(group) if group is not None else None,
        "discriminant_group_tex": group_tex(group) if group is not None else None,
        "genus_symbol": integral.genus_symbol if integral else None,
        "genus_class_count": integral.genus_class_count if integral else None,
        "hyperbolic_index": integral.hyperbolic_index if integral else None,
        "overlattice_count": integral.overlattice_count if integral else None,
        "delta": integral.delta if integral else None,
        "minimum": str(definite.minimum) if definite and definite.minimum is not None else None,
        "minimum_value": float(definite.minimum) if definite and definite.minimum is not None else None,
        "kissing_number": definite.kissing_number if definite else None,
        "automorphism_group_order": str(order) if order is not None else None,
        "automorphism_group_order_value": float(order) if order is not None else None,
        "root_system": " ".join(definite.root_system) if definite and definite.root_system is not None else None,
        "root_system_tex": root_system_tex(definite.root_system) if definite and definite.root_system else None,
        "phi_type": " ".join(phi) if phi is not None else None,
        "phi_type_tex": (root_system_tex(phi) or "\\varnothing") if phi is not None else None,
        "root_span": span_name[0] if span_name else None,
        "root_span_tex": span_name[1] if span_name else None,
        "families": list(lattice.families),
    }


def collections(directory: Path, rows: Sequence[Row], every_lattice: bool = True) -> tuple[CollectionPage, ...]:
    """The pages of `pages/`. `rows` holds the row of every lattice of the site unless `every_lattice` is false."""
    pages = []
    for path in sorted(directory.glob("*.md")):
        document = read_card(path)
        collection = Collection.model_validate(document.metadata)
        assert set(collection.where) <= set(rows[0]), f"{path}: unknown row keys {sorted(set(collection.where) - set(rows[0]))}"
        members = tuple(entry for entry in rows if matches_collection(entry, collection))
        assert members or not every_lattice, f"{path}: no lattice satisfies the conditions"
        pages.append(CollectionPage(path.stem, collection, document.content, members))
    return tuple(pages)


def articles(directory: Path) -> tuple[ArticlePage, ...]:
    pages = []
    for path in directory.glob("*.md"):
        document = read_card(path)
        pages.append(ArticlePage(path.stem, Article.model_validate(document.metadata), document.content))
    orders = [page.article.order for page in pages]
    assert len(set(orders)) == len(orders), f"{directory}: two theory pages have one order"
    return tuple(sorted(pages, key=lambda page: page.article.order))


def check_links(target: Path, pages: Sequence[str] = ("**/*.html",)) -> None:
    """Validate the generated HTML that `pages` selects, including local assets and fragments, offline."""
    target = target.resolve()
    subprocess.run(
        [
            "lychee", "--offline", "--no-ignore", "--hidden", "--include-fragments",
            "--root-dir", str(target), "--index-files", "index.html", *pages,
        ],
        cwd=target,
        check=True,
    )


def database_query(collection: Collection) -> str | None:
    """The query string that selects the members of a collection on the database page, when its conditions are filter panes."""
    parameters = {}
    for parameter, key in PANES.items():
        match collection.where.get(key):
            case None:
                continue
            case list() as wanted:
                parameters[parameter] = ",".join(wanted)
            case value:
                parameters[parameter] = str(value)
    return urlencode(parameters) if len(parameters) == len(collection.where) else None


def markdown_to_html(texts: Sequence[str], bibliography: Path | None = None) -> list[Markup]:
    """HTML for each Markdown text. TeX stays as `\\(...\\)` for MathJax.

    One pandoc process converts all the texts that cite nothing: a process for each text spent 50 ms
    a text on its start. A text with citations keeps its own process, because its bibliography lists
    the works of that text.
    """
    if bibliography is not None:
        command = ["pandoc", "--from=markdown", "--to=html", "--mathjax", "--citeproc", "--fail-if-warnings", f"--bibliography={bibliography}"]
        return [Markup(subprocess.run(command, input=text, capture_output=True, text=True, check=True).stdout) for text in texts]
    local_markdown = MarkdownIt("commonmark")
    local = [text.startswith(("Source entry `", "Catalogue of Lattices archive entry `")) for text in texts]
    remaining = [text for text, is_local in zip(texts, local, strict=True) if not is_local]
    converted: Iterator[str] = iter(())
    if remaining:
        script = str(files("latticedb") / "markdown.lua")
        done = subprocess.run(["pandoc", "lua", script], input=json.dumps(remaining), stdout=subprocess.PIPE, text=True, check=True)
        converted = iter(TypeAdapter(list[str]).validate_json(done.stdout))
    return [Markup(local_markdown.render(text) if is_local else next(converted)) for text, is_local in zip(texts, local, strict=True)]


def fields() -> Iterator[tuple[str, str | None, type[BaseModel]]]:
    """The models of the schema: heading, block key, model."""
    yield "Every lattice", None, Lattice
    yield "Bilinear form", "form", FormData
    yield "Integral lattice", "integral", IntegralData
    yield (
        "Series of orbits of primitive vectors",
        "integral.primitive_orbits.<group>",
        PrimitiveOrbitSeries,
    )
    yield (
        "Series of orbits on the discriminant group",
        "integral.discriminant_orbits.<group>",
        PrimitiveOrbitSeries,
    )
    yield (
        "Chamber of a reflection group",
        "integral.cusp_chambers.<group>[]",
        CuspChamber,
    )
    yield (
        "Orbits of the root classes at a cusp",
        "integral.cusp_root_orbits.<group>[]",
        CuspRootOrbitRow,
    )
    yield "Definite lattice", "definite", DefiniteData
    yield (
        "Component of the root system of a definite lattice",
        "definite.roots[]",
        RootSystemComponent,
    )
    yield "Indefinite lattice", "indefinite", IndefiniteData
    yield "Generators of an isometry group that is infinite", "automorphisms", Automorphisms
    yield "Hyperbolic lattice", "hyperbolic", HyperbolicData
    yield "Roots of a lattice that is not definite", "root_span", RootSpan
    yield "Related lattice", "related[]", Related
    yield "Reference", "references[]", Reference
    yield "Morphism", "morphisms[]", Morphism
    yield "Lie group card", "lie-groups/<slug>.md", LieGroup
    yield "Arithmetic group card", "arithmetic-groups/<slug>.md", ArithmeticGroup


def orthogonal_groups(
    target: Path,
    environment: Environment,
    orthogonal_group_of: Mapping[str, str],
    groups: dict[str, LieGroup],
    arithmetic_groups: dict[str, ArithmeticGroup],
) -> None:
    """Write the Lie-group index from explicit lattice -> arithmetic -> Lie-group links."""
    counts: dict[tuple[int, int], int] = {}
    for slug in orthogonal_group_of.values():
        arithmetic = arithmetic_groups.get(slug)
        if arithmetic is None:
            continue
        ambient = groups.get(arithmetic.ambient_lie_group)
        if ambient is None or ambient.orthogonal_signature is None:
            continue
        key = (ambient.orthogonal_signature[0], ambient.orthogonal_signature[1])
        counts[key] = counts.get(key, 0) + 1
    orthogonal = {tuple(group.orthogonal_signature): group for group in groups.values() if group.orthogonal_signature is not None}
    limit = max((q for _, q in orthogonal), default=0)
    columns = list(range(limit + 1))
    rows = [
        (
            p,
            [(q, orthogonal.get((p, q)), counts.get((p, q), 0)) if q >= p else (q, None, None) for q in columns],
        )
        for p in columns
    ]
    rendered = environment.get_template("orthogonal-groups.html.j2").render(
        root="./",
        columns=columns,
        rows=rows,
        groups=tuple(sorted(groups.values(), key=lambda group: group.slug)),
    )
    (target / "orthogonal-groups.html").write_text(rendered)
    (target / "lie-groups.html").write_text(rendered)


@dataclass(frozen=True)
class CardRequest:
    """The pages of consecutive lattices, which one process writes."""

    root: Path
    target: Path
    cards: tuple[tuple[str | None, str, str | None], ...]
    """For each page, the tag before it, its tag and the tag after it."""
    sources: Mapping[str, tuple[str, ...]]
    """`corpus.morphism_sources`."""
    total: int


@dataclass(frozen=True)
class Listing:
    """What the pages that list lattices read of them."""

    rows: tuple[Row, ...] = ()
    orthogonal_groups: Mapping[str, str] = field(default_factory=dict)
    """Tag -> slug of the arithmetic group that the card names as $O(L)$."""


def _environment(total: int) -> Environment:
    environment = Environment(
        loader=PackageLoader("latticedb"),
        autoescape=select_autoescape(["html", "j2"]),
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
    )
    environment.filters["inline_markup"] = inline_markup
    environment.globals.update(
        rational_tex=rational_tex,
        group_tex=group_tex,
        genus_tex=genus_tex,
        orbit_group_tex=orbit_group_tex,
        subgroup_tex=subgroup_tex,
        cardinality_tex=cardinality_tex,
        orbit_series_tex=orbit_series_tex,
        cone_zeta_tex=cone_zeta_tex,
        nonzero_zeta_tex=nonzero_zeta_tex,
        theta_tex=theta_tex,
        root_system_tex=root_system_tex,
        set_tex=set_tex,
        combination_tex=combination_tex,
        block_tex=block_tex,
        properties=properties,
        definiteness_label=DEFINITENESS_LABEL,
        total=total,
    )
    return environment


def _summands(lattice: Lattice) -> set[str]:
    span = lattice.root_span
    return {summand.tag for summand in span.summands} if span is not None and span.summands is not None else set()


def _write_cards(request: CardRequest) -> tuple[Listing, tuple[str, ...]]:
    """Write the requested pages. Returns what the other pages list, and the problems of the cards that were read."""
    root, sources = request.root, request.sources
    own = [tag for _, tag, _ in request.cards]
    try:
        entries = lattices_of(root, own)
        read = set[str]().union(*(_summands(entry.lattice) for entry in entries), *(sources.get(tag, ()) for tag in own))
        others = lattices_of(root, (tag for tag in read.difference(own) if holds(root, tag)))
    except CorpusInvalid as error:
        return Listing(), error.problems
    lattices = {entry.lattice.tag: entry.lattice for entry in (*entries, *others)}
    links = {entry.lattice.tag: related(root, entry.lattice) for entry in entries}
    quoted = {tag for before, _, after in request.cards for tag in (before, after) if tag is not None}
    for entry in entries:
        lattice = entry.lattice
        targets = [morphism.target for morphism in lattice.morphisms]
        assert list(stated_targets(entry.path)) == targets, f"{entry.path}: the text scan does not find the morphism targets {targets}"
        assert label(root, lattice.tag) == (lattice.tag, lattice.latex), f"{entry.path}: the text scan does not find the latex {lattice.latex!r}"
        quoted.update(targets, (link.tag for link in links[lattice.tag]))
    labels = {tag: label(root, tag) for tag in quoted if holds(root, tag)}
    return render_cards(request, entries, lattices, links, labels, catalogues_of(root))


def render_cards(request, entries, lattices, links, labels, catalogues) -> tuple[Listing, tuple[str, ...]]:
    """Render one batch with its incoming maps and labels from the same corpus."""
    sources = request.sources
    lie_groups = {entry.value.slug: entry.value for entry in catalogues.lie_groups}
    arithmetic_groups = {entry.value.slug: entry.value for entry in catalogues.arithmetic_groups}
    varieties = [entry.geometric for entry in catalogues.geometric if isinstance(entry.geometric, ProjectiveComplexVariety)]
    environment = _environment(request.total)
    environment.globals.update(families=catalogues.families)
    page = environment.get_template("lattice.html.j2")
    prose = markdown_to_html([entry.prose for entry in entries])
    for (before, tag, after), rendered_prose in zip(request.cards, prose, strict=True):
        lattice = lattices[tag]
        components = json.dumps([[int(value) if value.denominator == 1 else str(value) for value in components_row] for components_row in lattice.gram_tensor or ()])
        incoming = [
            (lattices[source], morphism)
            for source in sorted({*sources.get(tag, ()), tag})
            for morphism in lattices[source].morphisms
            if morphism.target == tag
        ]
        orthogonal_group = arithmetic_groups.get(lattice.orthogonal_group) if lattice.orthogonal_group is not None else None
        (request.target / "tag" / f"{tag}.html").write_text(
            page.render(
                root="../",
                lattice=lattice,
                nullity=lattice.nullity,
                prose=rendered_prose,
                components_text=components.replace('"', ""),
                related=[(labels[link.tag], link.relation) for link in links[tag] if link.tag in labels],
                span_name=root_span_name(lattice, lattices),
                span_summands=span_summands(lattice, lattices),
                span_images=summand_images(lattice, lattices),
                incoming_morphisms=incoming,
                outgoing_morphisms=[
                    (morphism, labels[morphism.target], matrix_tex(morphism), matrix_text(morphism)) for morphism in lattice.morphisms if morphism.target in labels
                ],
                geometric_objects=[variety for variety in varieties if any(link.tag == tag for link in variety.cohomology_lattices)],
                ambient_lie_group=lie_groups.get(orthogonal_group.ambient_lie_group) if orthogonal_group is not None else None,
                orthogonal_group=orthogonal_group,
                arithmetic_groups=[arithmetic_groups[slug] for slug in lattice.arithmetic_groups if slug in arithmetic_groups],
                subgroup_latex={slug: group.latex for slug, group in arithmetic_groups.items() if group.lattice == tag},
                previous=labels[before] if before is not None else None,
                following=labels[after] if after is not None else None,
            )
        )
    listing = Listing(
        tuple(row(entry.lattice, lattices) for entry in entries),
        {entry.lattice.tag: entry.lattice.orthogonal_group for entry in entries if entry.lattice.orthogonal_group is not None},
    )
    return listing, ()


REQUESTS = 48
"""How many requests share the pages of one run, so that the processors finish together."""


def evenly(root: Path, tags: Sequence[str], count: int) -> list[Sequence[str]]:
    """`tags` cut into at most `count` runs of consecutive tags that take about the same time.

    The time of a page grows with its card, and one card of 29 MB outweighs 5,000 usual ones. The
    constant is the time that a page takes whatever its card holds, in bytes of card. A lattice that a
    family gives has no card of its own.
    """
    paths = (card_path(root, tag) for tag in tags)
    ends = list(accumulate((path.stat().st_size if path.exists() else 0) + 4096 for path in paths))
    runs = [
        tags[bisect_left(ends, ends[-1] * index / count) if index else 0 : bisect_left(ends, ends[-1] * (index + 1) / count) if index + 1 < count else None]
        for index in range(count if ends else 0)
    ]
    return [run for run in runs if run]


def write_cards(root: Path, target: Path, wanted: Iterable[str], sources: Mapping[str, tuple[str, ...]]) -> Listing:
    """Write `tag/<TAG>.html` for each tag of `wanted`, with one process for each processor.

    Raises `CorpusInvalid` with the problems of every card that was read.
    """
    every = tags_of(root)
    position = {tag: index for index, tag in enumerate(every)}
    chosen = sorted(set(wanted))
    requests = [
        CardRequest(
            root,
            target,
            tuple((every[index - 1] if index > 0 else None, every[index], every[index + 1] if index + 1 < len(every) else None) for index in map(position.__getitem__, run)),
            sources,
            len(every),
        )
        for run in evenly(root, chosen, min(REQUESTS, len(chosen) // 100 + 1))
    ]
    if len(requests) < 2:
        written = [_write_cards(request) for request in requests]
    else:
        with ProcessPoolExecutor(mp_context=multiprocessing.get_context("spawn")) as pool:
            written = list(pool.map(_write_cards, requests))
    problems = tuple(dict.fromkeys(problem for _, found in written for problem in found))
    if problems:
        raise CorpusInvalid(problems)
    return Listing(
        tuple(entry for listing, _ in written for entry in listing.rows),
        {tag: group for listing, _ in written for tag, group in listing.orthogonal_groups.items()},
    )


def write_graphs(root: Path, target: Path) -> None:
    """Write the pages of `graphs/`, whose diagram classes the preamble answers. Every catalogue is read, so a record without the shape of its schema is reported."""
    render_graphs(root, target, load(root, ()), len(tags_of(root)))


def render_graphs(root: Path, target: Path, corpus: catalogue.Corpus, total: int) -> None:
    """Render the graph catalogue beside the other pages of the same snapshot."""
    environment = _environment(total)
    (target / "graphs").mkdir(parents=True)
    prose = markdown_to_html([entry.prose for entry in corpus.graphs], root / "geometric-bibliography.bib")
    page = environment.get_template("graph.html.j2")
    for entry, rendered_prose in zip(corpus.graphs, prose, strict=True):
        objects = [
            other.geometric
            for other in corpus.geometric
            if isinstance(other.geometric, (RiemannianSymmetricSpace, HermitianSymmetricSpace)) and entry.graph.slug in other.geometric.diagrams
        ]
        (target / "graphs" / f"{entry.graph.slug}.html").write_text(page.render(root="../", graph=entry.graph, objects=objects, prose=rendered_prose))
    (target / "graphs.html").write_text(environment.get_template("graphs.html.j2").render(root="./", graphs=corpus.graphs))


def catalogue_tags(root: Path) -> set[str]:
    """The lattices that a geometric object or an arithmetic group names, whose rows the pages of these catalogues read."""
    catalogues = catalogues_of(root)
    named = {entry.value.lattice for entry in catalogues.arithmetic_groups}
    for entry in catalogues.geometric:
        if isinstance(entry.geometric, ProjectiveComplexVariety):
            named.update(link.tag for link in entry.geometric.cohomology_lattices)
    return {tag for tag in named if holds(root, tag)}


def write_lists(root: Path, target: Path, listing: Listing, every_lattice: bool = True) -> None:
    """Write every page but those of the lattices and the graphs, the assets, and `lattices.json`.

    `listing` holds every lattice of the site. A part of the site that needs these pages only as the
    targets of its links passes the lattices it has, with `every_lattice` false.
    """
    render_lists(root, target, listing, every_lattice, catalogues_of(root), len(tags_of(root)), successors(root))


def render_lists(root: Path, target: Path, listing: Listing, every_lattice: bool, catalogues: catalogue.Catalogues, total: int, retired_tags: dict[str, tuple[str, str]]) -> None:
    """Render the index and the permanent addresses of retired records."""
    rows = sorted(listing.rows, key=lambda entry: str(entry["tag"]))
    by_tag = {str(entry["tag"]): entry for entry in rows}
    geometric, geometric_families = catalogues.geometric, catalogues.geometric_families
    lie_groups = {entry.value.slug: entry.value for entry in catalogues.lie_groups}
    arithmetic_groups = {entry.value.slug: entry.value for entry in catalogues.arithmetic_groups}
    pages = collections(root / "pages", rows, every_lattice)
    theory = articles(root / "theory")
    environment = _environment(total)
    environment.globals.update(collections=pages, theory=theory, families=catalogues.families)
    for name in ("collection", "theory", "lie-group", "arithmetic-group", "geometric-objects", "geometric-families"):
        (target / name).mkdir(parents=True)
    shutil.copytree(str(files("latticedb") / "assets"), target / "assets")

    by_rank: dict[int | None, list[Row]] = {rank: [] for rank in sorted({entry["rank"] for entry in rows if entry["rank"] is not None})}
    for entry in rows:
        by_rank.setdefault(entry["rank"], []).append(entry)
    print("site: render the collection, theory and catalogue pages", flush=True)
    prose = markdown_to_html([page.prose for page in pages] + [page.prose for page in theory])
    collection_page = environment.get_template("collection.html.j2")
    for page, rendered_prose in zip(pages, prose[: len(pages)], strict=True):
        html = collection_page.render(root="../", page=page, prose=rendered_prose, query=database_query(page.collection))
        (target / "collection" / f"{page.slug}.html").write_text(html)
    article_page = environment.get_template("article.html.j2")
    for article, rendered_prose in zip(theory, prose[len(pages) :], strict=True):
        (target / "theory" / f"{article.slug}.html").write_text(article_page.render(root="../", page=article, prose=rendered_prose))
    (target / "theory.html").write_text(environment.get_template("theory.html.j2").render(root="./"))
    orthogonal_groups(target, environment, listing.orthogonal_groups, lie_groups, arithmetic_groups)
    lie_group_prose = markdown_to_html([entry.prose for entry in catalogues.lie_groups])
    lie_group_page = environment.get_template("lie-group.html.j2")
    for lie_entry, rendered_prose in zip(catalogues.lie_groups, lie_group_prose, strict=True):
        group = lie_entry.value
        members = [
            by_tag[tag]
            for tag, slug in sorted(listing.orthogonal_groups.items())
            if slug in arithmetic_groups and arithmetic_groups[slug].ambient_lie_group == group.slug
        ]
        (target / "lie-group" / f"{group.slug}.html").write_text(
            lie_group_page.render(
                root="../",
                group=group,
                prose=rendered_prose,
                lattices=members,
                lie_groups=lie_groups,
            )
        )
    arithmetic_prose = markdown_to_html([entry.prose for entry in catalogues.arithmetic_groups])
    arithmetic_group_page = environment.get_template("arithmetic-group.html.j2")
    for arithmetic_entry, rendered_prose in zip(catalogues.arithmetic_groups, arithmetic_prose, strict=True):
        arithmetic_group = arithmetic_entry.value
        (target / "arithmetic-group" / f"{arithmetic_group.slug}.html").write_text(
            arithmetic_group_page.render(
                root="../",
                group=arithmetic_group,
                prose=rendered_prose,
                lattice=by_tag[arithmetic_group.lattice],
                ambient=lie_groups[arithmetic_group.ambient_lie_group],
                parent=arithmetic_groups.get(arithmetic_group.parent_group) if arithmetic_group.parent_group else None,
            )
        )
    (target / "arithmetic-groups.html").write_text(
        environment.get_template("arithmetic-groups.html.j2").render(
            root="./",
            groups=tuple(sorted(arithmetic_groups.values(), key=lambda group: group.slug)),
            by_slug=arithmetic_groups,
            lie_groups=lie_groups,
        )
    )
    (target / "hodge-diamonds.html").write_text(
        environment.get_template("hodge-diamonds.html.j2").render(
            root="./",
            has_k3=any(entry.geometric.slug == "k3-surface" for entry in geometric),
        )
    )
    bibliography = root / "geometric-bibliography.bib"
    geometric_prose = markdown_to_html([entry.prose for entry in geometric], bibliography)
    variety_page = environment.get_template("geometric-object.html.j2")
    space_page = environment.get_template("geometric-space.html.j2")
    for geometric_entry, rendered_prose in zip(geometric, geometric_prose, strict=True):
        record = geometric_entry.geometric
        if isinstance(record, ProjectiveComplexVariety):
            diamond = [
                [
                    record.hodge_number(p, degree - p)
                    for p in range(
                        max(0, degree - record.dimension),
                        min(degree, record.dimension) + 1,
                    )
                ]
                for degree in range(2 * record.dimension + 1)
            ]
            html = variety_page.render(
                root="../",
                geometric=record,
                rows=diamond,
                lattices=by_tag,
                families={entry.family.slug: entry.family for entry in geometric_families},
                prose=rendered_prose,
            )
        else:
            html = space_page.render(root="../", geometric=record, prose=rendered_prose)
        (target / "geometric-objects" / f"{record.slug}.html").write_text(html)
    family_prose = markdown_to_html([entry.prose for entry in geometric_families], bibliography)
    family_page = environment.get_template("geometric-family.html.j2")
    for family_entry, rendered_prose in zip(geometric_families, family_prose, strict=True):
        family = family_entry.family
        instances = [entry.geometric for entry in geometric if isinstance(entry.geometric, ProjectiveComplexVariety) and entry.geometric.family == family.slug]
        (target / "geometric-families" / f"{family.slug}.html").write_text(family_page.render(root="../", family=family, instances=instances, prose=rendered_prose))
    (target / "geometric-objects.html").write_text(
        environment.get_template("geometric-objects.html.j2").render(root="./", geometric=geometric, geometric_families=geometric_families)
    )
    models = [(heading, key, model.__doc__, list(model.model_fields.items())) for heading, key, model in fields()]
    print("site: write the index pages and lattices.json", flush=True)
    (target / "index.html").write_text(environment.get_template("index.html.j2").render(root="./", by_rank=by_rank))
    (target / "tags.html").write_text(environment.get_template("tags.html.j2").render(root="./", by_rank=by_rank))
    retired = environment.get_template("retired.html.j2")
    for tag, (name, kept) in retired_tags.items():
        if kept in by_tag:
            (target / "tag" / f"{tag}.html").write_text(retired.render(root="../", tag=tag, name=name, kept=by_tag[kept]))
    (target / "database.html").write_text(environment.get_template("database.html.j2").render(root="./"))
    family_counts = Counter(family for entry in rows for family in entry["families"])
    (target / "fields.html").write_text(
        environment.get_template("fields.html.j2").render(
            root="./",
            models=models,
            property_meanings=PROPERTY_MEANINGS,
            family_counts={family: family_counts[family] for family in catalogues.families},
        )
    )
    (target / "lattices.json").write_text(json.dumps({"rows": rows}, separators=(",", ":")))


def require_checker() -> None:
    if shutil.which("lychee") is None:
        raise RuntimeError("Site publication requires lychee on PATH")


def build(root: Path, target: Path) -> int:
    """Write the site for the corpus under `root` to `target`. Returns the number of lattices."""
    require_checker()
    every = tags_of(root)
    if not every:
        raise CorpusInvalid((f"{root / 'lattices'}: no records",))
    if target.exists():
        assert (target / "lattices.json").exists(), f"{target} exists and is not a site that this command built"
        shutil.rmtree(target)
    (target / "tag").mkdir(parents=True)
    print("site: render the lattice pages", flush=True)
    listing = write_cards(root, target, every, morphism_sources(root))
    write_lists(root, target, listing)
    write_graphs(root, target)
    print("site: check the links", flush=True)
    check_links(target)
    return len(every)
