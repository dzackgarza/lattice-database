"""The site that `build` writes from the corpus of this repository.

Validation subtree. The build costs about 35 ms per card on this tree — a card's read, its page's render
(which asks the owner for the quadratic hypersurface zeta factorization, 16 ms of the 35) and the link
check over the page — so the full corpus of 302,504 cards is some four and a half hours, which no
per-test ceiling and no job budget holds (#29: the `built` fixture below ran past the 30-minute ceiling
inside `site.markdown_to_html`). So the module builds a *bounded* corpus: the tags these tests name,
every lattice those cards' morphisms reach, and every lattice an arithmetic-group or lie-group card
names. Every assertion stays an assertion about the site the builder makes; what shrinks is the corpus.
The named cards include E8, U, U ⊕ U(2), Λ_9, Z^10, U(3), U ⊕ ⟨-2⟩ ⊕ E8,
K12, Z^12(2), D12, Λ_23 and T_En. Only the two exercised collection pages are
copied because the builder rejects empty collections.
Fast coverage of the same site logic on fixtures lives in `tests/test_geometric.py` and
`tests/test_catalogue_schemas.py`.
"""

import json
import shutil
from pathlib import Path

import frontmatter
import pytest
from markupsafe import escape

from latticedb import corpus, site

ROOT = Path(__file__).resolve().parent.parent.parent
NAMED = {"0001", "0016", "0036", "0094", "0110", "0120", "0124", "0128", "0150", "0151", "0233", "029J"}
DIRECTORIES = ("theory", "arithmetic-groups", "lie-groups", "geometric-objects", "geometric-families", "graphs", "lattice-families")
PAGES = ("even-unimodular.md", "root-lattices.md")
FILES = (corpus.FAMILIES_FILE, "geometric-bibliography.bib")


def _bounded_tags() -> set[str]:
    """The cards the bounded corpus holds: the named ones, what their morphisms reach, and the group cards' lattices."""
    tags = {tag for tag in NAMED if corpus.holds(ROOT, tag)}
    for directory in ("arithmetic-groups", "lie-groups"):
        for card in (ROOT / directory).glob("*.md"):
            named = frontmatter.load(str(card)).metadata.get("lattice")
            if isinstance(named, str) and corpus.holds(ROOT, named):
                tags.add(named)
    pending = list(tags)
    while pending:
        metadata = corpus.read_card(corpus.card_path(ROOT, pending.pop())).metadata
        for morphism in metadata.get("morphisms") or ():
            target = morphism.get("target")
            if isinstance(target, str) and target not in tags and corpus.holds(ROOT, target):
                tags.add(target)
                pending.append(target)
    return tags


@pytest.fixture(scope="module")
def root(tmp_path_factory: pytest.TempPathFactory, postgresql_noproc):
    """A corpus holding the cards this module's assertions need, and the parts of the tree they link to.

    A family of sums names every one of its members, so the bounded corpus holds the members it needs as cards.
    """
    directory = tmp_path_factory.mktemp("corpus")
    from pytest_postgresql.janitor import DatabaseJanitor
    import psycopg
    from latticedb.store import documents
    from latticedb.store.snapshot import Snapshot

    tags = sorted(_bounded_tags())
    with psycopg.connect() as source:
        snapshot = Snapshot(source, ROOT)
        groups = documents.group_values(source, tags)
        members = snapshot.entries(tags)
        retired = list(source.execute("SELECT tag,reason,replaced_by FROM retired WHERE replaced_by = ANY(%s)", [tags]))
    for name in FILES:
        shutil.copy(ROOT / name, directory / name)
    (directory / "pages").mkdir()
    for name in PAGES:
        shutil.copy(ROOT / "pages" / name, directory / "pages" / name)
    for name in DIRECTORIES:
        shutil.copytree(ROOT / name, directory / name)
    for sums in corpus.sum_families(ROOT):
        (directory / "lattice-families" / f"{sums.record.slug}.md").unlink()
    server = postgresql_noproc
    config = dict(user=server.user, password=server.password, host=server.host, port=server.port, dbname=server.dbname + "_pages")
    with DatabaseJanitor(**config), pytest.MonkeyPatch.context() as patch:
        with psycopg.connect(**config) as destination:
            documents.create(destination)
            destination.cursor().executemany("INSERT INTO retired VALUES (%s,%s,%s)", retired)
            for entry in members:
                fields = corpus.front_matter(corpus.read_card(entry.path))
                documents.add(destination, fields, entry.prose)
                changes = {f"arithmetic-group.{slug}.{key}": value for slug, values in groups.items() for key, value in values.items()
                           if f"arithmetic-group.{slug}.{key}" in fields.get("certifications", {})}
                documents.change(destination, fields, fields, fields.get("certifications"), "fixture", changes)
        for key, value in config.items():
            patch.setenv("PGDATABASE" if key == "dbname" else "PG" + key.upper(), str(value or ""))
        yield directory


