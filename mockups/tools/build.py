#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 José M. Requena Plens
# SPDX-License-Identifier: MIT
"""Build the library's pages, or check that what is committed is what the sources give.

    tools/build.py                     write every page whose inputs changed, the captures'
                                       metadata, the record and the README's index; draw the PNG
                                       and WebP of every page whose pictures on disk are not
                                       current
    tools/build.py --force             write every page again
    tools/build.py --raster            draw every page's PNG and WebP from its committed SVG and
                                       fail where one drifts from the picture its record describes
    tools/build.py --raster --since R  the same for the pages whose SVG or record changed since R
                                       only, or every page if the drawing code or the pinned
                                       stack changed
    tools/build.py --check --static    what needs no browser: each page's SVG is what its sources
                                       give, its digest is current, it is the recorded file
    tools/build.py --check             draw every page again and fail on any difference in a pixel
                                       from its record; refused under another browser than the
                                       one that drew it
    tools/build.py --check --tolerant  draw again under any browser and fail on gross drift only

Only the SVG pages are committed (owner, 2026-12-20). Their PNG and WebP are
built: CI draws them as a build artifact, every page on its schedule and on a
manual run, and on a pull request or a push only the pages whose SVG or record
changed, or every page when the code that draws them or the pinned stack did;
on a machine they stay on disk, ignored by git, for whatever they are wanted
for. What a picture of a page is, its size, the digest of its pixels and a
small gray thumbnail of it, is recorded in ``exports.json`` beside the SVG's
digest, so a check can tell a picture drawn again from the one the builder
drew, and brand's imagery rule can tell a copy of a page anywhere else in the
repository, with no picture of it committed.

A page is rewritten only when the digest of what it is drawn from changed:
its template, its scenes' entries in ``library.json`` and their captures'
pixels, the class, area and words it shows, the drawing code (the library's
modules, this builder and every module of brand's ``kleidos_brand`` package)
and brand's mark, lockup, tokens and fonts (and, for a cover, the board fronts
and their unlock screens). The digest is printed in the page's footer beside
the firmware's version, so a page says what it was drawn from, and a change to
one screen rewrites only the pages that show it. A page whose digest is current
but whose SVG is not what its sources give now, is missing or not the recorded
one, or whose record does not say it was drawn from its SVG is written again
too, so what ``--check --static`` reports of a page the builder always fixes.
A capture no scene lists any more is no generated file: it is removed by hand.

Each SVG holds outlines and the captures as pixels; Chromium draws it to a
PNG, Pillow encodes that again from its pixels alone with brand's metadata
profile, and a lossless WebP copy follows. The embedded pixels are compared
as pixels, never as the bytes an encoder wrote, so a page built on one
machine checks on another.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))

import library
import pages
import ui_records
from kleidos_brand import boards, meta, png, raster, record, webp

ROOT = library.ROOT
#: How far a page drawn under another browser may stray from its record: the largest difference
#: of one cell of their 32 x 32 gray thumbnails, 0 to 255 (a cell is 80 x 50 pixels of a 2560 x
#: 1600 page). Every word is an outline and every capture embedded pixels, so another browser
#: only shades an edge apart: CI's Linux Chromium drew all 240 pages at a distance of 0 from the
#: macOS records. A part of a page gone moves its cell by far more: one key cap of a legend 11,
#: one word 16, one legend row 17, a note and its source line 22 (measured on a Core list page).
#: A mean of the cells would not do: the whole legend gone moves it by 0.6.
TOLERANCE = 4
COMMENT = (
    "Written by tools/build.py: for each page, the digest of what it is drawn from, the browser"
    " that drew it, the bytes of its SVG and what its picture is (size, pixel digest, gray"
    " thumbnail); for each capture, its bytes. Do not edit; run the builder."
)
#: The code a page's drawing depends on, as paths relative to the library: the modules that
#: compose a page and write its record, and this builder, which stamps and draws it.
DRAWING_CODE = (
    Path("tools/library.py"),
    Path("tools/layout.py"),
    Path("tools/pages.py"),
    Path("tools/ui_records.py"),
    Path("tools/build.py"),
)
#: The brand files every page is drawn from, relative to the brand repository.
BRAND_INPUTS = (
    Path("logo/src/mark.svg"),
    Path("logo/src/lockups.json"),
    Path("tokens/tokens.json"),
    Path("fonts/mona-sans/MonaSansVF[wdth,opsz,wght].ttf"),
    Path("fonts/mona-sans/MonaSansMonoVF[wght].ttf"),
)
#: Brand's drawing code, relative to the brand repository: every module of the package is an
#: input, so no module a page imports, now or after a refactor, can change a page unseen.
BRAND_CODE = Path("tools/kleidos_brand")
#: What a page's picture is drawn with besides its SVG and its record, relative to the library:
#: the code that draws, stamps and encodes it, and the pinned stack (Playwright's Chromium,
#: Pillow's libwebp). ``--raster --since`` draws every page when any of these changed.
DRAWN_WITH = (
    *DRAWING_CODE,
    library.BRAND / BRAND_CODE,
    library.BRAND / "requirements.txt",
)
#: The generated folder that is committed, and the ones that are built only and ignored by git.
COMMITTED_DIRS = (library.SVG_DIR,)
BUILT_DIRS = (library.PNG_DIR, library.WEBP_DIR)
#: What the PNG and WebP on this machine were drawn from, by page: ignored by git, like them.
RASTER_RECORD = Path(".rasters.json")
INDEX_BLOCK = "index"


@dataclass(frozen=True)
class Job:
    """One page to build: the page, the digest of its inputs, its canvas."""

    page: library.Page
    digest: str
    size: tuple[int, int]

    @property
    def files(self) -> tuple[Path, Path, Path]:
        return self.page.svg(), self.page.png(), self.page.webp()


def _canonical(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, ensure_ascii=False).encode("utf-8")


def brand_code(brand: Path) -> tuple[Path, ...]:
    """Return every module of brand's ``kleidos_brand`` package, relative to *brand*, in order."""
    return tuple(path.relative_to(brand) for path in sorted((brand / BRAND_CODE).rglob("*.py")))


