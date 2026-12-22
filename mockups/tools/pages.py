# SPDX-FileCopyrightText: 2026 José M. Requena Plens
# SPDX-License-Identifier: MIT
"""A page of the library, composed from its template, the library's data and the captures.

Three kinds of page, each from its template under ``src/``:

- an area page (``page.svg``): the scenes of one area on one class, each in a
  token frame at the panel's size times the class's scale, with its words
  beside or under it (``frame.svg`` sets their type and colors): the
  provenance badge, the scene's name and state, a note, the line of the
  firmware that draws it, and the input legend, one row per input: its key
  chip, the gesture (a short press, a hold and for how long, a repeat, a
  double press, a tap, a swipe) and what it does;
- a fleet page (``fleet.svg``): one scene of the same area on each class, at
  one scale, side by side, without the input legends the area pages carry;
- a cover (``cover.svg``): the class, its boards and its inputs, the ten
  areas, and the class's boards on a shelf, the only place a board is drawn.

The frames are rectangles in token colors, never a drawing of a device: the
board fronts are the boards repository's, on the covers alone. Each capture
is enlarged pixel for pixel (nearest neighbor) before it is embedded, so no
browser smooths it. Every word is set as outlines from the pinned Mona Sans;
a CoreInk page, its cover too, is drawn on the paper ground, in the light
ground's roles.
"""

from __future__ import annotations

import base64
import copy
import hashlib
import io
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

import layout
import library
from kleidos_brand import SVG_HEADER, boards, logo, meta, png, svgtext, tokens, xmlsafe

SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)
#: What a page leaves of its template: the guides go, and the attributes that only told the
#: builder something.
DESCRIPTIVE = frozenset({"title", "desc", "metadata"})
#: The colors of a dark page and the paper page's role for each (tokens ``social`` and
#: ``social.light``); the plate under a capture becomes the light hairline.
PAPER_ROLES = {
    "social.ground": "social.light.ground",
    "social.ink": "social.light.ink",
    "social.ink-2": "social.light.ink-2",
    "social.signal": "social.light.signal",
    "social.rule": "social.light.rule",
    "social.plate": "social.light.rule",
}
#: Space between the parts of a scene's words, in user units.
BADGE_PAD = 12.0
CHIP_PAD = 22.0
CHIP_GAP = 16.0
KEY_PAD = 12.0
KEY_MIN = 64.0
PART_GAP = 18.0
ROW_GAP = 16.0
GESTURE_GAP = 14.0
#: The decimal sign each language writes a duration with.
DECIMAL = {"en": "."}


def tag(element: ET.Element) -> str:
    return element.tag.rsplit("}", 1)[-1]


def number(value: float) -> str:
    """Write a coordinate with at most two decimals."""
    rounded = round(value, 2)
    return str(int(rounded)) if rounded == int(rounded) else f"{rounded:.2f}".rstrip("0")


def by_id(tree: ET.Element) -> dict[str, ET.Element]:
    return {element.get("id", ""): element for element in tree.iter() if element.get("id")}


def parents_of(tree: ET.Element) -> dict[ET.Element, ET.Element]:
    return {child: parent for parent in tree.iter() for child in parent}


def remove(tree: ET.Element, element: ET.Element) -> None:
    parents_of(tree)[element].remove(element)


def rect_box(element: ET.Element) -> layout.Box:
    x, y = float(element.get("x", "0")), float(element.get("y", "0"))
    return x, y, x + float(element.get("width", "0")), y + float(element.get("height", "0"))


def style_of(element: ET.Element) -> layout.Style:
    """Return how a template's ``<text>`` is set."""
    opsz = None
    if element.get("style"):
        match = svgtext.OPSZ.fullmatch(element.get("style", ""))
        opsz = float(match.group(1)) if match else None
    return layout.Style(
        family=element.get("font-family", "Mona Sans"),
        size=float(element.get("font-size", "16")),
        weight=float(element.get("font-weight", "400")),
        fill=element.get("fill", "#000000"),
        stretch=float(element.get("font-stretch", "100%").rstrip("%")),
        opsz=opsz,
        spacing=float(element.get("letter-spacing", "0em").removesuffix("em")),
        upper=element.get("data-case") == "upper",
    )


