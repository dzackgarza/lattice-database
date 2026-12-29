"""Preserve the declarations of the imported card format across schema changes."""

import examples
from latticedb import corpus
from pathlib import Path

import frontmatter

from latticedb import legacy_morphisms

REPOSITORY = Path(__file__).resolve().parent.parent
PINNED = REPOSITORY / "tests" / "fixtures" / "imported-revision-287b70c9791a898e35a9400fd57b276ef599812d"


def test_imported_implicit_scales_become_explicit_without_changing_scaled_maps(empty_database, tmp_path: Path) -> None:
    (tmp_path / "lattices").mkdir()
    path = tmp_path / "lattices" / "0002.md"
    examples.put((PINNED / "lattices" / "0002.md").read_text())
    original = corpus.read_card(path).metadata["morphisms"]
    assert "scale" not in original[0]
    scaled = [morphism for morphism in original if morphism.get("scale") == 2]
    assert scaled
    document = corpus.read_card(path)
    document.metadata["morphisms"].append({"target": "0011", "name": "Authored after import", "matrix": [[1], [0]]})
    examples.put(frontmatter.dumps(document))
    legacy_morphisms.restore(tmp_path, PINNED)
    migrated = corpus.read_card(path).metadata["morphisms"]
    assert migrated[0]["scale"] == 1
    assert [morphism for morphism in migrated if morphism.get("scale") == 2] == scaled
    assert "scale" not in migrated[-1]
    assert legacy_morphisms.restore(tmp_path, PINNED) == ()
