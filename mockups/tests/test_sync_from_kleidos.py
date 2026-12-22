# SPDX-FileCopyrightText: 2026 José M. Requena Plens
# SPDX-License-Identifier: MIT
"""The sync from the firmware's host renders, and the checks that hold the captures to them."""

from __future__ import annotations

import hashlib
import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest
import sync_from_kleidos

import library

#: The planted scenes and the function that draws their screens (the ``synthetic`` fixture).
Synthetic = tuple[list[dict[str, Any]], Callable[[tuple[int, int], str], Any]]


def checkout(base: Path, tree: Path, synthetic: Synthetic, *, drop: str | None = None) -> Path:
    """Write a stand-in firmware checkout under *base* whose renders are the planted scenes."""
    scenes, screen = synthetic
    root = base / "firmware"
    renders = root / sync_from_kleidos.RENDERS_DIR
    (root / "version.txt").parent.mkdir(parents=True, exist_ok=True)
    (root / "version.txt").write_text("0.1.0\n", encoding="utf-8")
    data = library.load(tree)
    pictures = []
    for entry in scenes:
        key = entry["id"] + (f"--{entry['state']}" if "state" in entry else "")
        if key == drop:
            continue
        name = f"stick/06-popups/{key}-en.png"
        target = renders / name
        target.parent.mkdir(parents=True, exist_ok=True)
        screen(tuple(data["classes"]["stick"]["panel"]), key).save(target)
        source, _, _line = entry["source"].partition(":")
        firmware_source = root / source
        firmware_source.parent.mkdir(parents=True, exist_ok=True)
        firmware_source.write_text("//\n" * 500, encoding="utf-8")
        pictures.append(
            {
                "class": "stick",
                "variant": "sticks3",
                "scene": f"06-popups/{key}",
                "lang": "en",
                "composition": entry["provenance"],
                "source": source,
                "file": name,
                "width": 135,
                "height": 240,
                "sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
                "inputs_digest": "1" * 64,
                "renderer_version": 1,
            }
        )
    manifest = {"renderer_version": 1, "tolerance": 2, "pictures": pictures}
    (renders / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    return root


def test_the_committed_captures_are_the_recorded_renders() -> None:
    assert sync_from_kleidos.recorded_findings(library.ROOT) == []


def test_the_planted_captures_are_the_recorded_renders(tree: Path) -> None:
    assert sync_from_kleidos.recorded_findings(tree) == []


def test_a_capture_changed_by_hand_fails_the_check(tree: Path) -> None:
    from PIL import Image

    target = tree / "captures/stick/06-popups/confirm-destructive-first-en.png"
    Image.new("RGB", (135, 240), (1, 2, 3)).save(target)
    found = sync_from_kleidos.recorded_findings(tree)
    assert any("pixels are not the render" in line for line in found), found
    assert sync_from_kleidos.main(["--check", "--root", str(tree)]) == 1


def test_a_scene_with_no_recorded_render_fails_the_check(tree: Path, edit_library: Any) -> None:
    edit_library(tree, lambda d: d["scenes"][0].update(provenance="real"))
    found = sync_from_kleidos.recorded_findings(tree)
    assert any("its scene says real; the render was catalog" in line for line in found), found


def test_the_copy_takes_the_renders_in_and_the_check_then_passes(
    tree: Path, tmp_path: Path, synthetic: Synthetic
) -> None:
    firmware = checkout(tmp_path, tree, synthetic)
    assert sync_from_kleidos.main(["--copy", str(firmware), "--root", str(tree)]) == 0
    assert sync_from_kleidos.recorded_findings(tree) == []
    assert sync_from_kleidos.main(["--check", str(firmware), "--root", str(tree)]) == 0
    data = library.load(tree)
    record = json.loads((tree / "renders.json").read_text(encoding="utf-8"))
    assert data["firmware"] == record["firmware"]
    assert data["firmware"]["version"] == "0.1.0"
    assert len(record["captures"]) == len(synthetic[0])
    assert library.findings(tree, data) == []


def test_renders_moved_in_the_firmware_are_read_from_the_folder_given(
    tree: Path, tmp_path: Path, synthetic: Synthetic, capsys: pytest.CaptureFixture[str]
) -> None:
    """The firmware may move its renders (the retirement of its docs/design/): the sync says how
    to follow them, and reads them from the folder --renders names."""
    firmware = checkout(tmp_path, tree, synthetic)
    sync_from_kleidos.main(["--copy", str(firmware), "--root", str(tree)])
    moved = Path("design/ui-renders")
    (firmware / moved).parent.mkdir(parents=True)
    (firmware / sync_from_kleidos.RENDERS_DIR).rename(firmware / moved)
    capsys.readouterr()
    assert sync_from_kleidos.main(["--check", str(firmware), "--root", str(tree)]) == 1
    assert "give their folder with --renders" in capsys.readouterr().err
    assert (
        sync_from_kleidos.main(
            ["--check", str(firmware), "--renders", moved.as_posix(), "--root", str(tree)]
        )
        == 0
    )


def test_a_render_that_changed_is_drift(tree: Path, tmp_path: Path, synthetic: Synthetic) -> None:
    from PIL import Image

    firmware = checkout(tmp_path, tree, synthetic)
    sync_from_kleidos.main(["--copy", str(firmware), "--root", str(tree)])
    render = (
        firmware
        / sync_from_kleidos.RENDERS_DIR
        / "stick/06-popups/confirm-destructive-first-en.png"
    )
    Image.new("RGB", (135, 240), (9, 9, 9)).save(render)
    manifest_path = firmware / sync_from_kleidos.MANIFEST
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["pictures"][0]["sha256"] = hashlib.sha256(render.read_bytes()).hexdigest()
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    found = sync_from_kleidos.drift_findings(tree, sync_from_kleidos.read_firmware(firmware))
    assert any("the render changed" in line for line in found), found
    assert any("library.json: firmware is" in line for line in found), found
    assert sync_from_kleidos.main(["--check", str(firmware), "--root", str(tree)]) == 1


def test_a_scene_the_firmware_renders_no_longer_is_drift_and_blocks_the_copy(
    tree: Path, tmp_path: Path, synthetic: Synthetic
) -> None:
    firmware = checkout(tmp_path, tree, synthetic, drop="confirm-destructive-final--holding")
    found = sync_from_kleidos.drift_findings(tree, sync_from_kleidos.read_firmware(firmware))
    assert any("the firmware renders no longer" in line for line in found), found
    before = (tree / "library.json").read_bytes()
    assert sync_from_kleidos.main(["--copy", str(firmware), "--root", str(tree)]) == 1
    assert (tree / "library.json").read_bytes() == before


def test_a_render_without_a_scene_blocks_the_copy(
    tree: Path, tmp_path: Path, edit_library: Any, synthetic: Synthetic
) -> None:
    firmware = checkout(tmp_path, tree, synthetic)
    edit_library(tree, lambda d: d["scenes"].pop(0))
    with pytest.raises(ValueError, match="no scene 'stick/06-popups/confirm-destructive-first'"):
        sync_from_kleidos.copy(tree, sync_from_kleidos.read_firmware(firmware))


def test_a_source_line_past_the_firmware_file_is_refused(
    tree: Path, tmp_path: Path, edit_library: Any, synthetic: Synthetic
) -> None:
    firmware = checkout(tmp_path, tree, synthetic)
    edit_library(
        tree, lambda d: d["scenes"][0].update(source="src/ui/popup/popup_system_hold.cpp:9999")
    )
    found = sync_from_kleidos.scene_findings(
        library.load(tree), sync_from_kleidos.read_firmware(firmware)
    )
    assert any("names line 9999" in line for line in found), found


def test_a_folder_that_is_no_firmware_checkout_is_refused(tmp_path: Path, tree: Path) -> None:
    assert sync_from_kleidos.main(["--check", str(tmp_path), "--root", str(tree)]) == 1