def text(
    parent: ET.Element,
    style: layout.Style,
    x: float,
    y: float,
    words: str,
    anchor: str = "start",
    runs: tuple[tuple[str, str], ...] = (),
) -> ET.Element:
    """Add a ``<text>`` set in *style* to *parent*; *runs* are further words, each in its own
    color."""
    attributes = {
        "x": number(x),
        "y": number(y),
        "font-size": number(style.size),
        "font-family": style.family,
        "font-weight": number(style.weight),
        "letter-spacing": f"{number(style.spacing)}em",
        "fill": style.fill,
    }
    if style.family == "Mona Sans":
        attributes["font-stretch"] = f"{number(style.stretch)}%"
        if style.opsz is not None:
            attributes["style"] = f"font-variation-settings:'opsz' {number(style.opsz)}"
    if anchor != "start":
        attributes["text-anchor"] = anchor
    if style.upper:
        attributes["data-case"] = "upper"
    element = ET.SubElement(parent, f"{{{SVG_NS}}}text", attributes)
    element.text = words
    for piece, fill in runs:
        span = ET.SubElement(element, f"{{{SVG_NS}}}tspan", {"fill": fill})
        span.text = piece
    return element


def set_words(element: ET.Element, words: str) -> None:
    for child in list(element):
        element.remove(child)
    element.text = words


def split_at(word: str, style: layout.Style, room: float, separators: str) -> list[str]:
    """Return a word that has no space broken after its *separators* into lines no wider than
    *room* (a scene's id at its hyphens, a firmware path at its slashes, colon and underscores)."""
    pieces = re.findall(rf"[^{re.escape(separators)}]*[{re.escape(separators)}]?", word)
    lines: list[str] = []
    current = ""
    for piece in (piece for piece in pieces if piece):
        if current and layout.width(current + piece, style) > room:
            lines.append(current)
            current = piece
        else:
            current += piece
    lines.append(current)
    if any(layout.width(line, style) > room for line in lines):
        raise ValueError(f"{word!r} cannot be broken to fit {room:.0f} px")
    return lines


def lockup_children(brand: Path, ground: str) -> list[ET.Element]:
    """Return the shapes of brand's horizontal lockup for the page's ground."""
    stem = "kleidos-lockup-horizontal-for-" + ("light" if ground == "paper" else "dark")
    chosen = next(item for item in logo.build(brand) if item.stem == stem)
    drawn = xmlsafe.fromstring(chosen.svg)
    return [child for child in drawn if tag(child) not in DESCRIPTIVE]


def paste_lockup(holder: ET.Element, brand: Path, ground: str) -> None:
    for child in list(holder):
        holder.remove(child)
    holder.extend(lockup_children(brand, ground))


def recolor(tree: ET.Element, roles: dict[str, str], skip: set[ET.Element]) -> None:
    """Paint every fill and stroke outside *skip* in its paper role."""
    for element in tree.iter():
        if element in skip:
            continue
        for key in ("fill", "stroke"):
            value = element.get(key)
            if value and value.lower() in roles:
                element.set(key, roles[value.lower()])


def paper_roles(brand: Path) -> dict[str, str]:
    values = tokens.resolve(tokens.load(brand))
    return {values[dark].lower(): values[light].lower() for dark, light in PAPER_ROLES.items()}


def enlarged(path: Path, scale: int) -> bytes:
    """Return a capture's pixels enlarged *scale* times, nearest neighbor, as a bare PNG."""
    from PIL import Image

    with Image.open(path) as opened:
        pixels = opened.convert("RGB")
    big = pixels.resize((pixels.width * scale, pixels.height * scale), Image.Resampling.NEAREST)
    return png.encode(big)


