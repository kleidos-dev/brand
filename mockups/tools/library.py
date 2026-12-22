# SPDX-FileCopyrightText: 2026 José M. Requena Plens
# SPDX-License-Identifier: MIT
"""The library's one data file, what it may say, and where everything is.

``library.json`` lists the five screen classes, the ten areas, the five
languages, the gestures an input legend names, every scene (a capture of one
screen of one class, in one or more languages, with its note, the line of the
firmware it comes from and what each input does on it) and every page (an
area page of one class, a fleet page, a cover). The builder, the check and the
README's index all read it; nothing else says what the library holds.

This module also puts brand's ``tools`` on the path, last, so every other
module of ``tools/`` imports it first and then ``kleidos_brand``: the library
is drawn with brand's rules, brand's browser and brand's encoder, and brand's
own ``build.py`` and ``check.py`` never stand in for the library's.
"""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

#: The library: the ``mockups/`` folder of the brand repository.
ROOT = Path(__file__).resolve().parents[1]
#: The brand repository, as a path relative to the library.
BRAND = Path("..")
#: Where the library is in the brand repository.
PREFIX = Path("mockups")

if not (ROOT / BRAND / "tools" / "kleidos_brand").is_dir():
    sys.exit("the library runs from the mockups/ folder of a clone of the brand repository")
if str(ROOT / BRAND / "tools") not in sys.path:
    sys.path.append(str(ROOT / BRAND / "tools"))

LIBRARY_JSON = Path("library.json")
EXPORTS_JSON = Path("exports.json")
README = Path("README.md")
SRC_DIR = Path("src")
CAPTURES_DIR = Path("captures")
SVG_DIR = Path("svg")
PNG_DIR = Path("png")
WEBP_DIR = Path("webp")
TEMPLATES = {
    "area": SRC_DIR / "page.svg",
    "fleet": SRC_DIR / "fleet.svg",
    "cover": SRC_DIR / "cover.svg",
}
FRAME_TEMPLATE = SRC_DIR / "frame.svg"

#: The screen classes, in the order a fleet page and every index lists them.
CLASSES = ("stick", "core", "cardputer", "tdeck", "coreink")
#: The areas, in order; their titles are translated, their ids never are.
AREAS = (
    "00-foundations",
    "01-lock",
    "02-onboarding",
    "03-keychain",
    "04-credential",
    "05-settings",
    "06-popups",
    "07-connectivity",
    "08-sd-backup",
    "09-system",
)
#: The languages of the firmware's catalog (i18n/strings.csv), English first.
LANGUAGES = ("en", "es", "fr", "de", "it")
#: Where a scene's pixels come from, and the badge its frame wears: the firmware's UI rendered on a
#: host, in a catalog composition or the real one. A capture taken on a board is never one: it
#: paints hardware addresses and device names, so it stays in the firmware as an oracle and never
#: reaches this public tree (owner decision D2 of the library's plan).
PROVENANCES = ("catalog", "real")
#: The area of the component specimens: sheets of one component each, no screen, so a class that
#: needs an input legend on every scene asks one of them only where the component takes an input.
SPECIMENS = "00-foundations"
#: The words every page needs besides the library's data.
WORDS = ("library", "inputs", "legend", "areas", "fleet")
GROUNDS = ("dark", "paper")
LEGENDS = ("side", "below")
#: When a gesture takes a duration: always (a hold), never (a press), or when it matters.
TIMED = ("always", "never", "optional")
PAGE_KINDS = ("area", "fleet", "cover")

