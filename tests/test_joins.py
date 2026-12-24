"""The join of two records that state one Gram tensor."""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from latticedb import certificates, checks, corpus, genus, joins, records
from latticedb.certificates import Certificate
from latticedb.model import Lattice, Yaml

PLANE: list[Yaml] = [[0, 1], [1, 0]]
SWAP: dict[str, Yaml] = {"target": "0002", "name": "Swap", "description": "The exchange of the two basis vectors.", "matrix": [[0, 1], [1, 0]], "scale": 1}
SOURCE = "A. Author, Isotropic vectors of the hyperbolic plane, Theorem 1."


def write(root: Path, tag: str, fields: dict[str, Yaml], prose: str) -> Path:
    path = root / "lattices" / f"{tag}.md"
    path.write_text(records.record_text({"tag": tag, "latex": f"L_{{{tag}}}", "rank": 2, "gram_tensor": PLANE, **fields}, prose))
    return path


@pytest.fixture
def root(tmp_path: Path) -> Path:
    """Two records of the hyperbolic plane, where the later one holds a certified value that a source proves."""
    (tmp_path / "lattices").mkdir()
    (tmp_path / corpus.FAMILIES_FILE).write_text("{}\n")
    (tmp_path / corpus.RETIRED_FILE).write_text("'0009': <0>\n")
    write(tmp_path, "0001", {"name": "U", "aliases": ["H"], "integral": {"parity": "even"}, "references": [{"citation": "First."}]}, "The hyperbolic plane.")
    fields: dict[str, Yaml] = {
        "name": "Second plane",
        "aliases": ["H", "II_{1,1}"],
        "integral": {"parity": "even", "primitive_orbits": {"O": {"constant": 1, "reference": {"citation": SOURCE}}}},
        "morphisms": [SWAP],
        "references": [{"citation": "First."}, {"citation": SOURCE}],
        "families": [],
    }
    lattice = Lattice.model_validate({"tag": "0002", "latex": "L", "rank": 2, "gram_tensor": PLANE, **fields})
    integral = fields["integral"]
    assert isinstance(integral, dict)
    value = genus.certified_value("primitive_orbits", integral["primitive_orbits"], lattice)
    digest = certificates.certification_hash("0002 integral.primitive_orbits", lattice, value)
    write(tmp_path, "0002", {**fields, "certifications": {"integral.primitive_orbits": digest}}, "A second statement.")
    certificates.save(tmp_path, {"0002 integral.primitive_orbits": Certificate(hash=digest, by=SOURCE)})
    return tmp_path


def test_the_earlier_record_takes_every_statement_of_the_later_one(root: Path) -> None:
    (pair,) = joins.run(root)
    assert (pair.kept, pair.retired, pair.name) == ("0001", "0002", "Second plane")
    assert corpus.tags(root) == ("0001",)

    document = corpus.read_card(corpus.card_path(root, "0001"))
    fields = corpus.front_matter(document)
    assert fields["name"] == "U"
    assert fields["aliases"] == ["H", "Second plane", "II_{1,1}"]
    assert fields["integral"] == {"parity": "even", "primitive_orbits": {"O": {"constant": 1, "reference": {"citation": SOURCE}}}}
    assert fields["morphisms"] == [{**SWAP, "target": "0001"}]
    assert fields["references"] == [{"citation": "First."}, {"citation": SOURCE}]
    assert document.content.split("\n\n") == ["The hyperbolic plane.", "A second statement."]


def test_the_certificate_moves_with_its_value_and_its_source(root: Path) -> None:
    (pair,) = joins.run(root)
    (reissued,) = pair.certificates
    held = certificates.load(root)
    assert held == {"0001 integral.primitive_orbits": Certificate(hash=reissued.after, by=SOURCE)}
    assert reissued.before != reissued.after
    loaded = corpus.load(root)
    assert loaded.entries[0].lattice.certifications == {"integral.primitive_orbits": reissued.after}
    assert checks.records.problems(loaded, held) == []


def test_the_retired_tag_leads_to_the_kept_record(root: Path) -> None:
    joins.run(root)
    assert yaml.safe_load((root / corpus.RETIRED_FILE).read_text()) == {
        "0009": "<0>",
        "0002": "Second plane; its Gram tensor is stated by lattice card 0001",
    }
    assert corpus.successors(root) == {"0002": ("Second plane", "0001")}
    assert corpus.next_tag(root) == "000A"
    assert joins.run(root) == ()


def test_a_chain_of_retired_tags_leads_to_the_last_record(root: Path) -> None:
    joins.run(root)
    with (root / corpus.RETIRED_FILE).open("a") as output:
        output.write("'0003': Third plane; its Gram tensor is stated by lattice card 0002\n")
    assert corpus.successors(root)["0003"] == ("Third plane", "0001")


def test_a_retired_tag_whose_record_is_absent_is_a_problem(root: Path) -> None:
    joins.run(root)
    with (root / corpus.RETIRED_FILE).open("a") as output:
        output.write("'0003': Plane; its Gram tensor is stated by lattice card 0008\n")
    found = checks.relations.lattice_problems(corpus.load(root), root)
    assert found == [f"{root / corpus.RETIRED_FILE}: the entry of 0003 names 0008, which is not in the corpus"]


def test_records_that_disagree_do_not_join(root: Path) -> None:
    before = {path.name: path.read_bytes() for path in (root / "lattices").iterdir()}
    write(root, "0001", {"name": "U", "integral": {"parity": "odd"}}, "")
    before["0001.md"] = (root / "lattices" / "0001.md").read_bytes()
    with pytest.raises(AssertionError, match="integral.parity"):
        joins.run(root)
    assert {path.name: path.read_bytes() for path in (root / "lattices").iterdir()} == before


def test_a_value_without_its_certificate_does_not_move(root: Path) -> None:
    certificates.save(root, {})
    with pytest.raises(ValueError, match="contradicts its completed computation certificate"):
        joins.run(root)


def test_a_record_that_names_the_later_tag_is_reported_first(root: Path) -> None:
    write(root, "0003", {"name": "2U", "gram_tensor": [[0, 2], [2, 0]], "related": [{"tag": "0002", "relation": "the same form at scale two"}]}, "")
    with pytest.raises(ValueError, match=r"lattices/0003\.md: name the earlier record of the lattice 0002"):
        joins.run(root)
    assert corpus.holds(root, "0002")
