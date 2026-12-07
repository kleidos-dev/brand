#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 José M. Requena Plens
# SPDX-License-Identifier: MIT
"""Hold the tree to its rules. Needs no browser; the pre-commit hook and CI run it.

    tools/check.py            check this repository
    tools/check.py --root X   check the copy of it at X (the tests plant defects in one)

What it holds:

- built:    every picture's bytes are the recorded ones, none is stale against its source, its row
            or the brand files it was drawn from, and the README's tables are current
            (tools/export.py --check --static);
- pack:     every repository has a card and every card a row; every file answers to a platform rule
            and weighs less than its limit; nothing in png/ or previews/ is unlisted;
- sources:  each source keeps brand's source rules (layers, plain shapes, token colors, the two
            families, no opacity, filter or picture) and opens with the license header; its lockup
            is the one brand's logo files draw;
- mark:     every copy of the mark is brand's, shape for shape; the keyhole is never drawn without
            its ring; an image of the mark alone holds the mark where pack.json says and nothing
            else;
- keep:     words, lockup, mark and motif stay inside each image's safe area, by geometry and on the
            painted pixels of every exported file; a card's safe area is inside the 1.91:1 crop;
- series:   every member of pack.json's series keeps its template's ground layer (the band and
            the rule), its title's two lines in their place, size and colors, its mark and its
            guides; in each, the title stays inside its guide, every other shape in the band
            inside the glyph's square, the boards and their shelves inside the stage, and no word,
            mark or board's screen reaches into the corner a badge covers;
- cards:    one template; each motif in the motifs' line language, inside its box and standing on
            the shelf; the words inside their column; the line still readable at 400 px, title and
            mark at 320;
- banners:  one template; each README banner's words inside their column and its motif on the shelf;
            the text block and the motif's box centered on the middle; the mark readable at 279 px,
            the line and the label at 823; the light file is the dark file plus its ground; each
            file is what its row gives, byte for byte, under the rule's weight; every file a README
            listed under readme_banners.consumers reads by its address is here, and every banner has
            a reader;
- licenses: every license tag of the pack is GPL-3.0-or-later (the artwork and the pack's data) or
            MIT (the tooling); no font file and no picture out of place; the pack holds no
            LICENSES/ folder, LICENSE or REUSE.toml of its own (brand's, at its root, cover it,
            held by brand's tools/check.py);
- metadata: every picture carries brand's metadata profile (kleidos_brand.meta), exactly as its
            record in tools/records.py gives it, before its pixels; its license and holders are
            brand's REUSE.toml for its path; no value holds an address, a path, a host, a machine's
            time or a tool's name, nor an identity pattern of the private deny-list (the
            KLEIDOS_DENY_EXTRA secret, or brand's tools/deny-local.txt; CI fails without it, a local
            run warns); tools/check_metadata.py runs this rule alone;
- public:   nothing private in any file of the pack, whatever its folder; no board drawing (the
            fronts are brand's copies under boards/, read from there; the boards banner,
            svg/readme/boards/, draws them with their unlock screens as inner PNGs, as the boards
            card does in pixels); no registered-trademark sign.
"""

from __future__ import annotations

import argparse
import os
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))

import cards
import export
import pack
import readme_banners
import records
import source
from kleidos_brand import PROJECT_CONTACT, SVG_HEADER, mark, meta, public_tree, svg_rules, tokens

ALLOWED_LICENSES = frozenset({"GPL-3.0-or-later", "MIT"})
#: The project's contact: the one address a file may hold (brand's ``PROJECT_CONTACT``).
ALLOWED_EMAILS = frozenset({PROJECT_CONTACT})
PICTURE_DIRS = ("png", "previews")
#: The folder of generated pictures that draw the board fronts, screens embedded: the boards banner.
BOARD_PICTURES = ("svg/readme/boards",)
#: The share of the canvas an image of the mark alone must fill with its ring, at least.
MARK_ALONE_FILL = 0.69
#: The names of brand's licensing files, which the pack holds none of: brand's cover it.
BRAND_LICENSING = frozenset({"LICENSES", "LICENSE", "REUSE.toml"})
#: What brand's license_findings says of a tree with no licensing files: the pack is one.
NO_LICENSING_OF_ITS_OWN = frozenset(
    {"REUSE.toml: missing", *(f"LICENSES/{name}.txt: missing" for name in ALLOWED_LICENSES)}
)


