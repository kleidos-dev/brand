# SPDX-FileCopyrightText: 2026 José M. Requena Plens
# SPDX-License-Identifier: MIT
"""Where everything goes on a page: the grid of frames, the text columns, the fleet's two rows.

A page is 2560 x 1600. Its frames stand in the box the page template's guide
``frames`` draws, in a grid of cells: one cell per scene, each a token frame
at the panel's size times the class's scale, with its words (the badge, the
scene's name, its note, the firmware line and the input legend) in a column
beside it (``side``, the Sticks, whose panel stands upright) or a block under
it (``below``, every other class). How many cells a page holds follows from
those sizes, so a page that lists more scenes than fit is refused by the
check, never squeezed.

A fleet page sets one scene of each class at one scale, ×2, side by side on
one row, their panels' bottom edges on one line, so the same screen reads
across the five classes at a glance. Their widths at ×2 add up to 2430 px,
which leaves no room for the gutters in 2560, and two rows would leave the
tallest panels no room for their captions: a fleet page is drawn on a canvas
of its own, 3200 x 1600 (``src/fleet.svg``).

Words are wrapped here, with the widths HarfBuzz shapes them to from the
pinned fonts, so a line that would not fit its column is known before
anything is drawn.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import library  # noqa: F401  puts brand's tools on the path
from kleidos_brand import BRAND_ROOT, lettering

CANVAS = (2560, 1600)
#: The box the frames stand in when the template is not read (the tests' default).
FRAMES_BOX = (64.0, 340.0, 2496.0, 1456.0)
GUTTER = 44.0
#: The words' column beside an upright frame, and the gap between them.
SIDE_WIDTH = 344.0
SIDE_GAP = 28.0
#: The words' block under a wide frame, and the gap between them.
BELOW_HEIGHT = 380.0
BELOW_GAP = 24.0
#: A fleet page's canvas, its frames' box, its one scale and the room for each caption.
FLEET_CANVAS = (3200, 1600)
FLEET_BOX = (64.0, 340.0, 3136.0, 1456.0)
FLEET_SCALE = 2
FLEET_CAPTION = 420.0

Box = tuple[float, float, float, float]  # left, top, right, bottom


@dataclass(frozen=True)
class Style:
    """How a line of words is set: the presentation attributes a template's ``<text>`` carries."""

    family: str
    size: float
    weight: float
    fill: str
    stretch: float = 100.0
    opsz: float | None = None
    spacing: float = 0.0  # in ems
    upper: bool = False

    def axes(self) -> tuple[tuple[str, float], ...]:
        axes = [("wght", self.weight)]
        if self.family == "Mona Sans":
            axes.append(("wdth", self.stretch))
            if self.opsz is not None:
                axes.append(("opsz", self.opsz))
        return tuple(axes)

    @property
    def leading(self) -> float:
        """Return the distance from one baseline to the next."""
        return round(self.size * 1.32)


def width(text: str, style: Style, root: Path = BRAND_ROOT) -> float:
    """Return how wide *text* is set in *style*, in user units."""
    shown = text.upper() if style.upper else text
    line = lettering.shape(shown, style.family, style.axes(), style.spacing, root)
    return line.advance * style.size / line.upem


def wrap(text: str, style: Style, room: float, root: Path = BRAND_ROOT) -> list[str]:
    """Return *text* broken into lines no wider than *room*, at spaces.

    :raises ValueError: when one word alone is wider than *room*.
    """
    lines: list[str] = []
    current = ""
    for word in text.split():
        trial = f"{current} {word}" if current else word
        if width(trial, style, root) <= room:
            current = trial
            continue
        if not current:
            raise ValueError(f"{word!r} alone is wider than its column ({room:.0f} px)")
        lines.append(current)
        current = word
        if width(current, style, root) > room:
            raise ValueError(f"{word!r} alone is wider than its column ({room:.0f} px)")
    if current:
        lines.append(current)
    return lines


@dataclass(frozen=True)
class Cell:
    """One scene's place on a page: its frame, the box its words go in, and how far right its
    input legend may spread when its rows do not fit under the frame in one column (the words'
    own right edge when nothing beside them is free)."""

    frame: Box
    words: Box
    legend_right: float | None = None


