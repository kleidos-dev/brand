# SPDX-FileCopyrightText: 2026 José M. Requena Plens
# SPDX-License-Identifier: MIT
"""Where everything goes: the grid of frames, the fleet's row, words wrapped to their column."""

from __future__ import annotations

from typing import Any

import pytest

import layout
import library

MONO = layout.Style("Mona Sans Mono", 20, 500, "#eceef1")


def inside(inner: layout.Box, outer: layout.Box) -> bool:
    return (
        inner[0] >= outer[0] - 0.01
        and inner[1] >= outer[1] - 0.01
        and inner[2] <= outer[2] + 0.01
        and inner[3] <= outer[3] + 0.01
    )


def overlap(one: layout.Box, two: layout.Box) -> bool:
    return one[0] < two[2] and two[0] < one[2] and one[1] < two[3] and two[1] < one[3]


def test_each_class_holds_at_least_three_scenes_a_page(data: dict[str, Any]) -> None:
    rooms = {name: layout.capacity(data["classes"][name]) for name in library.CLASSES}
    assert rooms == {"stick": 3, "core": 3, "cardputer": 4, "tdeck": 3, "coreink": 5}


@pytest.mark.parametrize("name", library.CLASSES)
def test_every_cell_stays_in_the_box_and_apart(data: dict[str, Any], name: str) -> None:
    entry = data["classes"][name]
    cells = layout.cells(entry, layout.capacity(entry))
    for cell in cells:
        assert inside(cell.frame, layout.FRAMES_BOX)
        assert inside(cell.words, layout.FRAMES_BOX)
        assert not overlap(cell.frame, cell.words)
        width, height = layout.frame_size(entry)
        assert (cell.frame[2] - cell.frame[0], cell.frame[3] - cell.frame[1]) == (width, height)
    for index, one in enumerate(cells):
        for two in cells[index + 1 :]:
            assert not overlap(one.frame, two.frame)
            assert not overlap(one.words, two.words)


def test_a_stick_legend_stands_beside_its_upright_frame(data: dict[str, Any]) -> None:
    cell = layout.cells(data["classes"]["stick"], 1)[0]
    assert cell.words[0] > cell.frame[2]
    core = layout.cells(data["classes"]["core"], 1)[0]
    assert core.words[1] > core.frame[3]


def test_too_many_scenes_are_refused(data: dict[str, Any]) -> None:
    with pytest.raises(ValueError, match="do not fit"):
        layout.cells(data["classes"]["stick"], 4)


def test_the_fleet_stands_on_one_row_at_one_scale(data: dict[str, Any]) -> None:
    cells = layout.fleet_cells(data["classes"])
    assert list(cells) == list(library.CLASSES)
    bottoms = {cell.frame[3] for cell in cells.values()}
    assert len(bottoms) == 1
    for name, cell in cells.items():
        width, height = layout.frame_size(data["classes"][name], layout.FLEET_SCALE)
        assert (cell.frame[2] - cell.frame[0], cell.frame[3] - cell.frame[1]) == (width, height)
        assert inside(cell.frame, layout.FLEET_BOX)
        assert inside(cell.words, layout.FLEET_BOX)
    with pytest.raises(ValueError, match="wide"):
        layout.fleet_cells(data["classes"], (0.0, 0.0, 2560.0, 1600.0))


def test_wrapping_keeps_every_line_inside_its_column() -> None:
    text = "Keep holding until the cell is full and the screen moves on"
    lines = layout.wrap(text, MONO, 200)
    assert " ".join(lines) == text
    assert len(lines) > 1
    assert all(layout.width(line, MONO) <= 200 for line in lines)


def test_a_word_wider_than_its_column_is_refused() -> None:
    with pytest.raises(ValueError, match="wider than its column"):
        layout.wrap("unbreakable-identifier-of-a-scene", MONO, 120)


def test_capitals_are_measured_as_they_are_drawn() -> None:
    upper = layout.Style("Mona Sans Mono", 20, 500, "#eceef1", upper=True)
    assert layout.width("abc", upper) == layout.width("ABC", MONO)


def test_words_under_a_frame_take_the_height_the_page_leaves(data: dict[str, Any]) -> None:
    """A CoreInk page holds one row: its words reach the frames' box's bottom edge."""
    entry = data["classes"]["coreink"]
    assert layout.grid(entry)[1] == 1
    cell = layout.cells(entry, 1)[0]
    assert cell.words[3] == layout.FRAMES_BOX[3]
    assert cell.words[3] - cell.words[1] > layout.BELOW_HEIGHT