@pytest.fixture(scope="module")
def loaded(root: Path) -> corpus.Corpus:
    return corpus.load(root)


@pytest.fixture(scope="module")
def built(root: Path, tmp_path_factory: pytest.TempPathFactory) -> Path:
    target = tmp_path_factory.mktemp("site") / "_site"
    site.build(root, target)
    return target


@pytest.fixture(scope="module")
def rows(built: Path) -> dict[str, site.Row]:
    return {row["tag"]: row for row in json.loads((built / "lattices.json").read_text())["rows"]}


def sections(built: Path, tag: str) -> set[str]:
    """The sections of the page of a lattice that come from the blocks of its record."""
    html = (built / "tag" / f"{tag}.html").read_text()
    return {block for block in ("integral", "definite", "indefinite", "hyperbolic") if f'<h2 id="{block}">' in html}


def test_the_database_has_one_row_for_each_record_and_a_page_for_each_record_and_joined_tag(
    built: Path, rows: dict[str, site.Row], loaded: corpus.Corpus
) -> None:
    tags = {entry.lattice.tag for entry in loaded.entries}
    joined = {tag for tag, entry in loaded.retired.items() if entry.rpartition(corpus.STATED_BY)[2] in tags}
    assert set(rows) == tags
    assert {path.stem for path in (built / "tag").glob("*.html")} == tags | joined


def test_the_page_of_a_joined_tag_links_the_record_that_states_its_lattice(built: Path) -> None:
    """The tag 3EQ4 was a second record of <1>, whose record is 0001."""
    html = (built / "tag" / "3EQ4.html").read_text()
    assert '<a href="../tag/0001.html">' in html
    assert "watson 1:1" in html


def test_the_row_of_e8_states_its_invariants(rows: dict[str, site.Row]) -> None:
    e8 = rows["0094"]
    assert e8["rank"] == 8
    assert e8["signature"] == "(8, 0)"
    assert e8["determinant"] == "1"
    assert e8["definiteness"] == "positive definite"
    assert e8["properties"] == ["integral", "even", "root lattice"]
    assert e8["discriminant_group"] == "0"
    assert e8["kissing_number"] == 240
    assert e8["automorphism_group_order"] == "696729600"
    assert e8["root_system"] == "E8"


def test_a_page_has_a_section_exactly_for_each_block_of_its_record(built: Path) -> None:
    assert sections(built, "0094") == {"integral", "definite"}
    assert sections(built, "0233") == {"integral", "indefinite", "hyperbolic"}


def test_the_page_of_a_lattice_shows_the_components_of_its_gram_tensor(
    built: Path,
) -> None:
    html = (built / "tag" / "0094.html").read_text()
    assert "[[2,0,-1,0,0,0,0,0]," in html.replace(" ", "")


