<!--
SPDX-FileCopyrightText: 2026 José M. Requena Plens
SPDX-License-Identifier: GPL-3.0-or-later
-->

# mockups

The device UI library of [Kleidos](https://kleidos.dev): every screen of the device, as pages with the Kleidos identity, ordered by area and, inside each area, by screen class, so one screen can be compared across the whole fleet. It is drawn from the rest of the [`brand`](../README.md) repository this folder is in: its mark, its lockup, its colors and its typefaces.

Kleidos is free firmware that turns a small ESP32 board into a hardware password manager.

![The Sticks' cover of the library: the class's four boards on their unlock screens, its inputs and the ten areas](png/covers/kleidos-ui-cover-stick-en.png)

## What a page shows

- **The classes.** `stick` (M5StickS3, M5StickC Plus2, Plus 1.1 and Plus SE, 135 x 240), `core` (M5Stack CoreS3 SE and Core2 v1.3, 320 x 240, touch), `cardputer` (M5Stack Cardputer ADV, 240 x 135), `tdeck` (LILYGO T-Deck Plus, 320 x 240) and `coreink` (M5Stack CoreInk, 200 x 200, e-paper, drawn on a paper page, its cover too).
- **The areas.** `00-foundations`, `01-lock`, `02-onboarding`, `03-keychain`, `04-credential`, `05-settings`, `06-popups`, `07-connectivity`, `08-sd-backup` and `09-system`; their titles are given in English, Spanish, French, German and Italian, the languages of the firmware.
- **Each scene on an area page.** The screen at its panel's pixels, enlarged by a whole number (x3 on the Sticks, x2 elsewhere) and set in a plain frame at the panel's size; a badge that says where its pixels come from; its name and state; a note; the line of the firmware that draws it; and **what each input does**: the button, key or touch zone, how it is used (a short press, a hold and for how long, a repeat, a double press, a tap, a swipe) and what follows. On the Sticks, where two buttons and the power key do everything, every scene carries this legend.
- **The footer.** The firmware version the screens come from and the digest of what the page is drawn from: its screens, words and templates, the drawing code, and brand's mark, lockup, tokens and fonts (and, on a cover, the board fronts). A page is drawn again when that digest changes, or when its SVG is no longer what those sources give.
- **The covers.** Each class's boards at one scale, each on its own unlock screen, the class's inputs and the ten areas.
- **The fleet pages.** One screen of one area on each of the five classes, side by side at one scale (x2, the Sticks too), each with its badge, name, state, note and firmware line but no input legend: the area pages carry it.

| Badge | What the pixels are |
| --- | --- |
| Catalog composition | The firmware's own drawing code, with the screen's composition set in a scene |
| Real composition | The screen as the firmware paints it |

Every screen is the firmware's UI rendered on a host; no capture taken on a board is published here. The area pages come once the first render is synced from the firmware.

Every page is an SVG with its words as outlines and its screens embedded, a PNG drawn from it and a lossless WebP copy, each carrying brand's metadata profile. The library is GPL-3.0-or-later with the two additional terms of [`TRADEMARKS.md`](../TRADEMARKS.md); its tooling is MIT. The press kit's screens stay the product's pictures; these pages are the design reference.

[`AGENTS.md`](AGENTS.md) holds the library's rules and commands.

## The pages

<!-- BEGIN GENERATED: index (tools/build.py); do not edit by hand -->

Firmware 0.1.0.

| Page | Kind | Class | Area | Language | Scenes | Digest |
| --- | --- | --- | --- | --- | --- | --- |
| [`kleidos-ui-cover-stick-en`](svg/covers/kleidos-ui-cover-stick-en.svg) ([PNG](png/covers/kleidos-ui-cover-stick-en.png)) | cover | Sticks | all ten | en | 0 | `ba91918a5936` |

<!-- END GENERATED: index -->
