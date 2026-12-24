"""Source-intake checks for the Nebe--Sloane catalogue and union archive.

These tests exercise archived-source parsing and source-to-card transcription.
They are provenance/importer checks, not mathematical certification.
"""

import gzip
import shutil
from fractions import Fraction
from pathlib import Path

import pytest
from sage_extensions.categories.lattices import Lattices
from sage_extensions.categories.modules.framed.formed.form_modules import FormModules
from sage_extensions.categories.modules.pure.modules import Modules
from sage_extensions.rings import QQ, ZZ

from latticedb import corpus, nebe_sloane, records
from latticedb.model import Lattice, Yaml

REPOSITORY = Path(__file__).resolve().parent.parent.parent


def _declared(name: str, gram_tensor: list[list[int | str]]) -> dict[str, Yaml]:
    return {
        "tag": "0001",
        "name": name,
        "latex": name,
        "aliases": [],
        "gram_tensor": gram_tensor,
        "families": [],
        "related": [],
        "references": [],
    }


def _corpus(directory: Path) -> Path:
    lattices = directory / "lattices"
    lattices.mkdir()
    shutil.copy(REPOSITORY / corpus.FAMILIES_FILE, directory / corpus.FAMILIES_FILE)
    (directory / corpus.RETIRED_FILE).write_text("{}\n")
    record = _declared("I_{1,0}", [[1]]) | {"rank": 1}
    (lattices / "0001.md").write_text(records.record_text(record, ""))
    return directory


def _archive(directory: Path, rows: str) -> Path:
    """A union archive holding the standard-format rows of `rows`."""
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / "union.gz"
    path.write_bytes(gzip.compress(rows.encode("latin-1")))
    return path


@pytest.mark.parametrize(
    ("printed", "value"),
    [
        ("48", 48),
        ("2^18", 262144),
        ("2^13*3^2", 73728),
        ("2^13 * 3^2", 73728),
        ("2^17 3^7 5 7 11 = 110361968640", 110361968640),
        ("737280 = 2^14 * 3^2 * 5", 737280),
        ("29376= 2^6*3^3*17", 29376),
        ("<2 10> <3 4> <5 3> <7 1>", 72576000),
        ("<2, 12>, <3, 4>", 331776),
        ("[ <2, 9>, <3, 1> ]", 1536),
        ("|Aut| = 336 * 24 = 2^7 * 3^2 * 7 = 8064", 8064),
        ("5080320 = 2^8 * 3^4 * 5 * 7^2 */ >;", 5080320),
    ],
)
def test_nebe_sloane_reads_each_printed_form_of_a_group_order(printed: str, value: int) -> None:
    assert nebe_sloane.order(printed) == value


def test_nebe_sloane_refuses_a_group_order_whose_forms_disagree() -> None:
    with pytest.raises(AssertionError, match="do not give one order"):
        nebe_sloane.order("48 = 2^5 * 3")


def test_nebe_sloane_reads_a_determinant_and_a_group_order_from_the_archive(tmp_path: Path) -> None:
    archive = _archive(
        tmp_path,
        "%NAME\nTwoByTwo\n%DIMENSION\n2\n%DETERMINANT\n5\n%MINIMAL_NORM\n2\n%KISSING_NUMBER\n4\n%GROUP_ORDER\n24 = 2^3 * 3\n%GRAM\n2\n2 1\n1 2\n",
    )
    entry = nebe_sloane.archive_entry(archive, "TwoByTwo")
    assert (entry.dimension, entry.determinant, entry.minimal_norm, entry.kissing_number, entry.group_order) == (2, 5, 2, 4, 24)
    declared, _ = nebe_sloane.record(entry, "TwoByTwo", "T", (), ())
    assert declared["determinant"] == 5
    assert declared["definite"] == {"minimum": 2, "kissing_number": 4, "automorphism_group_order": 24}


def test_nebe_sloane_names_a_card_that_disagrees_with_its_archive_row(tmp_path: Path) -> None:
    """The archived-source check has teeth: it reports the card, not only the absence of trouble."""
    root = _corpus(tmp_path)
    source = root / "sources" / "nebe_sloane"
    archive = _archive(
        source,
        "%NAME\nLine\n%DIMENSION\n1\n%DET\n2\n%MINIMAL_NORM\n2\n%KISSING_NUMBER\n2\n%GROUP_ORDER\n12\n%GRAM\n1\n2\n",
    )
    entry = nebe_sloane.archive_entry(archive, "Line")
    declared, prose = nebe_sloane.record(entry, "Line", "L", (), ())
    (source / "Line.json").write_text(entry.model_dump_json() + "\n")
    (root / "lattices" / "0002.md").write_text(records.record_text(declared | {"tag": "0002"}, prose))
    assert nebe_sloane.stored_problems(root, corpus.load(root)) == []
    disagreed = declared | {"tag": "0002", "definite": declared["definite"] | {"automorphism_group_order": 24}}
    (root / "lattices" / "0002.md").write_text(records.record_text(disagreed, prose))
    assert nebe_sloane.stored_problems(root, corpus.load(root)) == [
        f"{source / 'Line.json'}: source-stated fields differ from record 0002"
    ]


