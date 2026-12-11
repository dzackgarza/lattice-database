"""Read the pinned Brandhorst–Muller definite-lattice census in its native ZIP format."""

from collections import Counter
from collections.abc import Iterator
from dataclasses import dataclass
from fractions import Fraction
from hashlib import file_digest, sha256
from itertools import islice
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import quote
from urllib.request import urlopen
from zipfile import ZipFile
import gzip
import io
import json
import re
import shutil
import subprocess
import tarfile

from latticedb.catalogues import DefLatDBArchive, LatticeGenus
from latticedb.model import Lattice, Yaml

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


def _indexed_grams(root: Path, *, writing: bool = False) -> dict[str, list[str]]:
    from latticedb import corpus

    if _sparse(root):
        index = corpus.GramIndex.model_validate_json((root / corpus.GRAM_INDEX_FILE).read_text())
        tracked = subprocess.check_output(["git", "-C", str(root), "ls-files", "-z", "--", ":(glob)lattices/*.md"], text=True)
        tags = {Path(path).stem for path in tracked.split("\0") if path} | set(corpus.tags(root))
        if {tag for matches in index.grams.values() for tag in matches} | set(index.without) != tags:
            raise ValueError("Sparse checkout Gram index does not cover all tracked cards")
        return index.grams
    if writing:
        return corpus.gram_index(root)
    index = corpus.stored_gram_index(root)
    if index is not None:
        return index
    result: dict[str, list[str]] = {}
    for tag in corpus.tags(root):
        lattice = Lattice.model_validate(corpus.read_card(root / "lattices" / f"{tag}.md").metadata)
        if lattice.gram_tensor is not None:
            result.setdefault(corpus.gram_key(lattice.gram_tensor), []).append(tag)
    return result


def _gram_key(gram: list[list[int | str]]) -> str:
    from latticedb import corpus
    from latticedb.card_serialization import gram_tensor

    return corpus.gram_key(gram_tensor(gram))


def member_payload(member: Member, index: dict[str, list[str]]) -> dict[str, Yaml]:
    gram: list[list[int | str]] = [list[int | str](row) for row in member.gram]
    return {
        "label": member.label, "revision": REVISION, "ordinal": member.ordinal,
        "gram_tensor": gram, "automorphism_group_order": member.order,
        "reference": member.reference(), "existing_tags": index.get(_gram_key(gram), []),
    }


def _fields(member: Member, gram: list[list[int | str]], scale: Fraction, tag: str) -> dict[str, Yaml]:
    from latticedb.card_serialization import rational

    rank = member.genus.signature[0]
    name = f"DefLatDB {member.label}, class {member.ordinal}"
    if scale != 1:
        name += f", scale {scale}"
    escaped = name.translate(str.maketrans({"\\": r"\textbackslash{}", "{": r"\{", "}": r"\}", "_": r"\_", "^": r"\^{}", "&": r"\&", "%": r"\%", "#": r"\#", "$": r"\$"}))
    fields: dict[str, Yaml] = {
        "tag": tag, "name": name, "latex": r"\text{" + escaped + "}",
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


def materialize(
    root: Path, member: Member, *, gram: list[list[int | str]] | None = None, scale: Fraction = Fraction(1),
    index: dict[str, list[str]] | None = None,
) -> tuple[str, dict[str, list[Yaml]]]:
    from latticedb import corpus
    from latticedb.card_serialization import gram_tensor, record_text

    if gram is None:
        gram = [list[int | str](row) for row in member.gram]
    if index is None:
        index = _indexed_grams(root, writing=True)
    key = _gram_key(gram)
    if matches := index.get(key):
        tag = matches[0]
        return tag, _attach(root, tag, _fields(member, gram, scale, tag))
    if _sparse(root):
        raise ValueError("Materializing a new permanent tag requires a complete checkout")
    tag = corpus.next_tag(root)
    fields = _fields(member, gram, scale, tag)
    Lattice.model_validate(fields)
    with (root / "lattices" / f"{tag}.md").open("x") as output:
        output.write(record_text(fields, ""))
    corpus.append_index(root, tag, gram_tensor(gram))
    index[key] = [tag]
    return tag, {}


def exact_join(root: Path, source: Path | None = None) -> dict[str, Yaml]:
    index = _indexed_grams(root, writing=True)
    triangles: dict[bytes, list[str]] = {}
    for key, tags in index.items():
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
        result = _attach(root, tag, _fields(member, gram, Fraction(1), tag))
        if result:
            conflicts[tag] = result
    return {"matched_rows": matched_rows, "matched_cards": len({tag for _, tag in found}), "conflicts": conflicts}
