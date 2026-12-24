"""Read the pinned Brandhorst–Muller definite-lattice census in its native ZIP format."""

from __future__ import annotations

from collections import Counter
from collections.abc import Iterator
from dataclasses import dataclass
from contextlib import redirect_stdout
from fractions import Fraction
from hashlib import file_digest
from itertools import islice
from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import TYPE_CHECKING
from urllib.parse import quote
from urllib.request import urlopen
from zipfile import ZipFile
import gzip
import io
import json
import re
import shutil
import subprocess
import sys
import tarfile

from latticedb.catalogues import DefLatDBArchive, LatticeGenus
from latticedb.model import GramTensor, Lattice, Morphism, Yaml

if TYPE_CHECKING:
    from sage_extensions.categories.lattices import Lattices

    from latticedb import corpus

REVISION = "971d6880923b203f73bb164a478ce4074b13becd"
MANIFEST = Path("sources/deflatdb/genera.jsonl.gz")
ARCHIVES = Path("sources/deflatdb/archives")
URL = "https://github.com/StevellM/DefLatDB"
DOWNLOAD = f"https://codeload.github.com/StevellM/DefLatDB/tar.gz/{REVISION}"
_TRIANGLE = re.compile(rb"\[(?:0|-?[1-9][0-9]*)(?:,(?:0|-?[1-9][0-9]*))*\]")
_ORDER = re.compile(rb"[1-9][0-9]*")


def _source(root: Path, source: Path | None) -> Path:
    path = root / ARCHIVES if source is None else source
    if not path.is_dir():
        raise FileNotFoundError(f"{path}: obtain the pinned source with latticedb deflatdb fetch")
    return path


def _digest(path: Path) -> str:
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


def _archive(genus: LatticeGenus) -> DefLatDBArchive:
    assert genus.source is not None
    return genus.source


def genera(root: Path) -> tuple[LatticeGenus, ...]:
    with gzip.open(root / MANIFEST, "rt", encoding="utf-8") as stream:
        entries = tuple(LatticeGenus.model_validate_json(line) for line in stream if line.strip())
    labels = [_archive(entry).label for entry in entries]
    if labels != sorted(set(labels)) or any(_archive(entry).revision != REVISION for entry in entries):
        raise ValueError("DefLatDB manifest must name unique ordered labels at the pinned revision")
    return entries


def _genus(root: Path, label: str) -> LatticeGenus:
    for genus in genera(root):
        if _archive(genus).label == label:
            return genus
    raise ValueError(f"Unknown DefLatDB genus: {label}")


def _raw_rows(path: Path, rank: int, expected: str) -> Iterator[tuple[int, bytes, int]]:
    with path.open("rb") as stream:
        if file_digest(stream, "sha256").hexdigest() != expected:
            raise ValueError(f"{path}: SHA-256 differs from pinned source")
        stream.seek(0)
        with ZipFile(stream) as archive:
            if archive.namelist() != [path.name]:
                raise ValueError(f"{path}: expected one ZIP member named by its genus")
            with archive.open(path.name) as rows:
                ordinal = 0
                for line in rows:
                    line = line.strip()
                    if not line:
                        continue
                    ordinal += 1
                    triangle, separator, order = line.partition(b"|")
                    if not separator or triangle.count(b",") + 1 != rank * (rank + 1) // 2 or not _TRIANGLE.fullmatch(triangle) or not _ORDER.fullmatch(order):
                        raise ValueError(f"{path}:{ordinal}: invalid DefLatDB row")
                    yield ordinal, triangle, int(order)


def _summary(path: Path, digest: str) -> LatticeGenus:
    archive = DefLatDBArchive(label=path.name, revision=REVISION, sha256=digest, level=int(path.name.split(".", 4)[3]))
    rank, positive, determinant, level, symbol = archive.label_fields()
    orders: Counter[int] = Counter(order for _, _, order in _raw_rows(path, rank, digest))
    return LatticeGenus(
        slug=archive.slug, signature=(positive, rank - positive), determinant=determinant,
        parity="even" if symbol.startswith("II") else "odd", symbol=symbol,
        representative_tags=[], class_number=sum(orders.values()), representatives_complete=True,
        mass=sum((Fraction(count, order) for order, count in orders.items()), Fraction()),
        source=archive,
    )


