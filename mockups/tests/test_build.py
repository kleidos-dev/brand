# SPDX-FileCopyrightText: 2026 José M. Requena Plens
# SPDX-License-Identifier: MIT
"""The builder: only what changed is written again, and the static check sees every drift."""

from __future__ import annotations

import json
import shutil
from pathlib import Path
from typing import Any

import build
import pytest

import library


def two_pages(tree: Path, edit_library: Any) -> dict[str, Any]:
    """Give the tree a second area page, a variant that shows the first scene alone."""

    def add(data: dict[str, Any]) -> None:
        data["pages"].append(
            {
                "kind": "area",
                "area": "06-popups",
                "class": "stick",
                "lang": "en",
                "variant": "first-card",
                "scenes": ["confirm-destructive-first"],
            }
        )

    result: dict[str, Any] = edit_library(tree, add)
    return result


def test_the_committed_library_is_what_its_sources_give() -> None:
    assert build.static_findings(library.ROOT) == []


def test_nothing_current_is_written_again(tree: Path, fake_browser: Any) -> None:
    fake_browser.drawn.clear()
    assert build.build(tree, browser_factory=fake_browser) == []
    assert fake_browser.drawn == []


def test_only_the_pages_a_change_reaches_are_written(
    tree: Path, edit_library: Any, fake_browser: Any
) -> None:
    two_pages(tree, edit_library)
    written = build.build(tree, browser_factory=fake_browser)
    assert [path.name for path in written] == ["kleidos-ui-06-popups-stick-first-card-en.svg"]
    assert build.build(tree, browser_factory=fake_browser) == []

    def reword(data: dict[str, Any]) -> None:
        data["scenes"][1]["note"]["en"] = "Second card: a two-second hold of A wipes."

    edit_library(tree, reword)
    written = build.build(tree, browser_factory=fake_browser)
    assert [path.name for path in written] == ["kleidos-ui-06-popups-stick-en.svg"]
    assert build.static_findings(tree) == []


def test_new_pixels_in_a_capture_rewrite_the_pages_that_show_it(
    tree: Path, edit_library: Any, fake_browser: Any
) -> None:
    from PIL import Image

    two_pages(tree, edit_library)
    build.build(tree, browser_factory=fake_browser)
    capture = tree / "captures/stick/06-popups/confirm-destructive-first-en.png"
    with Image.open(capture) as opened:
        changed = opened.convert("RGB")
    changed.putpixel((0, 0), (255, 255, 255))
    changed.save(capture)
    written = {path.name for path in build.build(tree, browser_factory=fake_browser)}
    assert written == {
        "kleidos-ui-06-popups-stick-en.svg",
        "kleidos-ui-06-popups-stick-first-card-en.svg",
    }
    assert build.static_findings(tree) == []  # and the capture got its record back


def own_brand_tools(tree: Path) -> Path:
    """Replace the tree's link to brand's tools with a copy a test may change; return the copy."""
    tools = tree.parent / "tools"
    real = tools.resolve()
    tools.unlink()
    shutil.copytree(real, tools, ignore=shutil.ignore_patterns("__pycache__"))
    return tools


@pytest.mark.parametrize(
    "module", ["boards.py", "tokens.py", "xmlsafe.py", "png.py", "__init__.py", "kicad.py"]
)
def test_a_change_to_any_module_of_brands_package_rewrites_every_page(
    tree: Path, fake_browser: Any, module: str
) -> None:
    path = own_brand_tools(tree) / "kleidos_brand" / module
    path.write_text(path.read_text(encoding="utf-8") + "\n# changed\n", encoding="utf-8")
    assert any("stale" in line for line in build.static_findings(tree))
    written = {path.name for path in build.build(tree, browser_factory=fake_browser)}
    assert written == {"kleidos-ui-06-popups-stick-en.svg", "kleidos-ui-cover-stick-en.svg"}
    assert build.static_findings(tree) == []


def test_a_change_to_the_builder_rewrites_every_page(tree: Path, fake_browser: Any) -> None:
    path = tree / "tools/build.py"
    path.write_text(path.read_text(encoding="utf-8") + "\n# changed\n", encoding="utf-8")
    written = {path.name for path in build.build(tree, browser_factory=fake_browser)}
    assert written == {"kleidos-ui-06-popups-stick-en.svg", "kleidos-ui-cover-stick-en.svg"}