#: A scene id, a state and a variant: lowercase words joined by hyphens.
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
#: An input's code as its chip prints it.
INPUT_CODE = re.compile(r"[A-Z0-9]{1,6}")
#: What a chip prints for a code that is a word, in a language: capitals, accented ones too.
CAP = re.compile(r"[A-Z0-9ÀÂÄÇÈÉÊËÌÎÏÒÔÖÙÛÜ]{1,8}")
#: The line of the firmware a scene is drawn by.
SOURCE_REF = re.compile(r"src/[A-Za-z0-9_./-]+\.(?:h|hpp|c|cpp):[1-9]\d*")
#: What a scene id never says: the container is the keychain (brand's words rule, and the Spanish
#: check of brand's texts).
BANNED_ID = re.compile(r"(?:^|-)(?:vault|vaults|boveda)(?:-|$)")
SPANISH_BANNED = re.compile(r"\b(?:vault|vaults|b[oó]veda|b[oó]vedas)\b", re.I)


@dataclass(frozen=True)
class Action:
    """One line of an input legend: which input, how, for how long, and what it does."""

    input: str
    gesture: str
    ms: int | None
    does: dict[str, str]


@dataclass(frozen=True)
class Scene:
    """One screen of one class in one state, captured in one or more languages."""

    id: str
    state: str | None
    cls: str
    area: str
    provenance: str
    langs: tuple[str, ...]
    source: str
    note: dict[str, str]
    actions: tuple[Action, ...]

    @property
    def key(self) -> str:
        """Return the scene's name on a page: its id, and its state after an ``@``."""
        return self.id if self.state is None else f"{self.id}@{self.state}"

    @property
    def ref(self) -> str:
        """Return the scene's reference across the library: ``<class>/<area>/<key>``, as its
        capture's path is. One screen keeps the same id in every class it is drawn in, so a fleet
        page compares it, and an id may come back in another area (a component's specimen and the
        screen it is drawn on)."""
        return f"{self.cls}/{self.area}/{self.key}"

    @property
    def file_key(self) -> str:
        """Return the scene's key as a file name writes it: the state after two hyphens, since an
        ``@`` in a path reads as an e-mail address to every scan of a public tree."""
        return self.id if self.state is None else f"{self.id}--{self.state}"

    def capture(self, lang: str) -> Path:
        """Return the path of the scene's capture in *lang*, relative to the library."""
        return CAPTURES_DIR / self.cls / self.area / f"{self.file_key}-{lang}.png"


@dataclass(frozen=True)
class Page:
    """One page: an area page of one class, a fleet page of one area, or a class's cover."""

    kind: str
    lang: str
    cls: str | None = None
    area: str | None = None
    variant: str | None = None
    scenes: tuple[str, ...] = ()
    part: str | None = None

    @property
    def stem(self) -> str:
        """Return the page's file name without its suffix."""
        part = f"-{self.part}" if self.part else ""
        if self.kind == "cover":
            return f"kleidos-ui-cover-{self.cls}-{self.lang}"
        if self.kind == "fleet":
            return f"kleidos-ui-fleet-{self.area}{part}-{self.lang}"
        variant = f"-{self.variant}" if self.variant else ""
        return f"kleidos-ui-{self.area}-{self.cls}{variant}{part}-{self.lang}"

    @property
    def folder(self) -> str:
        """Return the folder the page's files go in, under ``svg/``, ``png/`` and ``webp/``."""
        if self.kind == "cover":
            return "covers"
        if self.kind == "fleet":
            return "fleet"
        return str(self.area)

    def svg(self) -> Path:
        return SVG_DIR / self.folder / f"{self.stem}.svg"

    def png(self) -> Path:
        return PNG_DIR / self.folder / f"{self.stem}.png"

    def webp(self) -> Path:
        return WEBP_DIR / self.folder / f"{self.stem}.webp"


def brand_root(root: Path = ROOT) -> Path:
    """Return the brand repository the library at *root* is in."""
    return root / BRAND


def in_brand(path: Path) -> Path:
    """Return a path of the library as the brand repository names it."""
    return PREFIX / path


def load(root: Path = ROOT) -> dict[str, Any]:
    """Return ``library.json`` of the tree at *root*."""
    data: dict[str, Any] = json.loads((root / LIBRARY_JSON).read_text(encoding="utf-8"))
    return data


