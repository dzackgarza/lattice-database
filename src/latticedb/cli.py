"""Seed, author, enrich, verify, and publish lattice cards."""

import psycopg
import json
import os
import signal
import sys
from pathlib import Path
from types import FrameType
from typing import Annotated, Literal
from urllib.request import Request, urlopen

from cyclopts import App, Parameter

from latticedb import (
    addresses,
    bulk_index,
    bulk_sources,
    checks,
    corpus,
    deflatdb,
    records,
    site,
    summands,
)
from latticedb.model import Yaml
from latticedb.sum_family import tag_number
from latticedb.store import __main__ as db, documents, records as stored

SERVED = Path("/var/www/static-sites/lattice-database")
ADDRESS = "http://127.0.0.1/"
HOST = "lattice-database.localhost"

app = App(name="latticedb", help=__doc__)

Root = Annotated[Path, Parameter(help="Directory that holds `lattices/` and `pages/`.")]
Aliases = Annotated[
    tuple[str, ...],
    Parameter(
        name="--alias",
        help="Another name of the lattice, as plain text; repeat for each one.",
    ),
]
Families = Annotated[
    tuple[str, ...],
    Parameter(name="--family", help="A family that contains the lattice; repeat for each one."),
]


def _refuse(found: list[str]) -> None:
    """Print the problems and exit with status 1 when there are any."""
    if found:
        print("\n".join(found), file=sys.stderr)
        sys.exit(1)


for command in (db.new, db.next_tag, db.deduplicate, db.seed, db.regular_ternaries, db.certification_failures, db.retry_computation, db.certify, db.card, db.tensor, db.initialize):
    app.command(command)


@app.command(name="populate-standard-sums")
def populate_standard_sums(
    root: Root = Path(),
    max_rank: Annotated[int, Parameter(help="Largest rank of an authored construction (default: 10).")] = 10,
    max_content: Annotated[int, Parameter(help="Largest absolute form content after scaling (default: 2).")] = 2,
) -> None:
    """Author the small twists of known untwisted indecomposables and the family record of all their canonical sums."""
    from sage_extensions.categories.lattices import Lattices
    from sage_extensions.rings import ZZ

    from latticedb import construction_corpus

    category = Lattices(ZZ)
    seeds = category.Untwisted().Indecomposable().known_objects(max_rank=max_rank)
    result = construction_corpus.populate_standard_sums(
        root, seeds, max_rank=max_rank, max_content=max_content
    )
    print(f"{result.new_cards} cards authored; {result.existing_cards} presentations already held")
    if result.new_family is not None:
        print(f"{corpus.LATTICE_FAMILIES}/{result.new_family}.md states a new family")


@app.command
def member(
    address: Annotated[str, Parameter(help="A construction such as `Sum((II(1, 1), 2), Line(-6))`, or the slug of a family of `lattice-families/`.")],
    *values: Annotated[str, Parameter(help="A summand with its number of copies, `0002=3`, or a parameter with its value, `d=3`. Without one, the command lists members.")],
    containing: Annotated[str | None, Parameter(help="List only the members that contain this block.")] = None,
    start: Annotated[int, Parameter(name="--from", help="Leave out this many members of the list.")] = 0,
    count: Annotated[int | None, Parameter(help="The number of members to list; without it, all that remain.")] = None,
    maximum_rank: Annotated[int | None, Parameter(help="List only the members of at most this rank of a family with parameters.")] = None,
    root: Root = Path(),
) -> None:
    """Print the lattice of a construction, or members of a family, one JSON object per line: its address, its Gram tensor and its permanent tag, if there is one. One lattice comes with the certifications of its record."""
    try:
        held = addresses.Addresses(root)
        if "(" in address:
            found = iter([held.construction(address)])
        elif values:
            found = iter([held.member(address, addresses.multiplicities(values))])
        else:
            found = held.window(address, containing=containing, start=start, count=count, maximum_rank=maximum_rank)
        for lattice in found:
            print(json.dumps(lattice))
    except (KeyError, ValueError) as error:
        _refuse([str(error.args[0])])


@app.command(name="populate-construction-prefix")
def populate_construction_prefix(
    root: Root = Path(),
    max_expressions: Annotated[int, Parameter(help="Number of expressions to take from the unbounded preamble iterator.")] = 100,
    max_rank: Annotated[int, Parameter(help="Largest rank to store.")] = 10,
    max_content: Annotated[int, Parameter(help="Largest absolute form content to store.")] = 2,
) -> None:
    """Store a prefix of known lattice constructions, including tensors and gluings."""
    from sage_extensions.categories.lattices import Lattices
    from sage_extensions.rings import ZZ

    from latticedb import construction_corpus

    category = Lattices(ZZ)
    seeds = category.Untwisted().Indecomposable().known_objects(max_rank=max_rank)
    result = construction_corpus.populate_construction_prefix(
        root, seeds, max_expressions=max_expressions, max_rank=max_rank, max_content=max_content
    )
    print(f"{result.new_cards} cards authored; {result.existing_cards} presentations already held")