def pixels_digest(path: Path) -> str:
    """Return the SHA-256 of a picture's pixels alone, whatever its file holds besides."""
    from PIL import Image

    with Image.open(path) as opened:
        return hashlib.sha256(opened.convert("RGB").tobytes()).hexdigest()


#: The secret scan's rule for a bare hardware address (``mac-address-bare`` of
#: ``.gitleaks-mac.toml``): a word naming an address, then twelve hex digits. Base64 is letters
#: and digits, so a long run of it can spell one by chance; ``encoded`` breaks every such run with
#: a line break, which a data URL's base64 decoder skips (whitespace is no part of the data), so
#: no page reads as a leak.
ADDRESS_LIKE = re.compile(
    r"(?i)(?:mac|addr|bssid)[a-z0-9_]*[\"']?[ \t]*[:=]?[ \t]*[\"']?(?:0x)?"
    r"([0-9a-f]{12})(?:[^0-9a-f]|$)"
)


def encoded(data: bytes) -> str:
    """Return *data* in base64, a line break before every run the secret scan reads as an
    address."""
    text = base64.b64encode(data).decode("ascii")
    while match := ADDRESS_LIKE.search(text):
        text = text[: match.start(1)] + "\n" + text[match.start(1) :]
    return text


def image(parent: ET.Element, box: layout.Box, data: bytes) -> None:
    """Add a picture, its pixels embedded, stretched to *box*."""
    attributes = {
        "x": number(box[0]),
        "y": number(box[1]),
        "width": number(box[2] - box[0]),
        "height": number(box[3] - box[1]),
        "preserveAspectRatio": "none",
        "href": "data:image/png;base64," + encoded(data),
    }
    ET.SubElement(parent, f"{{{SVG_NS}}}image", attributes)


# --- Words ---------------------------------------------------------------------------------


def duration(ms: int, lang: str) -> str:
    """Return a duration as a legend writes it, to the millisecond: ``2 s``, ``0.6 s``,
    ``1.001 s`` (``0,6 s`` but in English)."""
    seconds = f"{ms / 1000:.3f}".rstrip("0").rstrip(".")
    return seconds.replace(".", DECIMAL.get(lang, ",")) + " s"


def cap(data: dict[str, Any], code: str, lang: str) -> str:
    """Return what an input's chip prints in *lang*: its word in that language when its code is a
    word (``caps`` in ``library.json``), else its code."""
    labels = data.get("caps", {}).get(code)
    return str(labels[lang]) if isinstance(labels, dict) else code


def gesture_words(data: dict[str, Any], action: library.Action, lang: str) -> str:
    """Return how a legend names an action's gesture: its word, and its duration when it has one."""
    words = data["gestures"][action.gesture][lang]
    return words if action.ms is None else f"{words} {duration(action.ms, lang)}"


class Column:
    """A column of words that grows downward from the top of its box and refuses to overflow it."""

    def __init__(self, parent: ET.Element, box: layout.Box, name: str) -> None:
        self.parent, self.box, self.name = parent, box, name
        self.top = box[1]

    @property
    def room(self) -> float:
        return self.box[2] - self.box[0]

    def lines(self, lines: list[str], style: layout.Style, x: float | None = None) -> None:
        left = self.box[0] if x is None else x
        for line in lines:
            baseline = self.top + style.size * 0.8
            text(self.parent, style, left, baseline, line)
            self.top += style.leading
        self.fits()

    def gap(self, space: float) -> None:
        self.top += space

    def fits(self) -> None:
        if self.top > self.box[3] + 0.5:
            raise ValueError(
                f"{self.name}: its words run {self.top - self.box[3]:.0f} px past their box"
            )


