"""The join of two records that state one Gram tensor.

A Gram tensor determines its lattice, so a lattice has one record. When an authored tensor turns out to
be stored already, the later record joins the earlier one: every value, certificate, citation, morphism,
name and paragraph of the later record goes to the earlier one, and `retired-tags.yaml` names the record
that keeps them.
"""

from __future__ import annotations

import re
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from pathlib import Path

import yaml

from latticedb import certificates, corpus, genus, seed
from latticedb.certificates import Certificate, Certificates
from latticedb.model import Lattice, Yaml

RECORDS = ("arithmetic-groups", "geometric-objects", "geometric-families")
"""The directories of the other records that name lattices."""


@dataclass(frozen=True)
class Reissued:
    """A certificate of the retired record, and the certificate of the same value on the kept record."""

    field: str
    before: str
    after: str
    by: str


@dataclass(frozen=True)
class Joined:
    """One retired record, the record that keeps its content, and what moved."""

    kept: str
    retired: str
    name: str
    moved: tuple[str, ...]
    certificates: tuple[Reissued, ...]


def _statements(fields: dict[str, Yaml]) -> Iterator[tuple[str, Yaml]]:
    """Each value of a record with its path, where an item of a list has the path of its list."""
    for key, value in fields.items():
        if isinstance(value, dict):
            yield from ((f"{key}.{field}", stated) for field, stated in value.items())
        elif isinstance(value, list) and key != "gram_tensor":
            yield from ((key, item) for item in value)
        else:
            yield key, value


def _strings(value: Yaml) -> list[str]:
    assert isinstance(value, list | None)
    return [str(item) for item in value or ()]


def _certified(tag: str, name: str, fields: dict[str, Yaml]) -> str:
    """The digest of the value that `fields` states for the computation `name` of the record `tag`."""
    block, _, field = name.partition(".")
    values = fields[block]
    assert isinstance(values, dict)
    lattice = Lattice.model_validate(fields)
    return certificates.certification_hash(f"{tag} {name}", lattice, genus.certified_value(field, values[field], lattice))


def naming(root: Path, tags: Iterable[str]) -> dict[str, list[str]]:
    """The records that name each of `tags` in their front matter as a related lattice, a morphism target or their lattice."""
    wanted = re.compile(rf"""(?:tag|target|lattice): ['"]?({"|".join(tags)})\b""".encode())
    found: dict[str, list[str]] = {}
    for directory in (corpus.LATTICES, *RECORDS):
        for path in sorted((root / directory).glob("*.md")):
            for tag in sorted({match.decode() for match in wanted.findall(path.read_bytes().split(b"\n---\n", 1)[0])}):
                if tag != path.stem:
                    found.setdefault(tag, []).append(str(path.relative_to(root)))
    return found


def join(root: Path, kept: str, retired: str, held: Certificates) -> Joined:
    """Move the record `retired` into the record `kept`, and its certificates in `held` to their new names."""
    survivor, path = corpus.card_path(root, kept), corpus.card_path(root, retired)
    document = corpus.read_card(path)
    fields = corpus.front_matter(document)
    before = corpus.front_matter(corpus.read_card(survivor))
    cited = Lattice.model_validate(fields).certifications
    for name, digest in cited.items():
        certificate = held.get(f"{retired} {name}")
        if certificate is None or certificate.hash != digest or (name != "derive" and digest != _certified(retired, name, fields)):
            raise ValueError(f"{path}: {name} contradicts its completed computation certificate")

    morphisms = fields.get("morphisms")
    assert isinstance(morphisms, list | None)
    fields["morphisms"] = [{**morphism, "target": kept} if isinstance(morphism, dict) and morphism["target"] == retired else morphism for morphism in morphisms or ()]
    seed.attach(survivor, fields, document.content.strip())

    joined = corpus.read_card(survivor)
    metadata = corpus.front_matter(joined)
    aliases = _strings(metadata.get("aliases"))
    names = [str(fields["name"]), *_strings(fields.get("aliases"))]
    metadata["aliases"] = [*aliases, *(name for name in dict.fromkeys(names) if name not in aliases and name != metadata["name"])]
    citations = dict(Lattice.model_validate(metadata).certifications)
    reissued = []
    for name, digest in cited.items():
        if name == "derive" or name in citations:
            continue
        by = held[f"{retired} {name}"].by
        citations[name] = _certified(kept, name, metadata)
        held[f"{kept} {name}"] = Certificate(hash=citations[name], by=by)
        reissued.append(Reissued(name, digest, citations[name], by))
    if citations:
        metadata["certifications"] = {**citations}
    corpus.write_card(survivor, metadata, joined.content)
    path.unlink()
    for name in [name for name in held if name.startswith(f"{retired} ")]:
        del held[name]

    stated = list(_statements(before))
    moved = dict.fromkeys(field for field, value in _statements(metadata) if (field, value) not in stated and not field.startswith("certifications."))
    return Joined(kept, retired, str(fields["name"]), tuple(moved), tuple(reissued))


def run(root: Path) -> tuple[Joined, ...]:
    """Join every record that states the Gram tensor of an earlier one into that one, and retire its tag."""
    ordered = [sorted(tags, key=lambda tag: (corpus.card_path(root, tag).exists(), tag)) for tags in corpus.tensors(root).repeated()]
    pairs = [(kept, retired) for kept, *later in ordered for retired in later]
    if not pairs:
        return ()
    named = naming(root, [retired for _, retired in pairs])
    if named:
        raise ValueError("; ".join(f"{', '.join(paths)}: name the earlier record of the lattice {tag}" for tag, paths in named.items()))
    joined = []
    for kept, retired in pairs:
        held = certificates.load(root, (kept, retired))
        joined.append(join(root, kept, retired, held))
        certificates.save(root, held, (kept, retired))
    entries = {pair.retired: f"{pair.name}{corpus.STATED_BY}{pair.kept}" for pair in joined}
    with (root / corpus.RETIRED_FILE).open("a") as output:
        output.write(yaml.safe_dump(entries, sort_keys=False, allow_unicode=True, width=100000))
    corpus.gram_index(root)
    return tuple(joined)
