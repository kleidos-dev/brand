# SPDX-FileCopyrightText: 2026 José M. Requena Plens
# SPDX-License-Identifier: MIT
"""A page as composed: outlines only, the captures enlarged pixel for pixel, the input legend."""

from __future__ import annotations

import base64
import io
import re
from pathlib import Path
from typing import Any

import pytest

import library
import pages

DIGEST = "0123456789abcdef" * 4


@pytest.fixture(scope="module")
def area_svg(planted: Path) -> str:
    data = library.load(planted)
    return pages.compose(planted, data, library.pages(data)[0], DIGEST)


def test_durations_are_written_as_each_language_writes_them() -> None:
    assert pages.duration(2000, "en") == "2 s"
    assert pages.duration(600, "en") == "0.6 s"
    assert pages.duration(600, "es") == "0,6 s"
    assert pages.duration(1250, "de") == "1,25 s"


def test_a_duration_is_written_to_the_millisecond() -> None:
    assert pages.duration(1001, "en") == "1.001 s"
    assert pages.duration(1, "en") == "0.001 s"
    assert pages.duration(2010, "it") == "2,01 s"


def test_a_gesture_names_its_duration(data: dict[str, Any]) -> None:
    hold = library.Action("A", "hold", 2000, {})
    press = library.Action("B", "press", None, {})
    assert pages.gesture_words(data, hold, "en") == "Hold 2 s"
    assert pages.gesture_words(data, hold, "es") == "Mantener 2 s"
    assert pages.gesture_words(data, press, "fr") == "Appui court"


def test_a_page_holds_outlines_and_no_live_text(area_svg: str) -> None:
    assert "<text" not in area_svg
    assert "<tspan" not in area_svg
    assert "@font-face" not in area_svg
    assert "data-" not in area_svg.replace("data:image", "")
    assert 'id="guides"' not in area_svg


def test_the_footer_names_the_version_and_the_digest(area_svg: str) -> None:
    assert 'aria-label="v0.1.0 · 0123456789ab"' in area_svg


def test_every_action_of_every_scene_is_drawn(area_svg: str, fixture_data: dict[str, Any]) -> None:
    page = library.pages(fixture_data)[0]
    scenes = library.scenes(fixture_data)
    for key in page.scenes:
        for action in scenes[key].actions:
            assert f'aria-label="{action.does["en"].split()[0]}' in area_svg
    holds = area_svg.count('aria-label="Hold 2 s"')
    assert holds == 2
    assert area_svg.count('aria-label="Short press"') == 6
    assert area_svg.count('aria-label="Let go early"') == 1


def test_each_capture_is_enlarged_pixel_for_pixel(area_svg: str, planted: Path) -> None:
    from PIL import Image

    pictures = re.findall(r'href="data:image/png;base64,([^"]+)"', area_svg)
    assert len(pictures) == 3
    capture = planted / "captures/stick/06-popups/confirm-destructive-first-en.png"
    with (
        Image.open(capture) as small,
        Image.open(io.BytesIO(base64.b64decode(pictures[0].replace("&#10;", "")))) as big,
    ):
        assert big.size == (small.width * 3, small.height * 3)
        again = small.convert("RGB").resize(big.size, Image.Resampling.NEAREST)
        assert again.tobytes() == big.convert("RGB").tobytes()


def test_the_frame_is_a_token_rectangle_not_a_device(area_svg: str) -> None:
    assert "screen-active" not in area_svg
    assert 'class="board' not in area_svg


def test_pixels_compare_as_pixels_not_as_bytes(area_svg: str) -> None:
    from PIL import Image

    match = re.search(r"data:image/png;base64,([^\"]+)", area_svg)
    assert match is not None
    with Image.open(io.BytesIO(base64.b64decode(match.group(1).replace("&#10;", "")))) as opened:
        buffer = io.BytesIO()
        opened.save(buffer, "PNG", compress_level=1)
    other = area_svg.replace(match.group(1), base64.b64encode(buffer.getvalue()).decode())
    assert other != area_svg
    assert pages.normalized(other) == pages.normalized(area_svg)


def test_a_cover_draws_the_class_boards_with_their_screens(data: dict[str, Any]) -> None:
    cover = library.pages(data)[0]
    assert (cover.kind, cover.cls, cover.lang) == ("cover", "stick", "en")
    svg = pages.compose(library.ROOT, data, cover, DIGEST)
    assert svg.count('class="board ') == 4
    assert len(re.findall(r"<image\b", svg)) == 4
    assert 'aria-label="Front key A"' in svg
    assert 'aria-label="Popups and dialogs"' in svg


def test_words_that_overflow_their_column_are_refused(tree: Path, edit_library: Any) -> None:
    def long_note(data: dict[str, Any]) -> None:
        data["scenes"][0]["note"]["en"] = " ".join(["A note far too long for its column."] * 30)

    data = edit_library(tree, long_note)
    with pytest.raises(ValueError, match="run .* px past their box"):
        pages.compose(tree, data, library.pages(data)[0], DIGEST)


def long_state(tree: Path, edit_library: Any, state: str) -> dict[str, Any]:
    """Give the fixture's scene in a state that name *state* instead, its capture renamed."""
    old = "confirm-destructive-final@holding"

    def rename(data: dict[str, Any]) -> None:
        data["scenes"][2]["state"] = state
        listed = data["pages"][0]["scenes"]
        listed[listed.index(old)] = f"confirm-destructive-final@{state}"

    folder = tree / "captures/stick/06-popups"
    (folder / "confirm-destructive-final--holding-en.png").rename(
        folder / f"confirm-destructive-final--{state}-en.png"
    )
    result: dict[str, Any] = edit_library(tree, rename)
    return result