def _action(entry: dict[str, Any]) -> Action:
    ms = entry.get("ms")
    return Action(
        entry.get("input", ""),
        entry.get("gesture", ""),
        None if ms is None else int(ms),
        entry.get("does", {}),
    )


def scenes(data: dict[str, Any]) -> dict[str, Scene]:
    """Return every scene, by its reference (``<class>/<area>/<key>``), in file order."""
    out: dict[str, Scene] = {}
    for entry in data["scenes"]:
        scene = Scene(
            entry["id"],
            entry.get("state"),
            entry["class"],
            entry["area"],
            entry["provenance"],
            tuple(entry["langs"]),
            entry["source"],
            entry["note"],
            tuple(_action(action) for action in entry.get("actions", ())),
        )
        out[scene.ref] = scene
    return out


def pages(data: dict[str, Any]) -> list[Page]:
    """Return every page, in file order, its scenes given by their references: an area page lists
    the keys of its class's scenes, a fleet page one key for each class."""
    out = []
    for entry in data["pages"]:
        listed = entry.get("scenes", ())
        if isinstance(listed, dict):  # a fleet page: one scene per class, in the classes' order
            refs = tuple(
                f"{cls}/{entry.get('area')}/{listed[cls]}" for cls in CLASSES if cls in listed
            )
        else:
            refs = tuple(f"{entry.get('class')}/{entry.get('area')}/{key}" for key in listed)
        out.append(
            Page(
                entry["kind"],
                entry["lang"],
                entry.get("class"),
                entry.get("area"),
                entry.get("variant"),
                refs,
                entry.get("part"),
            )
        )
    return out


def scene_classes(page: Page, by_key: dict[str, Scene]) -> list[str]:
    """Return the class of each scene of a page, in its order."""
    return [by_key[key].cls for key in page.scenes]


# --- What library.json may say -------------------------------------------------------------


def _translated(where: str, value: Any) -> list[str]:
    """Return what is wrong with a text that must be given in every language."""
    if not isinstance(value, dict):
        return [f"library.json: {where} is not a text in each language"]
    found = []
    for lang in LANGUAGES:
        text = value.get(lang)
        if text is not None and not isinstance(text, str):
            found.append(f"library.json: {where} in {lang} is {text!r}, not a text")
        elif not (text or "").strip():
            found.append(f"library.json: {where} has no {lang} text")
    found += [
        f"library.json: {where} has a text in {lang}, which is not one of the library's languages"
        for lang in value
        if lang not in LANGUAGES
    ]
    if isinstance(value.get("es"), str) and SPANISH_BANNED.search(value["es"]):
        found.append(
            f"library.json: {where} says 'vault' or 'bóveda' in Spanish; the container is el "
            "llavero"
        )
    return found


def _texts(where: str, value: Any) -> list[str]:
    """Return what is wrong with a translated text, its non-text keys left aside."""
    if not isinstance(value, dict):
        return [f"library.json: {where} is not a text in each language"]
    return _translated(where, {key: text for key, text in value.items() if key != "timed"})


def _class_findings(data: dict[str, Any]) -> list[str]:
    classes = data.get("classes", {})
    found = []
    if tuple(classes) != CLASSES:
        found.append(
            f"library.json: the classes are {list(classes)}; they are {list(CLASSES)}, in order"
        )
    for name, entry in classes.items():
        where = f"class {name!r}"
        found += _translated(f"{where} title", entry.get("title"))
        panel = entry.get("panel")
        if not (
            isinstance(panel, list)
            and len(panel) == 2
            and all(isinstance(v, int) and v > 0 for v in panel)
        ):
            found.append(f"library.json: {where} has no panel of [width, height] pixels")
        if not (isinstance(entry.get("scale"), int) and entry["scale"] >= 1):
            found.append(f"library.json: {where} has no whole scale")
        if entry.get("ground") not in GROUNDS:
            found.append(f"library.json: {where} has no ground of {GROUNDS}")
        if entry.get("legend") not in LEGENDS:
            found.append(
                f"library.json: {where} sets its legend {entry.get('legend')!r}; it is one of "
                f"{LEGENDS}"
            )
        if not isinstance(entry.get("actions_required"), bool):
            found.append(f"library.json: {where} does not say whether its scenes need a legend")
        if not entry.get("boards"):
            found.append(f"library.json: {where} names no board")
        inputs = entry.get("inputs") or {}
        if not inputs:
            found.append(f"library.json: {where} names no input")
        for code, names in inputs.items():
            if not INPUT_CODE.fullmatch(code):
                found.append(
                    f"library.json: {where} has an input {code!r}; a chip prints 1 to 6 capitals "
                    "or digits"
                )
            found += _translated(f"{where} input {code}", names)
    return found