def test_a_collection_page_links_exactly_the_lattices_that_satisfy_its_conditions(built: Path, rows: dict[str, site.Row], loaded: corpus.Corpus) -> None:
    html = (built / "collection" / "even-unimodular.html").read_text()
    lattices = [entry.lattice for entry in loaded.entries]
    members = {lattice.tag for lattice in lattices if "even-unimodular" in lattice.families}
    assert members
    assert {tag for tag in rows if f'href="../tag/{tag}.html"' in html} == members


def test_the_root_lattice_collection_lists_the_lattices_that_their_roots_generate(
    built: Path,
) -> None:
    html = (built / "collection" / "root-lattices.html").read_text()
    e8, z10, u_plus_negative_e8 = "0094", "0120", "0128"
    k12, u, u_plus_doubled_u, u_plus_doubled_e8 = "0150", "0016", "0036", "0124"
    listed = {
        tag
        for tag in (
            e8,
            z10,
            u_plus_negative_e8,
            k12,
            u,
            u_plus_doubled_u,
            u_plus_doubled_e8,
        )
        if f'href="../tag/{tag}.html"' in html
    }
    assert listed == {e8, z10, u_plus_negative_e8}


def test_the_page_of_a_root_lattice_states_norms_of_roots_that_generate_it(
    built: Path,
) -> None:
    assert r"S = \{2\}" in (built / "tag" / "0094.html").read_text()
    assert r"S = \{1\}" in (built / "tag" / "0120.html").read_text()
    assert r"S = \{-2, 2\}" in (built / "tag" / "0128.html").read_text()
    assert r"\(S = " not in (built / "tag" / "0016.html").read_text()


def test_rows_render_only_stored_root_type_and_root_span_data(
    rows: dict[str, site.Row],
) -> None:
    """Φ(Z^10) has type B10 with short roots of norm 1; B10(1/2) is Z^10.
    Λ_9's Φ is D8(2) ⊕ A1(4), with A1(4) the rank-one lattice ⟨8⟩.
    R(U) is ⟨2⟩ ⊕ ⟨−2⟩, represented by twists of the record ⟨1⟩ = 0001."""
    e8 = rows["0094"]
    assert (e8["phi_type"], e8["root_span"]) == ("E8", "E8")

    i10 = rows["0120"]
    assert (i10["root_system"], i10["phi_type"], i10["root_span"]) == (
        "D10",
        "B10",
        "B10(1/2)",
    )

    laminated_9 = rows["0110"]
    assert (
        laminated_9["root_system"],
        laminated_9["phi_type"],
        laminated_9["root_span"],
    ) == ("", "D8 A1", "D8(2) + A1(4)")
    assert rows["0016"]["root_span"] == "<1>(2) + <1>(-2)"
    assert (rows["0151"]["phi_type"], rows["0151"]["root_span"]) == ("D12", "D12")
    assert rows["0150"]["root_span"] == "0"


def test_the_page_of_a_lattice_writes_its_roots_in_the_basis_of_the_record(
    built: Path,
) -> None:
    """E8 uses its simple-root basis. The roots e_1 + e_2 and e_1 - e_2 of U
    generate a sublattice isometric to ⟨2⟩ ⊕ ⟨−2⟩."""
    e8 = (built / "tag" / "0094.html").read_text()
    for index in range(1, 9):
        assert rf"<td>\(\alpha_{{{index}}}\)</td>" in e8
        assert rf"<td>\(e_{{{index}}}\)</td>" in e8
    u = (built / "tag" / "0016.html").read_text()
    assert r"\(e_{1} + e_{2}\)" in u
    assert r"\(e_{1} - e_{2}\)" in u
    assert 'href="../tag/0001.html"' in u
    assert r"\langle 2 \rangle" in u
    assert r"\langle -2 \rangle" in u


def test_the_fields_page_defines_every_property_of_the_database(built: Path, loaded: corpus.Corpus) -> None:
    html = (built / "fields.html").read_text()
    labels = {label for entry in loaded.entries for label in site.properties(entry.lattice)}
    assert labels
    for label in labels:
        page, anchor, _ = site.PROPERTY_MEANINGS["p-elementary" if label.endswith("-elementary") else label]
        name = "p-elementary" if label.endswith("-elementary") else label
        assert f'<th scope="row"><a class="theory-link" href="./theory/{page}.html#{anchor}">{name}</a></th>' in html


