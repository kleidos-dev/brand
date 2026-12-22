# SPDX-FileCopyrightText: 2026 José M. Requena Plens
# SPDX-License-Identifier: MIT
"""Taking a picture in as a capture: only the panel's pixels, enlarged or not, and nothing else."""

from __future__ import annotations

from pathlib import Path

import pytest

import import_capture
import library
import ui_records
from kleidos_brand import meta


def picture(path: Path, size: tuple[int, int], factor: int = 1, noisy: bool = False) -> Path:
    from PIL import Image

    image = Image.new("RGB", size, (0, 0, 0))
    image.putpixel((3, 5), (255, 107, 107))
    big = image.resize((size[0] * factor, size[1] * factor), Image.Resampling.NEAREST)
    if noisy:
        big.putpixel((1, 0), (1, 2, 3))
    big.info["comment"] = "taken on a desk"
    big.save(path, pnginfo=None)
    return path


def test_an_enlarged_capture_is_brought_back_to_the_panel(tree: Path, tmp_path: Path) -> None:
    from PIL import Image

    source = picture(tmp_path / "shot.png", (135, 240), factor=2)
    written = import_capture.take(tree, "stick/06-popups/confirm-destructive-first", "en", source)
    data = (tree / written).read_bytes()
    with Image.open(tree / written) as opened:
        assert opened.size == (135, 240)
        assert opened.convert("RGB").getpixel((3, 5)) == (255, 107, 107)
    library_data = library.load(tree)
    scene = library.scenes(library_data)["stick/06-popups/confirm-destructive-first"]
    record = ui_records.capture(tree, library_data, scene, "en")
    assert meta.png_findings(written.as_posix(), data, record) == []


def test_a_resampled_picture_is_refused(tree: Path, tmp_path: Path) -> None:
    source = picture(tmp_path / "shot.png", (135, 240), factor=2, noisy=True)
    with pytest.raises(ValueError, match="pixel for pixel"):
        import_capture.take(tree, "stick/06-popups/confirm-destructive-first", "en", source)


def test_a_picture_of_another_panel_is_refused(tree: Path, tmp_path: Path) -> None:
    source = picture(tmp_path / "shot.png", (320, 240))
    with pytest.raises(ValueError, match="the panel is 135 x 240"):
        import_capture.take(tree, "stick/06-popups/confirm-destructive-first", "en", source)


def test_a_scene_or_language_not_listed_is_refused(tree: Path, tmp_path: Path) -> None:
    source = picture(tmp_path / "shot.png", (135, 240))
    with pytest.raises(ValueError, match="not a scene"):
        import_capture.take(tree, "nowhere", "en", source)
    with pytest.raises(ValueError, match="not 'es'"):
        import_capture.take(tree, "stick/06-popups/confirm-destructive-first", "es", source)


def test_the_command_reports_and_fails(tree: Path, tmp_path: Path) -> None:
    source = picture(tmp_path / "shot.png", (320, 240))
    args = ["stick/06-popups/confirm-destructive-first", "en", str(source), "--root", str(tree)]
    assert import_capture.main(args) == 1
    good = picture(tmp_path / "good.png", (135, 240))
    assert (
        import_capture.main(
            ["stick/06-popups/confirm-destructive-first", "en", str(good), "--root", str(tree)]
        )
        == 0
    )