def findings(root: Path, data: dict[str, Any], boards: frozenset[str] | None = None) -> list[str]:
    """Return what in ``library.json`` breaks the library's rules.

    :param boards: The boards brand holds a front of; a class names only those.
    """
    found: list[str] = []
    if data.get("schema") != 1:
        found.append("library.json: schema is 1")
    if tuple(data.get("languages", {})) != LANGUAGES:
        found.append(f"library.json: the languages are {list(LANGUAGES)}, in that order")
    firmware = data.get("firmware", {})
    if not re.fullmatch(r"\d+\.\d+\.\d+", str(firmware.get("version", ""))):
        found.append(
            "library.json: firmware.version is the firmware's version.txt, major.minor.patch"
        )
    digest = firmware.get("manifest_digest")
    if digest is not None and not re.fullmatch(r"[0-9a-f]{64}", str(digest)):
        found.append("library.json: firmware.manifest_digest is a SHA-256 in hex, or null")
    words = data.get("words", {})
    if tuple(words) != WORDS:
        found.append(f"library.json: the words are {list(WORDS)}, in that order")
    for name, value in words.items():
        found += _translated(f"word {name!r}", value)
    found += _class_findings(data)
    if boards is not None:
        for name, entry in data.get("classes", {}).items():
            found += [
                f"library.json: class {name!r} names {slug!r}, which brand holds no front of"
                for slug in entry.get("boards", ())
                if slug not in boards
            ]
    if tuple(data.get("areas", {})) != AREAS:
        found.append(f"library.json: the areas are {list(AREAS)}, in order")
    for name, title in data.get("areas", {}).items():
        found += _translated(f"area {name!r}", title)
    gestures = data.get("gestures", {})
    for name, entry in gestures.items():
        if entry.get("timed") not in TIMED:
            found.append(
                f"library.json: gesture {name!r} does not say when it is timed ({', '.join(TIMED)})"
            )
        found += _texts(f"gesture {name!r}", entry)
    codes = {code for entry in data.get("classes", {}).values() for code in entry.get("inputs", {})}
    for code, labels in data.get("caps", {}).items():
        if code == "$comment":
            continue
        if code not in codes:
            found.append(f"library.json: cap {code!r} is no class's input")
        found += _translated(f"cap {code!r}", labels)
        found += [
            f"library.json: cap {code!r} prints {label!r} in {lang}; a chip prints 1 to 8 capitals"
            for lang, label in (labels.items() if isinstance(labels, dict) else ())
            if isinstance(label, str) and not CAP.fullmatch(label)
        ]
        if isinstance(labels, dict) and labels.get("en") != code:
            found.append(f"library.json: cap {code!r} prints its code in English")
    if tuple(data.get("provenance", {})) != PROVENANCES:
        found.append(f"library.json: the provenances are {list(PROVENANCES)}")
    for name, badge in data.get("provenance", {}).items():
        found += _translated(f"provenance {name!r}", badge)
    if found:
        return found  # the scenes and pages are read against the vocabulary above
    found += _scene_findings(root, data)
    if not found:
        found += _page_findings(data)
    return found