def test_the_fields_page_lists_every_family_with_its_meaning_and_its_number_of_lattices(
    built: Path,
    loaded: corpus.Corpus,
) -> None:
    html = (built / "fields.html").read_text()
    assert loaded.families
    for family, meaning in loaded.families.items():
        count = sum(family in entry.lattice.families for entry in loaded.entries)
        assert f'<th scope="row"><code>{family}</code></th>' in html
        assert f'href="./database.html?family={family}">{count}</a>' in html
        assert escape(meaning.split("$")[0].split("`")[0].strip()) in html


def test_the_fields_page_documents_every_field_of_a_record(built: Path) -> None:
    html = (built / "fields.html").read_text()
    for _, _, model in site.fields():
        for field in model.model_fields:
            assert f"<code>{field}</code>" in html


def test_each_stored_morphism_is_rendered_on_its_source_and_backlinked_from_its_target(
    built: Path,
    loaded: corpus.Corpus,
) -> None:
    entries = loaded.entries
    stored = [(entry.lattice, morphism) for entry in entries for morphism in entry.lattice.morphisms]
    assert stored
    for source, morphism in stored:
        source_html = (built / "tag" / f"{source.tag}.html").read_text()
        target_html = (built / "tag" / f"{morphism.target}.html").read_text()
        assert str(site.inline_markup(morphism.name)) in source_html
        assert f'href="../tag/{source.tag}.html#morphisms"' in target_html


def test_a_source_lattice_page_draws_the_lines_of_its_morphism_matrices(
    built: Path,
) -> None:
    html = (built / "tag" / "0128.html").read_text()
    assert r"\begin{array}{rr|rrrrrrrr}" in html
    assert html.count(r"\hline") == 4


def test_the_theory_index_links_each_theory_page_and_a_lattice_page_links_the_theory_it_uses(
    built: Path,
) -> None:
    slugs = {path.stem for path in (ROOT / "theory").glob("*.md")}
    assert {path.stem for path in (built / "theory").glob("*.html")} == slugs
    index = (built / "theory.html").read_text()
    assert all(f'href="./theory/{slug}.html"' in index for slug in slugs)
    e8 = (built / "tag" / "0094.html").read_text()
    assert 'href="../theory/roots.html#roots"' in e8
    assert 'href="../theory/definite-lattices.html#theta-series"' in e8


def test_real_orthogonal_groups_are_first_class_cards_with_lattice_backlinks(built: Path, rows: dict[str, site.Row]) -> None:
    """The lattice reaches its ambient real group through its arithmetic-group card.
    O(p, q) attaches to the signature rather than a lattice named for the group."""
    html = (built / "lie-groups.html").read_text()
    signatures = {
        (min(row["n_plus"], row["n_minus"]), max(row["n_plus"], row["n_minus"]))
        for row in rows.values()
        if row["n_plus"] is not None and row["n_minus"] is not None and row["rank"] is not None and row["n_plus"] + row["n_minus"] == row["rank"]
    }
    assert signatures
    for p, q in signatures:
        slug = f"o-{p}-{q}"
        assert (built / "lie-group" / f"{slug}.html").exists()
        assert f'href="./lie-group/{slug}.html"' in html

    lattice_html = (built / "tag" / "029J.html").read_text()
    assert 'href="../lie-group/o-2-10.html"' in lattice_html
    assert 'href="../arithmetic-group/o-t-en.html"' in lattice_html
    arithmetic_html = (built / "arithmetic-group" / "gamma-en-2.html").read_text()
    assert 'href="../tag/029J.html"' in arithmetic_html
    assert 'href="../lie-group/o-2-10.html"' in arithmetic_html
    assert "I_{" not in html
