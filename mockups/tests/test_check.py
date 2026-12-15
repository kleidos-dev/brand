# SPDX-FileCopyrightText: 2026 José M. Requena Plens
# SPDX-License-Identifier: MIT
"""The library's check: every rule, on the committed tree and on planted defects."""

from __future__ import annotations

import shutil
from pathlib import Path
from typing import Any

import pytest

import check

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
