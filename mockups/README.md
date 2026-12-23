<!--
SPDX-FileCopyrightText: 2026 José M. Requena Plens
SPDX-License-Identifier: GPL-3.0-or-later
-->

# mockups

The device UI library of [Kleidos](https://kleidos.dev): every screen of the device, as pages with the Kleidos identity, ordered by area and, inside each area, by screen class, so one screen can be compared across the whole fleet. It is drawn from the rest of the [`brand`](../README.md) repository this folder is in: its mark, its lockup, its colors and its typefaces.

Kleidos is free firmware that turns a small ESP32 board into a hardware password manager.

![The Sticks' cover of the library: the class's four boards on their unlock screens, its inputs and the ten areas](svg/covers/kleidos-ui-cover-stick-en.svg)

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

Every page is an SVG with its words as outlines and its screens embedded, carrying brand's metadata profile; only the SVG pages are kept here. A PNG drawn from each and a lossless WebP copy, with the same profile, are built: each CI run keeps the ones it drew as its `library-pictures` artifact, and `tools/build.py` draws them on a machine, where git ignores them. The library is GPL-3.0-or-later with the two additional terms of [`TRADEMARKS.md`](../TRADEMARKS.md); its tooling is MIT. The press kit's screens stay the product's pictures; these pages are the design reference.

[`AGENTS.md`](AGENTS.md) holds the library's rules and commands.

## The pages

<!-- BEGIN GENERATED: index (tools/build.py); do not edit by hand -->

Firmware 0.1.0, render manifest `93e5b2307150`.

| Page | Kind | Class | Area | Language | Scenes | Digest |
| --- | --- | --- | --- | --- | --- | --- |
| [`kleidos-ui-cover-stick-en`](svg/covers/kleidos-ui-cover-stick-en.svg) | cover | Sticks | all ten | en | 0 | `c44beea75ee3` |
| [`kleidos-ui-cover-stick-es`](svg/covers/kleidos-ui-cover-stick-es.svg) | cover | Sticks | all ten | es | 0 | `6c564132b17b` |
| [`kleidos-ui-cover-stick-fr`](svg/covers/kleidos-ui-cover-stick-fr.svg) | cover | Sticks | all ten | fr | 0 | `5e17cd08c087` |
| [`kleidos-ui-cover-stick-de`](svg/covers/kleidos-ui-cover-stick-de.svg) | cover | Sticks | all ten | de | 0 | `bdcaea8bac02` |
| [`kleidos-ui-cover-stick-it`](svg/covers/kleidos-ui-cover-stick-it.svg) | cover | Sticks | all ten | it | 0 | `a39c1d0a1e1c` |
| [`kleidos-ui-cover-core-en`](svg/covers/kleidos-ui-cover-core-en.svg) | cover | Core2 and CoreS3 | all ten | en | 0 | `460eeb5632f0` |
| [`kleidos-ui-cover-core-es`](svg/covers/kleidos-ui-cover-core-es.svg) | cover | Core2 and CoreS3 | all ten | es | 0 | `d3c9e1299fd5` |
| [`kleidos-ui-cover-core-fr`](svg/covers/kleidos-ui-cover-core-fr.svg) | cover | Core2 and CoreS3 | all ten | fr | 0 | `d3788c95ce6e` |
| [`kleidos-ui-cover-core-de`](svg/covers/kleidos-ui-cover-core-de.svg) | cover | Core2 and CoreS3 | all ten | de | 0 | `a9f6aee34a9f` |
| [`kleidos-ui-cover-core-it`](svg/covers/kleidos-ui-cover-core-it.svg) | cover | Core2 and CoreS3 | all ten | it | 0 | `fb5e2f4a67a0` |
| [`kleidos-ui-cover-cardputer-en`](svg/covers/kleidos-ui-cover-cardputer-en.svg) | cover | Cardputer | all ten | en | 0 | `47a30b0b30b5` |
| [`kleidos-ui-cover-cardputer-es`](svg/covers/kleidos-ui-cover-cardputer-es.svg) | cover | Cardputer | all ten | es | 0 | `9ec1cb18c5c4` |
| [`kleidos-ui-cover-cardputer-fr`](svg/covers/kleidos-ui-cover-cardputer-fr.svg) | cover | Cardputer | all ten | fr | 0 | `c9516a8ac979` |
| [`kleidos-ui-cover-cardputer-de`](svg/covers/kleidos-ui-cover-cardputer-de.svg) | cover | Cardputer | all ten | de | 0 | `4b1e8393161b` |
| [`kleidos-ui-cover-cardputer-it`](svg/covers/kleidos-ui-cover-cardputer-it.svg) | cover | Cardputer | all ten | it | 0 | `ed2f9de9cde1` |
| [`kleidos-ui-cover-tdeck-en`](svg/covers/kleidos-ui-cover-tdeck-en.svg) | cover | T-Deck | all ten | en | 0 | `424460abd21e` |
| [`kleidos-ui-cover-tdeck-es`](svg/covers/kleidos-ui-cover-tdeck-es.svg) | cover | T-Deck | all ten | es | 0 | `381d3e6a2d7d` |
| [`kleidos-ui-cover-tdeck-fr`](svg/covers/kleidos-ui-cover-tdeck-fr.svg) | cover | T-Deck | all ten | fr | 0 | `5b8b3c1ab99c` |
| [`kleidos-ui-cover-tdeck-de`](svg/covers/kleidos-ui-cover-tdeck-de.svg) | cover | T-Deck | all ten | de | 0 | `fac31b32a8b7` |
| [`kleidos-ui-cover-tdeck-it`](svg/covers/kleidos-ui-cover-tdeck-it.svg) | cover | T-Deck | all ten | it | 0 | `070cee036f42` |
| [`kleidos-ui-cover-coreink-en`](svg/covers/kleidos-ui-cover-coreink-en.svg) | cover | CoreInk | all ten | en | 0 | `f187e73a350b` |
| [`kleidos-ui-cover-coreink-es`](svg/covers/kleidos-ui-cover-coreink-es.svg) | cover | CoreInk | all ten | es | 0 | `d8c8164bdbb0` |
| [`kleidos-ui-cover-coreink-fr`](svg/covers/kleidos-ui-cover-coreink-fr.svg) | cover | CoreInk | all ten | fr | 0 | `dd1810788f71` |
| [`kleidos-ui-cover-coreink-de`](svg/covers/kleidos-ui-cover-coreink-de.svg) | cover | CoreInk | all ten | de | 0 | `900aa193f399` |
| [`kleidos-ui-cover-coreink-it`](svg/covers/kleidos-ui-cover-coreink-it.svg) | cover | CoreInk | all ten | it | 0 | `ee2704f39e0f` |
| [`kleidos-ui-00-foundations-stick-1-en`](svg/00-foundations/kleidos-ui-00-foundations-stick-1-en.svg) | area | Sticks | Foundations | en | 3 | `7aa75a6e29b9` |
| [`kleidos-ui-00-foundations-stick-1-es`](svg/00-foundations/kleidos-ui-00-foundations-stick-1-es.svg) | area | Sticks | Foundations | es | 3 | `3c1d49711dff` |
| [`kleidos-ui-00-foundations-stick-1-fr`](svg/00-foundations/kleidos-ui-00-foundations-stick-1-fr.svg) | area | Sticks | Foundations | fr | 3 | `55fe64080145` |
| [`kleidos-ui-00-foundations-stick-1-de`](svg/00-foundations/kleidos-ui-00-foundations-stick-1-de.svg) | area | Sticks | Foundations | de | 3 | `2bdab38b7635` |
| [`kleidos-ui-00-foundations-stick-1-it`](svg/00-foundations/kleidos-ui-00-foundations-stick-1-it.svg) | area | Sticks | Foundations | it | 3 | `9ca14e432b9b` |
| [`kleidos-ui-00-foundations-stick-2-en`](svg/00-foundations/kleidos-ui-00-foundations-stick-2-en.svg) | area | Sticks | Foundations | en | 3 | `371b4745f41e` |
| [`kleidos-ui-00-foundations-stick-2-es`](svg/00-foundations/kleidos-ui-00-foundations-stick-2-es.svg) | area | Sticks | Foundations | es | 3 | `ef21bad21427` |
| [`kleidos-ui-00-foundations-stick-2-fr`](svg/00-foundations/kleidos-ui-00-foundations-stick-2-fr.svg) | area | Sticks | Foundations | fr | 3 | `ef88edda5095` |
| [`kleidos-ui-00-foundations-stick-2-de`](svg/00-foundations/kleidos-ui-00-foundations-stick-2-de.svg) | area | Sticks | Foundations | de | 3 | `df3039d3560f` |
| [`kleidos-ui-00-foundations-stick-2-it`](svg/00-foundations/kleidos-ui-00-foundations-stick-2-it.svg) | area | Sticks | Foundations | it | 3 | `57a915e91579` |
| [`kleidos-ui-00-foundations-stick-3-en`](svg/00-foundations/kleidos-ui-00-foundations-stick-3-en.svg) | area | Sticks | Foundations | en | 2 | `a7bead2f12c0` |
| [`kleidos-ui-00-foundations-stick-3-es`](svg/00-foundations/kleidos-ui-00-foundations-stick-3-es.svg) | area | Sticks | Foundations | es | 2 | `c5d0d3f034b4` |
| [`kleidos-ui-00-foundations-stick-3-fr`](svg/00-foundations/kleidos-ui-00-foundations-stick-3-fr.svg) | area | Sticks | Foundations | fr | 2 | `759740772c13` |
| [`kleidos-ui-00-foundations-stick-3-de`](svg/00-foundations/kleidos-ui-00-foundations-stick-3-de.svg) | area | Sticks | Foundations | de | 2 | `8c8f43d3960f` |
| [`kleidos-ui-00-foundations-stick-3-it`](svg/00-foundations/kleidos-ui-00-foundations-stick-3-it.svg) | area | Sticks | Foundations | it | 2 | `83530d69d656` |
| [`kleidos-ui-00-foundations-core-1-en`](svg/00-foundations/kleidos-ui-00-foundations-core-1-en.svg) | area | Core2 and CoreS3 | Foundations | en | 3 | `78aab144fcc9` |
| [`kleidos-ui-00-foundations-core-1-es`](svg/00-foundations/kleidos-ui-00-foundations-core-1-es.svg) | area | Core2 and CoreS3 | Foundations | es | 3 | `956bf26eaa84` |
| [`kleidos-ui-00-foundations-core-1-fr`](svg/00-foundations/kleidos-ui-00-foundations-core-1-fr.svg) | area | Core2 and CoreS3 | Foundations | fr | 3 | `3b958ff80442` |
| [`kleidos-ui-00-foundations-core-1-de`](svg/00-foundations/kleidos-ui-00-foundations-core-1-de.svg) | area | Core2 and CoreS3 | Foundations | de | 3 | `c051c81a2c18` |
| [`kleidos-ui-00-foundations-core-1-it`](svg/00-foundations/kleidos-ui-00-foundations-core-1-it.svg) | area | Core2 and CoreS3 | Foundations | it | 3 | `b8a2d202ee01` |
| [`kleidos-ui-00-foundations-core-2-en`](svg/00-foundations/kleidos-ui-00-foundations-core-2-en.svg) | area | Core2 and CoreS3 | Foundations | en | 3 | `04df00e19429` |
| [`kleidos-ui-00-foundations-core-2-es`](svg/00-foundations/kleidos-ui-00-foundations-core-2-es.svg) | area | Core2 and CoreS3 | Foundations | es | 3 | `e6486c3b134b` |
| [`kleidos-ui-00-foundations-core-2-fr`](svg/00-foundations/kleidos-ui-00-foundations-core-2-fr.svg) | area | Core2 and CoreS3 | Foundations | fr | 3 | `c9faa0038350` |
| [`kleidos-ui-00-foundations-core-2-de`](svg/00-foundations/kleidos-ui-00-foundations-core-2-de.svg) | area | Core2 and CoreS3 | Foundations | de | 3 | `0a80d2b745df` |
| [`kleidos-ui-00-foundations-core-2-it`](svg/00-foundations/kleidos-ui-00-foundations-core-2-it.svg) | area | Core2 and CoreS3 | Foundations | it | 3 | `ba07cb63478d` |
| [`kleidos-ui-00-foundations-core-3-en`](svg/00-foundations/kleidos-ui-00-foundations-core-3-en.svg) | area | Core2 and CoreS3 | Foundations | en | 2 | `71327dce0ae8` |
| [`kleidos-ui-00-foundations-core-3-es`](svg/00-foundations/kleidos-ui-00-foundations-core-3-es.svg) | area | Core2 and CoreS3 | Foundations | es | 2 | `1b329422807b` |
| [`kleidos-ui-00-foundations-core-3-fr`](svg/00-foundations/kleidos-ui-00-foundations-core-3-fr.svg) | area | Core2 and CoreS3 | Foundations | fr | 2 | `001ed131ade3` |
| [`kleidos-ui-00-foundations-core-3-de`](svg/00-foundations/kleidos-ui-00-foundations-core-3-de.svg) | area | Core2 and CoreS3 | Foundations | de | 2 | `bdb382680436` |
| [`kleidos-ui-00-foundations-core-3-it`](svg/00-foundations/kleidos-ui-00-foundations-core-3-it.svg) | area | Core2 and CoreS3 | Foundations | it | 2 | `1f2f33dd170b` |
| [`kleidos-ui-00-foundations-cardputer-1-en`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-1-en.svg) | area | Cardputer | Foundations | en | 4 | `86739013f3eb` |
| [`kleidos-ui-00-foundations-cardputer-1-es`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-1-es.svg) | area | Cardputer | Foundations | es | 4 | `f893f5060e8c` |
| [`kleidos-ui-00-foundations-cardputer-1-fr`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-1-fr.svg) | area | Cardputer | Foundations | fr | 4 | `5a2e2d618442` |
| [`kleidos-ui-00-foundations-cardputer-1-de`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-1-de.svg) | area | Cardputer | Foundations | de | 4 | `d3e5c2991eae` |
| [`kleidos-ui-00-foundations-cardputer-1-it`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-1-it.svg) | area | Cardputer | Foundations | it | 4 | `a6d81edfdc7e` |
| [`kleidos-ui-00-foundations-cardputer-2-en`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-2-en.svg) | area | Cardputer | Foundations | en | 4 | `4f7c098f16b2` |
| [`kleidos-ui-00-foundations-cardputer-2-es`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-2-es.svg) | area | Cardputer | Foundations | es | 4 | `9d57b74998b0` |
| [`kleidos-ui-00-foundations-cardputer-2-fr`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-2-fr.svg) | area | Cardputer | Foundations | fr | 4 | `52c769c6c312` |
| [`kleidos-ui-00-foundations-cardputer-2-de`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-2-de.svg) | area | Cardputer | Foundations | de | 4 | `0051d1946d80` |
| [`kleidos-ui-00-foundations-cardputer-2-it`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-2-it.svg) | area | Cardputer | Foundations | it | 4 | `3702545a4224` |
| [`kleidos-ui-00-foundations-tdeck-1-en`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-1-en.svg) | area | T-Deck | Foundations | en | 3 | `65018160a1b8` |
| [`kleidos-ui-00-foundations-tdeck-1-es`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-1-es.svg) | area | T-Deck | Foundations | es | 3 | `87c44d3e1ecf` |
| [`kleidos-ui-00-foundations-tdeck-1-fr`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-1-fr.svg) | area | T-Deck | Foundations | fr | 3 | `47e00241855c` |
| [`kleidos-ui-00-foundations-tdeck-1-de`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-1-de.svg) | area | T-Deck | Foundations | de | 3 | `fda3d63c085c` |
| [`kleidos-ui-00-foundations-tdeck-1-it`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-1-it.svg) | area | T-Deck | Foundations | it | 3 | `05e14f1dd8ad` |
| [`kleidos-ui-00-foundations-tdeck-2-en`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-2-en.svg) | area | T-Deck | Foundations | en | 3 | `44d93fea75b9` |
| [`kleidos-ui-00-foundations-tdeck-2-es`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-2-es.svg) | area | T-Deck | Foundations | es | 3 | `ed55af9324ef` |
| [`kleidos-ui-00-foundations-tdeck-2-fr`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-2-fr.svg) | area | T-Deck | Foundations | fr | 3 | `555a9b2b78ee` |
| [`kleidos-ui-00-foundations-tdeck-2-de`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-2-de.svg) | area | T-Deck | Foundations | de | 3 | `528b9000c4e2` |
| [`kleidos-ui-00-foundations-tdeck-2-it`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-2-it.svg) | area | T-Deck | Foundations | it | 3 | `c939091b42f4` |
| [`kleidos-ui-00-foundations-tdeck-3-en`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-3-en.svg) | area | T-Deck | Foundations | en | 2 | `98f41ce2e880` |
| [`kleidos-ui-00-foundations-tdeck-3-es`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-3-es.svg) | area | T-Deck | Foundations | es | 2 | `8f02fea086cd` |
| [`kleidos-ui-00-foundations-tdeck-3-fr`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-3-fr.svg) | area | T-Deck | Foundations | fr | 2 | `59655da2eacc` |
| [`kleidos-ui-00-foundations-tdeck-3-de`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-3-de.svg) | area | T-Deck | Foundations | de | 2 | `34f9984e80d9` |
| [`kleidos-ui-00-foundations-tdeck-3-it`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-3-it.svg) | area | T-Deck | Foundations | it | 2 | `e5c0baecd1b8` |
| [`kleidos-ui-00-foundations-coreink-1-en`](svg/00-foundations/kleidos-ui-00-foundations-coreink-1-en.svg) | area | CoreInk | Foundations | en | 5 | `843cb1ff85ac` |
| [`kleidos-ui-00-foundations-coreink-1-es`](svg/00-foundations/kleidos-ui-00-foundations-coreink-1-es.svg) | area | CoreInk | Foundations | es | 5 | `6c86a4675f7e` |
| [`kleidos-ui-00-foundations-coreink-1-fr`](svg/00-foundations/kleidos-ui-00-foundations-coreink-1-fr.svg) | area | CoreInk | Foundations | fr | 5 | `25c1f2645bf0` |
| [`kleidos-ui-00-foundations-coreink-1-de`](svg/00-foundations/kleidos-ui-00-foundations-coreink-1-de.svg) | area | CoreInk | Foundations | de | 5 | `a63fda58a2ad` |
| [`kleidos-ui-00-foundations-coreink-1-it`](svg/00-foundations/kleidos-ui-00-foundations-coreink-1-it.svg) | area | CoreInk | Foundations | it | 5 | `6b8cb6f4e151` |
| [`kleidos-ui-00-foundations-coreink-2-en`](svg/00-foundations/kleidos-ui-00-foundations-coreink-2-en.svg) | area | CoreInk | Foundations | en | 3 | `afd9799fe678` |
| [`kleidos-ui-00-foundations-coreink-2-es`](svg/00-foundations/kleidos-ui-00-foundations-coreink-2-es.svg) | area | CoreInk | Foundations | es | 3 | `48de2fa4c15e` |
| [`kleidos-ui-00-foundations-coreink-2-fr`](svg/00-foundations/kleidos-ui-00-foundations-coreink-2-fr.svg) | area | CoreInk | Foundations | fr | 3 | `5781fc759e01` |
| [`kleidos-ui-00-foundations-coreink-2-de`](svg/00-foundations/kleidos-ui-00-foundations-coreink-2-de.svg) | area | CoreInk | Foundations | de | 3 | `b921a35eccbb` |
| [`kleidos-ui-00-foundations-coreink-2-it`](svg/00-foundations/kleidos-ui-00-foundations-coreink-2-it.svg) | area | CoreInk | Foundations | it | 3 | `1094ea50703d` |
| [`kleidos-ui-01-lock-stick-en`](svg/01-lock/kleidos-ui-01-lock-stick-en.svg) | area | Sticks | Lock | en | 3 | `c63bec6c4635` |
| [`kleidos-ui-01-lock-stick-es`](svg/01-lock/kleidos-ui-01-lock-stick-es.svg) | area | Sticks | Lock | es | 3 | `ef25c2469a2c` |
| [`kleidos-ui-01-lock-stick-fr`](svg/01-lock/kleidos-ui-01-lock-stick-fr.svg) | area | Sticks | Lock | fr | 3 | `aedeaec0dbbc` |
| [`kleidos-ui-01-lock-stick-de`](svg/01-lock/kleidos-ui-01-lock-stick-de.svg) | area | Sticks | Lock | de | 3 | `f5611aa36e91` |
| [`kleidos-ui-01-lock-stick-it`](svg/01-lock/kleidos-ui-01-lock-stick-it.svg) | area | Sticks | Lock | it | 3 | `f30bdad75209` |
| [`kleidos-ui-01-lock-coreink-en`](svg/01-lock/kleidos-ui-01-lock-coreink-en.svg) | area | CoreInk | Lock | en | 3 | `3b1fdc7a8ddd` |
| [`kleidos-ui-01-lock-coreink-es`](svg/01-lock/kleidos-ui-01-lock-coreink-es.svg) | area | CoreInk | Lock | es | 3 | `a538f2f22c0e` |
| [`kleidos-ui-01-lock-coreink-fr`](svg/01-lock/kleidos-ui-01-lock-coreink-fr.svg) | area | CoreInk | Lock | fr | 3 | `1d96cd8e4e38` |
| [`kleidos-ui-01-lock-coreink-de`](svg/01-lock/kleidos-ui-01-lock-coreink-de.svg) | area | CoreInk | Lock | de | 3 | `8b39af95860e` |
| [`kleidos-ui-01-lock-coreink-it`](svg/01-lock/kleidos-ui-01-lock-coreink-it.svg) | area | CoreInk | Lock | it | 3 | `d056f15f623b` |
| [`kleidos-ui-03-keychain-stick-en`](svg/03-keychain/kleidos-ui-03-keychain-stick-en.svg) | area | Sticks | Keychain | en | 1 | `1fd72efc283a` |
| [`kleidos-ui-03-keychain-stick-es`](svg/03-keychain/kleidos-ui-03-keychain-stick-es.svg) | area | Sticks | Keychain | es | 1 | `26a37f6428e1` |
| [`kleidos-ui-03-keychain-stick-fr`](svg/03-keychain/kleidos-ui-03-keychain-stick-fr.svg) | area | Sticks | Keychain | fr | 1 | `9d69284faca0` |
| [`kleidos-ui-03-keychain-stick-de`](svg/03-keychain/kleidos-ui-03-keychain-stick-de.svg) | area | Sticks | Keychain | de | 1 | `5ec68fd411d2` |
| [`kleidos-ui-03-keychain-stick-it`](svg/03-keychain/kleidos-ui-03-keychain-stick-it.svg) | area | Sticks | Keychain | it | 1 | `97184f14df9f` |
| [`kleidos-ui-03-keychain-core-en`](svg/03-keychain/kleidos-ui-03-keychain-core-en.svg) | area | Core2 and CoreS3 | Keychain | en | 1 | `0fc80576e5c8` |
| [`kleidos-ui-03-keychain-core-es`](svg/03-keychain/kleidos-ui-03-keychain-core-es.svg) | area | Core2 and CoreS3 | Keychain | es | 1 | `f0678262d989` |
| [`kleidos-ui-03-keychain-core-fr`](svg/03-keychain/kleidos-ui-03-keychain-core-fr.svg) | area | Core2 and CoreS3 | Keychain | fr | 1 | `df2fa26562f7` |
| [`kleidos-ui-03-keychain-core-de`](svg/03-keychain/kleidos-ui-03-keychain-core-de.svg) | area | Core2 and CoreS3 | Keychain | de | 1 | `0eed333f8b47` |
| [`kleidos-ui-03-keychain-core-it`](svg/03-keychain/kleidos-ui-03-keychain-core-it.svg) | area | Core2 and CoreS3 | Keychain | it | 1 | `8c15f27c1b95` |
| [`kleidos-ui-03-keychain-cardputer-en`](svg/03-keychain/kleidos-ui-03-keychain-cardputer-en.svg) | area | Cardputer | Keychain | en | 1 | `ca564744fd86` |
| [`kleidos-ui-03-keychain-cardputer-es`](svg/03-keychain/kleidos-ui-03-keychain-cardputer-es.svg) | area | Cardputer | Keychain | es | 1 | `e1e272d2ff7e` |
| [`kleidos-ui-03-keychain-cardputer-fr`](svg/03-keychain/kleidos-ui-03-keychain-cardputer-fr.svg) | area | Cardputer | Keychain | fr | 1 | `61f73d54ab1b` |
| [`kleidos-ui-03-keychain-cardputer-de`](svg/03-keychain/kleidos-ui-03-keychain-cardputer-de.svg) | area | Cardputer | Keychain | de | 1 | `1acf99fe7a1a` |
| [`kleidos-ui-03-keychain-cardputer-it`](svg/03-keychain/kleidos-ui-03-keychain-cardputer-it.svg) | area | Cardputer | Keychain | it | 1 | `1feecdf5c91d` |
| [`kleidos-ui-03-keychain-tdeck-en`](svg/03-keychain/kleidos-ui-03-keychain-tdeck-en.svg) | area | T-Deck | Keychain | en | 1 | `693c45aa1c57` |
| [`kleidos-ui-03-keychain-tdeck-es`](svg/03-keychain/kleidos-ui-03-keychain-tdeck-es.svg) | area | T-Deck | Keychain | es | 1 | `9a3893bb6169` |
| [`kleidos-ui-03-keychain-tdeck-fr`](svg/03-keychain/kleidos-ui-03-keychain-tdeck-fr.svg) | area | T-Deck | Keychain | fr | 1 | `aa8c68fe8b4b` |
| [`kleidos-ui-03-keychain-tdeck-de`](svg/03-keychain/kleidos-ui-03-keychain-tdeck-de.svg) | area | T-Deck | Keychain | de | 1 | `cd5357e1242b` |
| [`kleidos-ui-03-keychain-tdeck-it`](svg/03-keychain/kleidos-ui-03-keychain-tdeck-it.svg) | area | T-Deck | Keychain | it | 1 | `1ae342844829` |
| [`kleidos-ui-03-keychain-coreink-en`](svg/03-keychain/kleidos-ui-03-keychain-coreink-en.svg) | area | CoreInk | Keychain | en | 1 | `fabab5d9906a` |
| [`kleidos-ui-03-keychain-coreink-es`](svg/03-keychain/kleidos-ui-03-keychain-coreink-es.svg) | area | CoreInk | Keychain | es | 1 | `2994e44a15d8` |
| [`kleidos-ui-03-keychain-coreink-fr`](svg/03-keychain/kleidos-ui-03-keychain-coreink-fr.svg) | area | CoreInk | Keychain | fr | 1 | `1f057c20d0c6` |
| [`kleidos-ui-03-keychain-coreink-de`](svg/03-keychain/kleidos-ui-03-keychain-coreink-de.svg) | area | CoreInk | Keychain | de | 1 | `c4f751258ff4` |
| [`kleidos-ui-03-keychain-coreink-it`](svg/03-keychain/kleidos-ui-03-keychain-coreink-it.svg) | area | CoreInk | Keychain | it | 1 | `e18620fc0960` |
| [`kleidos-ui-06-popups-stick-1-en`](svg/06-popups/kleidos-ui-06-popups-stick-1-en.svg) | area | Sticks | Popups and dialogs | en | 3 | `5f7765da4957` |
| [`kleidos-ui-06-popups-stick-1-es`](svg/06-popups/kleidos-ui-06-popups-stick-1-es.svg) | area | Sticks | Popups and dialogs | es | 3 | `0aeea1de8e52` |
| [`kleidos-ui-06-popups-stick-1-fr`](svg/06-popups/kleidos-ui-06-popups-stick-1-fr.svg) | area | Sticks | Popups and dialogs | fr | 3 | `e936754d6ec2` |
| [`kleidos-ui-06-popups-stick-1-de`](svg/06-popups/kleidos-ui-06-popups-stick-1-de.svg) | area | Sticks | Popups and dialogs | de | 3 | `67e7a7ab1ac5` |
| [`kleidos-ui-06-popups-stick-1-it`](svg/06-popups/kleidos-ui-06-popups-stick-1-it.svg) | area | Sticks | Popups and dialogs | it | 3 | `1c756985f20b` |
| [`kleidos-ui-06-popups-stick-2-en`](svg/06-popups/kleidos-ui-06-popups-stick-2-en.svg) | area | Sticks | Popups and dialogs | en | 3 | `d898001bdb14` |
| [`kleidos-ui-06-popups-stick-2-es`](svg/06-popups/kleidos-ui-06-popups-stick-2-es.svg) | area | Sticks | Popups and dialogs | es | 3 | `e3052b8a9b92` |
| [`kleidos-ui-06-popups-stick-2-fr`](svg/06-popups/kleidos-ui-06-popups-stick-2-fr.svg) | area | Sticks | Popups and dialogs | fr | 3 | `86010f175bdb` |
| [`kleidos-ui-06-popups-stick-2-de`](svg/06-popups/kleidos-ui-06-popups-stick-2-de.svg) | area | Sticks | Popups and dialogs | de | 3 | `4515c0b0aa5c` |
| [`kleidos-ui-06-popups-stick-2-it`](svg/06-popups/kleidos-ui-06-popups-stick-2-it.svg) | area | Sticks | Popups and dialogs | it | 3 | `d6e199ee600e` |
| [`kleidos-ui-06-popups-core-1-en`](svg/06-popups/kleidos-ui-06-popups-core-1-en.svg) | area | Core2 and CoreS3 | Popups and dialogs | en | 3 | `0b0a0cea8aae` |
| [`kleidos-ui-06-popups-core-1-es`](svg/06-popups/kleidos-ui-06-popups-core-1-es.svg) | area | Core2 and CoreS3 | Popups and dialogs | es | 3 | `4a767b69940e` |
| [`kleidos-ui-06-popups-core-1-fr`](svg/06-popups/kleidos-ui-06-popups-core-1-fr.svg) | area | Core2 and CoreS3 | Popups and dialogs | fr | 3 | `fa35e14c3c5f` |
| [`kleidos-ui-06-popups-core-1-de`](svg/06-popups/kleidos-ui-06-popups-core-1-de.svg) | area | Core2 and CoreS3 | Popups and dialogs | de | 3 | `e07284802901` |
| [`kleidos-ui-06-popups-core-1-it`](svg/06-popups/kleidos-ui-06-popups-core-1-it.svg) | area | Core2 and CoreS3 | Popups and dialogs | it | 3 | `e783cb7061f1` |
| [`kleidos-ui-06-popups-core-2-en`](svg/06-popups/kleidos-ui-06-popups-core-2-en.svg) | area | Core2 and CoreS3 | Popups and dialogs | en | 3 | `83e16d41ecf6` |
| [`kleidos-ui-06-popups-core-2-es`](svg/06-popups/kleidos-ui-06-popups-core-2-es.svg) | area | Core2 and CoreS3 | Popups and dialogs | es | 3 | `1a74203e452d` |
| [`kleidos-ui-06-popups-core-2-fr`](svg/06-popups/kleidos-ui-06-popups-core-2-fr.svg) | area | Core2 and CoreS3 | Popups and dialogs | fr | 3 | `855d5648ef7c` |
| [`kleidos-ui-06-popups-core-2-de`](svg/06-popups/kleidos-ui-06-popups-core-2-de.svg) | area | Core2 and CoreS3 | Popups and dialogs | de | 3 | `59ec81fdaeb7` |
| [`kleidos-ui-06-popups-core-2-it`](svg/06-popups/kleidos-ui-06-popups-core-2-it.svg) | area | Core2 and CoreS3 | Popups and dialogs | it | 3 | `e028d6e9c420` |
| [`kleidos-ui-06-popups-cardputer-1-en`](svg/06-popups/kleidos-ui-06-popups-cardputer-1-en.svg) | area | Cardputer | Popups and dialogs | en | 4 | `29bf69412ec7` |
| [`kleidos-ui-06-popups-cardputer-1-es`](svg/06-popups/kleidos-ui-06-popups-cardputer-1-es.svg) | area | Cardputer | Popups and dialogs | es | 4 | `e2ca8bd65755` |
| [`kleidos-ui-06-popups-cardputer-1-fr`](svg/06-popups/kleidos-ui-06-popups-cardputer-1-fr.svg) | area | Cardputer | Popups and dialogs | fr | 4 | `5e0876014763` |
| [`kleidos-ui-06-popups-cardputer-1-de`](svg/06-popups/kleidos-ui-06-popups-cardputer-1-de.svg) | area | Cardputer | Popups and dialogs | de | 4 | `72a5a47dc8a9` |
| [`kleidos-ui-06-popups-cardputer-1-it`](svg/06-popups/kleidos-ui-06-popups-cardputer-1-it.svg) | area | Cardputer | Popups and dialogs | it | 4 | `52368e0c8d2e` |
| [`kleidos-ui-06-popups-cardputer-2-en`](svg/06-popups/kleidos-ui-06-popups-cardputer-2-en.svg) | area | Cardputer | Popups and dialogs | en | 2 | `58596b8dab47` |
| [`kleidos-ui-06-popups-cardputer-2-es`](svg/06-popups/kleidos-ui-06-popups-cardputer-2-es.svg) | area | Cardputer | Popups and dialogs | es | 2 | `829fba05f460` |
| [`kleidos-ui-06-popups-cardputer-2-fr`](svg/06-popups/kleidos-ui-06-popups-cardputer-2-fr.svg) | area | Cardputer | Popups and dialogs | fr | 2 | `d827426457b7` |
| [`kleidos-ui-06-popups-cardputer-2-de`](svg/06-popups/kleidos-ui-06-popups-cardputer-2-de.svg) | area | Cardputer | Popups and dialogs | de | 2 | `f5d6fe1f1530` |
| [`kleidos-ui-06-popups-cardputer-2-it`](svg/06-popups/kleidos-ui-06-popups-cardputer-2-it.svg) | area | Cardputer | Popups and dialogs | it | 2 | `a987f6443907` |
| [`kleidos-ui-06-popups-tdeck-1-en`](svg/06-popups/kleidos-ui-06-popups-tdeck-1-en.svg) | area | T-Deck | Popups and dialogs | en | 3 | `0b6fa06d0c7b` |
| [`kleidos-ui-06-popups-tdeck-1-es`](svg/06-popups/kleidos-ui-06-popups-tdeck-1-es.svg) | area | T-Deck | Popups and dialogs | es | 3 | `a5ef864f709b` |
| [`kleidos-ui-06-popups-tdeck-1-fr`](svg/06-popups/kleidos-ui-06-popups-tdeck-1-fr.svg) | area | T-Deck | Popups and dialogs | fr | 3 | `423ff827cd99` |
| [`kleidos-ui-06-popups-tdeck-1-de`](svg/06-popups/kleidos-ui-06-popups-tdeck-1-de.svg) | area | T-Deck | Popups and dialogs | de | 3 | `78d2961e2da1` |
| [`kleidos-ui-06-popups-tdeck-1-it`](svg/06-popups/kleidos-ui-06-popups-tdeck-1-it.svg) | area | T-Deck | Popups and dialogs | it | 3 | `c440bd9bd478` |
| [`kleidos-ui-06-popups-tdeck-2-en`](svg/06-popups/kleidos-ui-06-popups-tdeck-2-en.svg) | area | T-Deck | Popups and dialogs | en | 3 | `8d6f09971ad8` |
| [`kleidos-ui-06-popups-tdeck-2-es`](svg/06-popups/kleidos-ui-06-popups-tdeck-2-es.svg) | area | T-Deck | Popups and dialogs | es | 3 | `f71e299ca104` |
| [`kleidos-ui-06-popups-tdeck-2-fr`](svg/06-popups/kleidos-ui-06-popups-tdeck-2-fr.svg) | area | T-Deck | Popups and dialogs | fr | 3 | `f643ad79dd91` |
| [`kleidos-ui-06-popups-tdeck-2-de`](svg/06-popups/kleidos-ui-06-popups-tdeck-2-de.svg) | area | T-Deck | Popups and dialogs | de | 3 | `7dbef46ff929` |
| [`kleidos-ui-06-popups-tdeck-2-it`](svg/06-popups/kleidos-ui-06-popups-tdeck-2-it.svg) | area | T-Deck | Popups and dialogs | it | 3 | `f05b7e23a2b8` |
| [`kleidos-ui-06-popups-coreink-1-en`](svg/06-popups/kleidos-ui-06-popups-coreink-1-en.svg) | area | CoreInk | Popups and dialogs | en | 3 | `802cbff8746c` |
| [`kleidos-ui-06-popups-coreink-1-es`](svg/06-popups/kleidos-ui-06-popups-coreink-1-es.svg) | area | CoreInk | Popups and dialogs | es | 3 | `edf05d5fb585` |
| [`kleidos-ui-06-popups-coreink-1-fr`](svg/06-popups/kleidos-ui-06-popups-coreink-1-fr.svg) | area | CoreInk | Popups and dialogs | fr | 3 | `8f56d63fb656` |
| [`kleidos-ui-06-popups-coreink-1-de`](svg/06-popups/kleidos-ui-06-popups-coreink-1-de.svg) | area | CoreInk | Popups and dialogs | de | 3 | `a17f5c5a6de5` |
| [`kleidos-ui-06-popups-coreink-1-it`](svg/06-popups/kleidos-ui-06-popups-coreink-1-it.svg) | area | CoreInk | Popups and dialogs | it | 3 | `d356e2f26629` |
| [`kleidos-ui-06-popups-coreink-2-en`](svg/06-popups/kleidos-ui-06-popups-coreink-2-en.svg) | area | CoreInk | Popups and dialogs | en | 3 | `7bf963e74421` |
| [`kleidos-ui-06-popups-coreink-2-es`](svg/06-popups/kleidos-ui-06-popups-coreink-2-es.svg) | area | CoreInk | Popups and dialogs | es | 3 | `4a8d80e98022` |
| [`kleidos-ui-06-popups-coreink-2-fr`](svg/06-popups/kleidos-ui-06-popups-coreink-2-fr.svg) | area | CoreInk | Popups and dialogs | fr | 3 | `98fec5c5457a` |
| [`kleidos-ui-06-popups-coreink-2-de`](svg/06-popups/kleidos-ui-06-popups-coreink-2-de.svg) | area | CoreInk | Popups and dialogs | de | 3 | `ab9d51585cf3` |
| [`kleidos-ui-06-popups-coreink-2-it`](svg/06-popups/kleidos-ui-06-popups-coreink-2-it.svg) | area | CoreInk | Popups and dialogs | it | 3 | `83bd11d705dd` |
| [`kleidos-ui-fleet-00-foundations-brand-en`](svg/fleet/kleidos-ui-fleet-00-foundations-brand-en.svg) | fleet | all five | Foundations | en | 5 | `590e53c16c59` |
| [`kleidos-ui-fleet-00-foundations-brand-es`](svg/fleet/kleidos-ui-fleet-00-foundations-brand-es.svg) | fleet | all five | Foundations | es | 5 | `3fafa1693966` |
| [`kleidos-ui-fleet-00-foundations-brand-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-brand-fr.svg) | fleet | all five | Foundations | fr | 5 | `e255c2348aa4` |
| [`kleidos-ui-fleet-00-foundations-brand-de`](svg/fleet/kleidos-ui-fleet-00-foundations-brand-de.svg) | fleet | all five | Foundations | de | 5 | `5cea934ceb66` |
| [`kleidos-ui-fleet-00-foundations-brand-it`](svg/fleet/kleidos-ui-fleet-00-foundations-brand-it.svg) | fleet | all five | Foundations | it | 5 | `c7175aec942b` |
| [`kleidos-ui-fleet-00-foundations-header-en`](svg/fleet/kleidos-ui-fleet-00-foundations-header-en.svg) | fleet | all five | Foundations | en | 5 | `70f3f729398b` |
| [`kleidos-ui-fleet-00-foundations-header-es`](svg/fleet/kleidos-ui-fleet-00-foundations-header-es.svg) | fleet | all five | Foundations | es | 5 | `95e931ca96df` |
| [`kleidos-ui-fleet-00-foundations-header-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-header-fr.svg) | fleet | all five | Foundations | fr | 5 | `a7099c9d7a53` |
| [`kleidos-ui-fleet-00-foundations-header-de`](svg/fleet/kleidos-ui-fleet-00-foundations-header-de.svg) | fleet | all five | Foundations | de | 5 | `1e03a749e632` |
| [`kleidos-ui-fleet-00-foundations-header-it`](svg/fleet/kleidos-ui-fleet-00-foundations-header-it.svg) | fleet | all five | Foundations | it | 5 | `3869a795a4da` |
| [`kleidos-ui-fleet-00-foundations-action-bar-en`](svg/fleet/kleidos-ui-fleet-00-foundations-action-bar-en.svg) | fleet | all five | Foundations | en | 5 | `a387b0b9bb98` |
| [`kleidos-ui-fleet-00-foundations-action-bar-es`](svg/fleet/kleidos-ui-fleet-00-foundations-action-bar-es.svg) | fleet | all five | Foundations | es | 5 | `1ec7e57c1b3e` |
| [`kleidos-ui-fleet-00-foundations-action-bar-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-action-bar-fr.svg) | fleet | all five | Foundations | fr | 5 | `86bad9ef94bf` |
| [`kleidos-ui-fleet-00-foundations-action-bar-de`](svg/fleet/kleidos-ui-fleet-00-foundations-action-bar-de.svg) | fleet | all five | Foundations | de | 5 | `332ae0867cf3` |
| [`kleidos-ui-fleet-00-foundations-action-bar-it`](svg/fleet/kleidos-ui-fleet-00-foundations-action-bar-it.svg) | fleet | all five | Foundations | it | 5 | `5ed52f76edbb` |
| [`kleidos-ui-fleet-00-foundations-tab-bar-en`](svg/fleet/kleidos-ui-fleet-00-foundations-tab-bar-en.svg) | fleet | all five | Foundations | en | 5 | `692309756c47` |
| [`kleidos-ui-fleet-00-foundations-tab-bar-es`](svg/fleet/kleidos-ui-fleet-00-foundations-tab-bar-es.svg) | fleet | all five | Foundations | es | 5 | `6a07e5b4f097` |
| [`kleidos-ui-fleet-00-foundations-tab-bar-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-tab-bar-fr.svg) | fleet | all five | Foundations | fr | 5 | `647023ebf89a` |
| [`kleidos-ui-fleet-00-foundations-tab-bar-de`](svg/fleet/kleidos-ui-fleet-00-foundations-tab-bar-de.svg) | fleet | all five | Foundations | de | 5 | `abef4f19755b` |
| [`kleidos-ui-fleet-00-foundations-tab-bar-it`](svg/fleet/kleidos-ui-fleet-00-foundations-tab-bar-it.svg) | fleet | all five | Foundations | it | 5 | `d786457eb46f` |
| [`kleidos-ui-fleet-00-foundations-icons-en`](svg/fleet/kleidos-ui-fleet-00-foundations-icons-en.svg) | fleet | all five | Foundations | en | 5 | `b6a1eaee6171` |
| [`kleidos-ui-fleet-00-foundations-icons-es`](svg/fleet/kleidos-ui-fleet-00-foundations-icons-es.svg) | fleet | all five | Foundations | es | 5 | `d9f057a50c5c` |
| [`kleidos-ui-fleet-00-foundations-icons-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-icons-fr.svg) | fleet | all five | Foundations | fr | 5 | `8e74fa4df8c2` |
| [`kleidos-ui-fleet-00-foundations-icons-de`](svg/fleet/kleidos-ui-fleet-00-foundations-icons-de.svg) | fleet | all five | Foundations | de | 5 | `83b28c4b9264` |
| [`kleidos-ui-fleet-00-foundations-icons-it`](svg/fleet/kleidos-ui-fleet-00-foundations-icons-it.svg) | fleet | all five | Foundations | it | 5 | `457d08429d2c` |
| [`kleidos-ui-fleet-00-foundations-status-chips-en`](svg/fleet/kleidos-ui-fleet-00-foundations-status-chips-en.svg) | fleet | all five | Foundations | en | 5 | `b2a65368e802` |
| [`kleidos-ui-fleet-00-foundations-status-chips-es`](svg/fleet/kleidos-ui-fleet-00-foundations-status-chips-es.svg) | fleet | all five | Foundations | es | 5 | `88d3b64df7c9` |
| [`kleidos-ui-fleet-00-foundations-status-chips-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-status-chips-fr.svg) | fleet | all five | Foundations | fr | 5 | `bade056f9d6c` |
| [`kleidos-ui-fleet-00-foundations-status-chips-de`](svg/fleet/kleidos-ui-fleet-00-foundations-status-chips-de.svg) | fleet | all five | Foundations | de | 5 | `027815a6bb42` |
| [`kleidos-ui-fleet-00-foundations-status-chips-it`](svg/fleet/kleidos-ui-fleet-00-foundations-status-chips-it.svg) | fleet | all five | Foundations | it | 5 | `cd69d1df65d2` |
| [`kleidos-ui-fleet-00-foundations-pin-dial-en`](svg/fleet/kleidos-ui-fleet-00-foundations-pin-dial-en.svg) | fleet | all five | Foundations | en | 5 | `8e60920eae52` |
| [`kleidos-ui-fleet-00-foundations-pin-dial-es`](svg/fleet/kleidos-ui-fleet-00-foundations-pin-dial-es.svg) | fleet | all five | Foundations | es | 5 | `4606a01a85a0` |
| [`kleidos-ui-fleet-00-foundations-pin-dial-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-pin-dial-fr.svg) | fleet | all five | Foundations | fr | 5 | `2a45a1ef91d7` |
| [`kleidos-ui-fleet-00-foundations-pin-dial-de`](svg/fleet/kleidos-ui-fleet-00-foundations-pin-dial-de.svg) | fleet | all five | Foundations | de | 5 | `82a5a14c0272` |
| [`kleidos-ui-fleet-00-foundations-pin-dial-it`](svg/fleet/kleidos-ui-fleet-00-foundations-pin-dial-it.svg) | fleet | all five | Foundations | it | 5 | `a14cedc6aa0f` |
| [`kleidos-ui-fleet-00-foundations-typography-en`](svg/fleet/kleidos-ui-fleet-00-foundations-typography-en.svg) | fleet | all five | Foundations | en | 5 | `226ee4c43d7d` |
| [`kleidos-ui-fleet-00-foundations-typography-es`](svg/fleet/kleidos-ui-fleet-00-foundations-typography-es.svg) | fleet | all five | Foundations | es | 5 | `973a448eb645` |
| [`kleidos-ui-fleet-00-foundations-typography-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-typography-fr.svg) | fleet | all five | Foundations | fr | 5 | `8f49d1210ca8` |
| [`kleidos-ui-fleet-00-foundations-typography-de`](svg/fleet/kleidos-ui-fleet-00-foundations-typography-de.svg) | fleet | all five | Foundations | de | 5 | `e431039a2b65` |
| [`kleidos-ui-fleet-00-foundations-typography-it`](svg/fleet/kleidos-ui-fleet-00-foundations-typography-it.svg) | fleet | all five | Foundations | it | 5 | `309c8bcca985` |
| [`kleidos-ui-fleet-03-keychain-en`](svg/fleet/kleidos-ui-fleet-03-keychain-en.svg) | fleet | all five | Keychain | en | 5 | `75730c77152e` |
| [`kleidos-ui-fleet-03-keychain-es`](svg/fleet/kleidos-ui-fleet-03-keychain-es.svg) | fleet | all five | Keychain | es | 5 | `74679d4dcd91` |
| [`kleidos-ui-fleet-03-keychain-fr`](svg/fleet/kleidos-ui-fleet-03-keychain-fr.svg) | fleet | all five | Keychain | fr | 5 | `653c94c5b654` |
| [`kleidos-ui-fleet-03-keychain-de`](svg/fleet/kleidos-ui-fleet-03-keychain-de.svg) | fleet | all five | Keychain | de | 5 | `0f0b56313dc5` |
| [`kleidos-ui-fleet-03-keychain-it`](svg/fleet/kleidos-ui-fleet-03-keychain-it.svg) | fleet | all five | Keychain | it | 5 | `686ef4632480` |
| [`kleidos-ui-fleet-06-popups-decision-en`](svg/fleet/kleidos-ui-fleet-06-popups-decision-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `f9ed945ec3d3` |
| [`kleidos-ui-fleet-06-popups-decision-es`](svg/fleet/kleidos-ui-fleet-06-popups-decision-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `ea1e9485ba2b` |
| [`kleidos-ui-fleet-06-popups-decision-fr`](svg/fleet/kleidos-ui-fleet-06-popups-decision-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `37b6a7e43cfe` |
| [`kleidos-ui-fleet-06-popups-decision-de`](svg/fleet/kleidos-ui-fleet-06-popups-decision-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `a6abbb4755ca` |
| [`kleidos-ui-fleet-06-popups-decision-it`](svg/fleet/kleidos-ui-fleet-06-popups-decision-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `feb2d53d494e` |
| [`kleidos-ui-fleet-06-popups-decision-hold-en`](svg/fleet/kleidos-ui-fleet-06-popups-decision-hold-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `f291d12d3ffe` |
| [`kleidos-ui-fleet-06-popups-decision-hold-es`](svg/fleet/kleidos-ui-fleet-06-popups-decision-hold-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `cb1ca4ced6ed` |
| [`kleidos-ui-fleet-06-popups-decision-hold-fr`](svg/fleet/kleidos-ui-fleet-06-popups-decision-hold-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `815b33b55fc7` |
| [`kleidos-ui-fleet-06-popups-decision-hold-de`](svg/fleet/kleidos-ui-fleet-06-popups-decision-hold-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `e83db1bf6fe2` |
| [`kleidos-ui-fleet-06-popups-decision-hold-it`](svg/fleet/kleidos-ui-fleet-06-popups-decision-hold-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `fc4d04fc7e8d` |
| [`kleidos-ui-fleet-06-popups-acknowledge-en`](svg/fleet/kleidos-ui-fleet-06-popups-acknowledge-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `7d01049e67e3` |
| [`kleidos-ui-fleet-06-popups-acknowledge-es`](svg/fleet/kleidos-ui-fleet-06-popups-acknowledge-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `53c8735aab33` |
| [`kleidos-ui-fleet-06-popups-acknowledge-fr`](svg/fleet/kleidos-ui-fleet-06-popups-acknowledge-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `da9caf17ee71` |
| [`kleidos-ui-fleet-06-popups-acknowledge-de`](svg/fleet/kleidos-ui-fleet-06-popups-acknowledge-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `3557dc582801` |
| [`kleidos-ui-fleet-06-popups-acknowledge-it`](svg/fleet/kleidos-ui-fleet-06-popups-acknowledge-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `bc8c476c2b8f` |
| [`kleidos-ui-fleet-06-popups-notice-en`](svg/fleet/kleidos-ui-fleet-06-popups-notice-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `4c918f2c8def` |
| [`kleidos-ui-fleet-06-popups-notice-es`](svg/fleet/kleidos-ui-fleet-06-popups-notice-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `2afca0398ee1` |
| [`kleidos-ui-fleet-06-popups-notice-fr`](svg/fleet/kleidos-ui-fleet-06-popups-notice-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `f355dfd68408` |
| [`kleidos-ui-fleet-06-popups-notice-de`](svg/fleet/kleidos-ui-fleet-06-popups-notice-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `e8fcb6116330` |
| [`kleidos-ui-fleet-06-popups-notice-it`](svg/fleet/kleidos-ui-fleet-06-popups-notice-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `23345b916c30` |
| [`kleidos-ui-fleet-06-popups-toast-en`](svg/fleet/kleidos-ui-fleet-06-popups-toast-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `22c387b3ab13` |
| [`kleidos-ui-fleet-06-popups-toast-es`](svg/fleet/kleidos-ui-fleet-06-popups-toast-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `c3825766ead9` |
| [`kleidos-ui-fleet-06-popups-toast-fr`](svg/fleet/kleidos-ui-fleet-06-popups-toast-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `f4d1abd920ec` |
| [`kleidos-ui-fleet-06-popups-toast-de`](svg/fleet/kleidos-ui-fleet-06-popups-toast-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `52039743c14e` |
| [`kleidos-ui-fleet-06-popups-toast-it`](svg/fleet/kleidos-ui-fleet-06-popups-toast-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `c37c6dafc8a1` |
| [`kleidos-ui-fleet-06-popups-progress-en`](svg/fleet/kleidos-ui-fleet-06-popups-progress-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `674180a46563` |
| [`kleidos-ui-fleet-06-popups-progress-es`](svg/fleet/kleidos-ui-fleet-06-popups-progress-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `c23d26f7302a` |
| [`kleidos-ui-fleet-06-popups-progress-fr`](svg/fleet/kleidos-ui-fleet-06-popups-progress-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `6be4fbd150e4` |
| [`kleidos-ui-fleet-06-popups-progress-de`](svg/fleet/kleidos-ui-fleet-06-popups-progress-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `eefcce6c72eb` |
| [`kleidos-ui-fleet-06-popups-progress-it`](svg/fleet/kleidos-ui-fleet-06-popups-progress-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `008ba9bb3296` |

<!-- END GENERATED: index -->