def tracked(root: Path) -> list[Path]:
    """Return the pack's own files, relative to it: the rest of brand is held by brand's checks."""
    return public_tree.tracked(root)


def licensing_findings(files: list[Path]) -> list[str]:
    """Return every file of the pack that is a licensing file of its own, at any depth."""
    return [
        f"{path.as_posix()}: the pack holds no license text, LICENSE or REUSE.toml of its own;"
        " brand's, at its root, cover it"
        for path in files
        if BRAND_LICENSING & set(path.parts)
    ]


def sources(root: Path) -> list[Path]:
    """Return every SVG source, relative to *root*."""
    return sorted(path.relative_to(root) for path in (root / pack.SRC_DIR).rglob("*.svg"))


def pack_findings(root: Path, data: dict[str, Any]) -> list[str]:
    found = cards.row_findings(data)
    found += readme_banners.row_findings(data)
    found += readme_banners.consumer_findings(root, data)
    listed: dict[str, str] = {}
    for image in pack.images(data):
        if not (root / image.source).is_file():
            found.append(f"pack.json: {image.source} does not exist")
        for output in image.outputs:
            name = output.file.as_posix()
            if name in listed:
                found.append(f"pack.json: {name} is listed twice")
            listed[name] = output.rule
            rule = data["rules"].get(output.rule)
            if rule is None:
                found.append(
                    f"pack.json: {name} answers to the rule {output.rule!r}, which pack.json does"
                    " not hold"
                )
            elif list(output.px) != rule["upload_px"]:
                found.append(
                    f"pack.json: {name} is {output.px[0]} x {output.px[1]}, and its rule asks for"
                    f" {rule['upload_px'][0]} x {rule['upload_px'][1]}"
                )
    card_rule = data["rules"].get(data["cards"]["rule"])
    if (
        card_rule is None
        or card_rule["upload_px"] != data["cards"]["px"]
        or card_rule["max_bytes"] > 1_000_000
    ):
        found.append(
            "pack.json: a card is drawn at its rule's size and weighs less than 1,000,000 bytes,"
            " GitHub's limit"
        )
    used = {image.source for image in pack.images(data)} | {
        Path(data["cards"]["template"]),
        readme_banners.template(data),
    }
    used |= {
        cards.motif_path(data, row.motif) for row in [*pack.rows(data), pack.template_row(data)]
    }
    for path in sources(root):
        if path not in used and path.parent != Path(data["cards"]["motifs"]):
            found.append(f"{path}: no image of pack.json is drawn from this source")
    for rule in data["rules"].values():
        for key in (
            "platform",
            "asset",
            "upload_px",
            "max_bytes",
            "formats",
            "crop",
            "safe_zone",
            "where",
            "source",
            "read",
        ):
            if key not in rule:
                found.append(
                    f"pack.json: the rule for {rule.get('asset', '?')} does not say its {key}"
                )
    return found


