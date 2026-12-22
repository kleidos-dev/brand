#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 José M. Requena Plens
# SPDX-License-Identifier: MIT
"""Hold the library to its rules. Needs no browser; the pre-commit hook and CI run it.

    tools/check.py            check this library
    tools/check.py --root X   check the copy of it at X (the tests plant defects in one)

What it holds:

- library:   library.json says only what the library may say: the five classes, the ten areas
             and the five languages in their order; every text in every language, and no Spanish
             text that says vault or bóveda; every scene of a known class and area, with a neutral
             id (never vault-*), its firmware line, a capture at the panel's own pixels in each of
             its languages, and an input legend whose inputs are its class's and whose gestures
             say for how long when they are holds; every scene of a class that needs a legend
             (the Sticks) carries one; every page shows scenes of its class and area that are
             captured in its language, no more than its class's page holds;
- renders:   every capture is the firmware's host render renders.json records for it, of the
             composition and the source file its scene names, and renders.json records the
             firmware library.json names (tools/sync_from_kleidos.py --check);
- built:     every page is what its sources give and its digest is current, every file is the
             recorded one, every capture carries its record, the README's index is current
             (tools/build.py --check --static);
- sources:   each template keeps brand's source rules (layers, plain shapes, token colors, the
             two families, no opacity, filter or picture), opens with the license header and
             carries brand's lockup as the logo files draw it;
- mark:      every copy of the mark is brand's, shape for shape, and the keyhole is never drawn
             without its ring;
- metadata:  every capture, page and copy carries brand's profile as its record gives it, with the
             license and holders brand's REUSE.toml says for its path, and no value holds an
             address, a path, a host, a machine's time, a tool's name or an identity pattern of
             the private deny-list;
- public:    nothing private in any file; a picture only under captures/, png/ and webp/, an
             embedded picture only in a generated page (svg/); no board drawing (a cover draws
             brand's copies of the fronts, the only place a board appears); no font file; no
             LICENSES/, LICENSE or REUSE.toml of the library's own (brand's cover it).
"""

from __future__ import annotations

import argparse
import os
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))

import build
import sync_from_kleidos

import library
import pages
import ui_records
from kleidos_brand import (
    PROJECT_CONTACT,
    SVG_HEADER,
    boards,
    mark,
    meta,
    public_tree,
    svg_rules,
    xmlsafe,
)
from kleidos_brand import tokens as brand_tokens

ALLOWED_LICENSES = frozenset({"GPL-3.0-or-later", "MIT"})
ALLOWED_EMAILS = frozenset({PROJECT_CONTACT})
PICTURE_DIRS = ("captures", "png", "webp")
#: The generated pages: the one place a picture is embedded (the captures, and on a cover the
#: board fronts' unlock screens).
PAGE_DIR = "svg"
BRAND_LICENSING = frozenset({"LICENSES", "LICENSE", "REUSE.toml"})
NO_LICENSING_OF_ITS_OWN = frozenset(
    {"REUSE.toml: missing", *(f"LICENSES/{name}.txt: missing" for name in ALLOWED_LICENSES)}
)


def tracked(root: Path) -> list[Path]:
    """Return the library's own files, relative to it."""
    return public_tree.tracked(root)


def source_findings(root: Path) -> list[str]:
    brand = library.brand_root(root)
    colors = brand_tokens.palette(brand_tokens.load(brand))
    found: list[str] = []
    for path in sorted((root / library.SRC_DIR).glob("*.svg")):
        name = path.relative_to(root).as_posix()
        found += svg_rules.findings(path, colors, brand, name)
        if not path.read_text(encoding="utf-8").startswith(SVG_HEADER):
            found.append(f"{name}: does not open with the license header")
        try:
            tree = xmlsafe.parse(path)
        except ET.ParseError:
            continue
        holder = pages.by_id(tree).get("lockup")
        if holder is not None:
            expected = pages.lockup_children(brand, "dark")
            if _canon(list(holder)) != _canon(expected):
                found.append(
                    f"{name}: its lockup is not the one brand's logo files draw; paste the group"
                    " again from the for-dark file"
                )
    for kind, path in {**library.TEMPLATES, "frame": library.FRAME_TEMPLATE}.items():
        if not (root / path).is_file():
            found.append(f"{path.as_posix()}: the {kind} template is missing")
    return found


def _canon(elements: list[ET.Element]) -> list[object]:
    return [
        (element.tag, tuple(sorted(element.attrib.items())), _canon(list(element)))
        for element in elements
    ]


def mark_findings(root: Path, files: list[Path]) -> list[str]:
    brand = library.brand_root(root)
    values = brand_tokens.resolve(brand_tokens.load(brand))
    inks = frozenset({values["social.ink"], values["social.light.ink"]})
    shapes = mark.shapes(brand)
    found: list[str] = []
    for path in files:
        if path.suffix == ".svg":
            found += mark.findings(root / path, shapes, inks, path.as_posix())
    return found


