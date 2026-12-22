#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 José M. Requena Plens
# SPDX-License-Identifier: MIT
"""Take a picture of one screen into the library as a scene's capture.

    tools/import_capture.py SCENE LANG PICTURE

SCENE is a scene's reference (``<class>/<area>/<id>``, and ``@state`` when it
has one), LANG the language the screen is in, PICTURE a PNG of the screen at the
panel's own pixels or enlarged a whole number of times, pixel for pixel. An
enlarged picture is brought back to the panel's pixels only when every block
of it is one color, so nothing is resampled; anything else is refused. The
capture is written from its pixels alone, with the record its scene gives
(``ui_records.capture``) and nothing of the picture's own file: no text, time
or color profile.

The firmware's host renders come in through ``tools/sync_from_kleidos.py``,
which takes each in with this tool's ``native`` and records it in
``renders.json``: the check refuses a capture renders.json does not record, so
this tool serves a capture the sync is about to record and the tests.

The picture is the firmware's UI rendered on a host; a capture taken on a
board is never taken in (it paints hardware addresses and device names). Look
at every picture before it is taken in: a capture shows no hardware address,
no device or host name and no other company's mark.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import library
import ui_records
from kleidos_brand import png


def native(picture: Path, size: tuple[int, int]) -> object:
    """Return *picture*'s pixels at the panel's *size*, or raise when it is not that screen."""
    from PIL import Image

    with Image.open(picture) as opened:
        pixels = opened.convert("RGB")
    width, height = size
    if (
        pixels.width % width
        or pixels.height % height
        or (pixels.width // width != pixels.height // height)
    ):
        raise ValueError(
            f"{picture.name} is {pixels.width} x {pixels.height}; the panel is {width} x {height},"
            " and a capture is that or a whole multiple of it"
        )
    factor = pixels.width // width
    small = pixels.resize(size, Image.Resampling.NEAREST)
    if factor > 1:
        again = small.resize(pixels.size, Image.Resampling.NEAREST)
        if again.tobytes() != pixels.tobytes():
            raise ValueError(
                f"{picture.name} is not the panel's pixels enlarged {factor} times, pixel for pixel"
            )
    return small


def take(root: Path, key: str, lang: str, picture: Path) -> Path:
    """Write the capture of scene *key* in *lang* from *picture*, and return its path."""
    data = library.load(root)
    scene = library.scenes(data).get(key)
    if scene is None:
        raise ValueError(f"{key!r} is not a scene of library.json")
    if lang not in scene.langs:
        raise ValueError(f"{key!r} lists the languages {list(scene.langs)}, not {lang!r}")
    size = tuple(data["classes"][scene.cls]["panel"])
    pixels = native(picture, (size[0], size[1]))
    target = root / scene.capture(lang)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(png.encode(pixels, ui_records.capture(root, data, scene, lang)))
    return scene.capture(lang)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    parser.add_argument(
        "scene", help="the scene's reference: <class>/<area>/<id>, and @state when it has one"
    )
    parser.add_argument("lang", choices=library.LANGUAGES)
    parser.add_argument("picture", type=Path)
    parser.add_argument("--root", type=Path, default=library.ROOT, help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    try:
        written = take(args.root.resolve(), args.scene, args.lang, args.picture)
    except (ValueError, OSError) as error:
        print(f"import_capture: {error}", file=sys.stderr)
        return 1
    print(f"wrote {written.as_posix()}; look at it, then run tools/build.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
