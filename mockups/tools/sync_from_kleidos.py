#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 José M. Requena Plens
# SPDX-License-Identifier: MIT
"""Bring the firmware's host renders into the library, or check that the library still shows them.

    tools/sync_from_kleidos.py --copy CHECKOUT    take every render of the firmware checkout's
                                                  docs/design/ui-renders/ in as its scene's capture,
                                                  write renders.json and the firmware block of
                                                  library.json; refuse when a render has no scene
    tools/sync_from_kleidos.py --check CHECKOUT   write nothing; fail when the library drifts from
                                                  the checkout's renders (a render changed, came or
                                                  went, the firmware's version or manifest moved)
    tools/sync_from_kleidos.py --check            without a checkout (CI: the firmware repository
                                                  is private): fail when a capture is not the
                                                  render renders.json records for it

The firmware's renderer (``scripts/ui_render/render_ui.py``) paints every
scene of its catalog on a computer with the firmware's own paint code and
writes ``docs/design/ui-renders/<class>/<area>/<scene>-<lang>.png`` and a
``manifest.json`` with one row per picture. Each row lands here as the
capture ``captures/<class>/<area>/<scene>-<lang>.png`` of the scene of that
class, area and id in ``library.json``, its pixels unchanged and its record
the library's (``ui_records.capture``). A scene's words (its note, the line of
the firmware that draws it, its input legend) are written by hand in
``library.json``: a render that has no scene there is refused, and named, so
it is written before anything is copied.

``renders.json`` records what was taken in: the firmware's version, the
digest of its manifest, and for each capture the render's file, the SHA-256
of its file and of its pixels, the digest of what the firmware drew it from,
its composition and its source file. The check without a checkout holds the
captures to that record, so a capture changed by hand fails brand's CI; it
cannot see a render that changed, came or went in the firmware. The check
with one holds the record to the firmware: it is run by hand against a
checkout, and the firmware's CI, which can read this public repository, can
run it to fail when the library falls behind (no CI runs it yet).

No commit of the firmware is recorded: the library is identified by what
its screens were made from (owner decision B2 of the library's plan).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))

import library
import ui_records
from kleidos_brand import png

RENDERS_JSON = Path("renders.json")
#: Where the renders are in a checkout of the firmware repository, unless ``--renders`` says
#: otherwise: the firmware's renderer writes them there, and a move of them on its side (the
#: retirement of its docs/design/) is followed by this constant, or for one run by the option.
RENDERS_DIR = Path("docs/design/ui-renders")
#: The render manifest's name, in the renders' folder.
MANIFEST_NAME = "manifest.json"
MANIFEST = RENDERS_DIR / MANIFEST_NAME
VERSION_TXT = Path("version.txt")
COMMENT = (
    "Written by tools/sync_from_kleidos.py --copy: the firmware's host renders each capture was"
    " taken from. Do not edit; run the sync."
)
#: The firmware block of library.json, as the file writes it: replaced in place, so the sync
#: leaves the rest of the hand-kept file as it is.
FIRMWARE_BLOCK = re.compile(r'"firmware": \{[^{}]*\}')


@dataclass(frozen=True)
class Render:
    """One row of the firmware's render manifest."""

    cls: str
    area: str
    scene: str
    lang: str
    composition: str
    source: str
    file: str
    sha256: str
    inputs_digest: str
    renderer_version: int

    @property
    def capture(self) -> Path:
        """Return the capture the render becomes, relative to the library."""
        return library.CAPTURES_DIR / self.cls / self.area / f"{self.scene}-{self.lang}.png"

    @property
    def ref(self) -> str:
        """Return the reference of the scene it is a capture of: a state is written after two
        hyphens in a file's name (``Scene.file_key``) and after ``@`` in a reference."""
        return f"{self.cls}/{self.area}/{self.scene.replace('--', '@', 1)}"


@dataclass(frozen=True)
class Firmware:
    """What a checkout of the firmware gives: its version, its manifest's digest, its renders."""

    root: Path
    renders_dir: Path
    version: str
    manifest_digest: str
    renders: tuple[Render, ...]


def pixels_of(path: Path) -> str:
    """Return the SHA-256 of a picture's pixels, read as RGB, whatever else its file holds."""
    from PIL import Image

    with Image.open(path) as opened:
        return hashlib.sha256(opened.convert("RGB").tobytes()).hexdigest()


