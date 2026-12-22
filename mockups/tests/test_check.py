# SPDX-FileCopyrightText: 2026 José M. Requena Plens
# SPDX-License-Identifier: MIT
"""The library's check: every rule, on the committed tree and on planted defects."""

from __future__ import annotations

import shutil
from pathlib import Path
from typing import Any

import pytest

import check
import library

BRAND = Path(__file__).resolve().parents[2]
#: What the public rules refuse, put together at run time so this file holds neither.
PRIVATE_MAIL = "owner" + "@" + "private-host.example.org"
HOME_PATH = "/" + "Users/someone"


def test_the_library_keeps_its_rules() -> None:
    assert check.findings() == []


def replace_in(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert old in text
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


@pytest.mark.parametrize(
    ("plant", "expected"),
    [
        (
            lambda tree: replace_in(tree / "src/frame.svg", 'fill="#2e3033"', 'fill="#123456"'),
            "not a token color",
        ),
        (
            lambda tree: replace_in(
                tree / "src/page.svg", 'font-family="Mona Sans Mono"', 'font-family="Inter"'
            ),
            "words are set in",
        ),
        (
            lambda tree: replace_in(tree / "src/cover.svg", "<!--\n  SPDX", "<!--\n SPDX"),
            "license header",
        ),
        (
            lambda tree: replace_in(
                tree / "src/page.svg",
                'stroke="#00D2FF" stroke-width="3"',
                'stroke="#00D2FF" stroke-width="4"',
            ),
            "lockup is not the one",
        ),
        (lambda tree: (tree / "src/fleet.svg").unlink(), "the fleet template is missing"),
        (
            lambda tree: replace_in(
                tree / "README.md", "# mockups", "# mockups\n\nAsk " + PRIVATE_MAIL
            ),
            "e-mail",
        ),
        (
            lambda tree: replace_in(tree / "README.md", "# mockups", "# mockups\n\n" + HOME_PATH),
            "home-directory path",
        ),
        (
            lambda tree: (tree / "LICENSE").write_text("MIT", encoding="utf-8"),
            "no license text, LICENSE or REUSE.toml of its own",
        ),
        (
            lambda tree: shutil.copyfile(
                tree / "captures/stick/06-popups/confirm-destructive-first-en.png",
                tree / "src/stray.png",
            ),
            "outside captures, png, webp",
        ),
        (
            lambda tree: shutil.copyfile(
                BRAND / "fonts/mona-sans/MonaSansMonoVF[wght].ttf", tree / "src/font.ttf"
            ),
            "font",
        ),
    ],
)
def test_a_planted_defect_is_found(tree: Path, plant: Any, expected: str) -> None:
    plant(tree)
    found = check.findings(tree)
    assert any(expected in line for line in found), found


def test_a_board_drawing_outside_a_cover_is_refused(tree: Path) -> None:
    (tree / "src/board.svg").write_text(
        (BRAND / "boards/sticks3.svg").read_text(encoding="utf-8"), encoding="utf-8"
    )
    assert any("board drawing" in line for line in check.findings(tree))


def test_a_page_whose_metadata_was_changed_by_hand_is_refused(tree: Path) -> None:
    replace_in(
        tree / "svg/06-popups/kleidos-ui-06-popups-stick-en.svg",
        "Kleidos device UI: Popups and dialogs, Sticks</dc:title>",
        "Something else</dc:title>",
    )
    found = check.findings(tree)
    assert any("M00" in line for line in found) or any("recorded" in line for line in found)


def test_the_command_line(capsys: pytest.CaptureFixture[str], tree: Path) -> None:
    assert check.main(["--root", str(tree)]) == 0
    assert "keeps its rules" in capsys.readouterr().out
    (tree / "LICENSE").write_text("MIT", encoding="utf-8")
    assert check.main(["--root", str(tree)]) == 1


SIGN = chr(0xAE)
SVG_HEAD = '<svg xmlns="http://www.w3.org/2000/svg">'


@pytest.mark.parametrize(
    ("body", "outside"),
    [
        (f'<g class="board tdeck-plus"><path aria-label="{SIGN}"/></g>', 0),
        (f'<g class="boards"><g class="board x"><text>{SIGN}</text></g></g>', 0),
        (f"<text>Kleidos{SIGN}</text>", 1),
        (f'<path aria-label="{SIGN}"/>', 1),
        (f'<g class="boards"><text>{SIGN}</text></g>', 1),
        (f'<g class="board x"><text>{SIGN}</text></g>{SIGN}', 1),
    ],
)
def test_a_sign_counts_only_outside_the_pasted_boards(
    tmp_path: Path, body: str, outside: int
) -> None:
    drawing = tmp_path / "cover.svg"
    drawing.write_text(f"{SVG_HEAD}{body}</svg>", encoding="utf-8")
    assert check.signs_outside_boards(drawing) == outside


def test_a_cover_may_print_the_sign_only_in_its_boards(tree: Path) -> None:
    cover = next((tree / "svg/covers").glob("*.svg"))
    name = cover.relative_to(tree).as_posix()

    def sign_found() -> bool:
        return any(
            line.startswith(f"{name}: prints the registered-trademark sign")
            for line in check.public_findings(tree, check.tracked(tree))
        )

    replace_in(cover, "</svg>", f'<g class="board x"><text>{SIGN}</text></g></svg>')
    assert not sign_found()
    replace_in(cover, "</svg>", f"<text>Kleidos{SIGN}</text></svg>")
    assert sign_found()


def test_a_specimen_carries_no_legend_on_any_class(
    tree: Path, edit_library: Any, data: dict[str, Any]
) -> None:
    """A specimen takes no input: each screen that uses its component says what its inputs do."""
    assert check.specimen_findings(data) == []
    edit_library(tree, lambda d: d["scenes"][0].update(area=library.SPECIMENS))
    assert any("is a specimen and carries an input legend" in line for line in check.findings(tree))