def frame_size(entry: dict[str, Any], scale: int | None = None) -> tuple[float, float]:
    """Return a class's frame: its panel's pixels times its scale."""
    width_px, height_px = entry["panel"]
    factor = entry["scale"] if scale is None else scale
    return float(width_px * factor), float(height_px * factor)


def cell_size(entry: dict[str, Any]) -> tuple[float, float]:
    """Return how much room one scene of a class takes, words included."""
    frame_w, frame_h = frame_size(entry)
    if entry["legend"] == "side":
        return frame_w + SIDE_GAP + SIDE_WIDTH, frame_h
    return frame_w, frame_h + BELOW_GAP + BELOW_HEIGHT


def grid(entry: dict[str, Any], box: Box = FRAMES_BOX) -> tuple[int, int]:
    """Return how many columns and rows of a class's cells fit in *box*."""
    cell_w, cell_h = cell_size(entry)
    columns = math.floor((box[2] - box[0] + GUTTER) / (cell_w + GUTTER))
    rows = math.floor((box[3] - box[1] + GUTTER) / (cell_h + GUTTER))
    return max(columns, 0), max(rows, 0)


def capacity(entry: dict[str, Any], box: Box = FRAMES_BOX) -> int:
    """Return how many scenes of a class one area page holds."""
    columns, rows = grid(entry, box)
    return columns * rows


def cells(entry: dict[str, Any], count: int, box: Box = FRAMES_BOX) -> list[Cell]:
    """Return the cells of *count* scenes of a class: rows filled left to right, each row centered
    in *box*, the rows from the top. A words block under its frame also takes its share of the
    height the rows leave in *box*, so a page with room to spare gives a long legend that room
    rather than refusing it."""
    columns, rows = grid(entry, box)
    if count > columns * rows:
        raise ValueError(f"{count} scenes do not fit; the page holds {columns * rows}")
    cell_w, cell_h = cell_size(entry)
    frame_w, frame_h = frame_size(entry)
    if entry["legend"] != "side":
        spare = box[3] - box[1] - rows * cell_h - (rows - 1) * GUTTER
        cell_h += max(spare, 0.0) / rows
    out = []
    for index in range(count):
        row, column = divmod(index, columns)
        in_row = min(columns, count - row * columns)
        span = in_row * cell_w + (in_row - 1) * GUTTER
        left = box[0] + (box[2] - box[0] - span) / 2 + column * (cell_w + GUTTER)
        top = box[1] + row * (cell_h + GUTTER)
        frame = (left, top, left + frame_w, top + frame_h)
        if entry["legend"] == "side":
            words = (frame[2] + SIDE_GAP, top, left + cell_w, top + frame_h)
        else:
            words = (left, frame[3] + BELOW_GAP, left + cell_w, top + cell_h)
        # A lone scene has the row beside it free: a legend too long for one column under its
        # frame takes a second column there, as wide as the first.
        wide = words[0] + 2 * cell_w + GUTTER
        legend_right = wide if count == 1 and entry["legend"] != "side" and wide <= box[2] else None
        out.append(Cell(frame, words, legend_right))
    return out


def fleet_cells(classes: dict[str, Any], box: Box = FLEET_BOX) -> dict[str, Cell]:
    """Return each class's cell on a fleet page: one scale, one row, centered in *box*, the panels'
    bottom edges on one line and each caption under its own panel."""
    sizes = {name: frame_size(classes[name], FLEET_SCALE) for name in classes}
    span = sum(width_ for width_, _ in sizes.values()) + GUTTER * (len(sizes) - 1)
    if span > box[2] - box[0]:
        raise ValueError(
            f"the fleet's row is {span:.0f} px wide; its box has {box[2] - box[0]:.0f}"
        )
    tallest = max(height for _, height in sizes.values())
    if tallest + BELOW_GAP + FLEET_CAPTION > box[3] - box[1]:
        raise ValueError("the fleet's row and its captions are taller than the frames' box")
    base = box[1] + tallest
    left = box[0] + (box[2] - box[0] - span) / 2
    out: dict[str, Cell] = {}
    for name, (frame_w, frame_h) in sizes.items():
        frame = (left, base - frame_h, left + frame_w, base)
        caption = (left, base + BELOW_GAP, left + frame_w, base + BELOW_GAP + FLEET_CAPTION)
        out[name] = Cell(frame, caption)
        left += frame_w + GUTTER
    return out
