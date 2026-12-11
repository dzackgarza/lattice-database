import json
from fractions import Fraction
from pathlib import Path
import shutil

import pytest

from latticedb import corpus, deflatdb, records
from latticedb.catalogues import LatticeGenus
from latticedb.checks.catalogues import slug_problems

LABEL = "3.3.10.10.I[{1}^{-2}{2}^{1}]_{3}{5}^{-1}"
FIXTURE = Path(__file__).parent / "fixtures" / "deflatdb"


@pytest.fixture
def source_root(tmp_path: Path) -> Path:
    (tmp_path / "lattices").mkdir()
    (tmp_path / "families.yaml").write_text("{}\n")
    (tmp_path / "retired-tags.yaml").write_text("{}\n")
    source = tmp_path / deflatdb.ARCHIVES
    shutil.copytree(FIXTURE, source)
    deflatdb.build_manifest(tmp_path, source)
    return tmp_path


def test_source_genus_and_exact_rows(source_root: Path) -> None:
    genus = deflatdb.genera(source_root)[0]
    assert genus.source is not None and genus.source.label == LABEL
    assert genus.signature == (3, 0)
    assert genus.class_number == 2 and genus.mass == Fraction(3, 16)
    assert genus.representatives_complete and genus.representative_tags == []
    first, second = deflatdb.members(source_root, LABEL)
    assert first.gram == [[4, 0, 1], [0, 10, 5], [1, 5, 3]]
    assert second.gram == [[1, 0, 0], [0, 1, 0], [0, 0, 10]]
    assert (first.order, second.order) == (8, 16)
    assert deflatdb.members(source_root, LABEL, start=2, limit=1) == (second,)
    assert deflatdb.verify_source(source_root) == (1, 2)
    with pytest.raises(ValueError):
        deflatdb.members(source_root, LABEL, start=3)
    with pytest.raises(ValueError):
        LatticeGenus.model_validate(dict(slug="ordinary", signature=[3, 0], determinant=10, parity="odd", symbol="I", representative_tags=[], class_number=2, representatives_complete=True))
    deflatdb.materialize(source_root, first)
    loaded = corpus.load(source_root)
    assert loaded.genera[0].value == genus
    assert slug_problems(loaded.genera) == []
    archive = source_root / deflatdb.ARCHIVES / LABEL
    archive.write_bytes(archive.read_bytes() + b"corrupt")
    with pytest.raises(ValueError, match="SHA-256"):
        deflatdb.members(source_root, LABEL)


def test_materialize_and_exact_join_preserve_existing_values(source_root: Path) -> None:
    first, second = deflatdb.members(source_root, LABEL)
    old = source_root / "lattices/0001.md"
    old.write_text(records.record_text({
        "tag": "0001", "name": "Existing", "latex": "L",
        "rank": 3, "gram_tensor": second.gram, "signature": [3, 0],
        "determinant": 10, "definiteness": "positive_definite",
        "definite": {"automorphism_group_order": 999},
    }, "Existing prose."))
    tag, conflicts = deflatdb.materialize(source_root, second)
    assert tag == "0001" and conflicts["definite.automorphism_group_order"] == [999, 16]
    record = corpus.cards(source_root, (tag,)).entries[0].lattice
    assert record.name == "Existing" and record.definite is not None
    assert record.definite.automorphism_group_order == 999
    assert len(record.references) == 1 and LABEL in record.references[0].citation
    assert "16" in record.references[0].citation
    assert not record.certifications
    after = old.read_bytes()
    assert deflatdb.materialize(source_root, second)[0] == tag
    assert old.read_bytes() == after
    new, _ = deflatdb.materialize(source_root, first)
    assert new != tag
    assert deflatdb.materialize(source_root, first)[0] == new
    assert len(corpus.tags(source_root)) == 2
    result = deflatdb.exact_join(source_root)
    assert result["matched_rows"] == 2 and result["matched_cards"] == 2
    assert len(corpus.tags(source_root)) == 2