def scene_words(
    column: Column,
    frame: dict[str, ET.Element],
    data: dict[str, Any],
    scene: library.Scene,
    lang: str,
    legend: bool = True,
    legend_right: float | None = None,
) -> None:
    """Set a scene's words in *column*: badge, name, state, note, firmware line, input legend.
    Where *legend_right* is given, a legend too long for one column takes a second one there."""
    badge_style = style_of(frame["badge-label"])
    badge_rect = frame["badge"]
    badge_height = float(badge_rect.get("height", "36"))
    label = data["provenance"][scene.provenance][lang]
    try:
        lines = layout.wrap(label, badge_style, column.room - 2 * BADGE_PAD)
    except ValueError as error:
        raise ValueError(f"{scene.key}: its badge is wider than its column ({error})") from error
    height = badge_height + (len(lines) - 1) * badge_style.leading
    ET.SubElement(
        column.parent,
        f"{{{SVG_NS}}}rect",
        {
            "x": number(column.box[0]),
            "y": number(column.top),
            "width": number(max(layout.width(line, badge_style) for line in lines) + 2 * BADGE_PAD),
            "height": number(height),
            "rx": badge_rect.get("rx", "6"),
            "fill": badge_rect.get("fill", "#2e3033"),
        },
    )
    offset = float(frame["badge-label"].get("y", "0")) - float(badge_rect.get("y", "0"))
    for index, line in enumerate(lines):
        baseline = column.top + offset + index * badge_style.leading
        text(column.parent, badge_style, column.box[0] + BADGE_PAD, baseline, line)
    column.top += height - badge_height
    column.gap(badge_height + PART_GAP)

    name_style = style_of(frame["scene"])
    column.lines(split_at(scene.id, name_style, column.room, "-"), name_style)
    if scene.state is not None:
        state_fill = next(iter(frame["scene"])).get("fill", name_style.fill)
        state_style = layout.Style(**{**name_style.__dict__, "fill": state_fill})
        column.lines(split_at(f"@{scene.state}", state_style, column.room, "-"), state_style)
    column.gap(PART_GAP / 2)
    note_style = style_of(frame["note"])
    column.lines(layout.wrap(scene.note[lang], note_style, column.room), note_style)
    column.gap(PART_GAP / 2)
    source_style = style_of(frame["source"])
    column.lines(split_at(scene.source, source_style, column.room, "/:_"), source_style)
    if not legend or not scene.actions:
        return
    trial = Column(ET.Element("g"), column.box, column.name)
    trial.top = column.top
    try:
        legend_block(trial, frame, data, scene, lang)
    except ValueError:
        if legend_right is None:
            raise
    else:
        legend_block(column, frame, data, scene, lang)
        return
    legend_block(column, frame, data, scene, lang, legend_right)


def legend_block(
    column: Column,
    frame: dict[str, ET.Element],
    data: dict[str, Any],
    scene: library.Scene,
    lang: str,
    right: float | None = None,
) -> None:
    """Set the input legend under a rule: its title, then one row per action. Given *right*, the
    rule runs to it and the rows take two columns as wide as *column*, the second beside the
    first, so a long legend under a lone frame uses the row's free room instead of running out."""
    column.gap(PART_GAP)
    rule = frame["rule"]
    ET.SubElement(
        column.parent,
        f"{{{SVG_NS}}}line",
        {
            "x1": number(column.box[0]),
            "y1": number(column.top),
            "x2": number(column.box[2] if right is None else right),
            "y2": number(column.top),
            "stroke": rule.get("stroke", "#2e3033"),
            "stroke-width": rule.get("stroke-width", "2"),
        },
    )
    column.gap(PART_GAP + 6)
    title_style = style_of(frame["legend-title"])
    column.lines(layout.wrap(data["words"]["legend"][lang], title_style, column.room), title_style)
    column.gap(PART_GAP / 2)
    if right is None:
        legend_rows(column, frame, data, scene, lang, scene.actions)
        return
    left, width, bottom = column.box[0], column.room, column.box[3]
    half = (len(scene.actions) + 1) // 2
    for index, actions in enumerate((scene.actions[:half], scene.actions[half:])):
        x = left + index * (width + layout.GUTTER)
        part = Column(column.parent, (x, column.top, x + width, bottom), column.name)
        legend_rows(part, frame, data, scene, lang, actions)


