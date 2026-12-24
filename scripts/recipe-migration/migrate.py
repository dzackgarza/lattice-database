"""Replace the generated cards of the standard orthogonal sums by one family record.

    python migrate.py ROOT [--maximum-rank N]

ROOT is a checkout whose cards state every sum. The blocks and their order come from the cards: a
block is a summand of a sum card, and the order is the one in which the generator extended the sums.
"""

import argparse
import graphlib
import json
import re
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from itertools import pairwise
from pathlib import Path

from latticedb import corpus, exceeded, failures, storage
from latticedb.card_serialization import catalogue_text, record_text
from latticedb.catalogues import SumFamily
from latticedb.sum_family import Sums, tag_at, tag_number

SLUG = "standard-sums"
SUM = re.compile(r"This presentation is obtained by orthogonal sum of ([0-9A-Z, ]+)\.\n")


def summands(path: Path) -> tuple[str, tuple[str, ...]] | None:
    found = SUM.search(path.read_text())
    return (path.stem, tuple(found[1].split(", "))) if found else None


def block_order(stated: list[tuple[str, tuple[str, ...]]]) -> tuple[str, ...]:
    """The order of the blocks: the summand of a sum never comes after the next one.

    Two blocks whose sum exceeds the rank bound are in no sum together. The generator gave ascending
    tags to the sums of the first block with each block, which orders those two.
    """
    before: dict[str, set[str]] = {block: set() for _, parts in stated for block in parts}
    for _, parts in stated:
        for left, right in pairwise(parts):
            if left != right:
                before[right].add(left)
    (first,) = (block for block, earlier in before.items() if not earlier)
    met = {parts[1]: tag_number(tag) for tag, parts in stated if len(parts) == 2 and parts[0] == first}
    sorter = graphlib.TopologicalSorter(before)
    sorter.prepare()
    order: list[str] = []
    ready: set[str] = set()
    while sorter.is_active():
        ready.update(sorter.get_ready())
        block = min(ready, key=met.__getitem__)
        ready.remove(block)
        order.append(block)
        sorter.done(block)
    return tuple(order)


def runs(tags: list[str]) -> list[list[str | int]]:
    found: list[list[str | int]] = []
    for tag in tags:
        if found and tag_number(tag) == tag_number(str(found[-1][0])) + int(found[-1][1]):
            found[-1][1] = int(found[-1][1]) + 1
        else:
            found.append([tag, 1])
    return found


def strip(entry: tuple[Path, str, tuple[str, ...], dict[str, object], str, bool]) -> str | None:
    """Drop the card of a member, or its generated links; answer the tag of a card that stays.

    A card stays when it states more than the rule, or when a computation of it has an attempt in triage.
    """
    path, construction, parents, fields, prose, attempted = entry
    document = corpus.read_card(path)
    metadata = corpus.front_matter(document)
    generated = [{"tag": parent, "relation": f"This presentation is obtained by {construction}."} for parent in parents]
    related = list(metadata.pop("related", []))
    for link in {(link["tag"], link["relation"]) for link in generated}:
        related.remove({"tag": link[0], "relation": link[1]})
    if related:
        metadata["related"] = related
    if metadata == fields and document.content == prose and not attempted:
        path.unlink()
        return None
    storage.write_text(path, record_text(metadata, document.content))
    return path.stem


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("--maximum-rank", type=int, default=10)
    arguments = parser.parse_args()
    root = arguments.root.absolute()
    paths = sorted((root / "lattices").glob("*.md"))
    index = json.loads((root / "gram-index.json").read_text())
    attempted = {name.split(" ", 1)[0] for name in (*failures.load(root), *exceeded.load(root))}
    with ProcessPoolExecutor() as pool:
        stated = [found for found in pool.map(summands, paths, chunksize=2000) if found]
        blocks = {block for _, parts in stated for block in parts}
        grams = {tag: corpus.key_gram(key) for key, tags in index["grams"].items() for tag in tags if tag in blocks}
        order = block_order(stated)
        record = {
            "slug": SLUG,
            "name": "Orthogonal sums of the standard indecomposable lattices and their small twists",
            "blocks": list(order),
            "minimum_length": 2,
            "maximum_rank": arguments.maximum_rank,
        }
        rule = Sums(SumFamily.model_validate(record), tuple(grams[block] for block in order))
        members = [rule.rule.member(ordinal) for ordinal in range(rule.rule.count)]
        tag_of = {key: tags for key, tags in index["grams"].items()}
        tags: list[str] = []
        for member in members:
            held = tag_of[corpus.gram_key(rule.gram(member))]
            assert len(held) == 1, held
            tags.append(held[0])
        record["tags"] = runs(tags)
        sums = Sums(SumFamily.model_validate(record), rule.grams)
        assert [sums.tag(member) for member in members] == tags
        entries = [
            (root / "lattices" / f"{tag}.md", sums.construction(member), sums.parents(member), *sums.document(tag, member), tag in attempted)
            for tag, member in zip(tags, members, strict=True)
        ]
        kept = sorted(tag for tag in pool.map(strip, entries, chunksize=500) if tag)
    contributed: dict[str, set[tuple[str, str]]] = defaultdict(set)
    for tag, member in zip(tags, members, strict=True):
        for parent in sums.parents(member):
            contributed[parent].add((tag, f"This presentation contributes to {tag} by {sums.construction(member)}."))
    for block, links in contributed.items():
        path = root / "lattices" / f"{block}.md"
        document = corpus.read_card(path)
        metadata = corpus.front_matter(document)
        authored = [link for link in metadata.pop("related") if (link["tag"], link["relation"]) not in links]
        if authored:
            metadata["related"] = authored
        storage.write_text(path, record_text(metadata, document.content))
    record["cards"] = kept
    prose = (
        "Each member is the orthogonal sum of at least two of the blocks, with repetition and in the order of the list, of total rank at most "
        f"{arguments.maximum_rank}, and its Gram tensor is the block-diagonal one in that order.\n"
        "The blocks are the standard indecomposable lattices of the preamble and their twists by $-1$, $2$ and $-2$ whose form has content at most $2$; "
        "two sums can be isometric, and the family does not claim that they are not."
    )
    storage.write_text(root / "lattice-families" / f"{SLUG}.md", catalogue_text(record, prose))
    held_tags = frozenset(tags)
    index["grams"] = {key: names for key, names in index["grams"].items() if not held_tags.issuperset(names)}
    (root / "gram-index.json").write_text(json.dumps(index, indent=2) + "\n")
    print(f"{len(tags)} members in {len(record['tags'])} runs, {len(kept)} with a card, {len(tags) - len(kept)} cards removed; tags {tag_at(min(map(tag_number, tags)))} to {tag_at(max(map(tag_number, tags)))}")


if __name__ == "__main__":
    main()