def test_scaled_lookup_and_collation(source_root: Path) -> None:
    first, second = deflatdb.members(source_root, LABEL)
    rows = [[Fraction(-3, 2) * x for x in row] for row in first.gram]
    match = deflatdb.lookup(source_root, tuple(map(tuple, rows)))
    assert match is not None
    entry, scale, selected = match
    assert entry == first.genus and scale == Fraction(-3, 2)
    assert len(selected) == 2
    assert selected[0][0] == first
    assert deflatdb.owned_gram(selected[0][1]) == tuple(map(tuple, rows))
    with pytest.raises(ValueError, match="definite"):
        deflatdb.lookup(source_root, ((Fraction(1), Fraction(0)), (Fraction(0), Fraction(-1))))
    assert deflatdb.lookup(source_root, ((Fraction(1),),)) is None
    legacy = source_root / "lattices/0001.md"
    legacy.write_text(records.record_text({
        "tag": "0001", "name": "Legacy", "latex": "L",
        "rank": 3, "gram_tensor": [[-6, 0, "3/2"], [0, -15, "-15/2"], ["3/2", "-15/2", "-9/2"]],
        "signature": [0, 3], "determinant": "-135/4",
        "definiteness": "negative_definite",
    }, ""))
    result = deflatdb.collate(source_root, "0001")
    assert result is not None and result["ordinal"] == 1 and result["scale"] == "-3/2"
    assert result["target"] != "0001"
    old, new = [corpus.cards(source_root, (tag,)).entries[0].lattice for tag in ("0001", result["target"])]
    assert len(old.morphisms) == 1
    assert not records.morphism_problems(old.morphisms[0], old, new)
    assert new.gram_tensor == tuple(map(tuple, rows))
    before = legacy.read_bytes()
    assert deflatdb.collate(source_root, "0001") == result
    assert legacy.read_bytes() == before
    assert second.ordinal == 2


def test_independent_benchmark(source_root: Path) -> None:
    from latticedb import certificates, site
    from zipfile import ZipFile

    result = deflatdb.benchmark(source_root, LABEL)
    assert result["matches"] is True
    assert result["enumerated_class_count"] == 2
    assert [row["computed"]["automorphism_group_order"] for row in result["representatives"]] == [8, 16]
    tags = tuple(row["tag"] for row in result["representatives"])
    held = certificates.load(source_root, tags)
    for entry in corpus.cards(source_root, tags).entries:
        card = entry.lattice
        assert card.definite.genus_mass == Fraction(3, 16)
        assert card.integral.genus_class_count == 2
        for field in ("definite.genus_mass", "definite.automorphism_group_order", "integral.genus_class_count"):
            assert f"{card.tag} {field}" in held and field in card.certifications
    before = {tag: (source_root / "lattices" / f"{tag}.md").read_bytes() for tag in tags}
    assert deflatdb.benchmark(source_root, LABEL) == result
    assert all((source_root / "lattices" / f"{tag}.md").read_bytes() == text for tag, text in before.items())
    archive = source_root / deflatdb.ARCHIVES / LABEL
    with ZipFile(archive) as source:
        data = source.read(LABEL)
    with ZipFile(archive, "w") as target:
        target.writestr(LABEL, data.replace(b"|8", b"|9", 1))
    deflatdb.build_manifest(source_root, archive.parent)
    mismatch = deflatdb.benchmark(source_root, LABEL, ordinal=1)
    assert mismatch["matches"] is False
    row = mismatch["representatives"][0]
    assert row["computed"]["automorphism_group_order"] == 8
    assert row["expected"]["automorphism_group_order"] == 9
    repository = Path(__file__).resolve().parents[2]
    publication = source_root / "publication"
    (publication / "lattices").mkdir(parents=True)
    for tag in ("0001", "0002", "0013", "0016", "0151", "027E", "027Z", "0283"):
        shutil.copyfile(repository / "lattices" / f"{tag}.md", publication / "lattices" / f"{tag}.md")
    for name in ("families.yaml", "retired-tags.yaml", "geometric-bibliography.bib"):
        shutil.copyfile(repository / name, publication / name)
    shutil.copytree(repository / "theory", publication / "theory")
    (publication / deflatdb.MANIFEST).parent.mkdir(parents=True)
    shutil.copyfile(repository / deflatdb.MANIFEST, publication / deflatdb.MANIFEST)
    deflatdb.materialize(publication, deflatdb.members(publication, LABEL, FIXTURE, limit=1)[0])
    target = source_root / "_site"
    physical = set(corpus.tags(publication))
    assert site.build(publication, target) == len(physical)
    assert {row["tag"] for row in json.loads((target / "lattices.json").read_text())["rows"]} == physical
    assert {path.stem for path in (target / "tag").glob("*.html")} == physical