def inputs_digest(root: Path, data: dict[str, Any], page: library.Page) -> str:
    """Return the SHA-256 of everything *page* is drawn from."""
    brand = library.brand_root(root)
    by_key = library.scenes(data)
    digest = hashlib.sha256()

    def add(label: str, payload: bytes) -> None:
        digest.update(label.encode("utf-8") + b"\0" + hashlib.sha256(payload).digest())

    add("kind", page.kind.encode())
    add("page", _canonical(page.__dict__))
    add("template", (root / library.TEMPLATES[page.kind]).read_bytes())
    if page.kind != "cover":
        add("frame", (root / library.FRAME_TEMPLATE).read_bytes())
    for path in DRAWING_CODE:
        add(path.as_posix(), (root / path).read_bytes())
    for path in (*BRAND_INPUTS, *brand_code(brand)):
        add(path.as_posix(), (brand / path).read_bytes())
    shared = {
        key: data.get(key)
        for key in ("schema", "firmware", "words", "gestures", "caps", "provenance")
    }
    add("shared", _canonical(shared))
    if page.kind == "fleet":
        add("classes", _canonical(data["classes"]))
    else:
        add("class", _canonical(data["classes"][str(page.cls)]))
    if page.kind == "cover":
        add("areas", _canonical(data["areas"]))
        add("boards", _canonical(boards.load(brand)["boards"]))
        for path in boards.inputs(brand):
            add(path.as_posix(), (brand / path).read_bytes())
    else:
        add("area", _canonical(data["areas"][str(page.area)]))
    for key in page.scenes:
        scene = by_key[key]
        entry = next(
            item
            for item in data["scenes"]
            if (item["class"], item["id"], item.get("state")) == (scene.cls, scene.id, scene.state)
        )
        add(f"scene {key}", _canonical(entry))
        add(f"pixels {key}", pages.pixels_digest(root / scene.capture(page.lang)).encode())
    return digest.hexdigest()


def jobs(root: Path, data: dict[str, Any]) -> list[Job]:
    """Return every page to build, in the order of ``library.json``."""
    return [
        Job(page, inputs_digest(root, data, page), pages.canvas(page))
        for page in library.pages(data)
    ]