def build_manifest(root: Path, source: Path) -> tuple[int, int]:
    entries = tuple(_summary(path, _digest(path)) for path in sorted(source.iterdir()) if path.is_file())
    if not entries:
        raise ValueError(f"{source}: no source archives")
    destination = root / MANIFEST
    destination.parent.mkdir(parents=True, exist_ok=True)
    buffer = io.BytesIO()
    with gzip.GzipFile(filename="", mode="wb", fileobj=buffer, mtime=0) as stream:
        for genus in entries:
            stream.write((json.dumps(genus.model_dump(mode="json"), sort_keys=True, separators=(",", ":")) + "\n").encode())
    destination.write_bytes(buffer.getvalue())
    return len(entries), sum(genus.class_number or 0 for genus in entries)


def _inventory(entries: tuple[LatticeGenus, ...], directory: Path) -> None:
    expected = {_archive(genus).label for genus in entries}
    actual = {path.name for path in directory.iterdir() if path.is_file()}
    if expected != actual:
        raise ValueError(f"{directory}: missing {sorted(expected - actual)}, unexpected {sorted(actual - expected)}")


def verify_source(root: Path, source: Path | None = None) -> tuple[int, int]:
    entries = genera(root)
    directory = _source(root, source)
    _inventory(entries, directory)
    count = 0
    for genus in entries:
        archive = _archive(genus)
        actual = _summary(directory / archive.label, archive.sha256)
        if actual != genus:
            raise ValueError(f"{archive.label}: source count, metadata or mass differs from manifest")
        count += actual.class_number or 0
    return len(entries), count


def fetch(root: Path, source: Path | None = None) -> Path:
    entries = genera(root)
    directory = root / ARCHIVES if source is None else _source(root, source)
    directory.mkdir(parents=True, exist_ok=True)
    expected = {_archive(genus).label: _archive(genus).sha256 for genus in entries}
    missing = {label for label, digest in expected.items() if not (directory / label).is_file() or _digest(directory / label) != digest}
    if source is not None:
        _inventory(entries, directory)
        if missing:
            raise ValueError(f"{directory}: SHA-256 mismatch for {sorted(missing)}")
        return directory
    if missing:
        with urlopen(DOWNLOAD) as response, tarfile.open(fileobj=response, mode="r|gz") as archive:
            for member in archive:
                parts = member.name.split("/")
                if len(parts) != 4 or parts[1:3] != ["data", "main"] or parts[3] not in missing:
                    continue
                label = parts[3]
                if not member.isfile():
                    raise ValueError(f"{member.name}: expected a regular file")
                contents = archive.extractfile(member)
                assert contents is not None
                with NamedTemporaryFile(dir=directory, delete=False) as output:
                    temporary = Path(output.name)
                    with contents:
                        shutil.copyfileobj(contents, output)
                try:
                    if _digest(temporary) != expected[label]:
                        raise ValueError(f"{label}: downloaded SHA-256 mismatch")
                    temporary.replace(directory / label)
                finally:
                    temporary.unlink(missing_ok=True)
                missing.remove(label)
    if missing:
        raise ValueError(f"Pinned archive omitted {sorted(missing)}")
    _inventory(entries, directory)
    return directory


