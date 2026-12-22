# SPDX-FileCopyrightText: 2026 José M. Requena Plens
# SPDX-License-Identifier: MIT
"""What each capture says about itself: a record within the profile's limits, in its language."""

from __future__ import annotations

import dataclasses
from typing import Any

import library
import ui_records


def a_scene(fixture_data: dict[str, Any], **changes: Any) -> library.Scene:
    scene = library.scenes(fixture_data)["stick/06-popups/confirm-destructive-first"]
    return dataclasses.replace(scene, **changes)


def test_a_long_scene_key_falls_back_to_a_title_that_fits(fixture_data: dict[str, Any]) -> None:
    scene = a_scene(fixture_data, id="-".join(["confirm"] * 8), langs=("en", "es"))
    assert len(f"Kleidos UI: {scene.key}".encode()) > 64
    english = ui_records.capture(library.ROOT, fixture_data, scene, "en")
    assert english.title == "Kleidos UI capture"
    assert scene.key in english.alt
    spanish = ui_records.capture(library.ROOT, fixture_data, scene, "es")
    assert spanish.title_es == "Captura de la interfaz de Kleidos"
    assert spanish.alt_es is not None and scene.key in spanish.alt_es


def test_a_spanish_capture_carries_a_spanish_record(fixture_data: dict[str, Any]) -> None:
    scene = a_scene(fixture_data, langs=("en", "es"))
    record = ui_records.capture(library.ROOT, fixture_data, scene, "es")
    assert record.language == "es"
    assert record.title_es == f"Interfaz de Kleidos: {scene.key} en Sticks"
    assert record.description_es is not None
    assert record.description_es.endswith(scene.note["es"])
    assert len(record.description_es) <= ui_records.DESCRIPTION_CHARACTERS
    assert record.alt_es == f"Una pantalla de Kleidos en Sticks: {scene.key}"
    assert record.visible("title") == record.title_es


def test_a_capture_in_another_language_keeps_the_english_record(
    fixture_data: dict[str, Any],
) -> None:
    scene = a_scene(fixture_data, langs=("en", "fr"))
    record = ui_records.capture(library.ROOT, fixture_data, scene, "fr")
    assert record.language == "en"
    assert record.title_es is None
    assert "in French" in record.description
