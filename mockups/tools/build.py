#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 José M. Requena Plens
# SPDX-License-Identifier: MIT
"""Build the library's pages, or check that what is committed is what the sources give.

    tools/build.py                     write every page whose inputs changed (SVG, PNG, WebP), the
                                       captures' metadata, the record and the README's index
    tools/build.py --force             write every page again
    tools/build.py --check --static    what needs no browser: each page's SVG is what its sources
                                       give, its digest is current, every file is the recorded one
    tools/build.py --check             draw every page again and fail on any difference in a pixel;
                                       refused under a browser other than the one that drew it
    tools/build.py --check --tolerant  draw again under any browser and fail on gross drift only

A page is rewritten only when the digest of what it is drawn from changed:
its template, its scenes' entries in ``library.json`` and their captures'
pixels, the class, area and words it shows, the drawing code (the library's
modules, this builder and every module of brand's ``kleidos_brand`` package)
and brand's mark, lockup, tokens and fonts (and, for a cover, the board fronts
and their unlock screens). The digest is printed in the page's footer beside
the firmware's version, so a page says what it was drawn from, and a change to
one screen rewrites only the pages that show it. A page whose digest is current
but whose SVG is not what its sources give now, one of whose files is missing
or not the recorded one, or whose record does not say it was drawn from its SVG
is written again too, so what ``--check --static`` reports of a page the
builder always fixes. A capture no scene lists any more is no generated file:
it is removed by hand.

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
#: The share of pixels that may differ by more than a shade under another browser.
TOLERANCE = 0.005
COMMENT = (
    "Written by tools/build.py: for each page, the digest of what it is drawn from, the browser"
    " that drew it and the bytes of each of its files; for each capture, its bytes. Do not edit;"
    " run the builder."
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
GENERATED_DIRS = (library.SVG_DIR, library.PNG_DIR, library.WEBP_DIR)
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
    shared = {key: data[key] for key in ("schema", "firmware", "words", "gestures", "provenance")}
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
            if item["id"] == scene.id and item.get("state") == scene.state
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


#: The keys under which a page's record holds the digest of each of its files, in the order of
#: ``Job.files``.
FILE_KEYS = ("svg", "png", "webp")


def missing_or_changed(root: Path, job: Job, entry: dict[str, Any]) -> list[Path]:
    """Return the files of a page that are missing, unrecorded or not the recorded bytes."""
    return [
        path
        for path, key in zip(job.files, FILE_KEYS, strict=True)
        if entry.get(key) is None or sha_of(root / path) != entry.get(key)
    ]


def current(root: Path, job: Job, entry: dict[str, Any] | None) -> bool:
    """Tell whether a page's files are all there and the ones recorded for its digest."""
    if entry is None or entry.get("inputs") != job.digest:
        return False
    return not missing_or_changed(root, job, entry)


def drawn_from(svg: str) -> str:
    """Return the digest of the SVG a page's pictures are drawn from, its pictures as pixels."""
    return record.sha256(pages.normalized(svg).encode("utf-8"))


def reusable(root: Path, job: Job, entry: dict[str, Any] | None, svg: str) -> bool:
    """Tell whether a page may stay as committed: its files are the recorded ones for its digest,
    its SVG is *svg*, and its record says its pictures were drawn from that SVG."""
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
            f"| [`{page.stem}`]({page.svg().as_posix()}) ([PNG]({page.png().as_posix()})) |"
            f" {page.kind} | {cls} | {area} | {page.lang} | {len(page.scenes)} |"
            f" `{job.digest[:12]}` |"
        )
    return "\n".join(lines)


def readme_with_index(root: Path, data: dict[str, Any], built: list[Job]) -> str:
    text = (root / library.README).read_text(encoding="utf-8")
    return record.with_block(text, INDEX_BLOCK, index(root, data, built))


def generated_files(root: Path) -> set[Path]:
    return {
        path.relative_to(root)
        for folder in GENERATED_DIRS
        if (root / folder).is_dir()
        for path in (root / folder).rglob("*")
        if path.is_file()
    }


BrowserFactory = Callable[[], Any]