def metadata_findings(root: Path) -> list[str]:
    """Return what in the records breaks the profile beyond the bytes (build.py holds those)."""
    found: list[str] = []
    identity, loaded = meta.identity_patterns()
    if loaded == "missing":
        if (
            os.environ.get("GITHUB_ACTIONS") == "true"
            and os.environ.get(meta.DENY_OPTIONAL_ENV) != "1"
        ):
            found.append(
                "tools/check.py: M004: the private deny-list is not loaded; set the "
                f"{meta.DENY_ENV}"
                " secret"
            )
        else:
            print(
                f"warning: no private deny-list ({meta.DENY_ENV}, or {meta.DENY_LOCAL.name} in"
                " brand's tools/); identity patterns not checked",
                file=sys.stderr,
            )
    data = library.load(root)
    described: list[tuple[Path, meta.MediaMeta]] = []
    for scene in library.scenes(data).values():
        described += [
            (scene.capture(lang), ui_records.capture(root, data, scene, lang))
            for lang in scene.langs
        ]
    for page in library.pages(data):
        size = pages.canvas(page)
        described += [
            (path, ui_records.page(root, data, page, path, size))
            for path in (page.svg(), page.png(), page.webp())
        ]
    for path, record in described:
        name = path.as_posix()
        spdx, holders = meta.reuse_truth(library.brand_root(root), library.in_brand(path))
        if (record.spdx, record.holders) != (spdx, holders):
            found.append(
                f"{name}: M003: its record says {record.spdx} by {record.holders}; brand's"
                f" REUSE.toml says {spdx} by {holders}"
            )
        found += meta.deny_findings(name, meta.xmp_values(record), identity)
        file = root / path
        if not file.is_file():
            continue
        if path.suffix == ".png":
            found += meta.png_findings(name, file.read_bytes(), record)
        elif path.suffix == ".webp":
            found += meta.webp_findings(name, file.read_bytes(), record)
        elif path.suffix == ".svg":
            slug = meta.svg_slug(path.stem)
            found += meta.svg_findings(name, file.read_text(encoding="utf-8"), record, slug)
    return found


def public_findings(root: Path, files: list[Path]) -> list[str]:
    found = [
        f"{path.as_posix()}: the library holds no license text, LICENSE or REUSE.toml of its own;"
        " brand's, at its root, cover it"
        for path in files
        if BRAND_LICENSING & set(path.parts)
    ]
    found += [
        line
        for line in public_tree.license_findings(root, files, ALLOWED_LICENSES)
        if line not in NO_LICENSING_OF_ITS_OWN
    ]
    found += public_tree.font_findings(root, files, {})
    board_print = board_printed_covers(root)
    found += [
        line
        for line in public_tree.findings(
            root, files, PICTURE_DIRS, ALLOWED_EMAILS, license_texts=False
        )
        if not (line.endswith(": embeds a picture") and line.startswith(f"{PAGE_DIR}/"))
        and line not in board_print
    ]
    return found


def board_printed_covers(root: Path) -> set[str]:
    """Return the registered-trademark findings of the covers that print the sign only inside the
    board fronts they paste: a cover pastes brand's board fronts whole (each a ``<g class="board
    ...">``), and a board's own print is the one place the sign may stand (brand's rule, which
    leaves boards/ out of it). A sign anywhere else on a cover stays a finding."""
    try:
        data = library.load(root)
    except ValueError, OSError:
        return set()
    return {
        f"{page.svg().as_posix()}: prints the registered-trademark sign; Kleidos is not a"
        " registered trademark"
        for page in library.pages(data)
        if page.kind == "cover"
        and (root / page.svg()).is_file()
        and signs_outside_boards(root / page.svg()) == 0
    }


def signs_outside_boards(svg: Path) -> int | None:
    """Return how many registered-trademark signs an SVG prints outside its pasted board fronts,
    in text and attributes alike, or None when it cannot be read."""
    try:
        drawing = xmlsafe.parse(svg)
    except ET.ParseError, OSError, ValueError:
        return None

    def count(element: ET.Element) -> int:
        if "board" in element.get("class", "").split():
            return (element.tail or "").count(public_tree.REGISTERED)
        own = sum(
            str(value).count(public_tree.REGISTERED)
            for value in (element.text, element.tail, *element.attrib.values())
            if value
        )
        return own + sum(count(child) for child in element)

    return count(drawing)


def specimen_findings(data: dict[str, Any]) -> list[str]:
    """Return every specimen of ``00-foundations`` that carries an input legend. A specimen is no
    screen and takes no input, on any class: each screen that uses its component says what its
    inputs do, so the Sticks, which need a legend on every screen, ask none of a specimen."""
    return [
        f"library.json: scene {entry.get('class')}/{library.SPECIMENS}/{entry.get('id')} is a"
        " specimen and carries an input legend; a specimen takes no input, and each screen that"
        " uses its component says what its inputs do"
        for entry in data.get("scenes", [])
        if entry.get("area") == library.SPECIMENS and entry.get("actions")
    ]


def findings(root: Path = library.ROOT) -> list[str]:
    """Return everything in the tree at *root* that breaks a rule."""
    files = tracked(root)
    try:
        data = library.load(root)
    except (ValueError, OSError) as error:
        return [f"library.json cannot be read, so nothing else was checked: {error!r}"]
    found = library.findings(root, data, frozenset(boards.load(library.brand_root(root))["boards"]))
    found += specimen_findings(data)
    found += source_findings(root)
    if not found:
        try:
            found += sync_from_kleidos.recorded_findings(root)
            found += build.static_findings(root)
            found += metadata_findings(root)
        except (ValueError, KeyError, ET.ParseError, OSError) as error:
            found.append(f"the pages cannot be composed, so nothing built was compared: {error}")
    found += mark_findings(root, files)
    found += public_findings(root, files)
    return list(dict.fromkeys(found))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    parser.add_argument(
        "--root", type=Path, default=library.ROOT, help="the tree to check (default: this library)"
    )
    args = parser.parse_args(argv)
    found = findings(args.root.resolve())
    for line in found:
        print(line)
    if found:
        print(f"\n{len(found)} finding(s).")
        return 1
    print("check: the library keeps its rules.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
