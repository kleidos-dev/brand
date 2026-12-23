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
| [`kleidos-ui-cover-stick-en`](svg/covers/kleidos-ui-cover-stick-en.svg) | cover | Sticks | all ten | en | 0 | `6b71e64ab3d2` |
| [`kleidos-ui-cover-stick-es`](svg/covers/kleidos-ui-cover-stick-es.svg) | cover | Sticks | all ten | es | 0 | `1544dfeae886` |
| [`kleidos-ui-cover-stick-fr`](svg/covers/kleidos-ui-cover-stick-fr.svg) | cover | Sticks | all ten | fr | 0 | `ad273497dd3f` |
| [`kleidos-ui-cover-stick-de`](svg/covers/kleidos-ui-cover-stick-de.svg) | cover | Sticks | all ten | de | 0 | `603e78772e24` |
| [`kleidos-ui-cover-stick-it`](svg/covers/kleidos-ui-cover-stick-it.svg) | cover | Sticks | all ten | it | 0 | `27d1f20bfab7` |
| [`kleidos-ui-cover-core-en`](svg/covers/kleidos-ui-cover-core-en.svg) | cover | Core2 and CoreS3 | all ten | en | 0 | `0e2c4b8c9fdb` |
| [`kleidos-ui-cover-core-es`](svg/covers/kleidos-ui-cover-core-es.svg) | cover | Core2 and CoreS3 | all ten | es | 0 | `6d9d7d531c15` |
| [`kleidos-ui-cover-core-fr`](svg/covers/kleidos-ui-cover-core-fr.svg) | cover | Core2 and CoreS3 | all ten | fr | 0 | `8b5e45dbd1ee` |
| [`kleidos-ui-cover-core-de`](svg/covers/kleidos-ui-cover-core-de.svg) | cover | Core2 and CoreS3 | all ten | de | 0 | `fd3120bf2f10` |
| [`kleidos-ui-cover-core-it`](svg/covers/kleidos-ui-cover-core-it.svg) | cover | Core2 and CoreS3 | all ten | it | 0 | `51d4b79ddf1a` |
| [`kleidos-ui-cover-cardputer-en`](svg/covers/kleidos-ui-cover-cardputer-en.svg) | cover | Cardputer | all ten | en | 0 | `61a111127038` |
| [`kleidos-ui-cover-cardputer-es`](svg/covers/kleidos-ui-cover-cardputer-es.svg) | cover | Cardputer | all ten | es | 0 | `08aac97d79db` |
| [`kleidos-ui-cover-cardputer-fr`](svg/covers/kleidos-ui-cover-cardputer-fr.svg) | cover | Cardputer | all ten | fr | 0 | `a0db8f1ee633` |
| [`kleidos-ui-cover-cardputer-de`](svg/covers/kleidos-ui-cover-cardputer-de.svg) | cover | Cardputer | all ten | de | 0 | `e720f378e82e` |
| [`kleidos-ui-cover-cardputer-it`](svg/covers/kleidos-ui-cover-cardputer-it.svg) | cover | Cardputer | all ten | it | 0 | `680abf817760` |
| [`kleidos-ui-cover-tdeck-en`](svg/covers/kleidos-ui-cover-tdeck-en.svg) | cover | T-Deck | all ten | en | 0 | `45efcda5ec47` |
| [`kleidos-ui-cover-tdeck-es`](svg/covers/kleidos-ui-cover-tdeck-es.svg) | cover | T-Deck | all ten | es | 0 | `7400ac3a69a9` |
| [`kleidos-ui-cover-tdeck-fr`](svg/covers/kleidos-ui-cover-tdeck-fr.svg) | cover | T-Deck | all ten | fr | 0 | `a17b734e2cef` |
| [`kleidos-ui-cover-tdeck-de`](svg/covers/kleidos-ui-cover-tdeck-de.svg) | cover | T-Deck | all ten | de | 0 | `fe7ccd355749` |
| [`kleidos-ui-cover-tdeck-it`](svg/covers/kleidos-ui-cover-tdeck-it.svg) | cover | T-Deck | all ten | it | 0 | `61ee852ec648` |
| [`kleidos-ui-cover-coreink-en`](svg/covers/kleidos-ui-cover-coreink-en.svg) | cover | CoreInk | all ten | en | 0 | `609b09ec60e1` |
| [`kleidos-ui-cover-coreink-es`](svg/covers/kleidos-ui-cover-coreink-es.svg) | cover | CoreInk | all ten | es | 0 | `1dd3c6bdb7bd` |
| [`kleidos-ui-cover-coreink-fr`](svg/covers/kleidos-ui-cover-coreink-fr.svg) | cover | CoreInk | all ten | fr | 0 | `bb23314378ec` |
| [`kleidos-ui-cover-coreink-de`](svg/covers/kleidos-ui-cover-coreink-de.svg) | cover | CoreInk | all ten | de | 0 | `00b741271582` |
| [`kleidos-ui-cover-coreink-it`](svg/covers/kleidos-ui-cover-coreink-it.svg) | cover | CoreInk | all ten | it | 0 | `dfe595333d57` |
| [`kleidos-ui-00-foundations-stick-1-en`](svg/00-foundations/kleidos-ui-00-foundations-stick-1-en.svg) | area | Sticks | Foundations | en | 3 | `d66a1558b4a3` |
| [`kleidos-ui-00-foundations-stick-1-es`](svg/00-foundations/kleidos-ui-00-foundations-stick-1-es.svg) | area | Sticks | Foundations | es | 3 | `27c55631147a` |
| [`kleidos-ui-00-foundations-stick-1-fr`](svg/00-foundations/kleidos-ui-00-foundations-stick-1-fr.svg) | area | Sticks | Foundations | fr | 3 | `aa5d43a2016a` |
| [`kleidos-ui-00-foundations-stick-1-de`](svg/00-foundations/kleidos-ui-00-foundations-stick-1-de.svg) | area | Sticks | Foundations | de | 3 | `7907c650c459` |
| [`kleidos-ui-00-foundations-stick-1-it`](svg/00-foundations/kleidos-ui-00-foundations-stick-1-it.svg) | area | Sticks | Foundations | it | 3 | `02a2a32bbed1` |
| [`kleidos-ui-00-foundations-stick-2-en`](svg/00-foundations/kleidos-ui-00-foundations-stick-2-en.svg) | area | Sticks | Foundations | en | 3 | `5b2c9afc0b7d` |
| [`kleidos-ui-00-foundations-stick-2-es`](svg/00-foundations/kleidos-ui-00-foundations-stick-2-es.svg) | area | Sticks | Foundations | es | 3 | `c7205fc490f7` |
| [`kleidos-ui-00-foundations-stick-2-fr`](svg/00-foundations/kleidos-ui-00-foundations-stick-2-fr.svg) | area | Sticks | Foundations | fr | 3 | `cf50b25dff52` |
| [`kleidos-ui-00-foundations-stick-2-de`](svg/00-foundations/kleidos-ui-00-foundations-stick-2-de.svg) | area | Sticks | Foundations | de | 3 | `c5e100f2b062` |
| [`kleidos-ui-00-foundations-stick-2-it`](svg/00-foundations/kleidos-ui-00-foundations-stick-2-it.svg) | area | Sticks | Foundations | it | 3 | `cb832aff153a` |
| [`kleidos-ui-00-foundations-stick-3-en`](svg/00-foundations/kleidos-ui-00-foundations-stick-3-en.svg) | area | Sticks | Foundations | en | 2 | `ccda8c3bab99` |
| [`kleidos-ui-00-foundations-stick-3-es`](svg/00-foundations/kleidos-ui-00-foundations-stick-3-es.svg) | area | Sticks | Foundations | es | 2 | `56d9b8fab8b1` |
| [`kleidos-ui-00-foundations-stick-3-fr`](svg/00-foundations/kleidos-ui-00-foundations-stick-3-fr.svg) | area | Sticks | Foundations | fr | 2 | `6f71c28cc146` |
| [`kleidos-ui-00-foundations-stick-3-de`](svg/00-foundations/kleidos-ui-00-foundations-stick-3-de.svg) | area | Sticks | Foundations | de | 2 | `b3570be7df90` |
| [`kleidos-ui-00-foundations-stick-3-it`](svg/00-foundations/kleidos-ui-00-foundations-stick-3-it.svg) | area | Sticks | Foundations | it | 2 | `a67f272b2890` |
| [`kleidos-ui-00-foundations-core-1-en`](svg/00-foundations/kleidos-ui-00-foundations-core-1-en.svg) | area | Core2 and CoreS3 | Foundations | en | 3 | `7dca912ed08d` |
| [`kleidos-ui-00-foundations-core-1-es`](svg/00-foundations/kleidos-ui-00-foundations-core-1-es.svg) | area | Core2 and CoreS3 | Foundations | es | 3 | `3f92229c4294` |
| [`kleidos-ui-00-foundations-core-1-fr`](svg/00-foundations/kleidos-ui-00-foundations-core-1-fr.svg) | area | Core2 and CoreS3 | Foundations | fr | 3 | `7fee4c422fcb` |
| [`kleidos-ui-00-foundations-core-1-de`](svg/00-foundations/kleidos-ui-00-foundations-core-1-de.svg) | area | Core2 and CoreS3 | Foundations | de | 3 | `4c4679f9f6e8` |
| [`kleidos-ui-00-foundations-core-1-it`](svg/00-foundations/kleidos-ui-00-foundations-core-1-it.svg) | area | Core2 and CoreS3 | Foundations | it | 3 | `fb1e5d47811c` |
| [`kleidos-ui-00-foundations-core-2-en`](svg/00-foundations/kleidos-ui-00-foundations-core-2-en.svg) | area | Core2 and CoreS3 | Foundations | en | 3 | `d50592ccd119` |
| [`kleidos-ui-00-foundations-core-2-es`](svg/00-foundations/kleidos-ui-00-foundations-core-2-es.svg) | area | Core2 and CoreS3 | Foundations | es | 3 | `60e4d6b941e5` |
| [`kleidos-ui-00-foundations-core-2-fr`](svg/00-foundations/kleidos-ui-00-foundations-core-2-fr.svg) | area | Core2 and CoreS3 | Foundations | fr | 3 | `04dba6b70b1a` |
| [`kleidos-ui-00-foundations-core-2-de`](svg/00-foundations/kleidos-ui-00-foundations-core-2-de.svg) | area | Core2 and CoreS3 | Foundations | de | 3 | `073ee7d466c4` |
| [`kleidos-ui-00-foundations-core-2-it`](svg/00-foundations/kleidos-ui-00-foundations-core-2-it.svg) | area | Core2 and CoreS3 | Foundations | it | 3 | `7e5db25d013c` |
| [`kleidos-ui-00-foundations-core-3-en`](svg/00-foundations/kleidos-ui-00-foundations-core-3-en.svg) | area | Core2 and CoreS3 | Foundations | en | 2 | `cf35ca20f412` |
| [`kleidos-ui-00-foundations-core-3-es`](svg/00-foundations/kleidos-ui-00-foundations-core-3-es.svg) | area | Core2 and CoreS3 | Foundations | es | 2 | `dcece79f24b9` |
| [`kleidos-ui-00-foundations-core-3-fr`](svg/00-foundations/kleidos-ui-00-foundations-core-3-fr.svg) | area | Core2 and CoreS3 | Foundations | fr | 2 | `f8ce04f92c13` |
| [`kleidos-ui-00-foundations-core-3-de`](svg/00-foundations/kleidos-ui-00-foundations-core-3-de.svg) | area | Core2 and CoreS3 | Foundations | de | 2 | `5fa1e71f27c5` |
| [`kleidos-ui-00-foundations-core-3-it`](svg/00-foundations/kleidos-ui-00-foundations-core-3-it.svg) | area | Core2 and CoreS3 | Foundations | it | 2 | `ebd508f1fe56` |
| [`kleidos-ui-00-foundations-cardputer-1-en`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-1-en.svg) | area | Cardputer | Foundations | en | 4 | `943aba7ac3b2` |
| [`kleidos-ui-00-foundations-cardputer-1-es`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-1-es.svg) | area | Cardputer | Foundations | es | 4 | `2db255bcfc32` |
| [`kleidos-ui-00-foundations-cardputer-1-fr`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-1-fr.svg) | area | Cardputer | Foundations | fr | 4 | `7470104d2f5b` |
| [`kleidos-ui-00-foundations-cardputer-1-de`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-1-de.svg) | area | Cardputer | Foundations | de | 4 | `b76dcc4fcdfc` |
| [`kleidos-ui-00-foundations-cardputer-1-it`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-1-it.svg) | area | Cardputer | Foundations | it | 4 | `d97e9a1ce24e` |
| [`kleidos-ui-00-foundations-cardputer-2-en`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-2-en.svg) | area | Cardputer | Foundations | en | 4 | `7d9c63e6a876` |
| [`kleidos-ui-00-foundations-cardputer-2-es`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-2-es.svg) | area | Cardputer | Foundations | es | 4 | `ea3fb2bedf95` |
| [`kleidos-ui-00-foundations-cardputer-2-fr`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-2-fr.svg) | area | Cardputer | Foundations | fr | 4 | `92770ac0f432` |
| [`kleidos-ui-00-foundations-cardputer-2-de`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-2-de.svg) | area | Cardputer | Foundations | de | 4 | `0049a6ab7158` |
| [`kleidos-ui-00-foundations-cardputer-2-it`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-2-it.svg) | area | Cardputer | Foundations | it | 4 | `71940fbfe8ed` |
| [`kleidos-ui-00-foundations-tdeck-1-en`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-1-en.svg) | area | T-Deck | Foundations | en | 3 | `91d6d7905817` |
| [`kleidos-ui-00-foundations-tdeck-1-es`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-1-es.svg) | area | T-Deck | Foundations | es | 3 | `3c64e2d5a8dd` |
| [`kleidos-ui-00-foundations-tdeck-1-fr`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-1-fr.svg) | area | T-Deck | Foundations | fr | 3 | `1be3efea15e1` |
| [`kleidos-ui-00-foundations-tdeck-1-de`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-1-de.svg) | area | T-Deck | Foundations | de | 3 | `ba18caa50e5e` |
| [`kleidos-ui-00-foundations-tdeck-1-it`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-1-it.svg) | area | T-Deck | Foundations | it | 3 | `d0b8d2b96ce5` |
| [`kleidos-ui-00-foundations-tdeck-2-en`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-2-en.svg) | area | T-Deck | Foundations | en | 3 | `cdc4ed4c2247` |
| [`kleidos-ui-00-foundations-tdeck-2-es`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-2-es.svg) | area | T-Deck | Foundations | es | 3 | `8dd52c4a5182` |
| [`kleidos-ui-00-foundations-tdeck-2-fr`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-2-fr.svg) | area | T-Deck | Foundations | fr | 3 | `a95f30067915` |
| [`kleidos-ui-00-foundations-tdeck-2-de`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-2-de.svg) | area | T-Deck | Foundations | de | 3 | `093ca0971072` |
| [`kleidos-ui-00-foundations-tdeck-2-it`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-2-it.svg) | area | T-Deck | Foundations | it | 3 | `e82f744a55c9` |
| [`kleidos-ui-00-foundations-tdeck-3-en`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-3-en.svg) | area | T-Deck | Foundations | en | 2 | `4ec482d70164` |
| [`kleidos-ui-00-foundations-tdeck-3-es`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-3-es.svg) | area | T-Deck | Foundations | es | 2 | `4f63f6015fc5` |
| [`kleidos-ui-00-foundations-tdeck-3-fr`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-3-fr.svg) | area | T-Deck | Foundations | fr | 2 | `4c457c463819` |
| [`kleidos-ui-00-foundations-tdeck-3-de`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-3-de.svg) | area | T-Deck | Foundations | de | 2 | `9e5e86f93a37` |
| [`kleidos-ui-00-foundations-tdeck-3-it`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-3-it.svg) | area | T-Deck | Foundations | it | 2 | `a7cb57902a3a` |
| [`kleidos-ui-00-foundations-coreink-1-en`](svg/00-foundations/kleidos-ui-00-foundations-coreink-1-en.svg) | area | CoreInk | Foundations | en | 5 | `b8933d08c747` |
| [`kleidos-ui-00-foundations-coreink-1-es`](svg/00-foundations/kleidos-ui-00-foundations-coreink-1-es.svg) | area | CoreInk | Foundations | es | 5 | `12871feb466e` |
| [`kleidos-ui-00-foundations-coreink-1-fr`](svg/00-foundations/kleidos-ui-00-foundations-coreink-1-fr.svg) | area | CoreInk | Foundations | fr | 5 | `ea6f42c2aabb` |
| [`kleidos-ui-00-foundations-coreink-1-de`](svg/00-foundations/kleidos-ui-00-foundations-coreink-1-de.svg) | area | CoreInk | Foundations | de | 5 | `73babe4c8c23` |
| [`kleidos-ui-00-foundations-coreink-1-it`](svg/00-foundations/kleidos-ui-00-foundations-coreink-1-it.svg) | area | CoreInk | Foundations | it | 5 | `d8a872a1fae9` |
| [`kleidos-ui-00-foundations-coreink-2-en`](svg/00-foundations/kleidos-ui-00-foundations-coreink-2-en.svg) | area | CoreInk | Foundations | en | 3 | `814dabfd9b70` |
| [`kleidos-ui-00-foundations-coreink-2-es`](svg/00-foundations/kleidos-ui-00-foundations-coreink-2-es.svg) | area | CoreInk | Foundations | es | 3 | `4d7d4d900ac2` |
| [`kleidos-ui-00-foundations-coreink-2-fr`](svg/00-foundations/kleidos-ui-00-foundations-coreink-2-fr.svg) | area | CoreInk | Foundations | fr | 3 | `1ac4cab6370d` |
| [`kleidos-ui-00-foundations-coreink-2-de`](svg/00-foundations/kleidos-ui-00-foundations-coreink-2-de.svg) | area | CoreInk | Foundations | de | 3 | `0308aee29234` |
| [`kleidos-ui-00-foundations-coreink-2-it`](svg/00-foundations/kleidos-ui-00-foundations-coreink-2-it.svg) | area | CoreInk | Foundations | it | 3 | `37a5c3ad0d26` |
| [`kleidos-ui-01-lock-stick-en`](svg/01-lock/kleidos-ui-01-lock-stick-en.svg) | area | Sticks | Lock | en | 3 | `78ea2377332c` |
| [`kleidos-ui-01-lock-stick-es`](svg/01-lock/kleidos-ui-01-lock-stick-es.svg) | area | Sticks | Lock | es | 3 | `dff6807b7cd3` |
| [`kleidos-ui-01-lock-stick-fr`](svg/01-lock/kleidos-ui-01-lock-stick-fr.svg) | area | Sticks | Lock | fr | 3 | `c248cc71b531` |
| [`kleidos-ui-01-lock-stick-de`](svg/01-lock/kleidos-ui-01-lock-stick-de.svg) | area | Sticks | Lock | de | 3 | `0b365cb792da` |
| [`kleidos-ui-01-lock-stick-it`](svg/01-lock/kleidos-ui-01-lock-stick-it.svg) | area | Sticks | Lock | it | 3 | `0a65954e0cfd` |
| [`kleidos-ui-01-lock-coreink-en`](svg/01-lock/kleidos-ui-01-lock-coreink-en.svg) | area | CoreInk | Lock | en | 3 | `b627b623e9c0` |
| [`kleidos-ui-01-lock-coreink-es`](svg/01-lock/kleidos-ui-01-lock-coreink-es.svg) | area | CoreInk | Lock | es | 3 | `c971965c503a` |
| [`kleidos-ui-01-lock-coreink-fr`](svg/01-lock/kleidos-ui-01-lock-coreink-fr.svg) | area | CoreInk | Lock | fr | 3 | `6d775d2c4205` |
| [`kleidos-ui-01-lock-coreink-de`](svg/01-lock/kleidos-ui-01-lock-coreink-de.svg) | area | CoreInk | Lock | de | 3 | `40ca2aaa8916` |
| [`kleidos-ui-01-lock-coreink-it`](svg/01-lock/kleidos-ui-01-lock-coreink-it.svg) | area | CoreInk | Lock | it | 3 | `b71a6e343563` |
| [`kleidos-ui-03-keychain-stick-en`](svg/03-keychain/kleidos-ui-03-keychain-stick-en.svg) | area | Sticks | Keychain | en | 1 | `818ee48d4e51` |
| [`kleidos-ui-03-keychain-stick-es`](svg/03-keychain/kleidos-ui-03-keychain-stick-es.svg) | area | Sticks | Keychain | es | 1 | `29ebcf4b67b9` |
| [`kleidos-ui-03-keychain-stick-fr`](svg/03-keychain/kleidos-ui-03-keychain-stick-fr.svg) | area | Sticks | Keychain | fr | 1 | `3d5ccb4f645d` |
| [`kleidos-ui-03-keychain-stick-de`](svg/03-keychain/kleidos-ui-03-keychain-stick-de.svg) | area | Sticks | Keychain | de | 1 | `dd85c613bfe7` |
| [`kleidos-ui-03-keychain-stick-it`](svg/03-keychain/kleidos-ui-03-keychain-stick-it.svg) | area | Sticks | Keychain | it | 1 | `8bfb33813357` |
| [`kleidos-ui-03-keychain-core-en`](svg/03-keychain/kleidos-ui-03-keychain-core-en.svg) | area | Core2 and CoreS3 | Keychain | en | 1 | `59efda308f89` |
| [`kleidos-ui-03-keychain-core-es`](svg/03-keychain/kleidos-ui-03-keychain-core-es.svg) | area | Core2 and CoreS3 | Keychain | es | 1 | `7b34f2226f87` |
| [`kleidos-ui-03-keychain-core-fr`](svg/03-keychain/kleidos-ui-03-keychain-core-fr.svg) | area | Core2 and CoreS3 | Keychain | fr | 1 | `8894565f336c` |
| [`kleidos-ui-03-keychain-core-de`](svg/03-keychain/kleidos-ui-03-keychain-core-de.svg) | area | Core2 and CoreS3 | Keychain | de | 1 | `135da3458f38` |
| [`kleidos-ui-03-keychain-core-it`](svg/03-keychain/kleidos-ui-03-keychain-core-it.svg) | area | Core2 and CoreS3 | Keychain | it | 1 | `c77ec7300291` |
| [`kleidos-ui-03-keychain-cardputer-en`](svg/03-keychain/kleidos-ui-03-keychain-cardputer-en.svg) | area | Cardputer | Keychain | en | 1 | `bc194c19af13` |
| [`kleidos-ui-03-keychain-cardputer-es`](svg/03-keychain/kleidos-ui-03-keychain-cardputer-es.svg) | area | Cardputer | Keychain | es | 1 | `5ebf0e73c4c8` |
| [`kleidos-ui-03-keychain-cardputer-fr`](svg/03-keychain/kleidos-ui-03-keychain-cardputer-fr.svg) | area | Cardputer | Keychain | fr | 1 | `2645d67ad12d` |
| [`kleidos-ui-03-keychain-cardputer-de`](svg/03-keychain/kleidos-ui-03-keychain-cardputer-de.svg) | area | Cardputer | Keychain | de | 1 | `4d4b7e4c3763` |
| [`kleidos-ui-03-keychain-cardputer-it`](svg/03-keychain/kleidos-ui-03-keychain-cardputer-it.svg) | area | Cardputer | Keychain | it | 1 | `541c26671c57` |
| [`kleidos-ui-03-keychain-tdeck-en`](svg/03-keychain/kleidos-ui-03-keychain-tdeck-en.svg) | area | T-Deck | Keychain | en | 1 | `e707f028ef63` |
| [`kleidos-ui-03-keychain-tdeck-es`](svg/03-keychain/kleidos-ui-03-keychain-tdeck-es.svg) | area | T-Deck | Keychain | es | 1 | `752c745fd387` |
| [`kleidos-ui-03-keychain-tdeck-fr`](svg/03-keychain/kleidos-ui-03-keychain-tdeck-fr.svg) | area | T-Deck | Keychain | fr | 1 | `9715d8d34ae4` |
| [`kleidos-ui-03-keychain-tdeck-de`](svg/03-keychain/kleidos-ui-03-keychain-tdeck-de.svg) | area | T-Deck | Keychain | de | 1 | `6ac356b07138` |
| [`kleidos-ui-03-keychain-tdeck-it`](svg/03-keychain/kleidos-ui-03-keychain-tdeck-it.svg) | area | T-Deck | Keychain | it | 1 | `417857baf21c` |
| [`kleidos-ui-03-keychain-coreink-en`](svg/03-keychain/kleidos-ui-03-keychain-coreink-en.svg) | area | CoreInk | Keychain | en | 1 | `8b5b4dc6f7f6` |
| [`kleidos-ui-03-keychain-coreink-es`](svg/03-keychain/kleidos-ui-03-keychain-coreink-es.svg) | area | CoreInk | Keychain | es | 1 | `f4c092bedf8d` |
| [`kleidos-ui-03-keychain-coreink-fr`](svg/03-keychain/kleidos-ui-03-keychain-coreink-fr.svg) | area | CoreInk | Keychain | fr | 1 | `b9a1c47c627d` |
| [`kleidos-ui-03-keychain-coreink-de`](svg/03-keychain/kleidos-ui-03-keychain-coreink-de.svg) | area | CoreInk | Keychain | de | 1 | `b8bc183161ea` |
| [`kleidos-ui-03-keychain-coreink-it`](svg/03-keychain/kleidos-ui-03-keychain-coreink-it.svg) | area | CoreInk | Keychain | it | 1 | `20dd56fe01d5` |
| [`kleidos-ui-06-popups-stick-1-en`](svg/06-popups/kleidos-ui-06-popups-stick-1-en.svg) | area | Sticks | Popups and dialogs | en | 3 | `29b9001ac2f9` |
| [`kleidos-ui-06-popups-stick-1-es`](svg/06-popups/kleidos-ui-06-popups-stick-1-es.svg) | area | Sticks | Popups and dialogs | es | 3 | `1e420b63f4dc` |
| [`kleidos-ui-06-popups-stick-1-fr`](svg/06-popups/kleidos-ui-06-popups-stick-1-fr.svg) | area | Sticks | Popups and dialogs | fr | 3 | `ee5d3b28c558` |
| [`kleidos-ui-06-popups-stick-1-de`](svg/06-popups/kleidos-ui-06-popups-stick-1-de.svg) | area | Sticks | Popups and dialogs | de | 3 | `b533b98dae4c` |
| [`kleidos-ui-06-popups-stick-1-it`](svg/06-popups/kleidos-ui-06-popups-stick-1-it.svg) | area | Sticks | Popups and dialogs | it | 3 | `206ceab4e326` |
| [`kleidos-ui-06-popups-stick-2-en`](svg/06-popups/kleidos-ui-06-popups-stick-2-en.svg) | area | Sticks | Popups and dialogs | en | 3 | `c278a897de71` |
| [`kleidos-ui-06-popups-stick-2-es`](svg/06-popups/kleidos-ui-06-popups-stick-2-es.svg) | area | Sticks | Popups and dialogs | es | 3 | `c67404f93b8a` |
| [`kleidos-ui-06-popups-stick-2-fr`](svg/06-popups/kleidos-ui-06-popups-stick-2-fr.svg) | area | Sticks | Popups and dialogs | fr | 3 | `21a41a28d67a` |
| [`kleidos-ui-06-popups-stick-2-de`](svg/06-popups/kleidos-ui-06-popups-stick-2-de.svg) | area | Sticks | Popups and dialogs | de | 3 | `339c9b4b607b` |
| [`kleidos-ui-06-popups-stick-2-it`](svg/06-popups/kleidos-ui-06-popups-stick-2-it.svg) | area | Sticks | Popups and dialogs | it | 3 | `78f3292431a2` |
| [`kleidos-ui-06-popups-core-1-en`](svg/06-popups/kleidos-ui-06-popups-core-1-en.svg) | area | Core2 and CoreS3 | Popups and dialogs | en | 3 | `d03315ffcc6e` |
| [`kleidos-ui-06-popups-core-1-es`](svg/06-popups/kleidos-ui-06-popups-core-1-es.svg) | area | Core2 and CoreS3 | Popups and dialogs | es | 3 | `fd46ab46c9aa` |
| [`kleidos-ui-06-popups-core-1-fr`](svg/06-popups/kleidos-ui-06-popups-core-1-fr.svg) | area | Core2 and CoreS3 | Popups and dialogs | fr | 3 | `7b51e4361e4b` |
| [`kleidos-ui-06-popups-core-1-de`](svg/06-popups/kleidos-ui-06-popups-core-1-de.svg) | area | Core2 and CoreS3 | Popups and dialogs | de | 3 | `b61ae1eb20b9` |
| [`kleidos-ui-06-popups-core-1-it`](svg/06-popups/kleidos-ui-06-popups-core-1-it.svg) | area | Core2 and CoreS3 | Popups and dialogs | it | 3 | `4bf6bc7a47e2` |
| [`kleidos-ui-06-popups-core-2-en`](svg/06-popups/kleidos-ui-06-popups-core-2-en.svg) | area | Core2 and CoreS3 | Popups and dialogs | en | 3 | `db9a5b823ae6` |
| [`kleidos-ui-06-popups-core-2-es`](svg/06-popups/kleidos-ui-06-popups-core-2-es.svg) | area | Core2 and CoreS3 | Popups and dialogs | es | 3 | `815726a6e7a2` |
| [`kleidos-ui-06-popups-core-2-fr`](svg/06-popups/kleidos-ui-06-popups-core-2-fr.svg) | area | Core2 and CoreS3 | Popups and dialogs | fr | 3 | `edf35bb1a29b` |
| [`kleidos-ui-06-popups-core-2-de`](svg/06-popups/kleidos-ui-06-popups-core-2-de.svg) | area | Core2 and CoreS3 | Popups and dialogs | de | 3 | `61ff2c0836c4` |
| [`kleidos-ui-06-popups-core-2-it`](svg/06-popups/kleidos-ui-06-popups-core-2-it.svg) | area | Core2 and CoreS3 | Popups and dialogs | it | 3 | `dd6b1413e7f7` |
| [`kleidos-ui-06-popups-cardputer-1-en`](svg/06-popups/kleidos-ui-06-popups-cardputer-1-en.svg) | area | Cardputer | Popups and dialogs | en | 4 | `b0c783dadce2` |
| [`kleidos-ui-06-popups-cardputer-1-es`](svg/06-popups/kleidos-ui-06-popups-cardputer-1-es.svg) | area | Cardputer | Popups and dialogs | es | 4 | `2cd8db9e8e87` |
| [`kleidos-ui-06-popups-cardputer-1-fr`](svg/06-popups/kleidos-ui-06-popups-cardputer-1-fr.svg) | area | Cardputer | Popups and dialogs | fr | 4 | `9f284c942b11` |
| [`kleidos-ui-06-popups-cardputer-1-de`](svg/06-popups/kleidos-ui-06-popups-cardputer-1-de.svg) | area | Cardputer | Popups and dialogs | de | 4 | `d85d02bc32c6` |
| [`kleidos-ui-06-popups-cardputer-1-it`](svg/06-popups/kleidos-ui-06-popups-cardputer-1-it.svg) | area | Cardputer | Popups and dialogs | it | 4 | `698b96ee0e8d` |
| [`kleidos-ui-06-popups-cardputer-2-en`](svg/06-popups/kleidos-ui-06-popups-cardputer-2-en.svg) | area | Cardputer | Popups and dialogs | en | 2 | `3285a855b5a7` |
| [`kleidos-ui-06-popups-cardputer-2-es`](svg/06-popups/kleidos-ui-06-popups-cardputer-2-es.svg) | area | Cardputer | Popups and dialogs | es | 2 | `95683c74bab0` |
| [`kleidos-ui-06-popups-cardputer-2-fr`](svg/06-popups/kleidos-ui-06-popups-cardputer-2-fr.svg) | area | Cardputer | Popups and dialogs | fr | 2 | `df530e8c8a0c` |
| [`kleidos-ui-06-popups-cardputer-2-de`](svg/06-popups/kleidos-ui-06-popups-cardputer-2-de.svg) | area | Cardputer | Popups and dialogs | de | 2 | `d731c23051c3` |
| [`kleidos-ui-06-popups-cardputer-2-it`](svg/06-popups/kleidos-ui-06-popups-cardputer-2-it.svg) | area | Cardputer | Popups and dialogs | it | 2 | `51f369965aaa` |
| [`kleidos-ui-06-popups-tdeck-1-en`](svg/06-popups/kleidos-ui-06-popups-tdeck-1-en.svg) | area | T-Deck | Popups and dialogs | en | 3 | `7375647d8e6b` |
| [`kleidos-ui-06-popups-tdeck-1-es`](svg/06-popups/kleidos-ui-06-popups-tdeck-1-es.svg) | area | T-Deck | Popups and dialogs | es | 3 | `29955ccb4590` |
| [`kleidos-ui-06-popups-tdeck-1-fr`](svg/06-popups/kleidos-ui-06-popups-tdeck-1-fr.svg) | area | T-Deck | Popups and dialogs | fr | 3 | `5515dc28ecfb` |
| [`kleidos-ui-06-popups-tdeck-1-de`](svg/06-popups/kleidos-ui-06-popups-tdeck-1-de.svg) | area | T-Deck | Popups and dialogs | de | 3 | `aa2732deee1c` |
| [`kleidos-ui-06-popups-tdeck-1-it`](svg/06-popups/kleidos-ui-06-popups-tdeck-1-it.svg) | area | T-Deck | Popups and dialogs | it | 3 | `a191cb63a011` |
| [`kleidos-ui-06-popups-tdeck-2-en`](svg/06-popups/kleidos-ui-06-popups-tdeck-2-en.svg) | area | T-Deck | Popups and dialogs | en | 3 | `427261d34e1a` |
| [`kleidos-ui-06-popups-tdeck-2-es`](svg/06-popups/kleidos-ui-06-popups-tdeck-2-es.svg) | area | T-Deck | Popups and dialogs | es | 3 | `9f95b7df67e6` |
| [`kleidos-ui-06-popups-tdeck-2-fr`](svg/06-popups/kleidos-ui-06-popups-tdeck-2-fr.svg) | area | T-Deck | Popups and dialogs | fr | 3 | `8a23eea3906e` |
| [`kleidos-ui-06-popups-tdeck-2-de`](svg/06-popups/kleidos-ui-06-popups-tdeck-2-de.svg) | area | T-Deck | Popups and dialogs | de | 3 | `8e1147f96f8a` |
| [`kleidos-ui-06-popups-tdeck-2-it`](svg/06-popups/kleidos-ui-06-popups-tdeck-2-it.svg) | area | T-Deck | Popups and dialogs | it | 3 | `ae0de6b7336a` |
| [`kleidos-ui-06-popups-coreink-1-en`](svg/06-popups/kleidos-ui-06-popups-coreink-1-en.svg) | area | CoreInk | Popups and dialogs | en | 3 | `cf2357a412d4` |
| [`kleidos-ui-06-popups-coreink-1-es`](svg/06-popups/kleidos-ui-06-popups-coreink-1-es.svg) | area | CoreInk | Popups and dialogs | es | 3 | `e30f623e7977` |
| [`kleidos-ui-06-popups-coreink-1-fr`](svg/06-popups/kleidos-ui-06-popups-coreink-1-fr.svg) | area | CoreInk | Popups and dialogs | fr | 3 | `83b8e8b8654c` |
| [`kleidos-ui-06-popups-coreink-1-de`](svg/06-popups/kleidos-ui-06-popups-coreink-1-de.svg) | area | CoreInk | Popups and dialogs | de | 3 | `16c2d2bd1d22` |
| [`kleidos-ui-06-popups-coreink-1-it`](svg/06-popups/kleidos-ui-06-popups-coreink-1-it.svg) | area | CoreInk | Popups and dialogs | it | 3 | `743679188667` |
| [`kleidos-ui-06-popups-coreink-2-en`](svg/06-popups/kleidos-ui-06-popups-coreink-2-en.svg) | area | CoreInk | Popups and dialogs | en | 3 | `e0dd9e94db4d` |
| [`kleidos-ui-06-popups-coreink-2-es`](svg/06-popups/kleidos-ui-06-popups-coreink-2-es.svg) | area | CoreInk | Popups and dialogs | es | 3 | `af3cf0acfa14` |
| [`kleidos-ui-06-popups-coreink-2-fr`](svg/06-popups/kleidos-ui-06-popups-coreink-2-fr.svg) | area | CoreInk | Popups and dialogs | fr | 3 | `7ae74fad05c4` |
| [`kleidos-ui-06-popups-coreink-2-de`](svg/06-popups/kleidos-ui-06-popups-coreink-2-de.svg) | area | CoreInk | Popups and dialogs | de | 3 | `e9aa9865f785` |
| [`kleidos-ui-06-popups-coreink-2-it`](svg/06-popups/kleidos-ui-06-popups-coreink-2-it.svg) | area | CoreInk | Popups and dialogs | it | 3 | `5feb9e6522a3` |
| [`kleidos-ui-fleet-00-foundations-brand-en`](svg/fleet/kleidos-ui-fleet-00-foundations-brand-en.svg) | fleet | all five | Foundations | en | 5 | `c3b039380015` |
| [`kleidos-ui-fleet-00-foundations-brand-es`](svg/fleet/kleidos-ui-fleet-00-foundations-brand-es.svg) | fleet | all five | Foundations | es | 5 | `e34f628c6965` |
| [`kleidos-ui-fleet-00-foundations-brand-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-brand-fr.svg) | fleet | all five | Foundations | fr | 5 | `c88f77337362` |
| [`kleidos-ui-fleet-00-foundations-brand-de`](svg/fleet/kleidos-ui-fleet-00-foundations-brand-de.svg) | fleet | all five | Foundations | de | 5 | `90bc53e23601` |
| [`kleidos-ui-fleet-00-foundations-brand-it`](svg/fleet/kleidos-ui-fleet-00-foundations-brand-it.svg) | fleet | all five | Foundations | it | 5 | `5e3ff7dceb56` |
| [`kleidos-ui-fleet-00-foundations-header-en`](svg/fleet/kleidos-ui-fleet-00-foundations-header-en.svg) | fleet | all five | Foundations | en | 5 | `eb4d31bde8d3` |
| [`kleidos-ui-fleet-00-foundations-header-es`](svg/fleet/kleidos-ui-fleet-00-foundations-header-es.svg) | fleet | all five | Foundations | es | 5 | `730f8d70bed9` |
| [`kleidos-ui-fleet-00-foundations-header-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-header-fr.svg) | fleet | all five | Foundations | fr | 5 | `799000fca42e` |
| [`kleidos-ui-fleet-00-foundations-header-de`](svg/fleet/kleidos-ui-fleet-00-foundations-header-de.svg) | fleet | all five | Foundations | de | 5 | `4134a4bcde9b` |
| [`kleidos-ui-fleet-00-foundations-header-it`](svg/fleet/kleidos-ui-fleet-00-foundations-header-it.svg) | fleet | all five | Foundations | it | 5 | `c731808539c0` |
| [`kleidos-ui-fleet-00-foundations-action-bar-en`](svg/fleet/kleidos-ui-fleet-00-foundations-action-bar-en.svg) | fleet | all five | Foundations | en | 5 | `c5efaf8607d2` |
| [`kleidos-ui-fleet-00-foundations-action-bar-es`](svg/fleet/kleidos-ui-fleet-00-foundations-action-bar-es.svg) | fleet | all five | Foundations | es | 5 | `9054cf3799d3` |
| [`kleidos-ui-fleet-00-foundations-action-bar-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-action-bar-fr.svg) | fleet | all five | Foundations | fr | 5 | `93cb173dec19` |
| [`kleidos-ui-fleet-00-foundations-action-bar-de`](svg/fleet/kleidos-ui-fleet-00-foundations-action-bar-de.svg) | fleet | all five | Foundations | de | 5 | `3bb079b76151` |
| [`kleidos-ui-fleet-00-foundations-action-bar-it`](svg/fleet/kleidos-ui-fleet-00-foundations-action-bar-it.svg) | fleet | all five | Foundations | it | 5 | `1eb8851a27db` |
| [`kleidos-ui-fleet-00-foundations-tab-bar-en`](svg/fleet/kleidos-ui-fleet-00-foundations-tab-bar-en.svg) | fleet | all five | Foundations | en | 5 | `9ac30c0f3e3b` |
| [`kleidos-ui-fleet-00-foundations-tab-bar-es`](svg/fleet/kleidos-ui-fleet-00-foundations-tab-bar-es.svg) | fleet | all five | Foundations | es | 5 | `1a0a8ce2f446` |
| [`kleidos-ui-fleet-00-foundations-tab-bar-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-tab-bar-fr.svg) | fleet | all five | Foundations | fr | 5 | `d6e08fc64647` |
| [`kleidos-ui-fleet-00-foundations-tab-bar-de`](svg/fleet/kleidos-ui-fleet-00-foundations-tab-bar-de.svg) | fleet | all five | Foundations | de | 5 | `24d55b0e344a` |
| [`kleidos-ui-fleet-00-foundations-tab-bar-it`](svg/fleet/kleidos-ui-fleet-00-foundations-tab-bar-it.svg) | fleet | all five | Foundations | it | 5 | `5f2027aed985` |
| [`kleidos-ui-fleet-00-foundations-icons-en`](svg/fleet/kleidos-ui-fleet-00-foundations-icons-en.svg) | fleet | all five | Foundations | en | 5 | `df8019d94dfb` |
| [`kleidos-ui-fleet-00-foundations-icons-es`](svg/fleet/kleidos-ui-fleet-00-foundations-icons-es.svg) | fleet | all five | Foundations | es | 5 | `836493e64469` |
| [`kleidos-ui-fleet-00-foundations-icons-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-icons-fr.svg) | fleet | all five | Foundations | fr | 5 | `8519c1b4cc72` |
| [`kleidos-ui-fleet-00-foundations-icons-de`](svg/fleet/kleidos-ui-fleet-00-foundations-icons-de.svg) | fleet | all five | Foundations | de | 5 | `cab7ca42c233` |
| [`kleidos-ui-fleet-00-foundations-icons-it`](svg/fleet/kleidos-ui-fleet-00-foundations-icons-it.svg) | fleet | all five | Foundations | it | 5 | `1356dd072996` |
| [`kleidos-ui-fleet-00-foundations-status-chips-en`](svg/fleet/kleidos-ui-fleet-00-foundations-status-chips-en.svg) | fleet | all five | Foundations | en | 5 | `4b264560d473` |
| [`kleidos-ui-fleet-00-foundations-status-chips-es`](svg/fleet/kleidos-ui-fleet-00-foundations-status-chips-es.svg) | fleet | all five | Foundations | es | 5 | `661a2bd34508` |
| [`kleidos-ui-fleet-00-foundations-status-chips-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-status-chips-fr.svg) | fleet | all five | Foundations | fr | 5 | `409e5efe0b12` |
| [`kleidos-ui-fleet-00-foundations-status-chips-de`](svg/fleet/kleidos-ui-fleet-00-foundations-status-chips-de.svg) | fleet | all five | Foundations | de | 5 | `dc491a39cbcb` |
| [`kleidos-ui-fleet-00-foundations-status-chips-it`](svg/fleet/kleidos-ui-fleet-00-foundations-status-chips-it.svg) | fleet | all five | Foundations | it | 5 | `239e7aad178d` |
| [`kleidos-ui-fleet-00-foundations-pin-dial-en`](svg/fleet/kleidos-ui-fleet-00-foundations-pin-dial-en.svg) | fleet | all five | Foundations | en | 5 | `5a0d280ef348` |
| [`kleidos-ui-fleet-00-foundations-pin-dial-es`](svg/fleet/kleidos-ui-fleet-00-foundations-pin-dial-es.svg) | fleet | all five | Foundations | es | 5 | `8a414a45d2dd` |
| [`kleidos-ui-fleet-00-foundations-pin-dial-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-pin-dial-fr.svg) | fleet | all five | Foundations | fr | 5 | `413d29a6b781` |
| [`kleidos-ui-fleet-00-foundations-pin-dial-de`](svg/fleet/kleidos-ui-fleet-00-foundations-pin-dial-de.svg) | fleet | all five | Foundations | de | 5 | `ab48c603a3e6` |
| [`kleidos-ui-fleet-00-foundations-pin-dial-it`](svg/fleet/kleidos-ui-fleet-00-foundations-pin-dial-it.svg) | fleet | all five | Foundations | it | 5 | `b7329ad4f7cd` |
| [`kleidos-ui-fleet-00-foundations-typography-en`](svg/fleet/kleidos-ui-fleet-00-foundations-typography-en.svg) | fleet | all five | Foundations | en | 5 | `830e3469cf08` |
| [`kleidos-ui-fleet-00-foundations-typography-es`](svg/fleet/kleidos-ui-fleet-00-foundations-typography-es.svg) | fleet | all five | Foundations | es | 5 | `ea91489346bc` |
| [`kleidos-ui-fleet-00-foundations-typography-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-typography-fr.svg) | fleet | all five | Foundations | fr | 5 | `c01ed40b4a80` |
| [`kleidos-ui-fleet-00-foundations-typography-de`](svg/fleet/kleidos-ui-fleet-00-foundations-typography-de.svg) | fleet | all five | Foundations | de | 5 | `a21787500c7c` |
| [`kleidos-ui-fleet-00-foundations-typography-it`](svg/fleet/kleidos-ui-fleet-00-foundations-typography-it.svg) | fleet | all five | Foundations | it | 5 | `4005edd232c0` |
| [`kleidos-ui-fleet-03-keychain-en`](svg/fleet/kleidos-ui-fleet-03-keychain-en.svg) | fleet | all five | Keychain | en | 5 | `550a2da96cdc` |
| [`kleidos-ui-fleet-03-keychain-es`](svg/fleet/kleidos-ui-fleet-03-keychain-es.svg) | fleet | all five | Keychain | es | 5 | `6baefdc9f0a2` |
| [`kleidos-ui-fleet-03-keychain-fr`](svg/fleet/kleidos-ui-fleet-03-keychain-fr.svg) | fleet | all five | Keychain | fr | 5 | `407ccc09d970` |
| [`kleidos-ui-fleet-03-keychain-de`](svg/fleet/kleidos-ui-fleet-03-keychain-de.svg) | fleet | all five | Keychain | de | 5 | `8e06722cc56d` |
| [`kleidos-ui-fleet-03-keychain-it`](svg/fleet/kleidos-ui-fleet-03-keychain-it.svg) | fleet | all five | Keychain | it | 5 | `d6861feda13a` |
| [`kleidos-ui-fleet-06-popups-decision-en`](svg/fleet/kleidos-ui-fleet-06-popups-decision-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `5b4bcc4f4309` |
| [`kleidos-ui-fleet-06-popups-decision-es`](svg/fleet/kleidos-ui-fleet-06-popups-decision-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `d10d3e4d64d4` |
| [`kleidos-ui-fleet-06-popups-decision-fr`](svg/fleet/kleidos-ui-fleet-06-popups-decision-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `59a85c924e39` |
| [`kleidos-ui-fleet-06-popups-decision-de`](svg/fleet/kleidos-ui-fleet-06-popups-decision-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `c3e74cef8f00` |
| [`kleidos-ui-fleet-06-popups-decision-it`](svg/fleet/kleidos-ui-fleet-06-popups-decision-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `40f5fc0ee6c6` |
| [`kleidos-ui-fleet-06-popups-decision-hold-en`](svg/fleet/kleidos-ui-fleet-06-popups-decision-hold-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `6f19db4c40c6` |
| [`kleidos-ui-fleet-06-popups-decision-hold-es`](svg/fleet/kleidos-ui-fleet-06-popups-decision-hold-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `3876e70e3154` |
| [`kleidos-ui-fleet-06-popups-decision-hold-fr`](svg/fleet/kleidos-ui-fleet-06-popups-decision-hold-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `6bbe24427bf1` |
| [`kleidos-ui-fleet-06-popups-decision-hold-de`](svg/fleet/kleidos-ui-fleet-06-popups-decision-hold-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `a1357e7090be` |
| [`kleidos-ui-fleet-06-popups-decision-hold-it`](svg/fleet/kleidos-ui-fleet-06-popups-decision-hold-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `8c8bd57f20f4` |
| [`kleidos-ui-fleet-06-popups-acknowledge-en`](svg/fleet/kleidos-ui-fleet-06-popups-acknowledge-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `2aafbdadeff1` |
| [`kleidos-ui-fleet-06-popups-acknowledge-es`](svg/fleet/kleidos-ui-fleet-06-popups-acknowledge-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `829e066c18d0` |
| [`kleidos-ui-fleet-06-popups-acknowledge-fr`](svg/fleet/kleidos-ui-fleet-06-popups-acknowledge-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `601af7d0a96a` |
| [`kleidos-ui-fleet-06-popups-acknowledge-de`](svg/fleet/kleidos-ui-fleet-06-popups-acknowledge-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `e3787f370002` |
| [`kleidos-ui-fleet-06-popups-acknowledge-it`](svg/fleet/kleidos-ui-fleet-06-popups-acknowledge-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `f14e41b79856` |
| [`kleidos-ui-fleet-06-popups-notice-en`](svg/fleet/kleidos-ui-fleet-06-popups-notice-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `ddf8fb77e020` |
| [`kleidos-ui-fleet-06-popups-notice-es`](svg/fleet/kleidos-ui-fleet-06-popups-notice-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `a046d95044d4` |
| [`kleidos-ui-fleet-06-popups-notice-fr`](svg/fleet/kleidos-ui-fleet-06-popups-notice-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `63d482ea0045` |
| [`kleidos-ui-fleet-06-popups-notice-de`](svg/fleet/kleidos-ui-fleet-06-popups-notice-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `15e15132473f` |
| [`kleidos-ui-fleet-06-popups-notice-it`](svg/fleet/kleidos-ui-fleet-06-popups-notice-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `2b57f6b74f75` |
| [`kleidos-ui-fleet-06-popups-toast-en`](svg/fleet/kleidos-ui-fleet-06-popups-toast-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `09344dac609a` |
| [`kleidos-ui-fleet-06-popups-toast-es`](svg/fleet/kleidos-ui-fleet-06-popups-toast-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `f326b6da655f` |
| [`kleidos-ui-fleet-06-popups-toast-fr`](svg/fleet/kleidos-ui-fleet-06-popups-toast-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `fa10b2678918` |
| [`kleidos-ui-fleet-06-popups-toast-de`](svg/fleet/kleidos-ui-fleet-06-popups-toast-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `2131feeb078d` |
| [`kleidos-ui-fleet-06-popups-toast-it`](svg/fleet/kleidos-ui-fleet-06-popups-toast-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `b96b1f515a85` |
| [`kleidos-ui-fleet-06-popups-progress-en`](svg/fleet/kleidos-ui-fleet-06-popups-progress-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `31118955d325` |
| [`kleidos-ui-fleet-06-popups-progress-es`](svg/fleet/kleidos-ui-fleet-06-popups-progress-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `dfcb60cccf54` |
| [`kleidos-ui-fleet-06-popups-progress-fr`](svg/fleet/kleidos-ui-fleet-06-popups-progress-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `eda3e3969d17` |
| [`kleidos-ui-fleet-06-popups-progress-de`](svg/fleet/kleidos-ui-fleet-06-popups-progress-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `1c5ac223d8f4` |
| [`kleidos-ui-fleet-06-popups-progress-it`](svg/fleet/kleidos-ui-fleet-06-popups-progress-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `6e5498f67852` |

<!-- END GENERATED: index -->