def legend_rows(
    column: Column,
    frame: dict[str, ET.Element],
    data: dict[str, Any],
    scene: library.Scene,
    lang: str,
    actions: tuple[library.Action, ...],
) -> None:
    """Set one row per action of *actions*: the key chip, the gesture and its duration, then what
    it does. The chips are as wide as the widest of all the scene's actions, so two columns of
    one legend line up."""
    key = frame["key"]
    key_style, gesture_style, does_style = (
        style_of(frame["key-label"]),
        style_of(frame["gesture"]),
        style_of(frame["does"]),
    )
    key_height = float(key.get("height", "36"))
    baseline_offset = float(frame["key-label"].get("y", "0")) - float(key.get("y", "0"))
    chip = max(
        KEY_MIN,
        *(
            layout.width(cap(data, action.input, lang), key_style) + 2 * KEY_PAD
            for action in scene.actions
        ),
    )
    words_left = column.box[0] + chip + GESTURE_GAP
    room = column.box[2] - words_left
    for action in actions:
        top = column.top
        ET.SubElement(
            column.parent,
            f"{{{SVG_NS}}}rect",
            {
                "x": number(column.box[0] + 1),
                "y": number(top + 1),
                "width": number(chip - 2),
                "height": number(key_height - 2),
                "rx": key.get("rx", "6"),
                "fill": "none",
                "stroke": key.get("stroke", "#9aa3ad"),
                "stroke-width": key.get("stroke-width", "2"),
            },
        )
        baseline = top + baseline_offset
        text(
            column.parent,
            key_style,
            column.box[0] + chip / 2,
            baseline,
            cap(data, action.input, lang),
            "middle",
        )
        gesture = gesture_words(data, action, lang)
        lines = layout.wrap(gesture, gesture_style, room)
        for index, line in enumerate(lines):
            text(
                column.parent,
                gesture_style,
                words_left,
                baseline + index * gesture_style.leading,
                line,
            )
        last = baseline + (len(lines) - 1) * gesture_style.leading
        for line in layout.wrap(action.does[lang], does_style, room):
            last += does_style.leading
            text(column.parent, does_style, words_left, last, line)
        column.top = max(top + key_height, last + does_style.size * 0.3) + ROW_GAP
        column.fits()


# --- Pages ---------------------------------------------------------------------------------


def template(root: Path, kind: str) -> ET.Element:
    return xmlsafe.parse(root / library.TEMPLATES[kind])


def frame_parts(root: Path) -> dict[str, ET.Element]:
    return by_id(xmlsafe.parse(root / library.FRAME_TEMPLATE))


def board_names(root: Path, slugs: list[str]) -> list[str]:
    listed = boards.load(library.brand_root(root))["boards"]
    return [listed[slug]["name"] for slug in slugs]


def chips(named: dict[str, ET.Element], texts: list[tuple[str, str]], right: float) -> float:
    """Set the header's chips right-aligned at *right* (the last of *texts* rightmost), remove the
    template's unused ones, and return the left edge of the leftmost."""
    left = right
    for name, words in reversed(texts):
        element, box = named[name], named[f"{name}-box"]
        style = style_of(element)
        set_words(element, words)
        width = layout.width(words, style) + 2 * CHIP_PAD
        left -= width
        box.set("x", number(left))
        box.set("width", number(width))
        element.set("x", number(left + CHIP_PAD))
        left -= CHIP_GAP
    return left + CHIP_GAP


def footer(named: dict[str, ET.Element], data: dict[str, Any], digest: str) -> None:
    set_words(named["footer-version"], f"v{data['firmware']['version']} · {digest[:12]}")


