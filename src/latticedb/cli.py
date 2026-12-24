"""Seed, author, enrich, verify, and publish lattice cards."""

import json
import os
import signal
import sys
import time
from pathlib import Path
from types import FrameType
from typing import Annotated, Literal
from urllib.request import Request, urlopen

from cyclopts import App, Parameter
from pydantic import TypeAdapter

from latticedb import (
    bulk_index,
    bulk_sources,
    certificates,
    checks,
    corpus,
    deflatdb,
    failures,
    genus,
    joins,
    keyed_merge,
    records,
    regular_ternaries,
    seed,
    site,
    summands,
)
from latticedb.card_serialization import rational
from latticedb.model import GramTensor, Yaml
from latticedb.sum_family import tag_number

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


def _author(root: Root, declared: dict[str, Yaml], prose: str) -> Path:
    """Write a new card with a filename-only tag allocation."""
    tag = corpus.next_tag(root)
    path = corpus.card_path(root, tag)
    with path.open("x") as output:
        output.write(records.record_text({"tag": tag, **declared}, prose))
    return path


@app.command
def new(
    *,
    gram: Annotated[
        str,
        Parameter(help="The components b(e_i, e_j) as JSON rows of integers or strings `p/q`: `[[2, 1], [1, 2]]`."),
    ],
    name: Annotated[str, Parameter(help="Name as plain text.")],
    latex: Annotated[str, Parameter(help="Name as TeX, without math delimiters.")],
    alias: Aliases = (),
    family: Families = (),
    reference: Annotated[
        tuple[str, ...],
        Parameter(help="A bibliographic citation as plain text; repeat for each one."),
    ] = (),
    prose: Annotated[str, Parameter(help="The notes of the record, in Pandoc Markdown.")] = "",
    root: Root = Path(),
) -> None:
    """Write a lattice card from authored fields, without computation or verification.

    Refuses a Gram tensor that a card of the corpus already states: the
    corpus records a lattice once, so a second card with the same tensor is
    never written.
    """
    try:
        parsed = records.gram_tensor(json.loads(gram))
    except AssertionError as error:
        print(f"--gram: {error}", file=sys.stderr)
        sys.exit(1)
    tensors = corpus.tensors(root)
    stated = tensors.tags(parsed)
    if stated:
        print(
            f"gram_tensor: the corpus already holds this tensor at {' '.join(stated)}",
            file=sys.stderr,
        )
        sys.exit(1)
    declared: dict[str, Yaml] = {
        "name": name,
        "latex": latex,
        "aliases": list(alias),
        "gram_tensor": json.loads(gram),
        "families": list(family),
        "related": [],
        "references": [{"citation": citation} for citation in reference],
    }
    path = _author(root, declared, prose)
    tensors.append(path.stem, parsed)
    print(path)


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
    family: Annotated[str, Parameter(help="The slug of a family of orthogonal sums of `lattice-families/`.")],
    *blocks: Annotated[str, Parameter(help="A summand with its number of copies, `0002=3`. Without one, the command lists members.")],
    containing: Annotated[str | None, Parameter(help="List only the members that contain this block.")] = None,
    start: Annotated[int, Parameter(name="--from", help="Leave out this many members of the list.")] = 0,
    count: Annotated[int | None, Parameter(help="The number of members to list; without it, all that remain.")] = None,
    root: Root = Path(),
) -> None:
    """Print members of a family of orthogonal sums, one JSON object per line: the summands, the Gram tensor and the permanent tag, if there is one."""
    try:
        sums = corpus.sum_family(root, family)
        if blocks:
            copies = {tag: int(number) for tag, _, number in (block.partition("=") for block in blocks)}
            chosen = iter([sums.member(copies)])
        elif containing is not None:
            chosen = sums.rule.holding(sums.position(containing), start, count)
        else:
            chosen = sums.rule.window(start, count)
        tensors = corpus.tensors(root)
        for found in chosen:
            gram = sums.gram(found)
            tags = tensors.tags(gram)
            print(json.dumps({"family": family, "blocks": dict(sums.multiplicities(found)), "tag": tags[0] if tags else None, "gram_tensor": [[rational(value) for value in row] for row in gram]}))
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


@app.command(name="merge-keyed-map")
def merge_keyed_map(base: Path, ours: Path, theirs: Path) -> None:
    """Git merge driver for the files of `certificates/` and `exceeded.yaml`: merge them key by key into OURS."""
    keyed_merge.merge_files(base, ours, theirs)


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


@app.command(name="seed")
def seed_cards(*, limit: int | None = None, root: Root = Path()) -> None:
    """Write permanent lattice cards from stored source rows without verification or enrichment."""
    seeded, attached, without_gram = seed.run(root, limit)
    print(f"{seeded} lattice cards written; {attached} source rows joined the card that states their Gram tensor; {len(without_gram)} source rows need a defining Gram tensor")