def read_firmware(checkout: Path, folder: Path = RENDERS_DIR) -> Firmware:
    """Return the renders of a firmware checkout, read from its *folder* (relative to the
    checkout).

    :raises ValueError: when the checkout holds no render manifest or version.
    """
    manifest = checkout / folder / MANIFEST_NAME
    version = checkout / VERSION_TXT
    if not manifest.is_file() or not version.is_file():
        raise ValueError(
            f"{checkout} is no checkout of the firmware: {(folder / MANIFEST_NAME).as_posix()} or"
            f" {VERSION_TXT.as_posix()} is missing (if the firmware moved its renders, give their"
            " folder with --renders)"
        )
    raw = manifest.read_bytes()
    loaded = json.loads(raw)
    renders = []
    for row in loaded["pictures"]:
        area, _, scene = row["scene"].partition("/")
        renders.append(
            Render(
                row["class"],
                area,
                scene,
                row["lang"],
                row["composition"],
                row["source"],
                row["file"],
                row["sha256"],
                row["inputs_digest"],
                int(row["renderer_version"]),
            )
        )
    return Firmware(
        checkout,
        checkout / folder,
        version.read_text(encoding="utf-8").strip(),
        hashlib.sha256(raw).hexdigest(),
        tuple(renders),
    )


def record_of(firmware: Firmware) -> dict[str, Any]:
    """Return the renders.json the firmware's renders give."""
    captures = {}
    for render in sorted(firmware.renders, key=lambda item: item.capture.as_posix()):
        captures[render.capture.as_posix()] = {
            "file": render.file,
            "sha256": render.sha256,
            "pixels": pixels_of(firmware.renders_dir / render.file),
            "inputs_digest": render.inputs_digest,
            "composition": render.composition,
            "source": render.source,
            "renderer_version": render.renderer_version,
        }
    return {
        "$comment": COMMENT,
        "firmware": {"version": firmware.version, "manifest_digest": firmware.manifest_digest},
        "captures": captures,
    }


def dump(record: dict[str, Any]) -> str:
    return json.dumps(record, indent=2, ensure_ascii=False) + "\n"


def load_record(root: Path) -> dict[str, Any] | None:
    path = root / RENDERS_JSON
    if not path.is_file():
        return None
    loaded: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    return loaded


def scene_findings(data: dict[str, Any], firmware: Firmware) -> list[str]:
    """Return how the scenes of library.json and the firmware's renders fail to match."""
    found: list[str] = []
    by_ref = library.scenes(data)
    rendered: dict[str, set[str]] = {}
    for render in firmware.renders:
        rendered.setdefault(render.ref, set()).add(render.lang)
        scene = by_ref.get(render.ref)
        if scene is None:
            found.append(
                f"render {render.file}: no scene {render.ref!r} in library.json; write its note,"
                " source line and legend first"
            )
            continue
        if scene.area != render.area:
            found.append(
                f"scene {render.ref!r}: is in {scene.area}; the firmware renders it in"
                f" {render.area}"
            )
        if scene.provenance != render.composition:
            found.append(
                f"scene {render.ref!r}: says {scene.provenance}; the firmware renders a"
                f" {render.composition} composition"
            )
        if scene.source.split(":", 1)[0] != render.source:
            found.append(
                f"scene {render.ref!r}: names {scene.source}; the firmware draws it in"
                f" {render.source}"
            )
        if render.lang not in scene.langs:
            found.append(f"scene {render.ref!r}: does not list {render.lang}, which is rendered")
    for ref, scene in by_ref.items():
        missing = set(scene.langs) - rendered.get(ref, set())
        if missing:
            found.append(
                f"scene {ref!r}: lists {sorted(missing)}, which the firmware renders no longer"
            )
        source, _, line = scene.source.partition(":")
        path = firmware.root / source
        if not path.is_file():
            found.append(f"scene {ref!r}: names {source}, which the firmware does not hold")
        elif int(line) > len(path.read_text(encoding="utf-8").splitlines()):
            found.append(f"scene {ref!r}: names line {line} of {source}, which is shorter")
    return found


def drift_findings(root: Path, firmware: Firmware) -> list[str]:
    """Return how the library differs from the renders of *firmware*."""
    data = library.load(root)
    found = scene_findings(data, firmware)
    expected = record_of(firmware)
    if data["firmware"] != expected["firmware"]:
        found.append(
            f"library.json: firmware is {data['firmware']}; the checkout gives"
            f" {expected['firmware']}"
        )
    recorded = load_record(root)
    if recorded is None:
        found.append(f"{RENDERS_JSON.as_posix()}: missing; run the sync with --copy")
    else:
        if recorded.get("firmware") != expected["firmware"]:
            found.append(f"{RENDERS_JSON.as_posix()}: records another firmware than the checkout")
        before, after = recorded.get("captures", {}), expected["captures"]
        found += [
            f"{name}: a render the library does not hold"
            for name in sorted(set(after) - set(before))
        ]
        found += [
            f"{name}: the firmware renders it no longer"
            for name in sorted(set(before) - set(after))
        ]
        found += [
            f"{name}: the render changed ({before[name]['file']})"
            for name in sorted(set(before) & set(after))
            if before[name] != after[name]
        ]
    for name, entry in expected["captures"].items():
        path = root / name
        if path.is_file() and pixels_of(path) != entry["pixels"]:
            found.append(f"{name}: its pixels are not the render's")
    return list(dict.fromkeys(found))


