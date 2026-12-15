# SPDX-FileCopyrightText: 2026 José M. Requena Plens
# SPDX-License-Identifier: MIT
"""What each file of the library says about itself: its record under brand's metadata profile.

Every capture, page and cover carries brand's ``kleidos-media-meta/1``
(:mod:`kleidos_brand.meta`): title, description, alt text, creator, the
copyright line and license that brand's ``REUSE.toml`` gives its path, the
additional terms, keywords, its public address and how it was made. The
words come from ``library.json``; the license and holders are never typed
here but checked against ``REUSE.toml``. The profile writes English and
Spanish; a page in French, German or Italian carries the English record and
says which language its words are in.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import library
from kleidos_brand import meta
from kleidos_brand import records as brand_records

LICENSE = "GPL-3.0-or-later"
HOLDERS = ("2026 José M. Requena Plens",)
#: The words outlined on a page, and the words a capture's pixels hold.
CREDIT_WORDS = brand_records.CREDIT_MONA_BOTH
CREDIT_SCREEN = brand_records.CREDIT_SCREEN_FONTS
CREDIT_BOARDS = brand_records.CREDIT_BOARDS
LANGUAGE_NAMES = {"en": "English", "es": "Spanish", "fr": "French", "de": "German", "it": "Italian"}


def _trademarks(root: Path, slugs: list[str]) -> tuple[str, ...]:
    from kleidos_brand import boards

    names = [boards.load(library.brand_root(root))["boards"][slug]["name"] for slug in slugs]
    notes = []
    if any(not name.startswith("LILYGO") for name in names):
        notes.append(meta.TRADEMARK_NOTE_M5)
    if any(name.startswith("LILYGO") for name in names):
        notes.append(meta.TRADEMARK_NOTE_LILYGO)
    return (*notes, meta.TRADEMARK_NOTE_KLEIDOS)


def _record(
    path: Path,
    title: str,
    description: str,
    alt: str,
    keywords: tuple[str, ...],
    source_type: str,
    size: tuple[int, int],
    credits: tuple[str, ...],
    trademarks: tuple[str, ...],
    spanish: tuple[str, str, str] | None = None,
) -> meta.MediaMeta:
    words = tuple(dict.fromkeys((*meta.BASE_KEYWORDS, *keywords)))[:12]
    extra: dict[str, Any] = {}
    if spanish is not None:
        extra = {
            "language": "es",
            "title_es": spanish[0],
            "description_es": spanish[1],
            "alt_es": spanish[2],
        }
    return meta.MediaMeta(
        title=title,
        description=description,
        alt=alt,
        keywords=words,
        digital_source_type=source_type,
        spdx=LICENSE,
        own_license=LICENSE,
        holders=HOLDERS,
        identifier_url=meta.identifier_url("brand", library.in_brand(path)),
        rights_url=meta.RIGHTS_URLS["brand"],
        credits=credits,
        trademarks=trademarks,
        extra_terms=(meta.extra_terms("brand"),),
        profile=meta.profile_for(size),
        repo="brand",
        spanish=brand_records.SPANISH,
        **extra,
    )


#: The profile's limits: a title's bytes, and a description's characters.
TITLE_BYTES = 64
DESCRIPTION_CHARACTERS = 300


def _fit(title: str, *shorter: str) -> str:
    """Return *title*, or the first of *shorter* within the profile's 64 bytes; the last of them
    is a constant that always fits."""
    return next(
        (candidate for candidate in (title, *shorter) if len(candidate.encode()) <= TITLE_BYTES),
        shorter[-1],
    )


def _cut(description: str) -> str:
    """Return *description*, cut at a word to the profile's 300 characters."""
    if len(description) <= DESCRIPTION_CHARACTERS:
        return description
    return description[: DESCRIPTION_CHARACTERS - 3].rsplit(" ", 1)[0] + "..."


