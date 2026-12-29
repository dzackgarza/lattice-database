"""Build the site in parts, each part in its own job of `.github/workflows/pages.yml`.

`check` renders the pages that a push can break and checks their links, without the rest of the site;
`.github/workflows/site-check.yml` runs it. The other commands publish the whole site. `cards` writes
the pages of one shard of the lattices and checks their links. `graphs` writes the pages of the
weighted graphs. `assemble` writes every other page from the rows of the shards, puts the
parts together, and checks the links of the pages that no shard has checked. The site is the one that
`python -m latticedb build` writes. Only `graphs` needs the preamble; the others run in plain Python,
which is why this module is not a part of `latticedb.cli`.
"""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path
from typing import Annotated

import psycopg
from latticedb.store import pages
from latticedb.store.snapshot import Snapshot
from cyclopts import App, Parameter
from pydantic import TypeAdapter

from latticedb import corpus, site

app = App(name="latticedb.publish", help=__doc__)

Root = Annotated[Path, Parameter(help="Directory that holds `lattices/` and `pages/`.")]
LISTING_FILE = "listing-{index}.json"
_LISTING = TypeAdapter(site.Listing)


def _shard(text: str) -> tuple[int, int]:
    """K and N of the shard `K/N`."""
    index, count = (int(part) for part in text.split("/"))
    assert 1 <= index <= count, f"{text} is not a shard K/N with 1 <= K <= N"
    return index, count


def _linked_by_fragment(own: set[str], sources: dict[str, tuple[str, ...]]) -> set[str]:
    """The pages outside `own` at whose `#morphisms` a page of `own`, or another page of the result, points."""
    found: set[str] = set()
    pending = list(own)
    while pending:
        new = set(sources.get(pending.pop(), ())) - own - found
        found |= new
        pending.extend(new)
    return found


def _checked_cards(snapshot: Snapshot, scratch: Path, own: Sequence[str]) -> site.Listing:
    """Write the pages of `own` to `scratch/tag`, check their links there, and return what the lists read of them.

    `scratch` becomes a site that holds these pages, every page that they reach by a fragment, the
    pages of the catalogues, and an empty file for each other page of a lattice or a graph.
    """
    site.require_checker()
    root = snapshot.root
    every = snapshot.tags
    sources = snapshot.sources
    (scratch / "tag").mkdir(parents=True)
    print(f"publish: render {len(own)} of {len(every)} lattice pages", flush=True)
    listing = pages.cards(snapshot, scratch, own)
    others = (_linked_by_fragment(set(own), sources) | site.catalogue_tags(snapshot.catalogues, snapshot.tags)).difference(own)
    beside = pages.cards(snapshot, scratch, others)
    pages.lists(
        snapshot,
        scratch,
        site.Listing(listing.rows + beside.rows, {**listing.orthogonal_groups, **beside.orthogonal_groups}),
        every_lattice=False,
    )
    for tag in set(every).difference(own, others):
        (scratch / "tag" / f"{tag}.html").touch()
    (scratch / "graphs").mkdir()
    (scratch / "graphs.html").touch()
    for path in (root / "graphs").glob("*.md"):
        (scratch / "graphs" / f"{path.stem}.html").touch()
    print("publish: check the links of these pages", flush=True)
    names = scratch / "own-pages.txt"
    names.write_text("".join(f"tag/{tag}.html\n" for tag in own))
    site.check_links(scratch, ("--files-from", names.name))
    return listing


@app.command
def cards(shard: str, output: Path, *, root: Root = Path(), scratch: Path = Path("_shard")) -> None:
    """Write the pages of shard K/N to `output/tag` and what the lists read of them to `output/listing-K.json`, their links checked."""
    index, count = _shard(shard)
    with psycopg.connect() as connection:
        snapshot = Snapshot(connection, root)
        own = sorted(snapshot.tags)[index - 1::count]
        listing = _checked_cards(snapshot, scratch, own)
    (output / "tag").mkdir(parents=True)
    (output / LISTING_FILE.format(index=index)).write_bytes(_LISTING.dump_json(listing))
    for tag in own:
        (scratch / "tag" / f"{tag}.html").rename(output / "tag" / f"{tag}.html")


REPRESENTATIVES = (
    "0036", "0099", "0125", "0128", "0178", "0220", "0269", "029J", "02AC", "05CW", "06MS", "3EUC", "4RF9", "5F55", "6JRR",
)
"""Cards that together hold every field that a card of the corpus holds, so their pages use every part of the page template."""


@app.command
def check(*, changed: Path, root: Root = Path(), scratch: Path = Path("_check")) -> None:
    """Render the pages of `REPRESENTATIVES`, of the cards that the file `changed` names, one path to a line, and of the catalogues, and check their links.

    A page lists the morphisms into its lattice, so a changed card also brings the targets of its morphisms.
    """
    with psycopg.connect() as connection:
        snapshot = Snapshot(connection, root)
        named = {Path(line).stem for line in changed.read_text().splitlines()}
        targets = {tag for tag, sources in snapshot.sources.items() if named.intersection(sources)}
        _checked_cards(snapshot, scratch, sorted(snapshot.tags.intersection(named | targets | set(REPRESENTATIVES))))
    print("publish: check the links of the other pages", flush=True)
    site.check_links(scratch, ("*.html", *(f"{path.name}/**/*.html" for path in sorted(scratch.iterdir()) if path.is_dir() and path.name not in ("tag", "graphs"))))


@app.command
def count(*, root: Root = Path()) -> None:
    """Print the number of lattices of the corpus, with and without a card."""
    print(len(corpus.tags(root)))


@app.command
def graphs(output: Path, *, root: Root = Path()) -> None:
    """Write the pages of the weighted graphs to `output`."""
    site.write_graphs(root, output)


@app.command
def assemble(target: Path, *, root: Root = Path()) -> None:
    """Complete `target`, which holds the pages and the listings of every shard and the graph pages."""
    site.require_checker()
    listings = [_LISTING.validate_json(path.read_bytes()) for path in sorted(target.glob(LISTING_FILE.format(index="*")))]
    for path in target.glob(LISTING_FILE.format(index="*")):
        path.unlink()
    rows = tuple(row for listing in listings for row in listing.rows)
    every = corpus.tags(root)
    written = {path.stem for path in (target / "tag").glob("*.html")}
    assert sorted(str(row["tag"]) for row in rows) == list(every) and written == set(every), "the shards do not hold each lattice of the corpus once"
    with psycopg.connect() as connection:
        pages.lists(Snapshot(connection, root), target, site.Listing(rows, {tag: group for listing in listings for tag, group in listing.orthogonal_groups.items()}))
    print("publish: check the links of the other pages", flush=True)
    site.check_links(target, ("*.html", *(f"{path.name}/**/*.html" for path in sorted(target.iterdir()) if path.is_dir() and path.name != "tag")))


if __name__ == "__main__":
    app()