def svg_of(root: Path, data: dict[str, Any], job: Job) -> str:
    """Return a page's published SVG: composed, then stamped with its record."""
    drawn = pages.compose(root, data, job.page, job.digest)
    described = ui_records.page(root, data, job.page, job.page.svg(), job.size)
    return meta.svg_stamp(drawn, described, meta.svg_slug(job.page.stem))


def ground_of(root: Path, data: dict[str, Any], page: library.Page) -> str:
    """Return the color the page is flattened on: its template's ground."""
    from kleidos_brand import tokens

    values = tokens.resolve(tokens.load(library.brand_root(root)))
    paper = page.kind != "fleet" and data["classes"][str(page.cls)]["ground"] == "paper"
    return str(values["social.light.ground" if paper else "social.ground"])


def draw(
    browser: raster.Browser, root: Path, data: dict[str, Any], job: Job, svg: str
) -> tuple[bytes, bytes]:
    """Return a page's PNG and its WebP copy, both with their records."""
    image = png.clean(
        browser.draw(svg, job.size, job.page.stem), flatten=ground_of(root, data, job.page)
    )
    picture = png.encode(image, ui_records.page(root, data, job.page, job.page.png(), job.size))
    copy = webp.copy_of(picture, ui_records.page(root, data, job.page, job.page.webp(), job.size))
    return picture, copy


def sha_of(path: Path) -> str | None:
    return record.file_sha256(path) if path.is_file() else None


def load_record(root: Path) -> dict[str, Any]:
    path = root / library.EXPORTS_JSON
    if not path.is_file():
        return {"pages": {}, "captures": {}}
    loaded: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    return loaded


def dump_record(data: dict[str, Any]) -> str:
    ordered = {"$comment": COMMENT, **{k: v for k, v in data.items() if k != "$comment"}}
    return json.dumps(ordered, indent=2, ensure_ascii=False) + "\n"


def svg_recorded(root: Path, job: Job, entry: dict[str, Any]) -> bool:
    """Tell whether a page's SVG is there and the bytes its record gives."""
    return entry.get("svg") is not None and sha_of(root / job.page.svg()) == entry.get("svg")


def current(root: Path, job: Job, entry: dict[str, Any] | None) -> bool:
    """Tell whether a page's SVG is there, the one recorded for its digest, and its record says
    what its picture is."""
    if entry is None or entry.get("inputs") != job.digest or not entry.get("likeness"):
        return False
    return svg_recorded(root, job, entry)


def likeness_of(picture: bytes) -> dict[str, Any]:
    """Return what the record keeps of a page's picture: its size, pixel digest and thumbnail."""
    size, pixels, thumbnail = png.likeness(picture)
    return {
        "size": list(size),
        "pixels": pixels,
        # Hex, never base64: a base64 run can spell a word the secret scan reads as naming a
        # hardware address, and hex digits spell none.
        "thumbnail": thumbnail.hex(),
    }


def unlike(entry: dict[str, Any], picture: bytes, exact: bool) -> str | None:
    """Return how *picture* is not the one *entry* records, or ``None`` when it is: the same
    pixels when *exact*, else the same size and no cell of its thumbnail more than ``TOLERANCE``
    from the recorded one's."""
    seen = entry.get("likeness") or {}
    size, pixels, thumbnail = png.likeness(picture)
    if list(size) != seen.get("size"):
        return f"drawn {size[0]}x{size[1]}, recorded {seen.get('size')}"
    if pixels == seen.get("pixels"):
        return None
    if exact:
        return "differs from its SVG drawn again"
    apart = png.farthest(thumbnail, bytes.fromhex(seen.get("thumbnail", "")))
    return f"drifts from its record (a cell {apart} apart)" if apart > TOLERANCE else None


def load_rasters(root: Path) -> dict[str, Any]:
    path = root / RASTER_RECORD
    if not path.is_file():
        return {}
    loaded: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    return loaded


def raster_current(root: Path, job: Job, entry: dict[str, Any], rasters: dict[str, Any]) -> bool:
    """Tell whether this machine's PNG and WebP of a page were drawn from its recorded SVG and
    are still the files drawn then."""
    drawn = rasters.get(job.page.svg().as_posix())
    _, png_path, webp_path = job.files
    return (
        drawn is not None
        and drawn.get("drawn_from") == entry.get("drawn_from")
        and drawn.get("png") == sha_of(root / png_path)
        and drawn.get("webp") == sha_of(root / webp_path)
    )


