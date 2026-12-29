"""Render the existing page templates from a single PostgreSQL snapshot."""

from __future__ import annotations

from collections.abc import Iterable
from itertools import batched
from pathlib import Path

from latticedb import corpus, site
from latticedb.store.snapshot import Snapshot


def cards(snapshot: Snapshot, target: Path, wanted: Iterable[str]) -> site.Listing:
    """Read a bounded batch of lattices, its incoming maps, and only the labels it quotes."""
    every = sorted(snapshot.tags)
    positions = {tag: i for i, tag in enumerate(every)}
    rows = []
    groups = {}
    (target / "tag").mkdir(parents=True, exist_ok=True)
    for batch in batched(sorted(set(wanted)), 512):
        neighbours = tuple(
            (
                every[i - 1] if i else None,
                every[i],
                every[i + 1] if i + 1 < len(every) else None,
            )
            for i in map(positions.__getitem__, batch)
        )
        request = site.CardRequest(
            snapshot.root, target, neighbours, snapshot.sources, len(every)
        )
        entries = snapshot.entries(batch)
        lattices = {entry.lattice.tag: entry.lattice for entry in entries}
        referenced = set()
        quoted = {
            tag for before, _, after in neighbours for tag in (before, after) if tag
        }
        links = {}
        for tag, lattice in lattices.items():
            referenced.update(snapshot.sources.get(tag, ()), site._summands(lattice))
            links[tag] = corpus.related_to(snapshot.sums, lattice)
            quoted.update(link.tag for link in links[tag])
            quoted.update(morphism.target for morphism in lattice.morphisms)
        others = snapshot.entries((referenced - lattices.keys()) & snapshot.tags)
        lattices.update((entry.lattice.tag, entry.lattice) for entry in others)
        listing, problems = site.render_cards(
            request,
            entries,
            lattices,
            links,
            snapshot.labels(quoted),
            snapshot.catalogues,
        )
        if problems:
            raise corpus.CorpusInvalid(problems)
        rows.extend(listing.rows)
        groups.update(listing.orthogonal_groups)
    return site.Listing(tuple(rows), groups)


def lists(snapshot: Snapshot, target: Path, listing: site.Listing, *, every_lattice: bool = True) -> None:
    """Publish all the lists, including redirects and the arithmetic-group catalogue."""
    site.render_lists(
        snapshot.root,
        target,
        listing,
        every_lattice,
        snapshot.catalogues,
        len(snapshot.tags),
        corpus.replacements(snapshot.retired),
    )


def build(snapshot: Snapshot, target: Path) -> int:
    """Build and check the complete site in a fresh directory."""
    site.require_checker()
    target.mkdir(parents=True)
    listing = cards(snapshot, target, snapshot.tags)
    lists(snapshot, target, listing)
    site.render_graphs(snapshot.root, target, snapshot.load(()), len(snapshot.tags))
    site.check_links(target)
    return len(snapshot.tags)