def build(
    root: Path = ROOT, force: bool = False, browser_factory: BrowserFactory = raster.Browser
) -> list[Path]:
    """Write what is out of date and return the pages written.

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
    pages_record: dict[str, Any] = {}
    written: list[Path] = []
    planned = jobs(root, data)
    browser: Any = None
    try:
        for job in planned:
            svg_path, png_path, webp_path = job.files
            entry = saved.get("pages", {}).get(svg_path.as_posix())
            svg = svg_of(root, data, job)
            if not force and reusable(root, job, entry, svg):
                pages_record[svg_path.as_posix()] = entry
                continue
            if browser is None:
                browser = browser_factory().__enter__()
            picture, copy = draw(browser, root, data, job, svg)
            for path, payload in (
                (svg_path, svg.encode("utf-8")),
                (png_path, picture),
                (webp_path, copy),
            ):
                (root / path).parent.mkdir(parents=True, exist_ok=True)
                (root / path).write_bytes(payload)
            pages_record[svg_path.as_posix()] = {
                "inputs": job.digest,
                "chromium": getattr(browser, "version", ""),
                "drawn_from": drawn_from(svg),
                "svg": record.sha256(svg.encode("utf-8")),
                "png": record.sha256(picture),
                "webp": record.sha256(copy),
            }
            written.append(svg_path)
    finally:
        if browser is not None:
            browser.__exit__(None, None, None)
    keep = {path for job in planned for path in job.files}
    for stray in generated_files(root) - keep:
        (root / stray).unlink()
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
        svg_path, png_path, _ = job.files
        name = svg_path.as_posix()
        entry = recorded.get(name)
        if entry is None:
            found.append(f"{name}: not built; run tools/build.py")
            continue
        if entry.get("inputs") != job.digest:
            found.append(f"{name}: stale, what it is drawn from changed; run tools/build.py")
            continue
        for path in missing_or_changed(root, job, entry):
            if not (root / path).is_file():
                found.append(f"{path.as_posix()}: missing; run tools/build.py")
            else:
                found.append(f"{path.as_posix()}: not the recorded file; run tools/build.py")
        if not (root / svg_path).is_file():
            continue
        committed = (root / svg_path).read_text(encoding="utf-8")
        if not composed_as(root, job, svg_of(root, data, job)):
            found.append(f"{name}: not what its sources give; run tools/build.py")
        if drawn_from(committed) != entry.get("drawn_from"):
            found.append(f"{png_path.as_posix()}: was not drawn from the committed SVG")
    found += [
        f"exports.json: records {name}, which is no page of library.json"
        for name in sorted(set(recorded) - {job.page.svg().as_posix() for job in planned})
    ]
    keep = {path for job in planned for path in job.files}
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
    """Return how each committed PNG differs from the page drawn again from its committed SVG."""
    data = library.load(root)
    saved = load_record(root).get("pages", {})
    found: list[str] = []
    with browser_factory() as browser:
        for job in jobs(root, data):
            svg_path, png_path, _ = job.files
            entry = saved.get(svg_path.as_posix(), {})
            if not (root / svg_path).is_file() or not (root / png_path).is_file():
                found.append(f"{svg_path.as_posix()}: not built; run tools/build.py")
                continue
            if not tolerant and entry.get("chromium") != browser.version:
                found.append(
                    f"{png_path.as_posix()}: drawn under Chromium {entry.get('chromium')}, this is"
                    f" {browser.version}; compare with --tolerant"
                )
                continue
            svg = (root / svg_path).read_text(encoding="utf-8")
            again, _ = draw(browser, root, data, job, svg)
            committed = (root / png_path).read_bytes()
            if tolerant:
                share = png.drift(committed, again)
                if share is None or share > TOLERANCE:
                    found.append(f"{png_path.as_posix()}: drifts from its SVG ({share})")
            elif png.differing(committed, again) != 0:  # None: the sizes differ
                found.append(f"{png_path.as_posix()}: differs from its SVG drawn again")
    return found


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    parser.add_argument("--check", action="store_true", help="compare, write nothing")
    parser.add_argument("--static", action="store_true", help="with --check: no browser")
    parser.add_argument("--tolerant", action="store_true", help="with --check: any browser")
    parser.add_argument("--force", action="store_true", help="write every page again")
    parser.add_argument("--root", type=Path, default=ROOT, help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    root = args.root.resolve()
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
        written = build(root, force=args.force)
    except ValueError as error:
        print(error, file=sys.stderr)
        return 1
    for path in written:
        print(f"wrote {path.as_posix()}")
    print(f"build: {len(written)} page(s) written; the rest were current.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