def capture(root: Path, data: dict[str, Any], scene: library.Scene, lang: str) -> meta.MediaMeta:
    """Return the record of a scene's capture in *lang*."""
    cls = data["classes"][scene.cls]
    width, height = cls["panel"]
    where = cls["title"]["en"]
    title = _fit(
        f"Kleidos UI: {scene.key} on the {where}, {lang}",
        f"Kleidos UI: {scene.key}",
        "Kleidos UI capture",
    )
    what = {
        "catalog": "a catalog composition of the real pixels",
        "real": "the screen's real composition",
    }[scene.provenance]
    description = _cut(
        f"One screen of the Kleidos firmware on the {where}, {width} x {height} pixels, "
        f"{what}, in {LANGUAGE_NAMES[lang]}: {scene.note['en']}"
    )
    spanish = None
    if lang == "es":
        where_es = cls["title"]["es"]
        what_es = {
            "catalog": "una composición de catálogo con los píxeles reales",
            "real": "la composición real de la pantalla",
        }[scene.provenance]
        spanish = (
            _fit(
                f"Interfaz de Kleidos: {scene.key} en {where_es}",
                f"Interfaz de Kleidos: {scene.key}",
                "Captura de la interfaz de Kleidos",
            ),
            _cut(
                f"Una pantalla del firmware de Kleidos en {where_es}, de {width} x {height}"
                f" píxeles, {what_es}, en español: {scene.note['es']}"
            ),
            f"Una pantalla de Kleidos en {where_es}: {scene.key}",
        )
    return _record(
        Path(scene.capture(lang)),
        title,
        description,
        f"A Kleidos screen on the {where}: {scene.key}",
        ("device UI", where, "screen capture", data["areas"][scene.area]["en"]),
        "screenCapture",
        (width, height),
        (CREDIT_SCREEN,),
        _trademarks(root, cls["boards"]),
        spanish,
    )


def page(
    root: Path, data: dict[str, Any], page_: library.Page, path: Path, size: tuple[int, int]
) -> meta.MediaMeta:
    """Return the record of a page's SVG, PNG or WebP file at *path*."""
    lang = page_.lang
    version = data["firmware"]["version"]
    in_language = "" if lang in ("en", "es") else f" Its words are in {LANGUAGE_NAMES[lang]}."
    if page_.kind == "cover":
        cls = data["classes"][str(page_.cls)]
        where = cls["title"]["en"]
        title = f"Kleidos device UI library: the {where}, cover"
        description = (
            f"The cover of the {where} in the Kleidos device UI library, firmware {version}: the"
            f" boards of the class at one scale on a shelf, each on its unlock screen, the"
            f" class's inputs and the ten areas.{in_language}"
        )
        alt = (
            f"The {where} of Kleidos on a shelf, beside the class's inputs and the library's areas"
        )
        keywords: tuple[str, ...] = ("device UI", where, "UI library")
        credits: tuple[str, ...] = (CREDIT_WORDS, CREDIT_SCREEN, CREDIT_BOARDS)
        slugs = cls["boards"]
        spanish = (
            f"Biblioteca de la interfaz de Kleidos: {cls['title']['es']}, portada",
            f"La portada de {cls['title']['es']} en la biblioteca de la interfaz del dispositivo"
            f" de Kleidos, firmware {version}: las placas de la clase a una escala, cada una con"
            " su pantalla de desbloqueo, sus controles y las diez áreas.",
            f"Las placas {cls['title']['es']} de Kleidos en una balda, junto a sus controles y"
            " las áreas de la biblioteca",
        )
    else:
        area_en = data["areas"][str(page_.area)]["en"]
        count = len(page_.scenes)
        if page_.kind == "fleet":
            where, slugs = (
                "every screen class",
                [slug for name in library.CLASSES for slug in data["classes"][name]["boards"]],
            )
            where_es = "todas las clases de pantalla"
        else:
            cls = data["classes"][str(page_.cls)]
            where, slugs, where_es = cls["title"]["en"], cls["boards"], cls["title"]["es"]
        title = _fit(
            f"Kleidos device UI: {area_en}, {where}",
            f"Kleidos device UI: {area_en}",
            "Kleidos device UI library",
        )
        description = (
            f"A page of the Kleidos device UI library, firmware {version}: {count} screens of the"
            f" {area_en} area on {where}, each in a frame at the panel's size with its note, the"
            f" firmware line that draws it and what each input does.{in_language}"
        )
        alt = f"{count} Kleidos screens of the {area_en} area on {where}, each with its notes"
        keywords = ("device UI", where, area_en, "input legend")
        credits = (CREDIT_WORDS, CREDIT_SCREEN)
        area_es = data["areas"][str(page_.area)]["es"]
        spanish = (
            _fit(
                f"Interfaz de Kleidos: {area_es}, {where_es}",
                f"Interfaz de Kleidos: {area_es}",
                "Biblioteca de la interfaz de Kleidos",
            ),
            f"Una página de la biblioteca de la interfaz del dispositivo de Kleidos, firmware"
            f" {version}: {count} pantallas del área {area_es} en {where_es}, cada una con su"
            " nota, la línea del firmware que la dibuja y qué hace cada control.",
            f"{count} pantallas de Kleidos del área {area_es} en {where_es}, cada una con sus "
            "notas",
        )
    return _record(
        path,
        _fit(title, "Kleidos device UI library"),
        description,
        alt,
        keywords,
        "composite",
        size,
        credits,
        _trademarks(root, slugs),
        spanish if lang == "es" else None,
    )