def test_a_page_its_sources_no_longer_give_is_written_again(
    tree: Path, fake_browser: Any, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Whatever the static check finds composed otherwise, the builder writes, digest or not."""
    composed = build.svg_of

    def drifted(root: Path, data: dict[str, Any], job: build.Job) -> str:
        return composed(root, data, job).replace("</svg>", "<!-- drawn otherwise --></svg>")

    monkeypatch.setattr(build, "svg_of", drifted)
    found = build.static_findings(tree)
    assert any("not what its sources give" in line for line in found), found
    written = {path.name for path in build.build(tree, browser_factory=fake_browser)}
    assert written == {"kleidos-ui-06-popups-stick-en.svg", "kleidos-ui-cover-stick-en.svg"}
    assert build.static_findings(tree) == []


AREA_PAGE = "svg/06-popups/kleidos-ui-06-popups-stick-en.svg"


def edit_record(tree: Path, change: Any) -> None:
    """Change the area page's entry of the tree's ``exports.json`` in place."""
    path = tree / "exports.json"
    saved = json.loads(path.read_text(encoding="utf-8"))
    change(saved["pages"][AREA_PAGE])
    path.write_text(json.dumps(saved, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


@pytest.mark.parametrize("kind", ["png", "webp"])
def test_a_page_missing_a_file_and_its_record_is_drawn_again(
    tree: Path, fake_browser: Any, kind: str
) -> None:
    """A file gone with its digest in the record is no file that matches it."""
    picture = tree / AREA_PAGE.replace("svg", kind)
    picture.unlink()
    edit_record(tree, lambda entry: entry.pop(kind))
    found = build.static_findings(tree)
    assert any(line.startswith(f"{kind}/06-popups/") and "missing" in line for line in found), found
    written = {path.name for path in build.build(tree, browser_factory=fake_browser)}
    assert written == {"kleidos-ui-06-popups-stick-en.svg"}
    assert picture.is_file()
    assert build.static_findings(tree) == []


def test_a_record_not_drawn_from_its_svg_is_drawn_again(tree: Path, fake_browser: Any) -> None:
    edit_record(tree, lambda entry: entry.update(drawn_from="0" * 64))
    found = build.static_findings(tree)
    assert any("was not drawn from the committed SVG" in line for line in found), found
    written = {path.name for path in build.build(tree, browser_factory=fake_browser)}
    assert written == {"kleidos-ui-06-popups-stick-en.svg"}
    assert build.static_findings(tree) == []


def test_a_picture_of_another_size_differs_in_the_exact_check(
    tree: Path, fake_browser: Any
) -> None:
    from PIL import Image

    name = AREA_PAGE.replace("svg", "png")  # drawn by the fake browser, which draws it again

    def of_the_page() -> list[str]:
        found = build.drawn_findings(tree, browser_factory=fake_browser)
        return [line for line in found if line.startswith(f"{name}:")]

    assert of_the_page() == []
    picture = tree / name
    with Image.open(picture) as opened:
        opened.resize((opened.width // 2, opened.height // 2)).save(picture)
    assert of_the_page() == [f"{name}: differs from its SVG drawn again"]


def test_a_page_no_longer_listed_is_removed(
    tree: Path, edit_library: Any, fake_browser: Any
) -> None:
    two_pages(tree, edit_library)
    build.build(tree, browser_factory=fake_browser)
    edit_library(tree, lambda data: data["pages"].pop())
    build.build(tree, browser_factory=fake_browser)
    assert not list((tree / "svg").rglob("*first-card*"))
    assert not list((tree / "png").rglob("*first-card*"))


def test_a_library_that_breaks_a_rule_writes_nothing(
    tree: Path, edit_library: Any, fake_browser: Any
) -> None:
    edit_library(tree, lambda data: data["scenes"][0].update(actions=[]))
    before = (tree / "exports.json").read_bytes()
    with pytest.raises(ValueError, match="no input legend"):
        build.build(tree, browser_factory=fake_browser)
    assert (tree / "exports.json").read_bytes() == before


@pytest.mark.parametrize(
    ("plant", "expected"),
    [
        (
            lambda tree, edit: edit(
                tree, lambda d: d["scenes"][0]["note"].update(en="A new note.")
            ),
            "stale",
        ),
        (
            lambda tree, _: (tree / "svg/06-popups/kleidos-ui-06-popups-stick-en.svg").write_text(
                (tree / "svg/06-popups/kleidos-ui-06-popups-stick-en.svg")
                .read_text(encoding="utf-8")
                .replace("#00d2ff", "#00708c"),
                encoding="utf-8",
            ),
            "not the recorded file",
        ),
        (
            lambda tree, _: (tree / "png/06-popups/stray.png").write_bytes(b"\x89PNG"),
            "no page of library.json",
        ),
        (
            lambda tree, _: (tree / "captures/stick/06-popups/orphan-en.png").write_bytes(
                (tree / "captures/stick/06-popups/confirm-destructive-first-en.png").read_bytes()
            ),
            "no scene of library.json lists this capture",
        ),
        (
            lambda tree, _: (tree / "README.md").write_text(
                (tree / "README.md").read_text(encoding="utf-8").replace("| area |", "| page |"),
                encoding="utf-8",
            ),
            "its index is not current",
        ),
        (
            lambda tree, _: (tree / "exports.json").write_text(
                json.dumps({"pages": {}, "captures": {}}), encoding="utf-8"
            ),
            "not built",
        ),
    ],
)
def test_the_static_check_sees_every_drift(
    tree: Path, edit_library: Any, plant: Any, expected: str
) -> None:
    plant(tree, edit_library)
    found = build.static_findings(tree)
    assert any(expected in line for line in found), found


def test_a_capture_without_its_record_is_found_and_stamped_again(
    tree: Path, fake_browser: Any
) -> None:
    from kleidos_brand import meta

    capture = tree / "captures/stick/06-popups/confirm-destructive-final-en.png"
    capture.write_bytes(meta.png_bare(capture.read_bytes()))
    assert any("its metadata is not its record's" in line for line in build.static_findings(tree))
    build.build(tree, browser_factory=fake_browser)
    assert build.static_findings(tree) == []


def test_the_command_line(
    tree: Path, capsys: pytest.CaptureFixture[str], edit_library: Any
) -> None:
    assert build.main(["--check", "--static", "--root", str(tree)]) == 0
    assert "every page is what its sources give" in capsys.readouterr().out
    edit_library(tree, lambda d: d["scenes"][0].update(actions=[]))
    assert build.main(["--check", "--static", "--root", str(tree)]) == 1
    assert build.main(["--root", str(tree)]) == 1