def source_findings(root: Path, files: list[Path]) -> list[str]:
    brand = pack.brand_root(root)
    values = tokens.resolve(tokens.load(brand))
    colors = tokens.palette(tokens.load(brand))
    inks = frozenset({values["social.ink"], values["social.light.ink"]})
    shapes = mark.shapes(brand)
    found = []
    # The mark's rule holds in every SVG of the tree, not only in the sources.
    for path in sorted({*files, *sources(root)}):
        if path.suffix == ".svg":
            found += mark.findings(root / path, shapes, inks, path.as_posix())
    for path in sources(root):
        name = path.as_posix()
        found += svg_rules.findings(root / path, colors, brand, name)
        if not (root / path).read_text(encoding="utf-8").startswith(SVG_HEADER):
            found.append(f"{name}: does not open with the license header")
        try:
            if not source.lockup_matches(source.parse(root / path), brand):
                found.append(
                    f"{name}: its lockup is not the one brand's logo files draw; paste the group"
                    " again from logo/svg/kleidos-lockup-horizontal-for-dark.svg"
                )
        except ET.ParseError:
            continue
    return found


def mark_alone_findings(collected: export.Collected) -> list[str]:
    found = []
    for image in pack.images(collected.data):
        if image.mark_alone is None:
            continue
        drawing = collected.sources[image.source]
        expected = (
            float(image.mark_alone["center"][0]),
            float(image.mark_alone["center"][1]),
            float(image.mark_alone["scale"]),
        )
        if drawing.marks != [expected]:
            found.append(
                f"{image.source}: an image of the mark alone holds the mark once, at {expected}; it"
                f" holds {drawing.marks}"
            )
            continue
        if (
            drawing.words
            or drawing.lockup is not None
            or drawing.motif is not None
            or drawing.shapes is not None
        ):
            found.append(
                f"{image.source}: an image of the mark alone holds the mark and nothing else"
            )
        ring = drawing.mark_boxes()[0]
        if (ring[2] - ring[0]) / drawing.size[0] < MARK_ALONE_FILL:
            found.append(
                f"{image.source}: the ring fills {(ring[2] - ring[0]) / drawing.size[0]:.0%} of the"
                f" picture; alone, it fills at least {MARK_ALONE_FILL:.0%}"
            )
    return found


def _intersects(box: source.Box, other: source.Box) -> bool:
    return box[0] < other[2] and other[0] < box[2] and box[1] < other[3] and other[1] < box[3]


def series_frame(tree: ET.Element) -> dict[str, Any]:
    """Return what a member of the series shares with its template: the ground layer, the title's
    lines without their words, the marks and the guides."""
    named = source.by_id(tree)

    def canon(element: ET.Element | None) -> Any:
        if element is None:
            return None
        return [
            (source.tag(child), tuple(sorted(child.attrib.items())), canon(child) or [])
            for child in element
        ]

    return {
        "the ground layer": canon(named.get("ground")),
        "the guides": canon(named.get("guides")),
        "the title's lines": [
            tuple(sorted(named[key].attrib.items())) if key in named else None
            for key in ("title.0", "title.1")
        ],
        "the mark": [
            element.get("transform")
            for element in tree.iter()
            if "mark" in element.get("class", "").split()
        ],
    }


def series_placed_findings(
    path: Path, tree: ET.Element, guides: dict[str, source.Box], fronts: list[Any]
) -> list[str]:
    """Return what of a series member's own drawing leaves its place: a shape that is neither in
    the glyph's square nor on the stage, and a board that is not on the stage.

    The title's lines, the mark and the shelves' boxes are held by the other rules of the series;
    the boards drawn in place of a shelf's box are measured as placed.
    """
    emblem, stage = guides.get("emblem"), guides.get("stage")
    if emblem is None or stage is None:
        return [f"{path}: a member of the series has an 'emblem' and a 'stage' guide"]
    content = source.by_id(tree).get("content")
    if content is None:
        return [f"{path}: has no content layer"]
    found = []

    def walk(parent: ET.Element) -> None:
        for element in parent:
            name = source.tag(element)
            if name in source.DESCRIPTIVE or element.get("id", "").startswith("title."):
                continue
            if "mark" in element.get("class", "").split() or element.get("data-boards"):
                continue
            if name == "g":
                if element.get("transform"):
                    found.append(f"{path}: a group in the content layer is moved; draw it in place")
                else:
                    walk(element)
                continue
            box = source.ink_box(element)
            if box is None:
                found.append(f"{path}: a <{name}> in the content layer cannot be measured")
            elif not (source.inside(box, emblem) or source.inside(box, stage)):
                found.append(
                    f"{path}: a <{name}> at ({box[0]:.0f}, {box[1]:.0f}, {box[2]:.0f},"
                    f" {box[3]:.0f}) is neither in the glyph's square nor on the stage"
                )

    walk(content)
    found += [
        f"{path}: the board {placed.front.name} leaves the stage"
        for placed in fronts
        if not source.inside(placed.box(), stage)
    ]
    return found