def recorded_findings(root: Path) -> list[str]:
    """Return how the captures differ from the renders renders.json records (no checkout)."""
    data = library.load(root)
    recorded = load_record(root)
    by_ref = library.scenes(data)
    listed = {
        scene.capture(lang).as_posix(): scene for scene in by_ref.values() for lang in scene.langs
    }
    if recorded is None:
        if listed:
            return [f"{RENDERS_JSON.as_posix()}: missing; the captures come in through the sync"]
        return []
    found: list[str] = []
    if recorded.get("firmware") != data["firmware"]:
        found.append(
            f"{RENDERS_JSON.as_posix()}: records firmware {recorded.get('firmware')};"
            f" library.json says {data['firmware']}"
        )
    captures = recorded.get("captures", {})
    found += [
        f"{name}: no render of renders.json; captures come in through the sync"
        for name in sorted(set(listed) - set(captures))
    ]
    found += [
        f"{RENDERS_JSON.as_posix()}: records {name}, which no scene lists"
        for name in sorted(set(captures) - set(listed))
    ]
    for name in sorted(set(listed) & set(captures)):
        entry, scene = captures[name], listed[name]
        path = root / name
        if path.is_file() and pixels_of(path) != entry.get("pixels"):
            found.append(f"{name}: its pixels are not the render renders.json records")
        if scene.provenance != entry.get("composition"):
            found.append(
                f"{name}: its scene says {scene.provenance}; the render was"
                f" {entry.get('composition')}"
            )
        if scene.source.split(":", 1)[0] != entry.get("source"):
            found.append(
                f"{name}: its scene names {scene.source}; the render was drawn in"
                f" {entry.get('source')}"
            )
    return found


def copy(root: Path, firmware: Firmware) -> list[Path]:
    """Take every render of *firmware* in and return the captures written.

    :raises ValueError: when a render has no scene in library.json, or a scene no render, or the
        two disagree on the area, the composition, the source file or a language (nothing is
        written then: the hand-kept words of library.json are corrected first).
    """
    import import_capture

    data = library.load(root)
    problems = scene_findings(data, firmware)
    if problems:
        raise ValueError("the renders and library.json do not match:\n" + "\n".join(problems))
    by_ref = library.scenes(data)
    written = []
    for render in firmware.renders:
        scene = by_ref[render.ref]
        size = tuple(data["classes"][scene.cls]["panel"])
        pixels = import_capture.native(firmware.renders_dir / render.file, (size[0], size[1]))
        payload = png.encode(pixels, ui_records.capture(root, data, scene, render.lang))
        target = root / render.capture
        if not target.is_file() or target.read_bytes() != payload:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(payload)
            written.append(render.capture)
    keep = {render.capture.as_posix() for render in firmware.renders}
    folder = root / library.CAPTURES_DIR
    if folder.is_dir():
        for stray in sorted(folder.rglob("*.png")):
            if stray.relative_to(root).as_posix() not in keep:
                stray.unlink()
    expected = record_of(firmware)
    (root / RENDERS_JSON).write_text(dump(expected), encoding="utf-8")
    text = (root / library.LIBRARY_JSON).read_text(encoding="utf-8")
    block = (
        '"firmware": {\n'
        f'    "version": {json.dumps(firmware.version)},\n'
        f'    "manifest_digest": {json.dumps(firmware.manifest_digest)}\n'
        "  }"
    )
    if not FIRMWARE_BLOCK.search(text):
        raise ValueError("library.json: no firmware block to update")
    (root / library.LIBRARY_JSON).write_text(
        FIRMWARE_BLOCK.sub(block, text, count=1), encoding="utf-8"
    )
    return written


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--copy", type=Path, metavar="CHECKOUT", help="take the renders in")
    mode.add_argument(
        "--check",
        nargs="?",
        const=None,
        default=False,
        type=Path,
        metavar="CHECKOUT",
        help="compare, write nothing; with no checkout, against renders.json",
    )
    parser.add_argument(
        "--renders",
        type=Path,
        default=RENDERS_DIR,
        metavar="DIR",
        help=f"the renders' folder in the checkout (default: {RENDERS_DIR.as_posix()})",
    )
    parser.add_argument("--root", type=Path, default=library.ROOT, help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    root = args.root.resolve()
    try:
        if args.copy is not None:
            written = copy(root, read_firmware(args.copy.resolve(), args.renders))
            for path in written:
                print(f"wrote {path.as_posix()}")
            print(f"sync: {len(written)} capture(s) written; look at them, then run tools/build.py")
            return 0
        if args.check is None:
            found = recorded_findings(root)
        else:
            found = drift_findings(root, read_firmware(args.check.resolve(), args.renders))
    except (ValueError, OSError, KeyError) as error:
        print(f"sync: {error}", file=sys.stderr)
        return 1
    for line in found:
        print(line)
    if found:
        print(f"\n{len(found)} finding(s).")
        return 1
    print("sync: every capture is the firmware's render.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