def finish(tree: ET.Element, root: Path, ground: str) -> str:
    """Return the page as the published file is before its metadata: the guides and the
    builder's attributes gone, the words outlined, the paper roles painted (on all but the lockup,
    already drawn for its ground, and the board fronts, which keep their own colors)."""
    named = by_id(tree)
    if "guides" in named:
        tree.remove(named["guides"])
    for element in tree.iter():
        for key in [
            key for key in element.attrib if key.startswith("data-") and key != "data-case"
        ]:
            del element.attrib[key]
    if ground == "paper":
        holder = named.get("lockup")
        skip = set(holder.iter()) if holder is not None else set()
        for group in tree.iter(f"{{{SVG_NS}}}g"):
            if group.get("class") == "boards":
                skip |= set(group.iter())
        recolor(tree, paper_roles(library.brand_root(root)), skip)
    svgtext.outline(tree, library.brand_root(root))
    ET.indent(tree, "  ")
    return SVG_HEADER + ET.tostring(tree, encoding="unicode") + "\n"


def _drop(tree: ET.Element, named: dict[str, ET.Element], *names: str) -> None:
    for name in names:
        if name in named:
            remove(tree, named[name])


def header(
    tree: ET.Element,
    named: dict[str, ET.Element],
    data: dict[str, Any],
    page: library.Page,
    boards_line: str,
    chip_texts: list[tuple[str, str]],
) -> None:
    """Set the area's number and title, the boards' line and the chips; refuse a collision."""
    area = str(page.area)
    set_words(named["kicker"], area.split("-", 1)[0])
    kicker = style_of(named["kicker"])
    title_x = float(named["kicker"].get("x", "0")) + layout.width(area[:2], kicker) + 28
    named["title"].set("x", number(title_x))
    title_words = data["areas"][area][page.lang]
    set_words(named["title"], title_words)
    title_right = title_x + layout.width(title_words, style_of(named["title"]))
    set_words(named["boards"], boards_line)
    boards_left = float(named["boards"].get("x", "0")) - layout.width(
        boards_line, style_of(named["boards"])
    )
    if title_right + 48 > boards_left:
        raise ValueError(f"{page.stem}: the area's title runs into the boards' line")
    guide = rect_box(named["chips"])
    left = chips(named, chip_texts, guide[2])
    if left < guide[0]:
        raise ValueError(f"{page.stem}: the chips run out of their guide")
    unused = {"chip-class", "chip-lang", "chip-variant", "chip-part"} - {
        name for name, _ in chip_texts
    }
    for name in unused:
        _drop(tree, named, name, f"{name}-box")


def part_chip(data: dict[str, Any], page: library.Page) -> list[tuple[str, str]]:
    """Return the chip that names a page's part of its area: ``2 / 3`` when the parts are
    numbered, the part itself (the screen a fleet page compares) when it is named."""
    if page.part is None:
        return []
    if not page.part.isdigit():
        return [("chip-part", page.part)]
    siblings = [
        other
        for other in library.pages(data)
        if (other.kind, other.cls, other.area, other.variant, other.lang)
        == (page.kind, page.cls, page.area, page.variant, page.lang)
    ]
    return [("chip-part", f"{page.part} / {len(siblings)}")]


