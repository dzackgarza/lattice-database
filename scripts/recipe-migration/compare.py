"""Compare every lattice record of a migrated checkout with the one of the baseline commit.

    python compare.py ROOT COMMIT

The migration must be in the index of ROOT, which decides what a checkout holds.

The baseline cards come from Git objects and are parsed as YAML; the migrated ones come from the
readers of `latticedb.corpus`. Two records are equal when their fields and prose are equal and
their links to related lattices are equal as multisets. Every other file must be unchanged.
"""

import argparse
import json
import subprocess
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import yaml

from latticedb import corpus
from latticedb.sum_family import Sums

MOVED = ("lattices/", "lattice-families/standard-sums.md", "gram-index.json", "scripts/recipe-migration/")


def git(root: Path, *arguments: str) -> str:
    return subprocess.check_output(["git", "-C", str(root), *arguments], text=True)


def blobs(root: Path, objects: list[str]) -> list[str]:
    raw = subprocess.run(["git", "-C", str(root), "cat-file", "--batch"], input="\n".join(objects).encode() + b"\n", stdout=subprocess.PIPE, check=True).stdout
    found, position = [], 0
    for _ in objects:
        end = raw.index(b"\n", position)
        size = int(raw[position:end].split()[2])
        found.append(raw[end + 1 : end + 1 + size].decode())
        position = end + size + 2
    return found


def parsed(text: str) -> tuple[dict[str, object], str]:
    _, front, prose = text.split("---\n", 2)
    return yaml.load(front, Loader=yaml.CSafeLoader), prose.strip()


def derived(families: tuple[Sums, ...], tag: str) -> Counter[tuple[str, str]]:
    links: Counter[tuple[str, str]] = Counter()
    for sums in families:
        member = sums.of_tag(tag)
        if member is not None:
            links.update((parent, f"This presentation is obtained by {sums.construction(member)}.") for parent in set(sums.parents(member)))
        position = sums.block_position.get(tag)
        if position is not None:
            for held in sums.rule.holding(position):
                name = sums.tag(held)
                links[str(name), f"This presentation contributes to {name} by {sums.construction(held)}."] += 1
    return links


def differences(batch: tuple[Path, list[tuple[str, str]]]) -> list[str]:
    root, entries = batch
    families = corpus.sum_families(root)
    found = []
    for (tag, _), text in zip(entries, blobs(root, [name for _, name in entries]), strict=True):
        path = corpus.card_path(root, tag)
        links = derived(families, tag)
        if path.exists() and not links and path.read_text() == text:
            continue
        before, prose = parsed(text)
        document = corpus.read_card(path)
        after = corpus.front_matter(document)
        old = Counter((link["tag"], link["relation"]) for link in before.pop("related", []))
        new = Counter((link["tag"], link["relation"]) for link in after.pop("related", []))
        if old != new + links:
            found.append(f"{tag}: related differs by {list(((old - new - links) + (new + links - old)).items())[:3]}")
        if before != after:
            found.append(f"{tag}: fields {sorted(key for key in before.keys() | after.keys() if before.get(key) != after.get(key))} differ")
        if prose != document.content.strip():
            found.append(f"{tag}: prose differs")
        if repr(before.get("gram_tensor")) != repr(after.get("gram_tensor")):
            found.append(f"{tag}: the Gram tensor is written in another type")
    return found


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("commit")
    arguments = parser.parse_args()
    root = arguments.root.absolute()
    listed = [line.split(None, 3) for line in git(root, "ls-tree", "-r", arguments.commit).splitlines()]
    baseline = [(Path(name).stem, blob) for _, _, blob, name in listed if name.startswith("lattices/")]
    found: list[str] = []
    if corpus.tags(root) != tuple(sorted(tag for tag, _ in baseline)):
        found.append("the tags of the two corpora differ")
    changed = git(root, "diff", "--cached", "--no-renames", "--name-only", arguments.commit).splitlines()
    found.extend(f"{name}: changed" for name in changed if not name.startswith(MOVED))
    batches = [(root, baseline[start : start + 1500]) for start in range(0, len(baseline), 1500)]
    with ProcessPoolExecutor() as pool:
        for problems in pool.map(differences, batches):
            found.extend(problems)
    stated = json.loads(blobs(root, [f"{arguments.commit}:gram-index.json"])[0])
    tensors = corpus.Tensors(root, json.loads((root / "gram-index.json").read_text())["grams"])
    found.extend(f"{tags}: the lookup of the tensor gives {held}" for key, tags in stated["grams"].items() if sorted(held := tensors.tags(corpus.key_gram(key))) != sorted(tags))
    if stated["without"] != json.loads((root / "gram-index.json").read_text())["without"]:
        found.append("the list of cards without a tensor differs")
    print("\n".join(found[:200]) or f"{len(baseline)} records, their links and {len(stated['grams'])} tensors are equal to {arguments.commit}; no other file changed")
    sys.exit(bool(found))


if __name__ == "__main__":
    main()