@app.command(name="populate-standard-products")
def populate_standard_products(
    root: Root = Path(),
    max_rank: Annotated[int, Parameter(help="Largest rank to store.")] = 10,
    max_content: Annotated[int, Parameter(help="Largest absolute form content to store.")] = 2,
    max_inclusions_per_source: Annotated[int | None, Parameter(help="Optional count of gluing inclusions to visit per source.")] = None,
) -> None:
    """Author tensor products of all known small twists and their proper overlattices."""
    from sage_extensions.categories.lattices import Lattices
    from sage_extensions.rings import ZZ

    from latticedb import construction_corpus

    category = Lattices(ZZ)
    seeds = category.Untwisted().Indecomposable().known_objects(max_rank=max_rank)
    result = construction_corpus.populate_standard_products(
        root, seeds, max_rank=max_rank, max_content=max_content,
        max_inclusions_per_source=max_inclusions_per_source,
    )
    print(f"{result.new_cards} cards authored; {result.existing_cards} presentations already held")


@app.command(name="populate-overlattices")
def populate_overlattices(
    root: Root = Path(),
    start_tag: Annotated[str, Parameter(help="First source-card tag to visit.")] = "0000",
    end_tag: Annotated[str | None, Parameter(help="Last source-card tag to visit, inclusive.")] = None,
    max_rank: Annotated[int, Parameter(help="Largest rank to store.")] = 10,
    max_content: Annotated[int, Parameter(help="Largest absolute form content to store.")] = 2,
    max_sources: Annotated[int | None, Parameter(help="Optional count of source cards to visit, in rank and tag order.")] = None,
    max_inclusions_per_source: Annotated[int | None, Parameter(help="Optional count of inclusions to visit per source.")] = None,
) -> None:
    """Author proper integral overlattices of selected existing cards."""
    from latticedb import construction_corpus

    start = tag_number(start_tag)
    end = None if end_tag is None else tag_number(end_tag)
    tags = (tag for tag in corpus.tags(root) if tag_number(tag) >= start and (end is None or tag_number(tag) <= end))
    result = construction_corpus.populate_overlattices_of_cards(
        root, tags, max_rank=max_rank, max_content=max_content,
        max_sources=max_sources, max_inclusions_per_source=max_inclusions_per_source,
    )
    print(f"{result.new_cards} cards authored; {result.existing_cards} presentations already held")


@app.command(name="bulk-source-fetch")
def bulk_source_fetch(root: Root = Path()) -> None:
    """Store the published Nipp, Brandt–Intrau, and Watson bulk source tables."""
    for path in bulk_sources.fetch(root):
        print(f"sources/{path}")


@app.command(name="bulk-index")
def bulk_index_write(root: Root = Path()) -> None:
    """Store parsed bulk source rows without deriving mathematical invariants."""
    for source, count in bulk_index.write(root).items():
        print(f"sources/normalized/{source}.jsonl.gz: {count} rows")


@app.command
def morphism(
    source: Annotated[str, Parameter(help="Tag of the source lattice.")],
    target: Annotated[str, Parameter(help="Tag of the target lattice.")],
    *,
    name: Annotated[str, Parameter(help="Name as plain text; TeX between `$` signs is rendered.")],
    matrix: Annotated[
        str,
        Parameter(help="JSON rows of integers, rank(target) rows by rank(source) columns: column j is the image of e_j."),
    ],
    description: Annotated[str | None, Parameter(help="One or two sentences on the morphism.")] = None,
    scale: Annotated[
        int | None,
        Parameter(help="The integer c with b_T(phi x, phi y) = c b_S(x, y): a morphism S(c) -> T."),
    ] = None,
    row_subdivisions: Annotated[
        str,
        Parameter(help="JSON list of the lines between rows, as SageMath's `M.subdivisions()[0]`."),
    ] = "[]",
    column_subdivisions: Annotated[
        str,
        Parameter(help="JSON list of the lines between columns, as SageMath's `M.subdivisions()[1]`."),
    ] = "[]",
    root: Root = Path(),
) -> None:
    """Author a morphism on the source lattice card."""
    added: dict[str, Yaml] = {
        "target": target,
        "name": name,
        "matrix": json.loads(matrix),
        "row_subdivisions": json.loads(row_subdivisions),
        "column_subdivisions": json.loads(column_subdivisions),
    }
    if description is not None:
        added["description"] = description
    if scale is not None:
        added["scale"] = scale
    from latticedb.model import Lattice

    with psycopg.connect() as connection:
        stored.read(connection, root, target)
        before = stored.locked(connection, root, source)
        after = {**before, "morphisms": [*before.get("morphisms", []), added]}
        Lattice.model_validate(after)
        documents.change(connection, before, after)
    print(source)