@dataclass(frozen=True)
class Member:
    genus: LatticeGenus
    ordinal: int
    triangle: tuple[int, ...]
    order: int

    @property
    def gram(self) -> list[list[int]]:
        rank = self.genus.signature[0]
        gram = [[0] * rank for _ in range(rank)]
        values = iter(self.triangle)
        for i in range(rank):
            for j in range(i, rank):
                gram[i][j] = gram[j][i] = next(values)
        return gram

    @property
    def label(self) -> str:
        return _archive(self.genus).label

    def reference(self, scale: Fraction = Fraction(1)) -> dict[str, str]:
        source = _archive(self.genus)
        return {
            "citation": f"S. Brandhorst and S. Muller, DefLatDB, revision {source.revision}, genus {source.label}, class {self.ordinal}; Hecke level {source.level}, symbol {self.genus.symbol}, source determinant {self.genus.determinant}, parity {self.genus.parity}, class number {self.genus.class_number}, mass {self.genus.mass}, automorphism group order {self.order}; scale {scale}.",
            "url": f"{URL}/blob/{source.revision}/data/main/{quote(source.label, safe='')}",
        }


def _member(genus: LatticeGenus, row: tuple[int, bytes, int]) -> Member:
    ordinal, triangle, order = row
    return Member(genus, ordinal, tuple(json.loads(triangle)), order)


def _window(genus: LatticeGenus, directory: Path, start: int, limit: int) -> Iterator[Member]:
    assert genus.class_number is not None
    if not 1 <= start <= genus.class_number or limit < 1:
        raise ValueError(f"Invalid source window: start={start}, limit={limit}, class count={genus.class_number}")
    archive = _archive(genus)
    with_rows = _raw_rows(directory / archive.label, genus.signature[0], archive.sha256)
    try:
        for row in islice(with_rows, start - 1, min(genus.class_number, start + limit - 1)):
            yield _member(genus, row)
    finally:
        with_rows.close()


def members(root: Path, label: str, source: Path | None = None, *, start: int = 1, limit: int = 20) -> tuple[Member, ...]:
    genus = _genus(root, label)
    result = tuple(_window(genus, _source(root, source), start, limit))
    assert genus.class_number is not None
    if len(result) != min(limit, genus.class_number - start + 1):
        raise ValueError(f"{label}: archive contains fewer rows than the manifest")
    return result


def _sparse(root: Path) -> bool:
    return (root / ".git").exists() and subprocess.run(
        ["git", "-C", str(root), "config", "--get", "--bool", "core.sparseCheckout"],
        capture_output=True, text=True,
    ).stdout.strip() == "true"


def _tensors(root: Path, *, writing: bool = False) -> corpus.Tensors:
    from latticedb import corpus

    if _sparse(root):
        index = corpus.GramIndex.model_validate_json((root / corpus.GRAM_INDEX_FILE).read_text())
        tracked = subprocess.check_output(["git", "-C", str(root), "ls-files", "-z", "--", ":(glob)lattices/*.md"], text=True)
        tags = {Path(path).stem for path in tracked.split("\0") if path} | set(corpus.tags(root))
        if {tag for matches in index.grams.values() for tag in matches} | set(index.without) != tags - corpus.member_tags(root):
            raise ValueError("Sparse checkout Gram index does not cover all tracked cards")
        return corpus.Tensors(root, index.grams)
    if writing:
        return corpus.tensors(root)
    index = corpus.stored_gram_index(root)
    if index is not None:
        return corpus.Tensors(root, index)
    result: dict[str, list[str]] = {}
    for tag, path in corpus.indexed_paths(root).items():
        lattice = Lattice.model_validate(corpus.read_card(path).metadata)
        if lattice.gram_tensor is not None:
            result.setdefault(corpus.gram_key(lattice.gram_tensor), []).append(tag)
    return corpus.Tensors(root, result)


def existing_tags(tensors: corpus.Tensors, gram: list[list[int | str]]) -> list[str]:
    """The tags of the records that state `gram`."""
    from latticedb.card_serialization import gram_tensor

    return tensors.tags(gram_tensor(gram))


def member_payload(member: Member, tensors: corpus.Tensors) -> dict[str, Yaml]:
    gram: list[list[int | str]] = [list[int | str](row) for row in member.gram]
    return {
        "label": member.label, "revision": REVISION, "ordinal": member.ordinal,
        "gram_tensor": gram, "automorphism_group_order": member.order,
        "reference": member.reference(), "existing_tags": existing_tags(tensors, gram),
    }