def _scene_findings(root: Path, data: dict[str, Any]) -> list[str]:
    from PIL import Image

    found: list[str] = []
    classes, gestures = data["classes"], data["gestures"]
    seen: set[str] = set()
    for index, entry in enumerate(data.get("scenes", [])):
        before = len(found)
        ident, state = entry.get("id"), entry.get("state")
        key = (ident if isinstance(ident, str) else f"#{index}") + (
            "" if state is None else f"@{state}"
        )
        ref = f"{entry.get('class')}/{entry.get('area')}/{key}"
        where = f"scene {ref!r}"
        if ref in seen:
            found.append(f"library.json: {where} is listed twice")
        seen.add(ref)
        if not (isinstance(ident, str) and SLUG.fullmatch(ident)):
            found.append(
                f"library.json: {where} has an id that is not lowercase words joined by hyphens"
            )
        elif BANNED_ID.search(ident):
            found.append(f"library.json: {where} names the vault; a scene id says keychain")
        if state is not None and not (isinstance(state, str) and SLUG.fullmatch(state)):
            found.append(
                f"library.json: {where} has a state that is not lowercase words joined by hyphens"
            )
        cls = entry.get("class")
        if cls not in classes:
            found.append(
                f"library.json: {where} is of class {cls!r}, which is not one of {list(CLASSES)}"
            )
            continue
        if entry.get("area") not in AREAS:
            found.append(
                f"library.json: {where} is in area {entry.get('area')!r}, which is not one of the "
                "ten"
            )
            continue
        if entry.get("provenance") not in PROVENANCES:
            found.append(f"library.json: {where} has provenance {entry.get('provenance')!r}")
        if not SOURCE_REF.fullmatch(str(entry.get("source", ""))):
            found.append(
                f"library.json: {where} does not name its firmware line as src/<file>:<line>"
            )
        found += _translated(f"{where} note", entry.get("note"))
        langs = entry.get("langs") or []
        if (
            not langs
            or any(lang not in LANGUAGES for lang in langs)
            or len(set(langs)) != len(langs)
        ):
            found.append(
                f"library.json: {where} lists its languages {langs}; each once, from "
                f"{list(LANGUAGES)}"
            )
            continue
        inputs = classes[cls]["inputs"]
        actions = entry.get("actions", [])
        if classes[cls]["actions_required"] and not actions and entry["area"] != SPECIMENS:
            found.append(
                f"library.json: {where} has no input legend; every scene of class {cls!r} says what"
                " each input does"
            )
        for number, action in enumerate(actions, 1):
            at = f"{where} action {number}"
            if action.get("input") not in inputs:
                found.append(
                    f"library.json: {at} names input {action.get('input')!r}; class {cls!r} has "
                    f"{list(inputs)}"
                )
            gesture = gestures.get(action.get("gesture"))
            if gesture is None:
                found.append(
                    f"library.json: {at} names gesture {action.get('gesture')!r}; the gestures "
                    f"are {list(gestures)}"
                )
            else:
                ms = action.get("ms")
                if gesture["timed"] == "always" and ms is None:
                    found.append(
                        f"library.json: {at} is a {action['gesture']} and says not for how long "
                        "(ms)"
                    )
                if gesture["timed"] == "never" and ms is not None:
                    found.append(
                        f"library.json: {at} is a {action['gesture']}, which takes no duration"
                    )
                if ms is not None and not (isinstance(ms, int) and 0 < ms <= 60_000):
                    found.append(
                        f"library.json: {at} lasts {ms!r}; a duration is whole milliseconds up to "
                        "a minute"
                    )
            found += _translated(f"{at} does", action.get("does"))
        if len(found) > before:
            continue  # a scene is built, and its captures read, only from a sound entry
        scene = scenes({"scenes": [entry]})[ref]
        width, height = classes[cls]["panel"]
        for lang in langs:
            path = root / scene.capture(lang)
            if not path.is_file():
                found.append(
                    f"library.json: {where} lists {lang}, and {scene.capture(lang).as_posix()} is "
                    "missing"
                )
                continue
            with Image.open(path) as opened:
                if opened.size != (width, height):
                    found.append(
                        f"{scene.capture(lang).as_posix()}: is {opened.size[0]} x {opened.size[1]};"
                        f" a {cls} capture is the panel's own {width} x {height} pixels"
                    )
    return found