@app.command
def verify(
    root: Root = Path(),
    shard: Annotated[
        str | None,
        Parameter(help="`i/n`: verify only the cards whose tag falls in shard `i` of `n`; every shard by default."),
    ] = None,
) -> None:
    """Report stored-card inconsistencies without changing cards; mathematics is delegated to the preamble."""
    selected: tuple[int, int] | None = None
    if shard is not None:
        index, count = (int(part) for part in shard.split("/"))
        if not 0 <= index < count:
            raise ValueError(f"shard {shard} names no shard of {count}")
        selected = (index, count)
    try:
        verified, problems = checks.run(root, selected)
    except corpus.CorpusInvalid as invalid:
        print("\n".join(invalid.problems), file=sys.stderr)
        print(f"{len(invalid.problems)} problems", file=sys.stderr)
        sys.exit(1)
    held = "" if selected is None else f" for {verified} cards in shard {selected[0]}/{selected[1]}"
    line = f"memory: {checks.peak()} peak{held}"
    print(line, flush=True)
    if os.environ.get("GITHUB_ACTIONS") == "true":
        title = "verify" if selected is None else f"shard {selected[0]}/{selected[1]}"
        print(f"::notice title={title}::{line}", flush=True)
    _refuse(problems)
    print(f"{verified} lattice cards structurally verified")


@app.command
def duplicates(root: Root = Path()) -> None:
    """List the tags that share a Gram tensor, without changing lattice cards."""
    found = corpus.tensors(root).repeated()
    for tags in found:
        print(f"{' '.join(tags)}")
    if found:
        print(
            f"{sum(len(tags) for tags in found)} cards share a Gram tensor",
            file=sys.stderr,
        )
        sys.exit(1)
    print(f"{len(corpus.tags(root))} lattice records have distinct Gram tensors")


@app.command
def enrich(
    *,
    tag: Annotated[
        tuple[str, ...],
        Parameter(help="Tag of a card to compute; repeat for each one. All cards when absent."),
    ] = (),
    root: Root = Path(),
) -> None:
    """Compute ordinary derived card fields without certifying them."""
    with psycopg.connect() as connection:
        selected = tag or documents.selected_tags(connection, None, (0, 1))
        connection.commit()
        for address in selected:
            with connection.transaction():
                before = stored.locked(connection, root, address)
                if before.get("gram_tensor") is None:
                    continue
                derived = records.derive(dict(before))
                if derived != before:
                    documents.change(connection, before, derived)
                    print(f"{address}: derived values written")


@app.command
def enrich_summand_maps(*, root: Root = Path()) -> None:
    """Write preamble-computed orthogonal summand maps over the corpus."""
    _refuse(summands.store(root, corpus.load(root)))


@app.command
def build(
    root: Root = Path(),
    target: Annotated[Path, Parameter(help="Directory for the site. The command replaces it.")] = Path("_site"),
) -> None:
    """Build the site from the corpus."""
    count = site.build(root, target)
    print(f"{count} lattices -> {target}")


@app.command
def deploy(root: Root = Path()) -> None:
    """Build the site, link it into the directory that nginx serves, and check that nginx serves it."""
    target = (root / "_site").resolve()
    site.build(root, target)
    if not SERVED.is_symlink():
        SERVED.symlink_to(target)
    assert SERVED.resolve() == target, f"{SERVED} links to {SERVED.resolve()}, not to {target}"
    with urlopen(Request(ADDRESS, headers={"Host": HOST})) as response:
        assert response.status == 200, f"{ADDRESS} with host {HOST} returned {response.status}"
    print(f"http://{HOST}/")


deflatdb_app = App(name="deflatdb", help="Query and collate the pinned DefLatDB source.")
app.command(deflatdb_app)


@deflatdb_app.command(name="fetch")
def deflatdb_fetch(*, source: Path | None = None, root: Root = Path()) -> None:
    """Obtain the pinned source or check an existing archive directory."""
    print(deflatdb.fetch(root, source))


@deflatdb_app.command(name="genera")
def deflatdb_genera(
    *, rank: int | None = None, determinant: int | None = None, parity: Literal["even", "odd"] | None = None,
    label: str | None = None, symbol: str | None = None, root: Root = Path(),
) -> None:
    """List matching complete source genera without reading their archives."""
    print(json.dumps([
        genus.model_dump(mode="json") for genus in deflatdb.genera(root)
        if (rank is None or genus.signature[0] == rank)
        and (determinant is None or genus.determinant == determinant)
        and (parity is None or genus.parity == parity)
        and (label is None or (genus.source is not None and genus.source.label == label))
        and (symbol is None or genus.symbol == symbol)
    ]))