def _fields(member: Member, gram: list[list[int | str]], scale: Fraction) -> dict[str, Yaml]:
    from latticedb.card_serialization import rational

    rank = member.genus.signature[0]
    name = f"DefLatDB {member.label}, class {member.ordinal}"
    if scale != 1:
        name += f", scale {scale}"
    escaped = name.translate(str.maketrans({"\\": r"\textbackslash{}", "{": r"\{", "}": r"\}", "_": r"\_", "^": r"\^{}", "&": r"\&", "%": r"\%", "#": r"\#", "$": r"\$"}))
    fields: dict[str, Yaml] = {
        "name": name, "latex": r"\text{" + escaped + "}",
        "gram_tensor": gram, "rank": rank,
        "signature": [rank, 0] if scale > 0 else [0, rank],
        "definiteness": "positive_definite" if scale > 0 else "negative_definite",
        "determinant": rational(Fraction(member.genus.determinant) * scale ** rank),
        "form": {"integer_valued": scale.denominator == 1},
        "definite": {"automorphism_group_order": member.order},
        "references": [member.reference(scale)],
    }
    if scale.denominator == 1:
        fields["integral"] = {
            "parity": "even" if scale.numerator % 2 == 0 else member.genus.parity,
            "genus_class_count": member.genus.class_number,
        }
    return fields


def _attach(root: Path, tag: str, fields: dict[str, Yaml]) -> dict[str, list[Yaml]]:
    from latticedb import corpus, seed
    from latticedb.card_serialization import gram_tensor

    path = root / "lattices" / f"{tag}.md"
    document = corpus.read_card(path)
    old = corpus.front_matter(document)
    lattice = Lattice.model_validate(old)
    if lattice.gram_tensor != gram_tensor(fields["gram_tensor"]):
        raise ValueError(f"{tag}: indexed Gram does not match the source row")
    conflicts: dict[str, list[Yaml]] = {}
    incoming = {"references": fields["references"]}
    for key, value in fields.items():
        if key in {"tag", "name", "latex", "gram_tensor", "references"}:
            continue
        present = old.get(key)
        if isinstance(value, dict):
            prior = present if isinstance(present, dict) else {}
            accepted = {}
            for subkey, claim in value.items():
                if prior.get(subkey) is not None and prior[subkey] != claim:
                    conflicts[f"{key}.{subkey}"] = [prior[subkey], claim]
                elif prior.get(subkey) is None:
                    accepted[subkey] = claim
            if accepted:
                incoming[key] = accepted
        elif present is not None and present != value:
            conflicts[key] = [present, value]
        elif present is None:
            incoming[key] = value
    seed.attach(path, incoming, "")
    return conflicts


def _create_card(root: Path, fields: dict[str, Yaml], tensors: corpus.Tensors) -> str:
    from latticedb import corpus
    from latticedb.card_serialization import record_text

    if _sparse(root):
        raise ValueError("Materializing a new permanent tag requires a complete checkout")
    tag = corpus.next_tag(root)
    metadata = {"tag": tag, **fields}
    card = Lattice.model_validate(metadata)
    assert card.gram_tensor is not None
    with (root / "lattices" / f"{tag}.md").open("x") as output:
        output.write(record_text(metadata, ""))
    tensors.append(tag, card.gram_tensor)
    return tag


def materialize(
    root: Path, member: Member, *, gram: list[list[int | str]] | None = None, scale: Fraction = Fraction(1),
    tensors: corpus.Tensors | None = None,
) -> tuple[str, dict[str, list[Yaml]]]:
    if gram is None:
        gram = [list[int | str](row) for row in member.gram]
    if tensors is None:
        tensors = _tensors(root, writing=True)
    if matches := existing_tags(tensors, gram):
        tag = matches[0]
        return tag, _attach(root, tag, _fields(member, gram, scale))
    return _create_card(root, _fields(member, gram, scale), tensors), {}


