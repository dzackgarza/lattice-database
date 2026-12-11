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