def series_findings(root: Path, collected: export.Collected) -> list[str]:
    """Return what breaks the series: a member that leaves its template's frame, a title past its
    guide, or a word, a mark or a board's screen in the badge's corner."""
    spec = collected.data.get("series")
    if spec is None:
        return []
    template = Path(spec["template"])
    found = []
    try:
        frame = series_frame(source.parse(root / template))
    except (OSError, ET.ParseError) as error:
        return [f"pack.json: the series template {template} cannot be read: {error}"]
    for member in [Path(path) for path in spec["members"]]:
        try:
            own = series_frame(source.parse(root / member))
        except (OSError, ET.ParseError) as error:
            found.append(f"pack.json: the series member {member} cannot be read: {error}")
            continue
        found += [
            f"{member}: {part} is not the series template's ({template})"
            for part, value in frame.items()
            if own[part] != value
        ]
    for path in [template, *(Path(path) for path in spec["members"])]:
        drawing = collected.sources.get(path)
        if drawing is None:
            found.append(f"pack.json: the series names {path}, which no image is drawn from")
            continue
        title, badge = drawing.guides.get("title"), drawing.guides.get("badge")
        if title is None or badge is None:
            found.append(f"{path}: a member of the series has a 'title' and a 'badge' guide")
            continue
        for key in ("title.0", "title.1"):
            placed = drawing.words.get(key)
            if placed is None:
                found.append(f"{path}: has no {key}")
            elif not source.inside(placed.box(), title):
                found.append(f"{path}: {key} ({placed.line.text!r}) runs past its guide")
        reached = [
            *(
                f"the words {key!r}"
                for key, placed in drawing.words.items()
                if _intersects(placed.box(), badge)
            ),
            *("the mark" for box in drawing.mark_boxes() if _intersects(box, badge)),
            *(
                f"the screen of {placed.front.name}"
                for placed in drawing.fronts
                if _intersects(placed.glass(), badge)
            ),
        ]
        found += [f"{path}: {what} reaches into the badge's corner" for what in reached]
        found += series_placed_findings(
            path, source.parse(root / path), drawing.guides, drawing.fronts
        )
    return found


def keep_findings(root: Path, collected: export.Collected) -> list[str]:
    found = []
    for drawing in collected.sources.values():
        found += source.keep_findings(drawing)
    for built in collected.cards:
        found += cards.card_findings(root, built)
    template = cards.card(root, collected.data, pack.template_row(collected.data))
    found += cards.card_findings(root, template)
    for banner in collected.banners:
        found += readme_banners.banner_findings(root, banner)
    for index in range(0, len(collected.banners), 2):
        found += readme_banners.pair_findings(collected.banners[index : index + 2])
    for path, drawing in collected.drawings.items():
        if (root / path).is_file():
            found += source.painted_findings(path.as_posix(), (root / path).read_bytes(), drawing)
    return found