def area_page(root: Path, data: dict[str, Any], page: library.Page, digest: str) -> str:
    """Return an area page: the scenes of one area on one class."""
    by_key = library.scenes(data)
    cls = data["classes"][str(page.cls)]
    tree = template(root, "area")
    named = by_id(tree)
    paste_lockup(named["lockup"], library.brand_root(root), cls["ground"])
    chip_texts = part_chip(data, page) + [
        ("chip-class", cls["title"][page.lang]),
        ("chip-lang", page.lang),
    ]
    if page.variant:
        chip_texts.append(("chip-variant", page.variant))
    names = board_names(root, cls["boards"])
    header(tree, named, data, page, " · ".join(names), chip_texts)
    footer(named, data, digest)
    frame = frame_parts(root)
    content = named["content"]
    box = rect_box(named["frames"])
    scenes = [by_key[key] for key in page.scenes]
    for index, (scene, cell) in enumerate(
        zip(scenes, layout.cells(cls, len(scenes), box), strict=True), 1
    ):
        group = ET.SubElement(content, f"{{{SVG_NS}}}g", {"id": f"scene-{index}"})
        draw_frame(root, group, frame, cell.frame, scene, page.lang, cls["scale"])
        scene_words(
            Column(group, cell.words, f"{page.stem} {scene.key}"),
            frame,
            data,
            scene,
            page.lang,
            legend_right=cell.legend_right,
        )
    return finish(tree, root, cls["ground"])


def draw_frame(
    root: Path,
    parent: ET.Element,
    frame: dict[str, ET.Element],
    box: layout.Box,
    scene: library.Scene,
    lang: str,
    scale: int,
) -> None:
    """Draw a scene's token frame and its capture, enlarged pixel for pixel."""
    outline = frame["frame"]
    stroke = float(outline.get("stroke-width", "2"))
    ET.SubElement(
        parent,
        f"{{{SVG_NS}}}rect",
        {
            "x": number(box[0] - stroke / 2),
            "y": number(box[1] - stroke / 2),
            "width": number(box[2] - box[0] + stroke),
            "height": number(box[3] - box[1] + stroke),
            "fill": outline.get("fill", "#000000"),
            "stroke": outline.get("stroke", "#2e3033"),
            "stroke-width": number(stroke),
        },
    )
    image(parent, box, enlarged(root / scene.capture(lang), scale))


def fleet_page(root: Path, data: dict[str, Any], page: library.Page, digest: str) -> str:
    """Return a fleet page: one scene of one area on each class, at one scale, on one row."""
    by_key = library.scenes(data)
    tree = template(root, "fleet")
    named = by_id(tree)
    paste_lockup(named["lockup"], library.brand_root(root), "dark")
    classes = data["classes"]
    titles = [classes[name]["title"][page.lang] for name in library.CLASSES]
    chip_texts = part_chip(data, page) + [
        ("chip-class", data["words"]["fleet"][page.lang]),
        ("chip-lang", page.lang),
    ]
    header(tree, named, data, page, " · ".join(titles), chip_texts)
    footer(named, data, digest)
    frame = frame_parts(root)
    cells = layout.fleet_cells(classes, rect_box(named["frames"]))
    for index, key in enumerate(page.scenes, 1):
        scene = by_key[key]
        group = ET.SubElement(named["content"], f"{{{SVG_NS}}}g", {"id": f"scene-{index}"})
        cell = cells[scene.cls]
        draw_frame(root, group, frame, cell.frame, scene, page.lang, layout.FLEET_SCALE)
        column = Column(group, cell.words, f"{page.stem} {scene.key}")
        scene_words(column, frame, data, scene, page.lang, legend=False)
    return finish(tree, root, "dark")


