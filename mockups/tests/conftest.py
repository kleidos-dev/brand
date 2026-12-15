# SPDX-FileCopyrightText: 2026 José M. Requena Plens
# SPDX-License-Identifier: MIT
"""What the tests share: the tools on the path, a throwaway copy of the library, a stand-in browser.

- ``tree``: a copy of the library (its data, templates, pages and record, without the caches)
  with the synthetic scenes below planted and built, for a test to plant a defect in,
  at ``<tmp>/brand/mockups``. Every other entry of that ``<tmp>/brand`` is a link to the real
  brand repository, which no test changes;
- ``planted``: one such tree for the whole session, which no test changes;
- ``data``: the library's committed ``library.json``, read once;
- ``fixture_data``: the ``library.json`` of the planted tree, read once;
- ``edit_library``: changes the library.json of a tree in place;
- ``fake_browser``: draws any page as a plain picture of its size, so the builder's bookkeeping is
  tested without Chromium (``tools/build.py --check`` draws with the real one).
"""

from __future__ import annotations

import hashlib
import io
import json
import shutil
import sys
from collections.abc import Callable
from pathlib import Path
from typing import Any, ClassVar

import pytest

ROOT = Path(__file__).resolve().parents[1]
BRAND = ROOT.parent
sys.path.insert(0, str(ROOT / "tools"))

SKIPPED_ANYWHERE = {".venv", ".git", "__pycache__", ".pytest_cache", ".ruff_cache"}
SKIPPED_IN_BRAND = {ROOT.name, "dist", ".coverage", "coverage.xml"}


def _skipped(names: list[str]) -> set[str]:
    return {name for name in names if name in SKIPPED_ANYWHERE}


def _copy(source: Path, base: Path) -> Path:
    """Copy the library at *source* to ``<base>/brand/mockups``, the rest of brand linked."""
    brand = base / "brand"
    brand.mkdir()
    for entry in BRAND.iterdir():
        if entry.name not in SKIPPED_ANYWHERE | SKIPPED_IN_BRAND:
            (brand / entry.name).symlink_to(entry, target_is_directory=entry.is_dir())
    target = brand / ROOT.name
    shutil.copytree(source, target, ignore=lambda _folder, names: _skipped(names))
    return target


