"""The publication gate checks the actual generated site, without network I/O."""

import shutil
import subprocess
from pathlib import Path

import pytest

from latticedb import publish, site


def _corpus(root: Path) -> None:
    """A corpus without cards, whose theory pages hold the anchors that every page links to."""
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
        "morphisms": ("morphisms",),
    }.items()):
        (theory / f"{slug}.md").write_text(
            f"---\ntitle: {slug}\nsummary: {slug}\norder: {order}\n---\n\n"
            + "\n\n".join(f"## {anchor} {{#{anchor}}}" for anchor in anchors)
        )


def test_build_checks_generated_nested_pages(tmp_path: Path, capfd: pytest.CaptureFixture[str]) -> None:
    root = tmp_path / "corpus"
    _corpus(root)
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


def test_the_parts_of_the_site_together_are_the_site(tmp_path: Path) -> None:
    """Three cards in two shards, with a morphism and a relation from one shard to the other."""
    root = tmp_path / "corpus"
    _corpus(root)
    cards = {
        "0011": "latex: A_1\ngram_tensor:\n- [2]\n",
        "0012": "latex: A_2\ngram_tensor:\n- [2, -1]\n- [-1, 2]\n",
        "0013": "latex: A_1\ngram_tensor:\n- [2]\nrelated:\n- tag: '0011'\n  relation: isometric\n"
        "morphisms:\n- target: '0012'\n  name: first root\n  matrix:\n  - [1, 0]\n",
    }
    for tag, record in cards.items():
        (root / "lattices" / f"{tag}.md").write_text(f"---\ntag: '{tag}'\nname: L{tag}\n{record}---\n\nThe *lattice* $L$.\n")
    whole, joined = tmp_path / "whole", tmp_path / "joined"
    assert site.build(root, whole) == 3
    publish.graphs(joined, root=root)
    for shard in ("1/2", "2/2"):
        publish.cards(shard, tmp_path / "part", root=root, scratch=tmp_path / "scratch")
        shutil.copytree(tmp_path / "part", joined, dirs_exist_ok=True)
        shutil.rmtree(tmp_path / "part")
        shutil.rmtree(tmp_path / "scratch")
    publish.assemble(joined, root=root)
    pages = {path.relative_to(whole): path.read_bytes() for path in whole.rglob("*") if path.is_file()}
    assert pages == {path.relative_to(joined): path.read_bytes() for path in joined.rglob("*") if path.is_file()}
    assert b"first root" in pages[Path("tag/0012.html")]


def test_a_push_checks_the_changed_cards_and_the_targets_of_their_morphisms(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capfd: pytest.CaptureFixture[str]
) -> None:
    root = tmp_path / "corpus"
    _corpus(root)
    monkeypatch.setattr(publish, "REPRESENTATIVES", ())
    cards = {
        "0011": "latex: A_1\n",
        "0012": "latex: A_2\ngram_tensor:\n- [2, -1]\n- [-1, 2]\n",
        "0013": "latex: A_1\ngram_tensor:\n- [2]\nmorphisms:\n- target: '0012'\n  name: first root\n  matrix:\n  - [1, 0]\n",
    }
    for tag, record in cards.items():
        (root / "lattices" / f"{tag}.md").write_text(f"---\ntag: '{tag}'\nname: L{tag}\n{record}---\n\nThe lattice $L$.\n")
    changed = tmp_path / "changed.txt"
    changed.write_text("lattices/0013.md\n")
    publish.check(changed=changed, root=root, scratch=tmp_path / "good")
    assert (tmp_path / "good" / "own-pages.txt").read_text() == "tag/0012.html\ntag/0013.html\n"
    with (root / "lattices" / "0013.md").open("a") as card:
        card.write("\n[Missing](missing.html)\n")
    with pytest.raises(subprocess.CalledProcessError):
        publish.check(changed=changed, root=root, scratch=tmp_path / "bad")
    result = capfd.readouterr()
    assert "missing.html" in result.out + result.err