def metadata_findings(
    root: Path, collected: export.Collected, only: set[str] | None = None
) -> list[str]:
    """Return what in the pictures' metadata breaks the profile beyond its bytes (those are
    export.static_findings').

    :param only: Check these pictures alone (as the repository names them).
    """
    found = []
    identity, loaded = meta.identity_patterns()
    if loaded == "missing":
        # In CI a missing list is a finding, unless KLEIDOS_DENY_OPTIONAL=1 says the job
        # cannot read the secret (the kit's tests job, which gets none: the pictures job
        # checks identity with it), as brand's check does.
        if (
            os.environ.get("GITHUB_ACTIONS") == "true"
            and os.environ.get(meta.DENY_OPTIONAL_ENV) != "1"
        ):
            found.append(
                "tools/check.py: M004: the private deny-list is not loaded; set the"
                f" {meta.DENY_ENV} secret"
            )
        else:
            print(
                f"warning: no private deny-list ({meta.DENY_ENV}, or {meta.DENY_LOCAL.name} in"
                " brand's tools/); identity patterns not checked",
                file=sys.stderr,
            )
    for picture in collected.pictures:
        name = picture.path.as_posix()
        if only is not None and name not in only:
            continue
        spdx, holders = meta.reuse_truth(pack.brand_root(root), pack.in_brand(picture.path))
        if (picture.meta.spdx, picture.meta.holders) != (spdx, holders):
            found.append(
                f"{name}: M003: its record says {picture.meta.spdx} by {picture.meta.holders};"
                f" brand's REUSE.toml says {spdx} by {holders}"
            )
        if (
            picture.meta.own_license != records.OWN_LICENSE
            or records.OWN_LICENSE not in meta.spdx_ids(spdx)
        ):
            found.append(
                f"{name}: M003: the license of the artwork, {records.OWN_LICENSE}, is not in"
                f" brand's REUSE.toml expression {spdx!r}"
            )
        if picture.meta.digital_source_type != records.SOURCE_TYPE:
            found.append(
                f"{name}: M012: a picture of this pack is a digitalCreation, not a"
                f" {picture.meta.digital_source_type}"
            )
        found += meta.deny_findings(name, meta.xmp_values(picture.meta), identity)
    return found


def findings(root: Path = pack.ROOT) -> list[str]:
    """Return everything in the tree at *root* that breaks a rule."""
    files = tracked(root)
    found: list[str] = []
    try:
        data = pack.load(root)
        found += pack_findings(root, data)
        found += cards.motif_findings(root, data)
    except (ValueError, KeyError, OSError) as error:
        return [f"pack.json cannot be read, so nothing else was checked: {error!r}"]
    found += source_findings(root, files)
    try:
        found += export.static_findings(root)
        collected = export.collect(root)
        found += mark_alone_findings(collected)
        found += keep_findings(root, collected)
        found += series_findings(root, collected)
        found += metadata_findings(root, collected)
    except (ValueError, KeyError, ET.ParseError, OSError, StopIteration) as error:
        found.append(f"the sources cannot be made ready, so nothing drawn was compared: {error}")
    # The license tags of the pack's own files. The pack has no LICENSES/ or REUSE.toml (brand's
    # cover it), so only their absence is left out; any it holds is refused.
    found += licensing_findings(files)
    found += [
        line
        for line in public_tree.license_findings(root, files, ALLOWED_LICENSES)
        if line not in NO_LICENSING_OF_ITS_OWN
    ]
    found += public_tree.font_findings(root, files, {})
    found += [
        line
        for line in public_tree.findings(
            root,
            files,
            PICTURE_DIRS,
            ALLOWED_EMAILS,
            board_dirs=BOARD_PICTURES,
            license_texts=False,
        )
        if not (
            line.endswith(": embeds a picture")
            and line.startswith(tuple(f"{folder}/" for folder in BOARD_PICTURES))
        )
    ]
    return list(dict.fromkeys(found))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    parser.add_argument(
        "--root", type=Path, default=pack.ROOT, help="the tree to check (default: this repository)"
    )
    args = parser.parse_args(argv)
    found = findings(args.root.resolve())
    for line in found:
        print(line)
    if found:
        print(f"\n{len(found)} finding(s).")
        return 1
    print("check: the tree keeps its rules.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