@pytest.fixture(scope="session")
def planted(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """Return a copy of the library with the fixture's scenes planted and built; never change it."""
    import build

    target = _copy(ROOT, tmp_path_factory.mktemp("planted"))
    plant(target)
    build.build(target, browser_factory=FakeBrowser)
    return target


@pytest.fixture
def tree(tmp_path: Path, planted: Path) -> Path:
    """Return a copy of the planted library a test may change, the rest of brand the real one."""
    return _copy(planted, tmp_path)


@pytest.fixture(scope="session")
def data() -> dict[str, Any]:
    loaded: dict[str, Any] = json.loads((ROOT / "library.json").read_text(encoding="utf-8"))
    return loaded


@pytest.fixture(scope="session")
def fixture_data(planted: Path) -> dict[str, Any]:
    loaded: dict[str, Any] = json.loads((planted / "library.json").read_text(encoding="utf-8"))
    return loaded


def _edit_library(root: Path, change: Callable[[dict[str, Any]], None]) -> dict[str, Any]:
    """Change the library.json of the tree at *root* in place, and return what it now says."""
    path = root / "library.json"
    loaded: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    change(loaded)
    path.write_text(json.dumps(loaded, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return loaded


class FakeBrowser:
    """A stand-in for brand's Chromium: every page comes out a plain picture of its size."""

    version = "fake"
    drawn: ClassVar[list[str]] = []

    def __enter__(self) -> FakeBrowser:
        return self

    def __exit__(self, *_: object) -> None:
        return None

    def draw(self, svg: str, size: tuple[int, int], name: str = "page") -> bytes:
        from PIL import Image

        FakeBrowser.drawn.append(name)
        buffer = io.BytesIO()
        Image.new("RGBA", size, (10, 12, 15, 255)).save(buffer, "PNG")
        return buffer.getvalue()


#: How a test changes a tree's library.json: ``edit_library(tree, change)``.
Editor = Callable[[Path, Callable[[dict[str, Any]], None]], dict[str, Any]]


@pytest.fixture
def edit_library() -> Editor:
    """Return the function that changes the library.json of a tree in place."""
    return _edit_library


@pytest.fixture
def fake_browser() -> type[FakeBrowser]:
    """Return the stand-in browser, its record of drawn pages emptied."""
    FakeBrowser.drawn.clear()
    return FakeBrowser


# --- The synthetic library -----------------------------------------------------------------
#
# The committed library holds only what the firmware's host render gives (owner decision D2 of
# the library's plan: a capture taken on a board never reaches this public tree), and until the
# first render is synced it holds no scene at all. The tests need scenes, so they plant these in
# a throwaway copy: the shape of the Sticks' two-card confirmation before a wipe, with screens
# drawn here from nothing (a token ground, a card and a pattern of known pixels), never a capture.

#: The area and class every scene of the fixture is in.
AREA = "06-popups"
CLASS = "stick"
LANGUAGES = ("en", "es", "fr", "de", "it")


def every(text: str) -> dict[str, str]:
    """Return *text* as a text in each language: the fixture's words need not be translated."""
    return dict.fromkeys(LANGUAGES, text)


def action(code: str, gesture: str, does: str, ms: int | None = None) -> dict[str, Any]:
    entry: dict[str, Any] = {"input": code, "gesture": gesture, "does": every(does)}
    if ms is not None:
        entry["ms"] = ms
    return entry


def scene(
    scene_id: str, state: str | None, source: str, note: str, actions: list[dict[str, Any]]
) -> dict[str, Any]:
    entry: dict[str, Any] = {"id": scene_id}
    if state is not None:
        entry["state"] = state
    entry.update(
        {
            "class": CLASS,
            "area": AREA,
            "provenance": "catalog",
            "langs": ["en"],
            "source": source,
            "note": every(note),
            "actions": actions,
        }
    )
    return entry


SCENES = [
    scene(
        "confirm-destructive-first",
        None,
        "src/ui/popup/popup_system_hold.cpp:467",
        "First of two cards before an irreversible step.",
        [
            action("A", "press", "Go on to the second card"),
            action("B", "press", "Cancel"),
            action("PWR", "press", "Cancel and lock"),
        ],
    ),
    scene(
        "confirm-destructive-final",
        None,
        "src/ui/popup/popup_system_hold.cpp:397",
        "Second card: only a two-second hold of A wipes.",
        [
            action("A", "hold", "Wipe; the A cell fills while you hold", 2000),
            action("B", "press", "Cancel"),
            action("PWR", "press", "Cancel and lock"),
        ],
    ),
    scene(
        "confirm-destructive-final",
        "holding",
        "src/ui/popup/popup_system_hold.cpp:251",
        "The hold under way: the A cell fills.",
        [
            action("A", "hold", "Keep holding until the cell is full", 2000),
            action("A", "release", "Nothing is wiped; the fill clears"),
            action("B", "press", "Cancel"),
        ],
    ),
]
#: The area page that shows the three scenes; the committed cover follows it.
PAGE = {
    "kind": "area",
    "area": AREA,
    "class": CLASS,
    "lang": "en",
    "variant": None,
    "scenes": [
        "confirm-destructive-first",
        "confirm-destructive-final",
        "confirm-destructive-final@holding",
    ],
}


def screen(size: tuple[int, int], name: str) -> Any:
    """Return a synthetic screen of *size*: a dark ground, a card, and a pattern *name* seeds."""
    from PIL import Image, ImageDraw

    seed = hashlib.sha256(name.encode()).digest()
    image = Image.new("RGB", size, (10, 12, 15))
    draw = ImageDraw.Draw(image)
    width, height = size
    draw.rectangle((8, 8, width - 9, height // 2), fill=(46, 48, 51))
    draw.rectangle((8, height - 40, width // 2 - 4, height - 9), fill=(0, 210, 255))
    draw.rectangle((width // 2 + 4, height - 40, width - 9, height - 9), fill=(255, 107, 107))
    for y in range(16, 48):
        for x in range(16, min(width - 16, 112)):
            image.putpixel((x, y), (seed[x % 32], seed[y % 32], (x * y) % 256))
    return image


def plant(root: Path) -> dict[str, Any]:
    """Give the library at *root* the fixture's scenes, its page and their screens."""
    path = root / "library.json"
    data: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    data["scenes"] = json.loads(json.dumps(SCENES))
    data["pages"] = [dict(PAGE), *data["pages"]]
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    panel = tuple(data["classes"][CLASS]["panel"])
    for entry in SCENES:
        key = entry["id"] + (f"--{entry['state']}" if "state" in entry else "")
        target = root / "captures" / CLASS / AREA / f"{key}-en.png"
        target.parent.mkdir(parents=True, exist_ok=True)
        screen(panel, key).save(target)
    return data