def _page_findings(data: dict[str, Any]) -> list[str]:
    import layout

    found: list[str] = []
    by_key = scenes(data)
    seen: set[str] = set()
    for index, entry in enumerate(data.get("pages", [])):
        kind = entry.get("kind")
        where = f"page #{index + 1}"
        if kind not in PAGE_KINDS:
            found.append(
                f"library.json: {where} is of kind {kind!r}; a page is one of {list(PAGE_KINDS)}"
            )
            continue
        lang = entry.get("lang")
        if lang not in LANGUAGES:
            found.append(f"library.json: {where} is in {lang!r}, which is not one of the languages")
            continue
        if kind in ("area", "cover") and entry.get("class") not in CLASSES:
            found.append(f"library.json: {where} is of class {entry.get('class')!r}")
            continue
        if kind in ("area", "fleet") and entry.get("area") not in AREAS:
            found.append(f"library.json: {where} is in area {entry.get('area')!r}")
            continue
        variant = entry.get("variant")
        if variant is not None and not SLUG.fullmatch(str(variant)):
            found.append(
                f"library.json: {where} has a variant that is not lowercase words joined by hyphens"
            )
            continue
        part = entry.get("part")
        if part is not None and (kind == "cover" or not SLUG.fullmatch(str(part))):
            found.append(
                f"library.json: {where} has a part that is not lowercase words joined by hyphens"
                " on an area or fleet page"
            )
            continue
        page = pages({"pages": [entry]})[0]
        where = f"page {page.stem}"
        if page.stem in seen:
            found.append(f"library.json: {where} is listed twice")
        seen.add(page.stem)
        if kind == "cover":
            if entry.get("scenes"):
                found.append(f"library.json: {where} is a cover, which shows no scene")
            continue
        if kind == "fleet":
            listed = entry.get("scenes")
            if not isinstance(listed, dict) or tuple(listed) != CLASSES:
                found.append(
                    f"library.json: {where} lists one scene for each class, {list(CLASSES)}, in "
                    "order"
                )
                continue
        if not page.scenes:
            found.append(f"library.json: {where} shows no scene")
            continue
        for key in page.scenes:
            scene = by_key.get(key)
            if scene is None:
                elsewhere = [
                    other
                    for ref, other in by_key.items()
                    if other.cls == key.split("/", 1)[0] and other.key == key.rsplit("/", 1)[-1]
                ]
                if kind == "area" and elsewhere:
                    found.append(
                        f"library.json: {where} shows {elsewhere[0].key!r}, a {elsewhere[0].cls}"
                        f" scene of {elsewhere[0].area}"
                    )
                else:
                    found.append(f"library.json: {where} shows {key!r}, which is not a scene")
                continue
            if kind == "area" and (scene.cls, scene.area) != (page.cls, page.area):
                found.append(
                    f"library.json: {where} shows {key!r}, a {scene.cls} scene of {scene.area}"
                )
            if kind == "fleet" and scene.area != page.area:
                found.append(f"library.json: {where} shows {key!r}, a scene of {scene.area}")
            if lang not in scene.langs:
                found.append(f"library.json: {where} is in {lang} and {key!r} has no capture in it")
        if len(set(page.scenes)) != len(page.scenes):
            found.append(f"library.json: {where} shows a scene twice")
        if kind == "fleet" and [by_key[key].cls for key in page.scenes if key in by_key] != list(
            CLASSES
        ):
            found.append(f"library.json: {where} shows each class once, in the classes' order")
        if kind == "area" and page.cls is not None:
            room = layout.capacity(data["classes"][page.cls])
            if len(page.scenes) > room:
                found.append(
                    f"library.json: {where} shows {len(page.scenes)} scenes; a {page.cls} page "
                    f"holds {room}"
                )
    return found