@app.command(name="regular-ternaries")
def regular_ternaries_seed(root: Root = Path()) -> None:
    """Write a card for each form of the stored regular and spinor regular ternary tables, its value certified by the table's citation.

    A form whose exact Gram tensor a card already states gets the value and the
    citation on that card, so the corpus still records each tensor once.
    """
    tensors = corpus.tensors(root)
    held = certificates.load(root)
    written = 0
    for entry in regular_ternaries.entries():
        gram = TypeAdapter(GramTensor).validate_python(entry.gram_tensor)
        if not tensors.tags(gram):
            path = _author(root, *regular_ternaries.record(entry))
            tensors.append(path.stem, gram)
            written += 1
        for tag in tensors.tags(gram):
            for field, reference in entry.certified.items():
                genus.cite(corpus.card_path(root, tag), field, entry.proved, reference, held)
    certificates.save(root, held)
    print(f"{written} lattice cards written; {len(regular_ternaries.entries())} table rows certified by citation")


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
    path = corpus.card_path(root, source)
    document = corpus.read_card(path)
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
    metadata = corpus.front_matter(document)
    existing = TypeAdapter(list[dict[str, Yaml]]).validate_python(metadata.get("morphisms", []))
    metadata["morphisms"] = [*existing, added]
    corpus.write_card(path, metadata, document.content)
    print(path)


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
def deduplicate(root: Root = Path()) -> None:
    """Join every record into the earliest record of its Gram tensor, retire its tag, and report what moved.

    Values that both records state must agree. The kept record takes the values, names, citations,
    morphisms and prose that it lacks, and a certificate of each value that only the retired record
    certified. `retired-tags.yaml` names the record that keeps them.
    """
    joined = joins.run(root)
    for pair in joined:
        print(f"{pair.retired} joins {pair.kept}: {', '.join(pair.moved)}")
        for certificate in pair.certificates:
            print(f"  {certificate.field}: certificate {certificate.before} reissued as {certificate.after}, by {certificate.by}")
    print(f"{len(joined)} records joined the earliest record of their Gram tensor")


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
    loaded = corpus.load(root)
    selected = set(tag)
    for entry in loaded.entries:
        lattice = entry.lattice
        if lattice.gram_tensor is None or (selected and lattice.tag not in selected):
            continue
        document = corpus.read_card(entry.path)
        derived = records.derive(corpus.front_matter(document))
        if corpus.write_card(entry.path, derived, document.content):
            print(f"{entry.path}: derived values written")


@app.command
def enrich_summand_maps(*, root: Root = Path()) -> None:
    """Write preamble-computed orthogonal summand maps over the corpus."""
    _refuse(summands.store(root, corpus.load(root)))


@app.command
def certification_failures(root: Root = Path()) -> None:
    """Show the durable triage ledger, including error evidence and retry history."""
    print(json.dumps({key: value.model_dump(mode="json") for key, value in failures.load(root).items()}, indent=2))


@app.command
def retry_computation(tag: str, computation: str, *, note: str, root: Root = Path()) -> None:
    """Release one failed computation after recording its repair or triage decision."""
    failures.retry(root, f"{tag} {computation}", note)


@app.command
def certify(
    *,
    tag: Annotated[
        tuple[str, ...],
        Parameter(help="Tag of a card to certify; repeat for each one. All cards when absent."),
    ] = (),
    minutes: Annotated[
        int,
        Parameter(help="Minutes until the job's timeout ends this run; a computation still running then stays in `exceeded.yaml`."),
    ],
    workers: Annotated[
        int,
        Parameter(help="Sage processes computing at once; a search that never returns holds only one. Defaults to the CPU count."),
    ] = os.cpu_count() or 1,
    shard: Annotated[
        str,
        Parameter(help="`i/n`: certify only the cards whose tag falls in shard `i` of `n`, so `n` jobs share the corpus."),
    ] = "0/1",
    phase: Annotated[
        str,
        Parameter(help="`all` runs the terminating fields and then the semi-decision searches; `fields` leaves the searches to another run; `searches` takes only them."),
    ] = "all",
    field: Annotated[
        tuple[str, ...],
        Parameter(help="Computation to run, such as `primitive_orbits` or one part of a row such as `primitive_orbits[Otilde].planes`; repeat for each. Every field when absent."),
    ] = (),
    root: Root = Path(),
) -> None:
    """Compute uncertified card values, replace disagreements, and certify the computed results."""
    deadline = time.time() + 60 * minutes
    index, count = (int(part) for part in shard.split("/"))
    if not 0 <= index < count:
        raise ValueError(f"shard {shard} names no shard of {count}")
    visible: tuple[str, ...] = tag
    if not visible and (index, count) != (0, 1):
        visible = tuple(name for name in corpus.tags(root) if genus.in_shard(name, (index, count)))
    if visible:
        loaded = corpus.cards(root, visible)
        held = certificates.load(root, visible)
    else:
        loaded = corpus.load(root)
        held = certificates.load(root)
    match phase:
        case "all":
            searches = None
        case "fields":
            searches = False
        case "searches":
            searches = True
        case _:
            raise ValueError(f"phase {phase} is not one of all, fields or searches")
    genus.certify(root, loaded, held, tag, deadline, workers, (index, count), searches, field)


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


@app.command
def next_tag(root: Root = Path()) -> None:
    """Print the tag for the next new record."""
    print(corpus.next_tag(root))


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
