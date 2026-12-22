# SPDX-FileCopyrightText: 2026 José M. Requena Plens
# SPDX-License-Identifier: MIT
"""library.json: what it may say, and every defect a scene or a page can carry."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest

import library


def findings(root: Path) -> list[str]:
    return library.findings(root, library.load(root))


def test_the_library_keeps_its_rules() -> None:
    assert findings(library.ROOT) == []


def test_the_vocabulary_is_the_plans(data: dict[str, Any]) -> None:
    assert tuple(data["classes"]) == ("stick", "core", "cardputer", "tdeck", "coreink")
    assert tuple(data["areas"])[0] == "00-foundations"
    assert tuple(data["areas"])[-1] == "09-system"
    assert tuple(data["languages"]) == ("en", "es", "fr", "de", "it")


def test_a_board_capture_is_no_provenance_of_the_library(data: dict[str, Any]) -> None:
    """Only the firmware's host render reaches brand: no badge, scene or capture of a board."""
    assert library.PROVENANCES == ("catalog", "real")
    assert tuple(data["provenance"]) == library.PROVENANCES
    assert all(entry["provenance"] in library.PROVENANCES for entry in data["scenes"])
    listed = {
        scene.capture(lang) for scene in library.scenes(data).values() for lang in scene.langs
    }
    held = {
        path.relative_to(library.ROOT)
        for path in (library.ROOT / library.CAPTURES_DIR).rglob("*")
        if path.is_file()
    }
    assert held <= listed


def test_a_scene_key_and_its_capture(fixture_data: dict[str, Any]) -> None:
    scenes = library.scenes(fixture_data)
    held = scenes["stick/06-popups/confirm-destructive-final@holding"]
    assert held.state == "holding"
    assert held.capture("en").as_posix() == (
        "captures/stick/06-popups/confirm-destructive-final--holding-en.png"
    )
    assert "@" not in held.capture("en").as_posix()


def test_page_paths(fixture_data: dict[str, Any]) -> None:
    area, cover = library.pages(fixture_data)
    assert area.svg().as_posix() == "svg/06-popups/kleidos-ui-06-popups-stick-en.svg"
    assert area.png().as_posix() == "png/06-popups/kleidos-ui-06-popups-stick-en.png"
    assert cover.webp().as_posix() == "webp/covers/kleidos-ui-cover-stick-en.webp"
    fleet = library.Page("fleet", "es", area="03-keychain", scenes=("x",))
    assert fleet.svg().as_posix() == "svg/fleet/kleidos-ui-fleet-03-keychain-es.svg"
    varied = library.Page("area", "en", cls="coreink", area="01-lock", variant="inverted")
    assert varied.stem == "kleidos-ui-01-lock-coreink-inverted-en"


def scene(data: dict[str, Any], index: int = 0) -> dict[str, Any]:
    found: dict[str, Any] = data["scenes"][index]
    return found


