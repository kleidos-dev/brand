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
def test_a_picture_missing_on_disk_is_drawn_again_and_no_page_written(
    tree: Path, fake_browser: Any, kind: str
) -> None:
    """The PNG and WebP are built, never committed: one gone is drawn, its SVG left alone."""
    picture = tree / AREA_PAGE.replace("svg", kind)
    picture.unlink()
    assert build.static_findings(tree) == []
    fake_browser.drawn.clear()
    assert build.build(tree, browser_factory=fake_browser) == []
    assert fake_browser.drawn == ["kleidos-ui-06-popups-stick-en"]
    assert picture.is_file()
    fake_browser.drawn.clear()
    assert build.build(tree, browser_factory=fake_browser) == []
    assert fake_browser.drawn == []


def test_without_pictures_the_builder_draws_none(tree: Path, fake_browser: Any) -> None:
    for kind in ("png", "webp"):
        shutil.rmtree(tree / kind)
    assert build.build(tree, browser_factory=fake_browser, rasters=False) == []
    assert fake_browser.drawn == []
    assert not (tree / "png").exists()


def test_a_record_that_says_nothing_of_the_picture_is_drawn_again(
    tree: Path, fake_browser: Any
) -> None:
    edit_record(tree, lambda entry: entry.pop("likeness"))
    found = build.static_findings(tree)
    assert any("says nothing of its picture" in line for line in found), found
    written = {path.name for path in build.build(tree, browser_factory=fake_browser)}
    assert written == {"kleidos-ui-06-popups-stick-en.svg"}
    assert build.static_findings(tree) == []


def test_a_record_not_drawn_from_its_svg_is_drawn_again(tree: Path, fake_browser: Any) -> None:
    edit_record(tree, lambda entry: entry.update(drawn_from="0" * 64))
    found = build.static_findings(tree)
    assert any("was not drawn from the committed SVG" in line for line in found), found
    written = {path.name for path in build.build(tree, browser_factory=fake_browser)}
    assert written == {"kleidos-ui-06-popups-stick-en.svg"}
    assert build.static_findings(tree) == []


def of_the_page(found: list[str]) -> list[str]:
    return [line for line in found if line.startswith(f"{AREA_PAGE}:")]


def test_the_exact_check_compares_a_drawing_with_its_record(tree: Path, fake_browser: Any) -> None:
    assert of_the_page(build.drawn_findings(tree, browser_factory=fake_browser)) == []
    edit_record(tree, lambda entry: entry["likeness"].update(pixels="0" * 64))
    assert of_the_page(build.drawn_findings(tree, browser_factory=fake_browser)) == [
        f"{AREA_PAGE}: differs from its SVG drawn again"
    ]
    # Under another browser the same thumbnail passes: only gross drift fails.
    assert of_the_page(build.drawn_findings(tree, True, browser_factory=fake_browser)) == []


def test_a_drawing_of_another_size_or_far_from_its_thumbnail_fails_even_tolerant(
    tree: Path, fake_browser: Any
) -> None:
    edit_record(tree, lambda entry: entry["likeness"].update(size=[1, 1]))
    [line] = of_the_page(build.drawn_findings(tree, True, browser_factory=fake_browser))
    assert "recorded [1, 1]" in line
    white = (bytes([255]) * 32 * 32).hex()
    edit_record(
        tree,
        lambda entry: entry["likeness"].update(size=[2560, 1600], pixels="0" * 64, thumbnail=white),
    )
    [line] = of_the_page(build.drawn_findings(tree, True, browser_factory=fake_browser))
    assert "drifts from its record" in line


def test_one_cell_far_from_its_thumbnail_fails_even_tolerant(tree: Path, fake_browser: Any) -> None:
    """A part of a page gone moves one cell of its thumbnail by tens and the mean by a fraction:
    the tolerant check is held to the cell, so a missing block of a legend fails."""
    [entry] = [json.loads((tree / "exports.json").read_text(encoding="utf-8"))["pages"][AREA_PAGE]]
    thumbnail = bytearray(bytes.fromhex(entry["likeness"]["thumbnail"]))
    for shift, fails in ((build.TOLERANCE, False), (build.TOLERANCE + 12, True)):
        moved = bytearray(thumbnail)
        moved[500] = min(255, moved[500] + shift)
        edit_record(
            tree,
            lambda entry, moved=moved: entry["likeness"].update(
                pixels="0" * 64, thumbnail=bytes(moved).hex()
            ),
        )
        found = of_the_page(build.drawn_findings(tree, True, browser_factory=fake_browser))
        assert bool(found) is fails, found
        if fails:
            assert found == [f"{AREA_PAGE}: drifts from its record (a cell {shift} apart)"]


def test_a_picture_drawn_for_a_kept_page_is_held_to_its_record(
    tree: Path, fake_browser: Any, capsys: pytest.CaptureFixture[str]
) -> None:
    """A page kept as committed whose picture is drawn again on this machine is compared with
    what its record says of it, and a drift is said, though the picture stays on disk."""
    (tree / AREA_PAGE.replace("svg", "png")).unlink()
    white = (bytes([255]) * 32 * 32).hex()
    edit_record(tree, lambda entry: entry["likeness"].update(pixels="0" * 64, thumbnail=white))
    assert build.build(tree, browser_factory=fake_browser) == []
    err = capsys.readouterr().err
    assert f"build: warning: {AREA_PAGE.replace('svg', 'png')}: drifts from its record" in err