def test_nebe_sloane_writes_the_record_of_a_stored_entry_with_its_reference(
    tmp_path: Path,
) -> None:
    root = _corpus(tmp_path)
    source = root / "sources" / "nebe_sloane"
    source.mkdir(parents=True)
    shutil.copy(REPOSITORY / "sources" / "nebe_sloane" / "K12.json", source / "K12.json")
    entry = nebe_sloane.stored(source, "K12")
    declared, prose = nebe_sloane.record(entry, "K12", "K_{12}", ("Coxeter-Todd lattice",), ())
    lattice = Lattice.model_validate(declared | {"tag": "0002"})
    assert (lattice.name, lattice.aliases, lattice.families) == (
        "K12",
        ("K12", "Coxeter-Todd lattice"),
        ("nebe-sloane-catalogue",),
    )
    assert (lattice.rank, lattice.determinant) == (12, 729)
    assert lattice.definite is not None
    assert (lattice.definite.minimum, lattice.definite.kissing_number) == (4, 756)
    assert [reference.url for reference in lattice.references] == ["https://www.math.rwth-aachen.de/~Gabriele.Nebe/LATTICES/K12.html"]
    assert "GRAM" in prose


def test_nebe_sloane_intakes_a_named_entry_from_the_union_archive(
    tmp_path: Path,
) -> None:
    root = _corpus(tmp_path)
    source = root / "sources" / "nebe_sloane"
    source.mkdir(parents=True)
    shutil.copy(REPOSITORY / "sources" / "nebe_sloane" / "union.gz", source / "union.gz")
    entry = nebe_sloane.archive_entry(source / "union.gz", "BGF.2.2112")
    (source / "BGF.2.2112.json").write_text(entry.model_dump_json() + "\n")
    declared, prose = nebe_sloane.record(entry, "BGF.2.2112", r"\mathrm{BGF.2.2112}", (), ())
    authored = declared | {"tag": "0002"}
    (root / "lattices" / "0002.md").write_text(records.record_text(authored, prose))
    lattice = corpus.load(root).entries[1].lattice
    assert (lattice.gram_tensor, lattice.determinant) == (((2, 1), (1, 12)), 23)
    assert lattice.definite is not None
    assert (lattice.definite.minimum, lattice.definite.kissing_number) == (2, 2)
    assert lattice.references[0].url == "https://www.math.rwth-aachen.de/~Gabriele.Nebe/LATTICES/union.gz"
    assert nebe_sloane.stored_problems(root, corpus.load(root)) == []


def test_nebe_sloane_accepts_an_indefinite_entry_without_definite_invariants() -> None:
    entry = nebe_sloane.Entry(
        name="IndefiniteSpecimen",
        title="IndefiniteSpecimen",
        url="https://example.org/IndefiniteSpecimen",
        dimension=2,
        determinant=-5,
        minimal_norm=None,
        kissing_number=None,
        references=(),
        gram_tensor=((2, 1), (1, -2)),
    )
    declared, _ = nebe_sloane.record(entry, "IndefiniteSpecimen", "S", (), ())
    lattice = Lattice.model_validate(declared | {"tag": "0002"})
    assert (lattice.rank, lattice.determinant, lattice.definite) == (2, -5, None)


def test_nebe_sloane_reads_the_full_matrix_of_shimada_86() -> None:
    entry = nebe_sloane.archive_entry(REPOSITORY / "sources" / "nebe_sloane" / "union.gz", "Shimada_86")
    assert (
        entry.dimension,
        entry.determinant,
        entry.minimal_norm,
        entry.kissing_number,
    ) == (86, 196608, 8, 109421928)
    integers = ZZ
    rationals = QQ
    module = integers.free_module(entry.dimension)
    # The values are the rational numbers restricted to the integers, each entry an element of that
    # module (`records.rational_gram`), as `records.derive` states the form of a card.
    values = Modules(rationals).restriction_of_scalars(integers.fraction_field_map())(rationals.regular_module())
    formed = FormModules(integers)(module.bilinear_hom_space(values)(records.rational_gram(entry.gram_tensor)))
    # Inertia needs ordered scalar values, so it is read on the rational extension.
    signature = Lattices(rationals)(entry.gram_tensor).signature_pair()
    assert (int(signature.first()), int(signature.second()), 0) == (86, 0, 0)
    # The owner's determinant is a rational element, not an int: read it the way `records.derive`
    # reads the same value, through its own numerator and denominator.
    determinant = formed.determinant()
    assert Fraction(int(determinant.numerator()), int(determinant.denominator())) == entry.determinant