def write_raster(
    root: Path, job: Job, picture: bytes, copy: bytes, svg: str, rasters: dict[str, Any]
) -> None:
    _, png_path, webp_path = job.files
    for path, payload in ((png_path, picture), (webp_path, copy)):
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_bytes(payload)
    rasters[job.page.svg().as_posix()] = {
        "drawn_from": drawn_from(svg),
        "png": record.sha256(picture),
        "webp": record.sha256(copy),
    }


def drawn_from(svg: str) -> str:
    """Return the digest of the SVG a page's pictures are drawn from, its pictures as pixels."""
    return record.sha256(pages.normalized(svg).encode("utf-8"))


def reusable(root: Path, job: Job, entry: dict[str, Any] | None, svg: str) -> bool:
    """Tell whether a page may stay as committed: its SVG is the recorded one for its digest and
    is *svg*, and its record says its picture was drawn from that SVG."""
    return (
        current(root, job, entry)
        and composed_as(root, job, svg)
        and entry is not None
        and entry.get("drawn_from") == drawn_from(svg)
    )


def composed_as(root: Path, job: Job, svg: str) -> bool:
    """Tell whether the committed SVG of a page is *svg*, its pictures compared as pixels."""
    path = root / job.page.svg()
    return path.is_file() and pages.normalized(path.read_text(encoding="utf-8")) == (
        pages.normalized(svg)
    )


def stamped_captures(root: Path, data: dict[str, Any]) -> dict[Path, bytes]:
    """Return every capture's bytes with the metadata its scene gives, its pixels untouched."""
    out = {}
    for scene in library.scenes(data).values():
        for lang in scene.langs:
            path = scene.capture(lang)
            described = ui_records.capture(root, data, scene, lang)
            out[path] = meta.png_stamp((root / path).read_bytes(), described)
    return out


