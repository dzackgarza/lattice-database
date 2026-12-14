"""The publication gate checks the actual generated site, without network I/O."""

import subprocess
from pathlib import Path

import pytest

from latticedb import site


def test_build_checks_generated_nested_pages(tmp_path: Path, capfd: pytest.CaptureFixture[str]) -> None:
    root = tmp_path / "corpus"
    (root / "lattices").mkdir(parents=True)
    (root / "families.yaml").write_text("{}\n")
    (root / "retired-tags.yaml").write_text("{}\n")
    theory = root / "theory"
    theory.mkdir()
    for order, (slug, anchors) in enumerate({
        "lattices": ("lattices", "definiteness", "integral", "degenerate"),
        "records": ("not-decided",),
        "roots": ("roots", "root-sublattices"),
        "discriminant-forms": ("unimodular", "two-elementary"),
        "indefinite-lattices": ("hyperbolic", "isotropic", "reflective"),
    }.items()):
        (theory / f"{slug}.md").write_text(
            f"---\ntitle: {slug}\nsummary: {slug}\norder: {order}\n---\n\n"
            + "\n\n".join(f"## {anchor} {{#{anchor}}}" for anchor in anchors)
        )
    card = root / "lattices" / "0012.md"
    source = '''---
tag: "0012"
name: A2
latex: A_2
---

[Styles](../assets/styles%2Ecss), [catalogue](/tags.html),
[collections](../index.html#collections), [offline](https://example.invalid/).
'''
    card.write_text(source)
    target = tmp_path / "_site"
    (tmp_path / ".gitignore").write_text("_site/\n")
    assert site.build(root, target) == 1
    card.write_text(source + "\n![Missing](missing.png) [Missing page](missing.html) [Missing anchor](#missing-anchor).\n")
    with pytest.raises(subprocess.CalledProcessError):
        site.build(root, target)
    result = capfd.readouterr()
    output = result.out + result.err
    assert "missing.png" in output
    assert "missing.html" in output
    assert "#missing-anchor" in output
    card.write_text(source)
    assert site.build(root, target) == 1


def test_offline_checker_resolves_pdf_and_directory_fragments(tmp_path: Path, capfd: pytest.CaptureFixture[str]) -> None:
    (tmp_path / "catalogue").mkdir()
    (tmp_path / "catalogue" / "index.html").write_text('<h2 id="record">Record</h2>')
    (tmp_path / "paper name.pdf").write_bytes(b"%PDF-1.7\n")
    (tmp_path / "paper.pdf").write_bytes(b"%PDF-1.7\n")
    (tmp_path / "index.html").write_text(
        '<h1 id="home">Home</h1><a href="#home">Home</a>'
        '<a href="paper%20name.pdf#page=3">Encoded PDF</a>'
        '<a href="paper.pdf#page=3">PDF</a>'
        '<a href="/catalogue/#record">Record</a>'
    )
    site.check_links(tmp_path)
    (tmp_path / "paper.pdf").unlink()
    (tmp_path / "catalogue" / "index.html").write_text('<h2 id="other">Other</h2>')
    with pytest.raises(subprocess.CalledProcessError):
        site.check_links(tmp_path)
    result = capfd.readouterr()
    output = result.out + result.err
    assert "paper.pdf" in output
    assert "#record" in output


def test_build_requires_the_checker(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PATH", "")
    with pytest.raises(RuntimeError, match="requires lychee on PATH"):
        site.build(tmp_path, tmp_path / "_site")