def cover(root: Path, data: dict[str, Any], page: library.Page, digest: str) -> str:
    """Return a class's cover: its name, boards and inputs, the areas, the boards on a shelf, on
    the class's ground."""
    brand = library.brand_root(root)
    cls = data["classes"][str(page.cls)]
    lang = page.lang
    tree = template(root, "cover")
    named = by_id(tree)
    paste_lockup(named["lockup"], brand, cls["ground"])
    chips(named, [("chip-lang", lang)], rect_box(named["chip-lang-box"])[2])
    set_words(named["kicker"], data["words"]["library"][lang])
    set_words(named["title"], cls["title"][lang])
    set_words(named["boards"], " · ".join(board_names(root, cls["boards"])))
    set_words(named["inputs-title"], data["words"]["inputs"][lang])
    set_words(named["areas-title"], data["words"]["areas"][lang])
    content = named["content"]
    inputs_box = rect_box(named["inputs"])
    key, key_label, input_name = named["input-key"], named["input-key-label"], named["input-name"]
    step = min(60.0, (inputs_box[3] - inputs_box[1]) / max(len(cls["inputs"]), 1))
    key_style = style_of(key_label)
    chip = max(
        KEY_MIN,
        *(layout.width(cap(data, code, lang), key_style) + 2 * KEY_PAD for code in cls["inputs"]),
    )
    for index, (code, names) in enumerate(cls["inputs"].items()):
        dy = index * step
        rect = copy.deepcopy(key)
        rect.attrib.pop("id")
        rect.set("y", number(float(key.get("y", "0")) + dy))
        rect.set("width", number(chip))
        content.append(rect)
        baseline = float(key_label.get("y", "0")) + dy
        x0 = float(key.get("x", "0"))
        text(content, key_style, x0 + chip / 2, baseline, cap(data, code, lang), "middle")
        name_style = style_of(input_name)
        if layout.width(names[lang], name_style) > inputs_box[2] - x0 - chip - 24:
            raise ValueError(f"{page.stem}: the input {code}'s name is wider than its column")
        text(content, name_style, x0 + chip + 24, baseline, names[lang])
    _drop(tree, named, "input-key", "input-key-label", "input-name")
    areas_box = rect_box(named["areas"])
    number_el, title_el = named["area-number"], named["area-title"]
    per_column = (len(library.AREAS) + 1) // 2
    column_width = (areas_box[2] - areas_box[0]) / 2
    row_step = (areas_box[3] - areas_box[1]) / per_column
    for index, area in enumerate(library.AREAS):
        column, row = divmod(index, per_column)
        dx, dy = column * column_width, row * row_step
        text(
            content,
            style_of(number_el),
            float(number_el.get("x", "0")) + dx,
            float(number_el.get("y", "0")) + dy,
            area[:2],
        )
        title_x = float(title_el.get("x", "0")) + dx
        title_style = style_of(title_el)
        words = data["areas"][area][lang]
        if title_x + layout.width(words, title_style) > areas_box[0] + dx + column_width - 16:
            raise ValueError(f"{page.stem}: the area title {words!r} is wider than its column")
        text(content, title_style, title_x, float(title_el.get("y", "0")) + dy, words)
    _drop(tree, named, "area-number", "area-title")
    named["shelf"].set("data-boards", " ".join(cls["boards"]))
    footer(named, data, digest)
    placements = boards.fill(tree, brand)
    for placed in placements:
        left, top, right, bottom = placed.glass()
        pixels = meta.png_bare((brand / boards.screen_path(placed.slug)).read_bytes())
        image(content, (left, top, right, bottom), pixels)
    return finish(tree, root, cls["ground"])


def compose(root: Path, data: dict[str, Any], page: library.Page, digest: str) -> str:
    """Return the SVG of *page*, before its metadata."""
    if page.kind == "cover":
        return cover(root, data, page, digest)
    if page.kind == "fleet":
        return fleet_page(root, data, page, digest)
    return area_page(root, data, page, digest)


def canvas(page: library.Page) -> tuple[int, int]:
    return layout.FLEET_CANVAS if page.kind == "fleet" else layout.CANVAS


INNER_PICTURE = re.compile(r"data:image/png;base64,((?:[A-Za-z0-9+/=]|&#10;|\n)+)")


def normalized(svg: str) -> str:
    """Return *svg* with each embedded picture given as the digest of its pixels, so two encoders
    of the same pixels compare equal."""
    from PIL import Image

    def pixels(match: re.Match[str]) -> str:
        data = re.sub(r"&#10;|\n", "", match.group(1))
        with Image.open(io.BytesIO(base64.b64decode(data))) as opened:
            return "pixels:" + hashlib.sha256(opened.convert("RGBA").tobytes()).hexdigest()

    return INNER_PICTURE.sub(pixels, svg)
