"""Build the site in parts, each part in its own job of `.github/workflows/pages.yml`.

`cards` writes the pages of one shard of the lattices and checks their links. `graphs` writes the
pages of the weighted graphs. `assemble` writes every other page from the rows of the shards, puts the
parts together, and checks the links of the pages that no shard has checked. The site is the one that
`python -m latticedb build` writes. Only `graphs` needs the preamble; the other two run in plain Python,
which is why this module is not a part of `latticedb.cli`.
"""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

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


@app.command
def cards(shard: str, output: Path, *, root: Root = Path(), scratch: Path = Path("_shard")) -> None:
    """Write the pages of shard K/N to `output/tag` and what the lists read of them to `output/listing-K.json`.

    The links of these pages are checked in `scratch`, a site that holds them, every page that they
    reach by a fragment, and an empty file for each other page of a lattice or a graph.
    """
    site.require_checker()
    every = corpus.tags(root)
    index, count = _shard(shard)
    own = site.evenly(root, every, count)[index - 1]
    sources = corpus.morphism_sources(root)
    (scratch / "tag").mkdir(parents=True)
    (output / "tag").mkdir(parents=True)
    print(f"publish: render {len(own)} of {len(every)} lattice pages", flush=True)
    listing = site.write_cards(root, scratch, own, sources)
    (output / LISTING_FILE.format(index=index)).write_bytes(_LISTING.dump_json(listing))
    others = (_linked_by_fragment(set(own), sources) | site.catalogue_tags(root)).difference(own)
    beside = site.write_cards(root, scratch, others, sources)
    site.write_lists(
        root,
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
    for tag in own:
        (scratch / "tag" / f"{tag}.html").rename(output / "tag" / f"{tag}.html")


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
    site.write_lists(root, target, site.Listing(rows, {tag: group for listing in listings for tag, group in listing.orthogonal_groups.items()}))
    print("publish: check the links of the other pages", flush=True)
    site.check_links(target, ("*.html", *(f"{path.name}/**/*.html" for path in sorted(target.iterdir()) if path.is_dir() and path.name != "tag")))


if __name__ == "__main__":
    app()