def exact_join(root: Path, source: Path | None = None) -> dict[str, Yaml]:
    triangles: dict[bytes, list[str]] = {}
    for key, tags in _tensors(root, writing=True).items():
        if "/" in key:
            continue
        rows = [row.split(",") for row in key.split(";")]
        rank = len(rows)
        triangles[("[" + ",".join(rows[i][j] for i in range(rank) for j in range(i, rank)) + "]").encode()] = tags
    entries = genera(root)
    directory = _source(root, source)
    _inventory(entries, directory)
    found: list[tuple[Member, str]] = []
    matched_rows = 0
    for genus in entries:
        archive = _archive(genus)
        for row in _raw_rows(directory / archive.label, genus.signature[0], archive.sha256):
            if tags := triangles.get(row[1]):
                matched_rows += 1
                member = _member(genus, row)
                found.extend((member, tag) for tag in tags)
    conflicts: dict[str, Yaml] = {}
    for member, tag in found:
        gram = [list[int | str](row) for row in member.gram]
        result = _attach(root, tag, _fields(member, gram, Fraction(1)))
        if result:
            conflicts[tag] = result
    return {"matched_rows": matched_rows, "matched_cards": len({tag for _, tag in found}), "conflicts": conflicts}


def owned_gram(lattice: Lattices.ParentMethods) -> GramTensor:
    from latticedb.records import _fraction_of

    rank = int(lattice.module_rank())
    gram = lattice.gram_tensor()
    return tuple(tuple(_fraction_of(gram[i, j]) for j in range(rank)) for i in range(rank))


def _reduce(gram: GramTensor) -> tuple[Lattices.ParentMethods, Fraction]:
    from latticedb import records
    from sage_extensions.categories.lattices import Lattices
    from sage_extensions.categories.modules.framed.formed.form_modules import FormModules

    rank = len(gram)
    if not rank or any(len(row) != rank for row in gram) or any(gram[i][j] != gram[j][i] for i in range(rank) for j in range(rank)):
        raise ValueError("Expected a nonempty symmetric square Gram tensor")
    signature = Lattices(records.QQ)(gram).signature_pair()
    if int(signature.first()) == rank:
        sign = 1
    elif int(signature.second()) == rank:
        sign = -1
    else:
        raise ValueError("DefLatDB lookup requires a nondegenerate definite lattice")
    formed = FormModules(records.ZZ)(records.integer_ring.free_module(rank).bilinear_hom_space(records._QQ_AS_ZZ_MODULE)(records.rational_gram(gram)))
    integral, denominator = records._integral_twist(formed)
    content = int(integral.form_content())
    reduced = integral.untwisted_form()
    return (reduced if sign == 1 else reduced.twist(-1)), Fraction(sign * content, denominator)


def _owned_member(member: Member, scale: Fraction = Fraction(1)) -> Lattices.ParentMethods:
    from latticedb import records
    from sage_extensions.categories.lattices import Lattices

    ring = records.ZZ if scale.denominator == 1 else records.QQ
    lattice = Lattices(ring)(member.gram)
    return lattice if scale == 1 else lattice.twist(ring(scale.numerator) if scale.denominator == 1 else ring(scale.numerator) / ring(scale.denominator))


def _matching_genus(root: Path, reduced: Lattices.ParentMethods, source: Path | None) -> LatticeGenus | None:
    rank = int(reduced.module_rank())
    determinant = int(reduced.determinant())
    parity = "even" if reduced.is_even() else "odd"
    candidates = [entry for entry in genera(root) if entry.signature == (rank, 0) and entry.determinant == determinant and entry.parity == parity]
    if not candidates:
        return None
    directory = _source(root, source)
    actual = reduced.genus()
    matches = []
    for entry in candidates:
        with_rows = tuple(_window(entry, directory, 1, 1))
        if len(with_rows) != 1:
            raise ValueError(f"{_archive(entry).label}: missing first representative")
        if _owned_member(with_rows[0]).genus() == actual:
            matches.append(entry)
    if len(matches) > 1:
        raise ValueError("Multiple DefLatDB genera match the owned genus")
    return matches[0] if matches else None