def test_the_raster_run_draws_every_page_and_writes_no_record(
    tree: Path, fake_browser: Any
) -> None:
    for kind in ("png", "webp"):
        shutil.rmtree(tree / kind)
    before = (tree / "exports.json").read_bytes()
    drawn, found = build.draw_rasters(tree, browser_factory=fake_browser)
    assert found == []
    assert {path.name for path in drawn} == {
        "kleidos-ui-06-popups-stick-en.png",
        "kleidos-ui-cover-stick-en.png",
    }
    assert all((tree / path).is_file() for path in drawn)
    assert all((tree / path.parent.as_posix().replace("png", "webp", 1)).is_dir() for path in drawn)
    assert (tree / "exports.json").read_bytes() == before
    # What was drawn is current: the builder draws nothing more.
    fake_browser.drawn.clear()
    assert build.build(tree, browser_factory=fake_browser) == []
    assert fake_browser.drawn == []


def test_the_raster_run_refuses_an_svg_not_the_recorded_one(tree: Path, fake_browser: Any) -> None:
    edit_record(tree, lambda entry: entry.update(drawn_from="0" * 64))
    _, found = build.draw_rasters(tree, browser_factory=fake_browser)
    assert found == [f"{AREA_PAGE}: not the recorded SVG; run tools/build.py"]


def git(tree: Path, *args: str) -> str:
    import subprocess

    return subprocess.run(
        ["git", "-c", "commit.gpgsign=false", "-c", "user.name=t", "-c", "user.email=t@t", *args],
        cwd=tree,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()


def test_the_raster_run_since_a_commit_draws_only_the_pages_whose_svg_changed(
    tree: Path, fake_browser: Any
) -> None:
    page = tree / AREA_PAGE
    built = page.read_text(encoding="utf-8")
    page.write_text(built.replace("</svg>", "<!-- before --></svg>"), encoding="utf-8")
    git(tree, "init", "-q")
    git(tree, "add", "svg", "exports.json")
    git(tree, "commit", "-q", "-m", "base")
    base = git(tree, "rev-parse", "HEAD")
    page.write_text(built, encoding="utf-8")
    git(tree, "commit", "-q", "-am", "the page as built")
    drawn, found = build.draw_rasters(tree, since="HEAD", browser_factory=fake_browser)
    assert (drawn, found) == ([], [])
    drawn, found = build.draw_rasters(tree, since=base, browser_factory=fake_browser)
    assert [path.name for path in drawn] == ["kleidos-ui-06-popups-stick-en.png"]
    assert found == []


def committed_tree(tree: Path) -> str:
    """Make *tree* a repository of its pages, record and tools, and return its commit."""
    git(tree, "init", "-q")
    git(tree, "add", "svg", "exports.json", "tools")
    git(tree, "commit", "-q", "-m", "base")
    return git(tree, "rev-parse", "HEAD")


def test_the_raster_run_since_a_commit_draws_a_page_whose_record_alone_changed(
    tree: Path, fake_browser: Any
) -> None:
    base = committed_tree(tree)
    edit_record(tree, lambda entry: entry["likeness"].update(pixels="0" * 64))
    git(tree, "commit", "-q", "-am", "a record drawn elsewhere")
    drawn, _ = build.draw_rasters(tree, since=base, browser_factory=fake_browser)
    assert [path.name for path in drawn] == ["kleidos-ui-06-popups-stick-en.png"]


def test_the_raster_run_since_a_commit_draws_every_page_when_the_drawing_code_changed(
    tree: Path, fake_browser: Any, capsys: pytest.CaptureFixture[str]
) -> None:
    base = committed_tree(tree)
    code = tree / "tools" / "ui_records.py"
    code.write_text(code.read_text(encoding="utf-8") + "\n", encoding="utf-8")
    git(tree, "commit", "-q", "-am", "the drawing code")
    drawn, found = build.draw_rasters(tree, since=base, browser_factory=fake_browser)
    assert len(drawn) == 2
    assert found == []
    assert "tools/ui_records.py, which every picture is drawn with" in capsys.readouterr().out


def test_the_raster_run_since_an_unknown_commit_draws_every_page(
    tree: Path, fake_browser: Any
) -> None:
    drawn, _ = build.draw_rasters(tree, since="0" * 40, browser_factory=fake_browser)
    assert len(drawn) == 2


def test_git_never_tracks_a_built_picture() -> None:
    import subprocess

    for name in ("png/03-keychain/page.png", "webp/03-keychain/page.webp", ".rasters.json"):
        ignored = subprocess.run(
            ["git", "check-ignore", "-q", name], cwd=library.ROOT, check=False
        ).returncode
        assert ignored == 0, name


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
            lambda tree, _: (tree / "svg/06-popups/stray.svg").write_text("<svg/>"),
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