@deflatdb_app.command(name="members")
def deflatdb_members(
    label: str, *, start: int = 1, limit: int = 20, source: Path | None = None, root: Root = Path(),
) -> None:
    """Read a contiguous window of exact source representatives."""
    tensors = deflatdb._tensors(root)
    print(json.dumps([deflatdb.member_payload(member, tensors) for member in deflatdb.members(root, label, source, start=start, limit=limit)]))


@deflatdb_app.command(name="member")
def deflatdb_member(label: str, ordinal: int, *, source: Path | None = None, root: Root = Path()) -> None:
    """Read one exact source representative by its one-based ordinal."""
    member = deflatdb.members(root, label, source, start=ordinal, limit=1)[0]
    print(json.dumps(deflatdb.member_payload(member, deflatdb._tensors(root))))


@deflatdb_app.command(name="materialize")
def deflatdb_materialize(
    label: str, ordinal: int, *, limit: int = 1, source: Path | None = None, root: Root = Path(),
) -> None:
    """Attach source provenance or write ordinary cards for selected representatives."""
    tensors = deflatdb._tensors(root, writing=True)
    result = []
    for member in deflatdb.members(root, label, source, start=ordinal, limit=limit):
        tag, conflicts = deflatdb.materialize(root, member, tensors=tensors)
        result.append({"ordinal": member.ordinal, "tag": tag, "conflicts": conflicts})
    print(json.dumps(result))


@deflatdb_app.command(name="lookup")
def deflatdb_lookup(
    tag: str | None = None, *, gram: str | None = None, start: int = 1, limit: int = 20,
    source: Path | None = None, root: Root = Path(),
) -> None:
    """Find the reduced source genus and return representatives in the input scale."""
    if (tag is None) == (gram is None):
        raise ValueError("Supply exactly one of TAG and --gram JSON")
    tensor = records.gram_tensor(json.loads(gram)) if gram is not None else deflatdb._card(root, tag).gram_tensor
    if tensor is None:
        raise ValueError(f"{tag}: no Gram tensor")
    result = deflatdb.lookup(root, tensor, source, start=start, limit=limit)
    if result is None:
        print("null")
        return
    entry, scale, selected = result
    tensors = deflatdb._tensors(root)
    rows = []
    for member, lattice in selected:
        matrix = deflatdb._serialized_gram(lattice)
        rows.append({**deflatdb.member_payload(member, tensors), "gram_tensor": matrix, "existing_tags": deflatdb.existing_tags(tensors, matrix), "reference": member.reference(scale), "signature": [entry.signature[0], 0] if scale > 0 else [0, entry.signature[0]], "determinant": records.rational(records._fraction_of(lattice.determinant()))})
    print(json.dumps({"genus": entry.model_dump(mode="json"), "scale": str(scale), "representatives": rows}))


@deflatdb_app.command(name="collate")
def deflatdb_collate(*tags: str, source: Path | None = None, root: Root = Path()) -> None:
    """Persist exact isometry correspondences for the selected existing cards."""
    if not tags:
        raise ValueError("Supply at least one tag")
    print(json.dumps([{"tag": tag, "match": deflatdb.collate(root, tag, source)} for tag in tags]))


@deflatdb_app.command(name="benchmark")
def deflatdb_benchmark(
    label: str, *, ordinal: int | None = None, source: Path | None = None, root: Root = Path(),
) -> None:
    """Independently compute and compare selected source classes and persist evidence."""
    result = deflatdb.benchmark(root, label, source, ordinal=ordinal)
    print(json.dumps(result))
    if not result["matches"]:
        sys.exit(1)


@deflatdb_app.command(name="exact-join")
def deflatdb_exact_join(*, source: Path | None = None, root: Root = Path()) -> None:
    """Attach every exact source Gram match without allocating new tags."""
    print(json.dumps(deflatdb.exact_join(root, source)))


@deflatdb_app.command(name="verify-source")
def deflatdb_verify_source(*, source: Path | None = None, root: Root = Path()) -> None:
    """Check the complete pinned archive inventory, row counts and reciprocal-order sums."""
    count, rows = deflatdb.verify_source(root, source)
    print(json.dumps({"genera": count, "representatives": rows}))



def main() -> None:
    """Run the CLI, unwinding workers and persistence on CI termination."""

    def terminate(signum: int, frame: FrameType | None) -> None:
        raise SystemExit(128 + signum)

    signal.signal(signal.SIGTERM, terminate)
    app()