def test_a_long_state_is_broken_at_its_hyphens(tree: Path, edit_library: Any) -> None:
    state = "holding-down-the-front-key-until-the-cell-is-full"
    data = long_state(tree, edit_library, state)
    svg = pages.compose(tree, data, library.pages(data)[0], DIGEST)
    labels = re.findall(r'aria-label="([^"]*)"', svg)
    start = next(index for index, label in enumerate(labels) if label.startswith("@holding"))
    lines = labels[start : start + 3]
    assert lines == ["@holding-down-the-front-", "key-until-the-cell-is-", "full"], lines


def test_a_state_that_cannot_be_broken_is_refused(tree: Path, edit_library: Any) -> None:
    data = long_state(tree, edit_library, "holdingdownthefrontkeyuntilthecellisfull")
    with pytest.raises(ValueError, match="cannot be broken"):
        pages.compose(tree, data, library.pages(data)[0], DIGEST)


def test_a_coreink_cover_is_drawn_on_paper(tree: Path, edit_library: Any) -> None:
    import xml.etree.ElementTree as ET

    from kleidos_brand import xmlsafe

    data = edit_library(
        tree, lambda d: d["pages"].append({"kind": "cover", "class": "coreink", "lang": "en"})
    )
    svg = pages.compose(tree, data, library.pages(data)[-1], DIGEST)
    drawn = xmlsafe.fromstring(svg)
    fronts = [g for g in drawn.iter(f"{{{pages.SVG_NS}}}g") if g.get("class") == "boards"]
    assert fronts, "the cover draws the board fronts"
    for group in fronts:  # the fronts keep their own colors; the rest is on paper
        for child in list(group):
            group.remove(child)
    rest = ET.tostring(drawn, encoding="unicode")
    assert 'fill="#ffffff"' in rest  # the paper ground
    assert "#0a0c0f" not in rest  # and nothing of the dark one
    assert "kleidos-lockup" not in rest


def test_a_coreink_page_is_drawn_on_paper(tree: Path, edit_library: Any) -> None:
    from PIL import Image

    def ink(data: dict[str, Any]) -> None:
        data["scenes"].append(
            {**data["scenes"][0], "id": "paper-sample", "class": "coreink", "actions": []}
        )
        data["pages"].append(
            {
                "kind": "area",
                "area": "06-popups",
                "class": "coreink",
                "lang": "en",
                "variant": None,
                "scenes": ["paper-sample"],
            }
        )

    data = edit_library(tree, ink)
    target = tree / "captures/coreink/06-popups/paper-sample-en.png"
    target.parent.mkdir(parents=True)
    Image.new("RGB", (200, 200), (255, 255, 255)).save(target)
    svg = pages.compose(tree, data, library.pages(data)[-1], DIGEST)
    assert 'fill="#ffffff"' in svg  # the paper ground
    assert 'fill="#0a0c0f"' not in svg  # and nothing of the dark one
    assert "kleidos-lockup" not in svg
    assert 'fill="#00D2FF"' in svg or 'stroke="#00D2FF"' in svg  # the mark keeps its cyan


def test_a_fleet_page_sets_each_class_once(tree: Path, edit_library: Any) -> None:
    from PIL import Image

    def fleet(data: dict[str, Any]) -> None:
        first = data["scenes"][0]
        listed = {"stick": "confirm-destructive-first"}
        for name in library.CLASSES[1:]:
            data["scenes"].append({**first, "id": f"sample-{name}", "class": name, "actions": []})
            listed[name] = f"sample-{name}"
        data["pages"].append({"kind": "fleet", "area": "06-popups", "lang": "en", "scenes": listed})

    data = edit_library(tree, fleet)
    for name in library.CLASSES[1:]:
        target = tree / f"captures/{name}/06-popups/sample-{name}-en.png"
        target.parent.mkdir(parents=True, exist_ok=True)
        Image.new("RGB", tuple(data["classes"][name]["panel"]), (0, 0, 0)).save(target)
    assert library.findings(tree, data) == []
    page = library.pages(data)[-1]
    svg = pages.compose(tree, data, page, DIGEST)
    assert 'viewBox="0 0 3200 1600"' in svg
    assert len(re.findall(r"<image\b", svg)) == 5
    assert "What each input does" not in svg  # a fleet page compares screens, without legends


def test_no_embedded_picture_reads_as_a_hardware_address() -> None:
    """A run of base64 that the secret scan's address rule would match is broken by a line break,
    and the picture decodes to the same bytes."""
    data = b"\x00" * 7 + bytes.fromhex("31a6b1c7") + bytes(range(256)) * 4
    for prefix in (b"", b"\x01", b"\x02\x03"):
        payload = prefix + data
        text = pages.encoded(payload)
        assert pages.ADDRESS_LIKE.search(text) is None
        assert base64.b64decode(text.replace("\n", "")) == payload
    planted = "mac" + "0123456789ab" + "/"
    raw = base64.b64decode(planted + "=" * (-len(planted) % 4))
    assert pages.ADDRESS_LIKE.search(base64.b64encode(raw).decode()) is not None
    assert pages.ADDRESS_LIKE.search(pages.encoded(raw)) is None