def lookup(
    root: Path, gram: GramTensor, source: Path | None = None, *, start: int = 1, limit: int = 20,
) -> tuple[LatticeGenus, Fraction, tuple[tuple[Member, Lattices.ParentMethods], ...]] | None:
    reduced, scale = _reduce(gram)
    entry = _matching_genus(root, reduced, source)
    if entry is None:
        return None
    return entry, scale, tuple((member, _owned_member(member, scale)) for member in members(root, _archive(entry).label, source, start=start, limit=limit))


def _card(root: Path, tag: str) -> Lattice:
    from latticedb import corpus

    return corpus.cards(root, (tag,)).entries[0].lattice


def _serialized_gram(lattice: Lattices.ParentMethods) -> list[list[int | str]]:
    from latticedb.card_serialization import rational

    return [[rational(value) for value in row] for row in owned_gram(lattice)]


def _persist_isometry(root: Path, tag: str, target: str, name: str, description: str, domain: Lattices.ParentMethods, codomain: Lattices.ParentMethods) -> list[list[int]] | None:
    from latticedb import corpus, records

    if tag == target:
        return None
    path = root / "lattices" / f"{tag}.md"
    document = corpus.read_card(path)
    metadata = corpus.front_matter(document)
    card = Lattice.model_validate(metadata)
    other = _card(root, target)
    for morphism in card.morphisms:
        if morphism.name == name and morphism.target == target:
            if morphism.scale != 1 or records.morphism_problems(morphism, card, other):
                raise ValueError(f"{tag}: invalid existing isometry {name}")
            return [list(row) for row in morphism.matrix]
    witness = codomain.isometry_matrix_to(domain)
    rank = int(domain.module_rank())
    matrix = [[int(witness[i, j]) for j in range(rank)] for i in range(rank)]
    data = {"target": target, "name": name, "description": description, "matrix": matrix, "scale": 1}
    problems = records.morphism_problems(Morphism.model_validate(data), card, other)
    if problems:
        raise ValueError("; ".join(problems))
    metadata["morphisms"] = [*metadata.get("morphisms", []), data]
    Lattice.model_validate(metadata)
    corpus.write_card(path, metadata, document.content)
    return matrix


def collate(root: Path, tag: str, source: Path | None = None) -> dict[str, Yaml] | None:
    from latticedb import seed

    card = _card(root, tag)
    if card.gram_tensor is None:
        raise ValueError(f"{tag}: no Gram tensor")
    reduced, scale = _reduce(card.gram_tensor)
    entry = _matching_genus(root, reduced, source)
    if entry is None:
        return None
    assert entry.class_number is not None
    for member in _window(entry, _source(root, source), 1, entry.class_number):
        candidate = _owned_member(member)
        if not candidate.is_isometric_to(reduced):
            continue
        gram = _serialized_gram(_owned_member(member, scale))
        if owned_gram(candidate) == owned_gram(reduced):
            target, conflicts = tag, _attach(root, tag, _fields(member, gram, scale))
            matrix = None
        else:
            target, conflicts = materialize(root, member, gram=gram, scale=scale)
            matrix = _persist_isometry(root, tag, target, f"DefLatDB isometry to {target}", f"{member.label}, class {member.ordinal}, scale {scale}.", reduced, candidate)
            seed.attach(root / "lattices" / f"{tag}.md", {"references": [member.reference(scale)]}, "")
        return {"tag": tag, "target": target, "label": member.label, "ordinal": member.ordinal, "revision": REVISION, "scale": str(scale), "matrix": matrix, "conflicts": conflicts}
    return None


