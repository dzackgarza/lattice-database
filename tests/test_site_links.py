"""The generated site must pass an offline check of its local links."""

from pathlib import Path

import frontmatter
import pytest

from latticedb import site


@pytest.fixture
def link_corpus(tmp_path: Path) -> Path:
    (tmp_path / "families.yaml").write_text("{}\n")
    (tmp_path / "retired-tags.yaml").write_text("{}\n")
    (tmp_path / ".gitignore").write_text("_site/\n")
    (tmp_path / "lattices").mkdir()
    (tmp_path / "theory").mkdir()
    (tmp_path / "lattices" / "0001.md").write_text(
        frontmatter.dumps(frontmatter.Post(
            '[Home](/index.html#collections)\n\n'
            '[Theory](../theory/with%20spaces.html#example)\n\n'
            '## Local heading\n\n[Local](#local-heading)',
            tag="0001", name="A", latex="A",
        ))
    )
    (tmp_path / "theory" / "with spaces.md").write_text(
        frontmatter.dumps(frontmatter.Post(
            "## Example", title="Example", summary="Example", order=1,
        ))
    )
    for order, (slug, headings) in enumerate(
        {
            "lattices": ("Lattices", "Definiteness", "Integral", "Degenerate"),
            "records": ("Not decided", "Declared"),
            "roots": ("Roots", "Root sublattices"),
            "discriminant-forms": ("Unimodular", "Two elementary"),
            "indefinite-lattices": ("Hyperbolic", "Isotropic", "Reflective"),
        }.items(),
        start=2,
    ):
        (tmp_path / "theory" / f"{slug}.md").write_text(
            frontmatter.dumps(frontmatter.Post(
                "\n\n".join(f"## {heading}" for heading in headings),
                title=slug, summary=slug, order=order,
            ))
        )
    return tmp_path


def test_build_accepts_root_relative_and_encoded_links(link_corpus: Path) -> None:
    assert site.build(link_corpus, link_corpus / "_site") == 1
