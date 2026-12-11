from fractions import Fraction
from pathlib import Path
import time

from latticedb import certificates, corpus, genus, records


def test_definite_genus_mass_certificate(tmp_path: Path) -> None:
    (tmp_path / "lattices").mkdir()
    (tmp_path / "retired-tags.yaml").write_text("{}\n")
    (tmp_path / "families.yaml").write_text("{}\n")
    path = tmp_path / "lattices/0001.md"
    path.write_text(records.record_text({
        "tag": "0001", "name": "Ternary determinant 10", "latex": "L",
        "rank": 3, "gram_tensor": [[1, 0, 0], [0, 1, 0], [0, 0, 10]],
        "definite": {"automorphism_group_order": 999},
    }, ""))
    loaded = corpus.cards(tmp_path, ("0001",))
    held = certificates.load(tmp_path, ("0001",))
    assert "genus_mass" in genus.requests(loaded, held, {}, ("0001",), wanted=("genus_mass",))[0]["fields"]
    genus.certify(tmp_path, loaded, held, ("0001",), time.time() + 45, fields=("genus_mass",))
    entry = corpus.cards(tmp_path, ("0001",)).entries[0].lattice
    assert entry.definite is not None
    assert entry.definite.genus_mass == Fraction(3, 16)
    expected = certificates.certification_hash("0001 definite.genus_mass", entry, "3/16")
    assert certificates.is_certified(
        certificates.load(tmp_path, ("0001",)), "0001 definite.genus_mass",
        entry.certifications["definite.genus_mass"], expected,
    )
    assert entry.definite.automorphism_group_order == 999
    assert "definite.automorphism_group_order" not in entry.certifications