def benchmark(root: Path, label: str, source: Path | None = None, *, ordinal: int | None = None) -> dict[str, Yaml]:
    from latticedb import certificates, corpus, genus as computations, seed

    entry = _genus(root, label)
    assert entry.class_number is not None and entry.mass is not None
    chosen = members(root, label, source, start=1 if ordinal is None else ordinal, limit=1 if ordinal is not None else entry.class_number)
    first = members(root, label, source, limit=1)[0]
    actual_genus = _owned_member(first).genus()
    tensors = _tensors(root, writing=True)
    tags = tuple(materialize(root, member, tensors=tensors)[0] for member in chosen)
    held = certificates.load(root, tags)
    fields = ("genus_mass", "genus_class_count", "automorphism_group_order", "genus_symbol")
    with redirect_stdout(sys.stderr):
        computations.certify(root, corpus.cards(root, tags), held, tags, float("inf"), fields=fields)
    held = certificates.load(root, tags)
    enumerated = tuple(actual_genus.representatives())
    rows = []
    correspondence = []
    all_matches = True
    for member, tag in zip(chosen, tags, strict=True):
        lattice = _owned_member(member)
        card = _card(root, tag)
        computed: dict[str, Yaml] = {}
        unavailable = []
        for field in fields:
            block = computations.stored_in(field, card.definiteness)[0]
            value = getattr(getattr(card, block), field, None)
            if isinstance(value, Fraction):
                value = str(value) if value.denominator != 1 else int(value)
            name = computations.name(tag, field, card.definiteness)
            if value is None or not certificates.is_certified(held, name, card.certifications.get(f"{block}.{field}"), certificates.certification_hash(name, card, computations.certified_value(field, value, card))) or held[name].by != "research preamble":
                unavailable.append(field)
            else:
                computed[field] = value
        expected = {"genus_mass": str(entry.mass) if entry.mass.denominator != 1 else int(entry.mass), "genus_class_count": entry.class_number, "automorphism_group_order": member.order}
        same_genus = lattice.genus() == actual_genus and int(lattice.module_rank()) == entry.signature[0] and int(lattice.determinant()) == entry.determinant and ("even" if lattice.is_even() else "odd") == entry.parity
        matches = [i for i, other in enumerate(enumerated) if other.is_isometric_to(lattice)]
        correspondence.extend(matches)
        witnesses = []
        for i in matches:
            other = enumerated[i]
            gram = _serialized_gram(other)
            if present := existing_tags(tensors, gram):
                target = present[0]
            else:
                rank, determinant = int(other.module_rank()), int(other.determinant())
                target = _create_card(root, {
                    "name": f"Preamble genus representative {label}, enumeration {i + 1}",
                    "latex": rf"\operatorname{{GenRep}}_{{{rank},{determinant},{i + 1}}}",
                    "gram_tensor": gram, "rank": rank, "signature": [rank, 0],
                    "determinant": determinant, "definiteness": "positive_definite",
                    "form": {"integer_valued": True},
                    "integral": {"parity": "even" if other.is_even() else "odd"},
                }, tensors)
            witness = _persist_isometry(root, tag, target, f"DefLatDB benchmark isometry to {target}", f"Independent preamble genus representative matching {label}, class {member.ordinal}.", lattice, other)
            if target != tag:
                seed.attach(
                    root / "lattices" / f"{target}.md",
                    {"references": [{
                        "citation": f"DefLatDB revision {REVISION}, genus {label}, class {member.ordinal}; isometric via the witness on card {tag}, not the source Gram presentation.",
                        "url": member.reference()["url"],
                    }]},
                    f"The research preamble enumerated this Gram presentation. The integral isometry recorded on card `{tag}` identifies it with DefLatDB genus `{label}`, class {member.ordinal}.",
                )
            witnesses.append({"enumerated_ordinal": i + 1, "target": target, "matrix": witness})
        agrees = not unavailable and same_genus and len(matches) == 1 and all(computed.get(key) == value for key, value in expected.items())
        all_matches &= agrees
        rows.append({"ordinal": member.ordinal, "tag": tag, "expected": expected, "computed": computed, "unavailable": unavailable, "same_genus": same_genus, "enumeration_matches": witnesses, "matches": agrees})
    if ordinal is None:
        all_matches &= sorted(correspondence) == list(range(len(enumerated))) and len(enumerated) == entry.class_number
    return {"label": label, "revision": REVISION, "enumerated_class_count": len(enumerated), "representatives": rows, "matches": all_matches}