@pytest.mark.parametrize(
    ("change", "expected"),
    [
        (lambda d: scene(d).update(actions=[]), "has no input legend"),
        (lambda d: scene(d)["actions"][0].pop("does"), "action 1 does is not a text"),
        (lambda d: scene(d)["actions"][0].update(input="C"), "names input 'C'"),
        (lambda d: scene(d)["actions"][0].update(gesture="wiggle"), "names gesture 'wiggle'"),
        (lambda d: scene(d)["actions"][0].update(gesture="hold"), "says not for how long"),
        (lambda d: scene(d)["actions"][0].update(ms=600), "takes no duration"),
        (lambda d: scene(d, 1)["actions"][0].update(ms=0), "lasts 0"),
        (lambda d: scene(d)["note"].pop("it"), "has no it text"),
        (lambda d: scene(d)["note"].update(en=123), "note in en is 123, not a text"),
        (lambda d: scene(d)["note"].update(fr="  "), "has no fr text"),
        (lambda d: scene(d)["actions"][0]["does"].update(de=["x"]), "does in de is ['x']"),
        (lambda d: d["classes"]["stick"]["title"].update(it=1), "title in it is 1, not a text"),
        (lambda d: scene(d).pop("note"), "note is not a text in each language"),
        (lambda d: scene(d).pop("source"), "src/<file>:<line>"),
        (lambda d: scene(d).pop("provenance"), "provenance None"),
        (lambda d: scene(d, 1)["actions"][0].update(ms="two"), "lasts 'two'"),
        (lambda d: scene(d)["note"].update(es="Borrar la bóveda."), "el llavero"),
        (lambda d: scene(d).update(id="vault-wipe-first"), "names the vault"),
        (lambda d: scene(d).update(id="Confirm_First"), "not lowercase words"),
        (
            lambda d: scene(d).update(id=123),
            "scene 'stick/06-popups/#0' has an id that is not lowercase",
        ),
        (lambda d: scene(d, 2).update(state=0), "has a state that is not lowercase"),
        (lambda d: scene(d, 2).update(state=""), "has a state that is not lowercase"),
        (lambda d: scene(d).update(id="123"), "stick/06-popups/123-en.png is missing"),
        (lambda d: scene(d).update(source="popup_system_hold.cpp"), "src/<file>:<line>"),
        (lambda d: scene(d).update(provenance="drawn"), "provenance 'drawn'"),
        (lambda d: scene(d).update(provenance="placeholder"), "provenance 'placeholder'"),
        (
            lambda d: d["provenance"].update(placeholder=dict(d["provenance"]["catalog"])),
            "the provenances are",
        ),
        (lambda d: scene(d).update(langs=["en", "es"]), "-es.png is missing"),
        (lambda d: d["scenes"].append(dict(scene(d))), "is listed twice"),
        (lambda d: d["classes"]["stick"]["inputs"].update(power={"en": "x"}), "1 to 6 capitals"),
        (lambda d: d["classes"]["stick"].update(legend="above"), "sets its legend 'above'"),
        (lambda d: d["classes"]["stick"].update(boards=["sticks4"]), "no front of"),
        (lambda d: d["areas"].pop("09-system"), "the areas are"),
        (lambda d: d["languages"].pop("it"), "the languages are"),
        (lambda d: d["words"]["legend"].pop("de"), "has no de text"),
        (lambda d: d["gestures"]["hold"].update(timed="sometimes"), "when it is timed"),
        (lambda d: d["firmware"].update(version="v1"), "major.minor.patch"),
        (lambda d: d["pages"][0].update(lang="es"), "has no capture in it"),
        (lambda d: d["pages"][0]["scenes"].append("nowhere"), "which is not a scene"),
        (lambda d: d["pages"][0].update(area="05-settings"), "a stick scene of 06-popups"),
        (lambda d: d["pages"][0]["scenes"].append(d["pages"][0]["scenes"][0]), "a scene twice"),
        (lambda d: d["pages"].append(dict(d["pages"][0])), "is listed twice"),
        (lambda d: d["pages"][1].update(scenes=["confirm-destructive-first"]), "shows no scene"),
        (
            lambda d: d["pages"].append(
                {
                    "kind": "fleet",
                    "area": "06-popups",
                    "lang": "en",
                    "scenes": {"stick": "confirm-destructive-first"},
                }
            ),
            "one scene for each class",
        ),
    ],
)
def test_a_defect_is_refused(tree: Path, change: Any, expected: str, edit_library: Any) -> None:
    edit_library(tree, change)
    found = library.findings(
        tree,
        library.load(tree),
        frozenset(
            {
                "sticks3",
                "m5stickc-plus2",
                "m5stickc-plus1",
                "m5stickc-plus-se",
                "cores3-se",
                "m5stack-core2-v13",
                "cardputer",
                "tdeck-plus",
                "coreink",
            }
        ),
    )
    assert any(expected in line for line in found), found


def test_a_page_that_holds_more_scenes_than_fit_is_refused(tree: Path, edit_library: Any) -> None:
    def more(data: dict[str, Any]) -> None:
        for state in ("one", "two"):
            data["scenes"].append({**scene(data), "state": state})
            data["pages"][0]["scenes"].append(f"confirm-destructive-first@{state}")

    edit_library(tree, more)
    capture = tree / "captures/stick/06-popups/confirm-destructive-first-en.png"
    for state in ("one", "two"):
        (capture.parent / f"confirm-destructive-first--{state}-en.png").write_bytes(
            capture.read_bytes()
        )
    found = findings(tree)
    assert any("shows 5 scenes; a stick page holds 3" in line for line in found), found


def test_a_capture_at_the_wrong_size_is_refused(tree: Path) -> None:
    from PIL import Image

    Image.new("RGB", (270, 480)).save(
        tree / "captures/stick/06-popups/confirm-destructive-first-en.png"
    )
    assert any("is 270 x 480" in line for line in findings(tree))


def test_a_class_without_a_required_legend_may_leave_it_out(data: dict[str, Any]) -> None:
    assert data["classes"]["stick"]["actions_required"] is True
    assert all(data["classes"][name]["actions_required"] is False for name in library.CLASSES[1:])


def test_a_page_part_names_the_page_and_must_be_a_slug(tree: Path, edit_library: Any) -> None:
    data = edit_library(tree, lambda d: d["pages"][0].update(part="2"))
    assert library.pages(data)[0].stem == "kleidos-ui-06-popups-stick-2-en"
    edit_library(tree, lambda d: d["pages"][0].update(part="Two Parts"))
    assert any("has a part that is not lowercase" in line for line in findings(tree))
    edit_library(tree, lambda d: (d["pages"][0].pop("part"), d["pages"][1].update(part="x")))
    assert any("has a part that is not lowercase" in line for line in findings(tree))


def test_scene_ids_may_repeat_across_classes_and_areas(data: dict[str, Any]) -> None:
    """One screen keeps its id in every class, and a specimen may share its screen's id."""
    refs = list(library.scenes(data))
    assert len(refs) == len(set(refs)) == len(data["scenes"])
    assert "stick/00-foundations/pin-dial" in refs
    assert "stick/01-lock/pin-dial" in refs
    assert "coreink/06-popups/decision" in refs


def test_a_stick_specimen_may_leave_its_legend_out(tree: Path, edit_library: Any) -> None:
    def specimen(d: dict[str, Any]) -> None:
        d["scenes"][0]["actions"] = []
        d["scenes"][0]["area"] = library.SPECIMENS

    edit_library(tree, specimen)
    assert not any("has no input legend" in line for line in findings(tree))