def index(root: Path, data: dict[str, Any], built: list[Job]) -> str:
    """Return the README's index: the firmware the library shows, and every page."""
    firmware = data["firmware"]
    manifest = firmware.get("manifest_digest")
    lines = [
        f"Firmware {firmware['version']}"
        + (f", render manifest `{manifest[:12]}`." if manifest else "."),
        "",
        "| Page | Kind | Class | Area | Language | Scenes | Digest |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for job in built:
        page = job.page
        cls = data["classes"][page.cls]["title"]["en"] if page.cls else "all five"
        area = data["areas"][page.area]["en"] if page.area else "all ten"
        lines.append(
            f"| [`{page.stem}`]({page.svg().as_posix()}) |"
            f" {page.kind} | {cls} | {area} | {page.lang} | {len(page.scenes)} |"
            f" `{job.digest[:12]}` |"
        )
    return "\n".join(lines)


def readme_with_index(root: Path, data: dict[str, Any], built: list[Job]) -> str:
    text = (root / library.README).read_text(encoding="utf-8")
    return record.with_block(text, INDEX_BLOCK, index(root, data, built))


def generated_files(root: Path, folders: tuple[Path, ...] = COMMITTED_DIRS) -> set[Path]:
    return {
        path.relative_to(root)
        for folder in folders
        if (root / folder).is_dir()
        for path in (root / folder).rglob("*")
        if path.is_file()
    }


def dump_rasters(root: Path, rasters: dict[str, Any]) -> None:
    (root / RASTER_RECORD).write_text(
        json.dumps(dict(sorted(rasters.items())), indent=2) + "\n", encoding="utf-8"
    )


BrowserFactory = Callable[[], Any]


def build(
    root: Path = ROOT,
    force: bool = False,
    browser_factory: BrowserFactory = raster.Browser,
    rasters: bool = True,
) -> list[Path]:
    """Write what is out of date and return the pages written; with *rasters*, draw too the PNG
    and WebP of every page whose pictures on disk are not current (they are never committed).

    :raises ValueError: when ``library.json`` breaks a rule (nothing is written then).
    """
    data = library.load(root)
    problems = library.findings(
        root, data, frozenset(boards.load(library.brand_root(root))["boards"])
    )
    if problems:
        raise ValueError("library.json is refused:\n" + "\n".join(problems))
    for path, data_bytes in stamped_captures(root, data).items():
        if (root / path).read_bytes() != data_bytes:
            (root / path).write_bytes(data_bytes)
    saved = load_record(root)
    drawn = load_rasters(root)
    pages_record: dict[str, Any] = {}
    written: list[Path] = []
    planned = jobs(root, data)
    browser: Any = None
    try:
        for job in planned:
            svg_path = job.page.svg()
            entry = saved.get("pages", {}).get(svg_path.as_posix())
            svg = svg_of(root, data, job)
            if not force and entry is not None and reusable(root, job, entry, svg):
                pages_record[svg_path.as_posix()] = entry
                if not rasters or raster_current(root, job, entry, drawn):
                    continue
            if browser is None:
                browser = browser_factory().__enter__()
            picture, copy = draw(browser, root, data, job, svg)
            write_raster(root, job, picture, copy, svg, drawn)
            if svg_path.as_posix() in pages_record:
                # The page stays as committed and its record says what its picture is: a picture
                # this machine draws otherwise is kept, as --raster keeps it, and said.
                problem = unlike(entry or {}, picture, exact=False)
                if problem:
                    print(
                        f"build: warning: {job.page.png().as_posix()}: {problem}", file=sys.stderr
                    )
                continue
            (root / svg_path).parent.mkdir(parents=True, exist_ok=True)
            (root / svg_path).write_bytes(svg.encode("utf-8"))
            pages_record[svg_path.as_posix()] = {
                "inputs": job.digest,
                "chromium": getattr(browser, "version", ""),
                "drawn_from": drawn_from(svg),
                "svg": record.sha256(svg.encode("utf-8")),
                "likeness": likeness_of(picture),
            }
            written.append(svg_path)
    finally:
        if browser is not None:
            browser.__exit__(None, None, None)
    keep = {path for job in planned for path in job.files}
    for stray in generated_files(root, COMMITTED_DIRS + BUILT_DIRS) - keep:
        (root / stray).unlink()
    names = {job.page.svg().as_posix() for job in planned}
    dump_rasters(root, {name: seen for name, seen in drawn.items() if name in names})
    captures = {
        path.as_posix(): record.file_sha256(root / path)
        for path in sorted(stamped_captures(root, data))
    }
    (root / library.EXPORTS_JSON).write_text(
        dump_record(
            {
                "webp": webp.settings(),
                "meta_profile": meta.META_PROFILE,
                "pages": pages_record,
                "captures": captures,
            }
        ),
        encoding="utf-8",
    )
    (root / library.README).write_text(readme_with_index(root, data, planned), encoding="utf-8")
    return written


def git_out(root: Path, *args: str) -> str | None:
    """Return what git prints for *args*, run in *root*, or ``None`` when it fails."""
    try:
        return subprocess.run(
            ["git", *args], cwd=root, capture_output=True, text=True, check=True
        ).stdout
    except OSError, subprocess.CalledProcessError:
        return None


def drawn_with(root: Path, top: Path) -> list[str]:
    """Return what a picture is drawn with besides its SVG and its record, as pathspecs from
    *root*, those in the repository at *top* only (a test's library is a repository alone)."""
    inside = []
    for path in DRAWN_WITH:
        full = Path(os.path.normpath(root.resolve() / path))
        if full == top or top in full.parents:
            inside.append(path.as_posix())
    return inside


def changed_since(root: Path, ref: str) -> tuple[set[str] | None, str]:
    """Return the SVG pages to draw again since *ref* (from its merge base with ``HEAD``), as the
    record names them: those whose SVG or record changed. Return ``None`` and why when every page
    is: git cannot tell (an unknown or empty *ref*), or what every picture is drawn with changed
    (the drawing code, Chromium or Pillow). Tokens, fonts, the mark and captures reach a picture
    only through its SVG, which the static check holds to them."""
    base = git_out(root, "merge-base", ref, "HEAD")
    top = git_out(root, "rev-parse", "--show-toplevel")
    if not base or not top:
        return None, f"git cannot tell what changed since {ref}"
    base = base.strip()
    tools = drawn_with(root, Path(top.strip()).resolve())
    if tools:
        listed = git_out(root, "diff", "--name-only", base, "HEAD", "--", *tools)
        if listed is None:
            return None, f"git cannot tell what changed since {ref}"
        if listed.strip():
            first = listed.split()[0]
            return None, f"{first}, which every picture is drawn with, changed since {ref}"
    listed = git_out(root, "diff", "--name-only", "--relative", base, "HEAD", "--", "svg")
    if listed is None:
        return None, f"git cannot tell what changed since {ref}"
    wanted = {line.strip() for line in listed.splitlines() if line.strip()}
    record_path = f"./{library.EXPORTS_JSON.as_posix()}"
    before = json.loads(git_out(root, "show", f"{base}:{record_path}") or "{}").get("pages", {})
    now = json.loads(git_out(root, "show", f"HEAD:{record_path}") or "{}").get("pages", {})
    wanted |= {name for name, entry in now.items() if entry != before.get(name)}
    return wanted, ""


def draw_rasters(
    root: Path = ROOT,
    since: str | None = None,
    browser_factory: BrowserFactory = raster.Browser,
) -> tuple[list[Path], list[str]]:
    """Draw the PNG and WebP of every page from its committed SVG (with *since*, only of those
    whose SVG or record changed since that commit, or of every page when what they are all drawn
    with changed), and return the pages drawn and how any of them drifts
    from the picture its record describes, within ``TOLERANCE`` (another machine's Chromium shades
    an edge apart even at the same version). The record is never written: what it says of a
    picture is the builder's, from the machine that drew the page."""
    data = library.load(root)
    saved = load_record(root).get("pages", {})
    rasters = load_rasters(root)
    wanted: set[str] | None = None
    if since:
        wanted, why = changed_since(root, since)
        if wanted is None:
            print(f"build: {why}; drawing every page")
    drawn: list[Path] = []
    found: list[str] = []
    selected = [j for j in jobs(root, data) if wanted is None or j.page.svg().as_posix() in wanted]
    if not selected:
        return drawn, found
    with browser_factory() as browser:
        for job in selected:
            svg_path, png_path, _ = job.files
            entry = saved.get(svg_path.as_posix(), {})
            if not (root / svg_path).is_file():
                found.append(f"{svg_path.as_posix()}: not built; run tools/build.py")
                continue
            svg = (root / svg_path).read_text(encoding="utf-8")
            if drawn_from(svg) != entry.get("drawn_from"):
                found.append(f"{svg_path.as_posix()}: not the recorded SVG; run tools/build.py")
                continue
            picture, copy = draw(browser, root, data, job, svg)
            write_raster(root, job, picture, copy, svg, rasters)
            drawn.append(png_path)
            problem = unlike(entry, picture, exact=False)
            if problem:
                found.append(f"{png_path.as_posix()}: {problem}")
    dump_rasters(root, rasters)
    return drawn, found


# --- Checks --------------------------------------------------------------------------------


def static_findings(root: Path = ROOT) -> list[str]:
    """Return how the committed files differ from what the sources give, without a browser."""
    data = library.load(root)
    problems = library.findings(
        root, data, frozenset(boards.load(library.brand_root(root))["boards"])
    )
    if problems:
        return problems
    found: list[str] = []
    saved = load_record(root)
    planned = jobs(root, data)
    recorded = saved.get("pages", {})
    for job in planned:
        svg_path = job.page.svg()
        name = svg_path.as_posix()
        entry = recorded.get(name)
        if entry is None:
            found.append(f"{name}: not built; run tools/build.py")
            continue
        if entry.get("inputs") != job.digest:
            found.append(f"{name}: stale, what it is drawn from changed; run tools/build.py")
            continue
        if not entry.get("likeness"):
            found.append(f"{name}: its record says nothing of its picture; run tools/build.py")
        if not (root / svg_path).is_file():
            found.append(f"{name}: missing; run tools/build.py")
            continue
        if not svg_recorded(root, job, entry):
            found.append(f"{name}: not the recorded file; run tools/build.py")
        committed = (root / svg_path).read_text(encoding="utf-8")
        if not composed_as(root, job, svg_of(root, data, job)):
            found.append(f"{name}: not what its sources give; run tools/build.py")
        if drawn_from(committed) != entry.get("drawn_from"):
            found.append(f"{name}: its picture was not drawn from the committed SVG")
    found += [
        f"exports.json: records {name}, which is no page of library.json"
        for name in sorted(set(recorded) - {job.page.svg().as_posix() for job in planned})
    ]
    keep = {job.page.svg() for job in planned}
    found += [
        f"{path.as_posix()}: no page of library.json; run tools/build.py"
        for path in sorted(generated_files(root) - keep)
    ]
    stamped = stamped_captures(root, data)
    listed = set(stamped)
    if (root / library.CAPTURES_DIR).is_dir():
        found += [
            f"{path.as_posix()}: no scene of library.json lists this capture"
            for path in sorted(
                p.relative_to(root) for p in (root / library.CAPTURES_DIR).rglob("*") if p.is_file()
            )
            if path not in listed
        ]
    for path, expected in stamped.items():
        if (root / path).read_bytes() != expected:
            found.append(f"{path.as_posix()}: its metadata is not its record's; run tools/build.py")
        if saved.get("captures", {}).get(path.as_posix()) != record.file_sha256(root / path):
            found.append(f"{path.as_posix()}: not the recorded capture; run tools/build.py")
    if (root / library.README).read_text(encoding="utf-8") != readme_with_index(
        root, data, planned
    ):
        found.append("README.md: its index is not current; run tools/build.py")
    return found


def drawn_findings(
    root: Path = ROOT, tolerant: bool = False, browser_factory: BrowserFactory = raster.Browser
) -> list[str]:
    """Return how each page, drawn again from its committed SVG, differs from the picture its
    record describes: in any pixel, or with *tolerant* by more than ``TOLERANCE``. Nothing is
    written."""
    data = library.load(root)
    saved = load_record(root).get("pages", {})
    found: list[str] = []
    with browser_factory() as browser:
        for job in jobs(root, data):
            svg_path = job.page.svg()
            name = svg_path.as_posix()
            entry = saved.get(name, {})
            if not (root / svg_path).is_file() or not entry.get("likeness"):
                found.append(f"{name}: not built; run tools/build.py")
                continue
            if not tolerant and entry.get("chromium") != browser.version:
                found.append(
                    f"{name}: drawn under Chromium {entry.get('chromium')}, this is"
                    f" {browser.version}; compare with --tolerant"
                )
                continue
            svg = (root / svg_path).read_text(encoding="utf-8")
            again, _ = draw(browser, root, data, job, svg)
            problem = unlike(entry, again, exact=not tolerant)
            if problem:
                found.append(f"{name}: {problem}")
    return found


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    parser.add_argument("--check", action="store_true", help="compare, write nothing")
    parser.add_argument("--static", action="store_true", help="with --check: no browser")
    parser.add_argument("--tolerant", action="store_true", help="with --check: any browser")
    parser.add_argument("--force", action="store_true", help="write every page again")
    parser.add_argument(
        "--raster", action="store_true", help="draw the PNG and WebP of the committed SVG pages"
    )
    parser.add_argument(
        "--since",
        metavar="REF",
        help="with --raster: only the pages whose SVG or record changed since REF",
    )
    parser.add_argument(
        "--no-raster", action="store_true", help="write the SVG pages, draw no PNG or WebP"
    )
    parser.add_argument("--root", type=Path, default=ROOT, help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    root = args.root.resolve()
    if args.raster:
        drawn, found = draw_rasters(root, since=args.since)
        for line in found:
            print(line)
        print(f"build: {len(drawn)} page(s) drawn to PNG and WebP.")
        return 1 if found else 0
    if args.check:
        found = static_findings(root)
        if not found and not args.static:
            found = drawn_findings(root, tolerant=args.tolerant)
        for line in found:
            print(line)
        if found:
            print(f"\n{len(found)} finding(s).")
            return 1
        print("build: every page is what its sources give.")
        return 0
    try:
        written = build(root, force=args.force, rasters=not args.no_raster)
    except ValueError as error:
        print(error, file=sys.stderr)
        return 1
    for path in written:
        print(f"wrote {path.as_posix()}")
    print(f"build: {len(written)} page(s) written; the rest were current.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
