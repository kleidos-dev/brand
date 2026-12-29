<!--
SPDX-FileCopyrightText: 2026 José M. Requena Plens
SPDX-License-Identifier: GPL-3.0-or-later
-->

# mockups

The device UI library of [Kleidos](https://kleidos.dev): every screen of the device, as pages with the Kleidos identity, ordered by area and, inside each area, by screen class, so one screen can be compared across the whole fleet. It is drawn from the rest of the [`brand`](../README.md) repository this folder is in: its mark, its lockup, its colors and its typefaces.

Kleidos is free firmware that turns a small ESP32 board into a hardware password manager.

![The Sticks' cover of the library: the class's four boards on their unlock screens, its inputs and the ten areas](svg/covers/kleidos-ui-cover-stick-en.svg)

## What a page shows

- **The classes.** `stick` (M5StickS3, M5StickC Plus2, Plus 1.1 and Plus SE, 135 x 240), `core` (M5Stack CoreS3 SE and Core2 v1.3, 320 x 240, touch), `cardputer` (M5Stack Cardputer ADV and Cardputer v1.1, 240 x 135; the cover draws the ADV), `tdeck` (LILYGO T-Deck Plus, 320 x 240) and `coreink` (M5Stack CoreInk, 200 x 200, e-paper, drawn on a paper page, its cover too).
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

Firmware 0.1.0, render manifest `1751d19b32c9`.

| Page | Kind | Class | Area | Language | Scenes | Digest |
| --- | --- | --- | --- | --- | --- | --- |
| [`kleidos-ui-cover-stick-en`](svg/covers/kleidos-ui-cover-stick-en.svg) | cover | Sticks | all ten | en | 0 | `a11bac3c2845` |
| [`kleidos-ui-cover-stick-es`](svg/covers/kleidos-ui-cover-stick-es.svg) | cover | Sticks | all ten | es | 0 | `0da4b273a6fb` |
| [`kleidos-ui-cover-stick-fr`](svg/covers/kleidos-ui-cover-stick-fr.svg) | cover | Sticks | all ten | fr | 0 | `b1cfef63f468` |
| [`kleidos-ui-cover-stick-de`](svg/covers/kleidos-ui-cover-stick-de.svg) | cover | Sticks | all ten | de | 0 | `925c4babf58c` |
| [`kleidos-ui-cover-stick-it`](svg/covers/kleidos-ui-cover-stick-it.svg) | cover | Sticks | all ten | it | 0 | `d9a5e54734aa` |
| [`kleidos-ui-cover-core-en`](svg/covers/kleidos-ui-cover-core-en.svg) | cover | Core2 and CoreS3 | all ten | en | 0 | `72d435ac94c7` |
| [`kleidos-ui-cover-core-es`](svg/covers/kleidos-ui-cover-core-es.svg) | cover | Core2 and CoreS3 | all ten | es | 0 | `7809e5596149` |
| [`kleidos-ui-cover-core-fr`](svg/covers/kleidos-ui-cover-core-fr.svg) | cover | Core2 and CoreS3 | all ten | fr | 0 | `9962ce409d0f` |
| [`kleidos-ui-cover-core-de`](svg/covers/kleidos-ui-cover-core-de.svg) | cover | Core2 and CoreS3 | all ten | de | 0 | `b35bbc65892c` |
| [`kleidos-ui-cover-core-it`](svg/covers/kleidos-ui-cover-core-it.svg) | cover | Core2 and CoreS3 | all ten | it | 0 | `9a0cd612d908` |
| [`kleidos-ui-cover-cardputer-en`](svg/covers/kleidos-ui-cover-cardputer-en.svg) | cover | Cardputer | all ten | en | 0 | `88017201f466` |
| [`kleidos-ui-cover-cardputer-es`](svg/covers/kleidos-ui-cover-cardputer-es.svg) | cover | Cardputer | all ten | es | 0 | `7f93796f7b37` |
| [`kleidos-ui-cover-cardputer-fr`](svg/covers/kleidos-ui-cover-cardputer-fr.svg) | cover | Cardputer | all ten | fr | 0 | `80421e3a8124` |
| [`kleidos-ui-cover-cardputer-de`](svg/covers/kleidos-ui-cover-cardputer-de.svg) | cover | Cardputer | all ten | de | 0 | `408e35946ae4` |
| [`kleidos-ui-cover-cardputer-it`](svg/covers/kleidos-ui-cover-cardputer-it.svg) | cover | Cardputer | all ten | it | 0 | `a3dc0f50bb32` |
| [`kleidos-ui-cover-tdeck-en`](svg/covers/kleidos-ui-cover-tdeck-en.svg) | cover | T-Deck | all ten | en | 0 | `a6a3b60ff23b` |
| [`kleidos-ui-cover-tdeck-es`](svg/covers/kleidos-ui-cover-tdeck-es.svg) | cover | T-Deck | all ten | es | 0 | `11e2581d369f` |
| [`kleidos-ui-cover-tdeck-fr`](svg/covers/kleidos-ui-cover-tdeck-fr.svg) | cover | T-Deck | all ten | fr | 0 | `4611ba2e517e` |
| [`kleidos-ui-cover-tdeck-de`](svg/covers/kleidos-ui-cover-tdeck-de.svg) | cover | T-Deck | all ten | de | 0 | `8ad71b2fd889` |
| [`kleidos-ui-cover-tdeck-it`](svg/covers/kleidos-ui-cover-tdeck-it.svg) | cover | T-Deck | all ten | it | 0 | `3149a13ae1af` |
| [`kleidos-ui-cover-coreink-en`](svg/covers/kleidos-ui-cover-coreink-en.svg) | cover | CoreInk | all ten | en | 0 | `9d6c488d2bc2` |
| [`kleidos-ui-cover-coreink-es`](svg/covers/kleidos-ui-cover-coreink-es.svg) | cover | CoreInk | all ten | es | 0 | `c12e4ffa07b9` |
| [`kleidos-ui-cover-coreink-fr`](svg/covers/kleidos-ui-cover-coreink-fr.svg) | cover | CoreInk | all ten | fr | 0 | `807888db9353` |
| [`kleidos-ui-cover-coreink-de`](svg/covers/kleidos-ui-cover-coreink-de.svg) | cover | CoreInk | all ten | de | 0 | `511eeaf0a644` |
| [`kleidos-ui-cover-coreink-it`](svg/covers/kleidos-ui-cover-coreink-it.svg) | cover | CoreInk | all ten | it | 0 | `752e0a0c021f` |
| [`kleidos-ui-00-foundations-stick-1-en`](svg/00-foundations/kleidos-ui-00-foundations-stick-1-en.svg) | area | Sticks | Foundations | en | 3 | `ff4a10930eb3` |
| [`kleidos-ui-00-foundations-stick-1-es`](svg/00-foundations/kleidos-ui-00-foundations-stick-1-es.svg) | area | Sticks | Foundations | es | 3 | `10f71b390c41` |
| [`kleidos-ui-00-foundations-stick-1-fr`](svg/00-foundations/kleidos-ui-00-foundations-stick-1-fr.svg) | area | Sticks | Foundations | fr | 3 | `fa968d2f04e8` |
| [`kleidos-ui-00-foundations-stick-1-de`](svg/00-foundations/kleidos-ui-00-foundations-stick-1-de.svg) | area | Sticks | Foundations | de | 3 | `510da28618c4` |
| [`kleidos-ui-00-foundations-stick-1-it`](svg/00-foundations/kleidos-ui-00-foundations-stick-1-it.svg) | area | Sticks | Foundations | it | 3 | `4cf873207c9d` |
| [`kleidos-ui-00-foundations-stick-2-en`](svg/00-foundations/kleidos-ui-00-foundations-stick-2-en.svg) | area | Sticks | Foundations | en | 3 | `9207fb587408` |
| [`kleidos-ui-00-foundations-stick-2-es`](svg/00-foundations/kleidos-ui-00-foundations-stick-2-es.svg) | area | Sticks | Foundations | es | 3 | `b9b3cf14f91d` |
| [`kleidos-ui-00-foundations-stick-2-fr`](svg/00-foundations/kleidos-ui-00-foundations-stick-2-fr.svg) | area | Sticks | Foundations | fr | 3 | `48cac8d6e2a2` |
| [`kleidos-ui-00-foundations-stick-2-de`](svg/00-foundations/kleidos-ui-00-foundations-stick-2-de.svg) | area | Sticks | Foundations | de | 3 | `f6b09bbf39d3` |
| [`kleidos-ui-00-foundations-stick-2-it`](svg/00-foundations/kleidos-ui-00-foundations-stick-2-it.svg) | area | Sticks | Foundations | it | 3 | `6de31d6e3b6b` |
| [`kleidos-ui-00-foundations-stick-3-en`](svg/00-foundations/kleidos-ui-00-foundations-stick-3-en.svg) | area | Sticks | Foundations | en | 2 | `b1a1f7e93ac1` |
| [`kleidos-ui-00-foundations-stick-3-es`](svg/00-foundations/kleidos-ui-00-foundations-stick-3-es.svg) | area | Sticks | Foundations | es | 2 | `ec3a226647a8` |
| [`kleidos-ui-00-foundations-stick-3-fr`](svg/00-foundations/kleidos-ui-00-foundations-stick-3-fr.svg) | area | Sticks | Foundations | fr | 2 | `accda3019eda` |
| [`kleidos-ui-00-foundations-stick-3-de`](svg/00-foundations/kleidos-ui-00-foundations-stick-3-de.svg) | area | Sticks | Foundations | de | 2 | `e840a1c4d530` |
| [`kleidos-ui-00-foundations-stick-3-it`](svg/00-foundations/kleidos-ui-00-foundations-stick-3-it.svg) | area | Sticks | Foundations | it | 2 | `c1aff0c756f2` |
| [`kleidos-ui-00-foundations-core-1-en`](svg/00-foundations/kleidos-ui-00-foundations-core-1-en.svg) | area | Core2 and CoreS3 | Foundations | en | 3 | `dafbca6fe87c` |
| [`kleidos-ui-00-foundations-core-1-es`](svg/00-foundations/kleidos-ui-00-foundations-core-1-es.svg) | area | Core2 and CoreS3 | Foundations | es | 3 | `ebd5b81aa8bb` |
| [`kleidos-ui-00-foundations-core-1-fr`](svg/00-foundations/kleidos-ui-00-foundations-core-1-fr.svg) | area | Core2 and CoreS3 | Foundations | fr | 3 | `156a47687ef6` |
| [`kleidos-ui-00-foundations-core-1-de`](svg/00-foundations/kleidos-ui-00-foundations-core-1-de.svg) | area | Core2 and CoreS3 | Foundations | de | 3 | `3e118b2f7335` |
| [`kleidos-ui-00-foundations-core-1-it`](svg/00-foundations/kleidos-ui-00-foundations-core-1-it.svg) | area | Core2 and CoreS3 | Foundations | it | 3 | `6ded81972c9a` |
| [`kleidos-ui-00-foundations-core-2-en`](svg/00-foundations/kleidos-ui-00-foundations-core-2-en.svg) | area | Core2 and CoreS3 | Foundations | en | 3 | `ca004e2d9c2e` |
| [`kleidos-ui-00-foundations-core-2-es`](svg/00-foundations/kleidos-ui-00-foundations-core-2-es.svg) | area | Core2 and CoreS3 | Foundations | es | 3 | `90d3d2c72435` |
| [`kleidos-ui-00-foundations-core-2-fr`](svg/00-foundations/kleidos-ui-00-foundations-core-2-fr.svg) | area | Core2 and CoreS3 | Foundations | fr | 3 | `f2759f29f504` |
| [`kleidos-ui-00-foundations-core-2-de`](svg/00-foundations/kleidos-ui-00-foundations-core-2-de.svg) | area | Core2 and CoreS3 | Foundations | de | 3 | `a03ad9ff21c1` |
| [`kleidos-ui-00-foundations-core-2-it`](svg/00-foundations/kleidos-ui-00-foundations-core-2-it.svg) | area | Core2 and CoreS3 | Foundations | it | 3 | `d59a261f8e57` |
| [`kleidos-ui-00-foundations-core-3-en`](svg/00-foundations/kleidos-ui-00-foundations-core-3-en.svg) | area | Core2 and CoreS3 | Foundations | en | 2 | `f008139c4390` |
| [`kleidos-ui-00-foundations-core-3-es`](svg/00-foundations/kleidos-ui-00-foundations-core-3-es.svg) | area | Core2 and CoreS3 | Foundations | es | 2 | `4c0ca91bb386` |
| [`kleidos-ui-00-foundations-core-3-fr`](svg/00-foundations/kleidos-ui-00-foundations-core-3-fr.svg) | area | Core2 and CoreS3 | Foundations | fr | 2 | `785268c58994` |
| [`kleidos-ui-00-foundations-core-3-de`](svg/00-foundations/kleidos-ui-00-foundations-core-3-de.svg) | area | Core2 and CoreS3 | Foundations | de | 2 | `2f7240e2684a` |
| [`kleidos-ui-00-foundations-core-3-it`](svg/00-foundations/kleidos-ui-00-foundations-core-3-it.svg) | area | Core2 and CoreS3 | Foundations | it | 2 | `60bf90ac6dc0` |
| [`kleidos-ui-00-foundations-cardputer-1-en`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-1-en.svg) | area | Cardputer | Foundations | en | 4 | `8a02762eaf14` |
| [`kleidos-ui-00-foundations-cardputer-1-es`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-1-es.svg) | area | Cardputer | Foundations | es | 4 | `ce8acc5f95df` |
| [`kleidos-ui-00-foundations-cardputer-1-fr`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-1-fr.svg) | area | Cardputer | Foundations | fr | 4 | `2b1380a0a76c` |
| [`kleidos-ui-00-foundations-cardputer-1-de`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-1-de.svg) | area | Cardputer | Foundations | de | 4 | `f45c4f41d22f` |
| [`kleidos-ui-00-foundations-cardputer-1-it`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-1-it.svg) | area | Cardputer | Foundations | it | 4 | `c72a21c4bc69` |
| [`kleidos-ui-00-foundations-cardputer-2-en`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-2-en.svg) | area | Cardputer | Foundations | en | 4 | `cf02417f8513` |
| [`kleidos-ui-00-foundations-cardputer-2-es`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-2-es.svg) | area | Cardputer | Foundations | es | 4 | `b7e56e0754e6` |
| [`kleidos-ui-00-foundations-cardputer-2-fr`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-2-fr.svg) | area | Cardputer | Foundations | fr | 4 | `1a8fd9218ecb` |
| [`kleidos-ui-00-foundations-cardputer-2-de`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-2-de.svg) | area | Cardputer | Foundations | de | 4 | `881713f11903` |
| [`kleidos-ui-00-foundations-cardputer-2-it`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-2-it.svg) | area | Cardputer | Foundations | it | 4 | `2bc576c1fc32` |
| [`kleidos-ui-00-foundations-tdeck-1-en`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-1-en.svg) | area | T-Deck | Foundations | en | 3 | `430310676851` |
| [`kleidos-ui-00-foundations-tdeck-1-es`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-1-es.svg) | area | T-Deck | Foundations | es | 3 | `51db46d95641` |
| [`kleidos-ui-00-foundations-tdeck-1-fr`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-1-fr.svg) | area | T-Deck | Foundations | fr | 3 | `896466ce0e98` |
| [`kleidos-ui-00-foundations-tdeck-1-de`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-1-de.svg) | area | T-Deck | Foundations | de | 3 | `acba7b69f026` |
| [`kleidos-ui-00-foundations-tdeck-1-it`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-1-it.svg) | area | T-Deck | Foundations | it | 3 | `64cb3f898b8a` |
| [`kleidos-ui-00-foundations-tdeck-2-en`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-2-en.svg) | area | T-Deck | Foundations | en | 3 | `52e04239d83f` |
| [`kleidos-ui-00-foundations-tdeck-2-es`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-2-es.svg) | area | T-Deck | Foundations | es | 3 | `6e5a17bace8e` |
| [`kleidos-ui-00-foundations-tdeck-2-fr`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-2-fr.svg) | area | T-Deck | Foundations | fr | 3 | `b77043b007b2` |
| [`kleidos-ui-00-foundations-tdeck-2-de`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-2-de.svg) | area | T-Deck | Foundations | de | 3 | `e1372c05e578` |
| [`kleidos-ui-00-foundations-tdeck-2-it`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-2-it.svg) | area | T-Deck | Foundations | it | 3 | `20889e5c0217` |
| [`kleidos-ui-00-foundations-tdeck-3-en`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-3-en.svg) | area | T-Deck | Foundations | en | 2 | `e3d994586548` |
| [`kleidos-ui-00-foundations-tdeck-3-es`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-3-es.svg) | area | T-Deck | Foundations | es | 2 | `9f3f692ee805` |
| [`kleidos-ui-00-foundations-tdeck-3-fr`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-3-fr.svg) | area | T-Deck | Foundations | fr | 2 | `71e56266725e` |
| [`kleidos-ui-00-foundations-tdeck-3-de`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-3-de.svg) | area | T-Deck | Foundations | de | 2 | `d8b9a6b8f2c7` |
| [`kleidos-ui-00-foundations-tdeck-3-it`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-3-it.svg) | area | T-Deck | Foundations | it | 2 | `8967a27ef451` |
| [`kleidos-ui-00-foundations-coreink-1-en`](svg/00-foundations/kleidos-ui-00-foundations-coreink-1-en.svg) | area | CoreInk | Foundations | en | 5 | `6c700cc82b75` |
| [`kleidos-ui-00-foundations-coreink-1-es`](svg/00-foundations/kleidos-ui-00-foundations-coreink-1-es.svg) | area | CoreInk | Foundations | es | 5 | `9c639feb2146` |
| [`kleidos-ui-00-foundations-coreink-1-fr`](svg/00-foundations/kleidos-ui-00-foundations-coreink-1-fr.svg) | area | CoreInk | Foundations | fr | 5 | `0794cd75478f` |
| [`kleidos-ui-00-foundations-coreink-1-de`](svg/00-foundations/kleidos-ui-00-foundations-coreink-1-de.svg) | area | CoreInk | Foundations | de | 5 | `b81fd26ea0fd` |
| [`kleidos-ui-00-foundations-coreink-1-it`](svg/00-foundations/kleidos-ui-00-foundations-coreink-1-it.svg) | area | CoreInk | Foundations | it | 5 | `b4ec687f84cf` |
| [`kleidos-ui-00-foundations-coreink-2-en`](svg/00-foundations/kleidos-ui-00-foundations-coreink-2-en.svg) | area | CoreInk | Foundations | en | 3 | `72c0184271d7` |
| [`kleidos-ui-00-foundations-coreink-2-es`](svg/00-foundations/kleidos-ui-00-foundations-coreink-2-es.svg) | area | CoreInk | Foundations | es | 3 | `b5d1c06c31c9` |
| [`kleidos-ui-00-foundations-coreink-2-fr`](svg/00-foundations/kleidos-ui-00-foundations-coreink-2-fr.svg) | area | CoreInk | Foundations | fr | 3 | `a8113097b932` |
| [`kleidos-ui-00-foundations-coreink-2-de`](svg/00-foundations/kleidos-ui-00-foundations-coreink-2-de.svg) | area | CoreInk | Foundations | de | 3 | `6ed61a5b0b67` |
| [`kleidos-ui-00-foundations-coreink-2-it`](svg/00-foundations/kleidos-ui-00-foundations-coreink-2-it.svg) | area | CoreInk | Foundations | it | 3 | `147cf14dbb88` |
| [`kleidos-ui-01-lock-stick-en`](svg/01-lock/kleidos-ui-01-lock-stick-en.svg) | area | Sticks | Lock | en | 3 | `1970f16fc39d` |
| [`kleidos-ui-01-lock-stick-es`](svg/01-lock/kleidos-ui-01-lock-stick-es.svg) | area | Sticks | Lock | es | 3 | `42c463326d90` |
| [`kleidos-ui-01-lock-stick-fr`](svg/01-lock/kleidos-ui-01-lock-stick-fr.svg) | area | Sticks | Lock | fr | 3 | `0f001969a427` |
| [`kleidos-ui-01-lock-stick-de`](svg/01-lock/kleidos-ui-01-lock-stick-de.svg) | area | Sticks | Lock | de | 3 | `97558e202375` |
| [`kleidos-ui-01-lock-stick-it`](svg/01-lock/kleidos-ui-01-lock-stick-it.svg) | area | Sticks | Lock | it | 3 | `38a16dccad69` |
| [`kleidos-ui-01-lock-coreink-en`](svg/01-lock/kleidos-ui-01-lock-coreink-en.svg) | area | CoreInk | Lock | en | 3 | `03b0eccc16c3` |
| [`kleidos-ui-01-lock-coreink-es`](svg/01-lock/kleidos-ui-01-lock-coreink-es.svg) | area | CoreInk | Lock | es | 3 | `444ce69f6c3a` |
| [`kleidos-ui-01-lock-coreink-fr`](svg/01-lock/kleidos-ui-01-lock-coreink-fr.svg) | area | CoreInk | Lock | fr | 3 | `ce223266bb67` |
| [`kleidos-ui-01-lock-coreink-de`](svg/01-lock/kleidos-ui-01-lock-coreink-de.svg) | area | CoreInk | Lock | de | 3 | `1093a6cccbe6` |
| [`kleidos-ui-01-lock-coreink-it`](svg/01-lock/kleidos-ui-01-lock-coreink-it.svg) | area | CoreInk | Lock | it | 3 | `9f83d6114aff` |
| [`kleidos-ui-03-keychain-stick-en`](svg/03-keychain/kleidos-ui-03-keychain-stick-en.svg) | area | Sticks | Keychain | en | 1 | `e6d7fa57f484` |
| [`kleidos-ui-03-keychain-stick-es`](svg/03-keychain/kleidos-ui-03-keychain-stick-es.svg) | area | Sticks | Keychain | es | 1 | `951f2bab1067` |
| [`kleidos-ui-03-keychain-stick-fr`](svg/03-keychain/kleidos-ui-03-keychain-stick-fr.svg) | area | Sticks | Keychain | fr | 1 | `8be958d9344c` |
| [`kleidos-ui-03-keychain-stick-de`](svg/03-keychain/kleidos-ui-03-keychain-stick-de.svg) | area | Sticks | Keychain | de | 1 | `c4186d51a031` |
| [`kleidos-ui-03-keychain-stick-it`](svg/03-keychain/kleidos-ui-03-keychain-stick-it.svg) | area | Sticks | Keychain | it | 1 | `275e4c42d2e8` |
| [`kleidos-ui-03-keychain-core-en`](svg/03-keychain/kleidos-ui-03-keychain-core-en.svg) | area | Core2 and CoreS3 | Keychain | en | 1 | `e7ed0be14735` |
| [`kleidos-ui-03-keychain-core-es`](svg/03-keychain/kleidos-ui-03-keychain-core-es.svg) | area | Core2 and CoreS3 | Keychain | es | 1 | `9345d38a2e8d` |
| [`kleidos-ui-03-keychain-core-fr`](svg/03-keychain/kleidos-ui-03-keychain-core-fr.svg) | area | Core2 and CoreS3 | Keychain | fr | 1 | `97a29816708e` |
| [`kleidos-ui-03-keychain-core-de`](svg/03-keychain/kleidos-ui-03-keychain-core-de.svg) | area | Core2 and CoreS3 | Keychain | de | 1 | `d0a8af3846c7` |
| [`kleidos-ui-03-keychain-core-it`](svg/03-keychain/kleidos-ui-03-keychain-core-it.svg) | area | Core2 and CoreS3 | Keychain | it | 1 | `cbca02530480` |
| [`kleidos-ui-03-keychain-cardputer-en`](svg/03-keychain/kleidos-ui-03-keychain-cardputer-en.svg) | area | Cardputer | Keychain | en | 1 | `5b8adc53bad7` |
| [`kleidos-ui-03-keychain-cardputer-es`](svg/03-keychain/kleidos-ui-03-keychain-cardputer-es.svg) | area | Cardputer | Keychain | es | 1 | `da3290c72410` |
| [`kleidos-ui-03-keychain-cardputer-fr`](svg/03-keychain/kleidos-ui-03-keychain-cardputer-fr.svg) | area | Cardputer | Keychain | fr | 1 | `a82c5463969a` |
| [`kleidos-ui-03-keychain-cardputer-de`](svg/03-keychain/kleidos-ui-03-keychain-cardputer-de.svg) | area | Cardputer | Keychain | de | 1 | `62eb96c73401` |
| [`kleidos-ui-03-keychain-cardputer-it`](svg/03-keychain/kleidos-ui-03-keychain-cardputer-it.svg) | area | Cardputer | Keychain | it | 1 | `6fda1ad32290` |
| [`kleidos-ui-03-keychain-tdeck-en`](svg/03-keychain/kleidos-ui-03-keychain-tdeck-en.svg) | area | T-Deck | Keychain | en | 1 | `022fba76e4d4` |
| [`kleidos-ui-03-keychain-tdeck-es`](svg/03-keychain/kleidos-ui-03-keychain-tdeck-es.svg) | area | T-Deck | Keychain | es | 1 | `10af6373565f` |
| [`kleidos-ui-03-keychain-tdeck-fr`](svg/03-keychain/kleidos-ui-03-keychain-tdeck-fr.svg) | area | T-Deck | Keychain | fr | 1 | `b1510fe7bde0` |
| [`kleidos-ui-03-keychain-tdeck-de`](svg/03-keychain/kleidos-ui-03-keychain-tdeck-de.svg) | area | T-Deck | Keychain | de | 1 | `d8f28141d346` |
| [`kleidos-ui-03-keychain-tdeck-it`](svg/03-keychain/kleidos-ui-03-keychain-tdeck-it.svg) | area | T-Deck | Keychain | it | 1 | `6d39244552cc` |
| [`kleidos-ui-03-keychain-coreink-en`](svg/03-keychain/kleidos-ui-03-keychain-coreink-en.svg) | area | CoreInk | Keychain | en | 1 | `0a98344f80d1` |
| [`kleidos-ui-03-keychain-coreink-es`](svg/03-keychain/kleidos-ui-03-keychain-coreink-es.svg) | area | CoreInk | Keychain | es | 1 | `a4b016d7e22f` |
| [`kleidos-ui-03-keychain-coreink-fr`](svg/03-keychain/kleidos-ui-03-keychain-coreink-fr.svg) | area | CoreInk | Keychain | fr | 1 | `53d47e716527` |
| [`kleidos-ui-03-keychain-coreink-de`](svg/03-keychain/kleidos-ui-03-keychain-coreink-de.svg) | area | CoreInk | Keychain | de | 1 | `b45d79508a32` |
| [`kleidos-ui-03-keychain-coreink-it`](svg/03-keychain/kleidos-ui-03-keychain-coreink-it.svg) | area | CoreInk | Keychain | it | 1 | `870f26df3f71` |
| [`kleidos-ui-06-popups-stick-1-en`](svg/06-popups/kleidos-ui-06-popups-stick-1-en.svg) | area | Sticks | Popups and dialogs | en | 3 | `f525507744b2` |
| [`kleidos-ui-06-popups-stick-1-es`](svg/06-popups/kleidos-ui-06-popups-stick-1-es.svg) | area | Sticks | Popups and dialogs | es | 3 | `04e49cf47513` |
| [`kleidos-ui-06-popups-stick-1-fr`](svg/06-popups/kleidos-ui-06-popups-stick-1-fr.svg) | area | Sticks | Popups and dialogs | fr | 3 | `fd4deb9bb8d6` |
| [`kleidos-ui-06-popups-stick-1-de`](svg/06-popups/kleidos-ui-06-popups-stick-1-de.svg) | area | Sticks | Popups and dialogs | de | 3 | `0d600d593a20` |
| [`kleidos-ui-06-popups-stick-1-it`](svg/06-popups/kleidos-ui-06-popups-stick-1-it.svg) | area | Sticks | Popups and dialogs | it | 3 | `e3c87c06ce79` |
| [`kleidos-ui-06-popups-stick-2-en`](svg/06-popups/kleidos-ui-06-popups-stick-2-en.svg) | area | Sticks | Popups and dialogs | en | 3 | `b2e965afb4f8` |
| [`kleidos-ui-06-popups-stick-2-es`](svg/06-popups/kleidos-ui-06-popups-stick-2-es.svg) | area | Sticks | Popups and dialogs | es | 3 | `d1120902ff72` |
| [`kleidos-ui-06-popups-stick-2-fr`](svg/06-popups/kleidos-ui-06-popups-stick-2-fr.svg) | area | Sticks | Popups and dialogs | fr | 3 | `a790a3e85cf9` |
| [`kleidos-ui-06-popups-stick-2-de`](svg/06-popups/kleidos-ui-06-popups-stick-2-de.svg) | area | Sticks | Popups and dialogs | de | 3 | `f66eb6c69bd9` |
| [`kleidos-ui-06-popups-stick-2-it`](svg/06-popups/kleidos-ui-06-popups-stick-2-it.svg) | area | Sticks | Popups and dialogs | it | 3 | `87d701206595` |
| [`kleidos-ui-06-popups-core-1-en`](svg/06-popups/kleidos-ui-06-popups-core-1-en.svg) | area | Core2 and CoreS3 | Popups and dialogs | en | 3 | `1c10737d89d6` |
| [`kleidos-ui-06-popups-core-1-es`](svg/06-popups/kleidos-ui-06-popups-core-1-es.svg) | area | Core2 and CoreS3 | Popups and dialogs | es | 3 | `b32bcc7ac710` |
| [`kleidos-ui-06-popups-core-1-fr`](svg/06-popups/kleidos-ui-06-popups-core-1-fr.svg) | area | Core2 and CoreS3 | Popups and dialogs | fr | 3 | `992bcb82ab35` |
| [`kleidos-ui-06-popups-core-1-de`](svg/06-popups/kleidos-ui-06-popups-core-1-de.svg) | area | Core2 and CoreS3 | Popups and dialogs | de | 3 | `677d8a666c87` |
| [`kleidos-ui-06-popups-core-1-it`](svg/06-popups/kleidos-ui-06-popups-core-1-it.svg) | area | Core2 and CoreS3 | Popups and dialogs | it | 3 | `b6058edab427` |
| [`kleidos-ui-06-popups-core-2-en`](svg/06-popups/kleidos-ui-06-popups-core-2-en.svg) | area | Core2 and CoreS3 | Popups and dialogs | en | 3 | `bda6d1e52551` |
| [`kleidos-ui-06-popups-core-2-es`](svg/06-popups/kleidos-ui-06-popups-core-2-es.svg) | area | Core2 and CoreS3 | Popups and dialogs | es | 3 | `953fbcc209aa` |
| [`kleidos-ui-06-popups-core-2-fr`](svg/06-popups/kleidos-ui-06-popups-core-2-fr.svg) | area | Core2 and CoreS3 | Popups and dialogs | fr | 3 | `76de161dc01b` |
| [`kleidos-ui-06-popups-core-2-de`](svg/06-popups/kleidos-ui-06-popups-core-2-de.svg) | area | Core2 and CoreS3 | Popups and dialogs | de | 3 | `f535b1ef7618` |
| [`kleidos-ui-06-popups-core-2-it`](svg/06-popups/kleidos-ui-06-popups-core-2-it.svg) | area | Core2 and CoreS3 | Popups and dialogs | it | 3 | `df47dc5ccf4a` |
| [`kleidos-ui-06-popups-cardputer-1-en`](svg/06-popups/kleidos-ui-06-popups-cardputer-1-en.svg) | area | Cardputer | Popups and dialogs | en | 4 | `cc448c22cc8f` |
| [`kleidos-ui-06-popups-cardputer-1-es`](svg/06-popups/kleidos-ui-06-popups-cardputer-1-es.svg) | area | Cardputer | Popups and dialogs | es | 4 | `09ee9ba94a5b` |
| [`kleidos-ui-06-popups-cardputer-1-fr`](svg/06-popups/kleidos-ui-06-popups-cardputer-1-fr.svg) | area | Cardputer | Popups and dialogs | fr | 4 | `becec2b38632` |
| [`kleidos-ui-06-popups-cardputer-1-de`](svg/06-popups/kleidos-ui-06-popups-cardputer-1-de.svg) | area | Cardputer | Popups and dialogs | de | 4 | `199736a05096` |
| [`kleidos-ui-06-popups-cardputer-1-it`](svg/06-popups/kleidos-ui-06-popups-cardputer-1-it.svg) | area | Cardputer | Popups and dialogs | it | 4 | `94b941acd609` |
| [`kleidos-ui-06-popups-cardputer-2-en`](svg/06-popups/kleidos-ui-06-popups-cardputer-2-en.svg) | area | Cardputer | Popups and dialogs | en | 2 | `9359db9fa744` |
| [`kleidos-ui-06-popups-cardputer-2-es`](svg/06-popups/kleidos-ui-06-popups-cardputer-2-es.svg) | area | Cardputer | Popups and dialogs | es | 2 | `15ca1186b8b6` |
| [`kleidos-ui-06-popups-cardputer-2-fr`](svg/06-popups/kleidos-ui-06-popups-cardputer-2-fr.svg) | area | Cardputer | Popups and dialogs | fr | 2 | `04a99e8c3643` |
| [`kleidos-ui-06-popups-cardputer-2-de`](svg/06-popups/kleidos-ui-06-popups-cardputer-2-de.svg) | area | Cardputer | Popups and dialogs | de | 2 | `38a989189a7e` |
| [`kleidos-ui-06-popups-cardputer-2-it`](svg/06-popups/kleidos-ui-06-popups-cardputer-2-it.svg) | area | Cardputer | Popups and dialogs | it | 2 | `d6523fbb6f8d` |
| [`kleidos-ui-06-popups-tdeck-1-en`](svg/06-popups/kleidos-ui-06-popups-tdeck-1-en.svg) | area | T-Deck | Popups and dialogs | en | 3 | `d4db1b38935f` |
| [`kleidos-ui-06-popups-tdeck-1-es`](svg/06-popups/kleidos-ui-06-popups-tdeck-1-es.svg) | area | T-Deck | Popups and dialogs | es | 3 | `d0d16a86c9c7` |
| [`kleidos-ui-06-popups-tdeck-1-fr`](svg/06-popups/kleidos-ui-06-popups-tdeck-1-fr.svg) | area | T-Deck | Popups and dialogs | fr | 3 | `879b8cc8bb67` |
| [`kleidos-ui-06-popups-tdeck-1-de`](svg/06-popups/kleidos-ui-06-popups-tdeck-1-de.svg) | area | T-Deck | Popups and dialogs | de | 3 | `74bdcf0a5c3b` |
| [`kleidos-ui-06-popups-tdeck-1-it`](svg/06-popups/kleidos-ui-06-popups-tdeck-1-it.svg) | area | T-Deck | Popups and dialogs | it | 3 | `fa3c7a4e42ec` |
| [`kleidos-ui-06-popups-tdeck-2-en`](svg/06-popups/kleidos-ui-06-popups-tdeck-2-en.svg) | area | T-Deck | Popups and dialogs | en | 3 | `1c54ce75a901` |
| [`kleidos-ui-06-popups-tdeck-2-es`](svg/06-popups/kleidos-ui-06-popups-tdeck-2-es.svg) | area | T-Deck | Popups and dialogs | es | 3 | `63ae9c78a23c` |
| [`kleidos-ui-06-popups-tdeck-2-fr`](svg/06-popups/kleidos-ui-06-popups-tdeck-2-fr.svg) | area | T-Deck | Popups and dialogs | fr | 3 | `17e56e07228a` |
| [`kleidos-ui-06-popups-tdeck-2-de`](svg/06-popups/kleidos-ui-06-popups-tdeck-2-de.svg) | area | T-Deck | Popups and dialogs | de | 3 | `8bfe63009a58` |
| [`kleidos-ui-06-popups-tdeck-2-it`](svg/06-popups/kleidos-ui-06-popups-tdeck-2-it.svg) | area | T-Deck | Popups and dialogs | it | 3 | `1d100c680969` |
| [`kleidos-ui-06-popups-coreink-1-en`](svg/06-popups/kleidos-ui-06-popups-coreink-1-en.svg) | area | CoreInk | Popups and dialogs | en | 3 | `5d570fda4ad4` |
| [`kleidos-ui-06-popups-coreink-1-es`](svg/06-popups/kleidos-ui-06-popups-coreink-1-es.svg) | area | CoreInk | Popups and dialogs | es | 3 | `8378daea3f82` |
| [`kleidos-ui-06-popups-coreink-1-fr`](svg/06-popups/kleidos-ui-06-popups-coreink-1-fr.svg) | area | CoreInk | Popups and dialogs | fr | 3 | `be2fe54a0e5c` |
| [`kleidos-ui-06-popups-coreink-1-de`](svg/06-popups/kleidos-ui-06-popups-coreink-1-de.svg) | area | CoreInk | Popups and dialogs | de | 3 | `c9c610bc5fe4` |
| [`kleidos-ui-06-popups-coreink-1-it`](svg/06-popups/kleidos-ui-06-popups-coreink-1-it.svg) | area | CoreInk | Popups and dialogs | it | 3 | `2d662ba08257` |
| [`kleidos-ui-06-popups-coreink-2-en`](svg/06-popups/kleidos-ui-06-popups-coreink-2-en.svg) | area | CoreInk | Popups and dialogs | en | 3 | `a323ddcc6688` |
| [`kleidos-ui-06-popups-coreink-2-es`](svg/06-popups/kleidos-ui-06-popups-coreink-2-es.svg) | area | CoreInk | Popups and dialogs | es | 3 | `f5faf186394e` |
| [`kleidos-ui-06-popups-coreink-2-fr`](svg/06-popups/kleidos-ui-06-popups-coreink-2-fr.svg) | area | CoreInk | Popups and dialogs | fr | 3 | `227fc2728b56` |
| [`kleidos-ui-06-popups-coreink-2-de`](svg/06-popups/kleidos-ui-06-popups-coreink-2-de.svg) | area | CoreInk | Popups and dialogs | de | 3 | `3fd94043d9ee` |
| [`kleidos-ui-06-popups-coreink-2-it`](svg/06-popups/kleidos-ui-06-popups-coreink-2-it.svg) | area | CoreInk | Popups and dialogs | it | 3 | `1dcdc81335bc` |
| [`kleidos-ui-fleet-00-foundations-brand-en`](svg/fleet/kleidos-ui-fleet-00-foundations-brand-en.svg) | fleet | all five | Foundations | en | 5 | `601a917ba2b7` |
| [`kleidos-ui-fleet-00-foundations-brand-es`](svg/fleet/kleidos-ui-fleet-00-foundations-brand-es.svg) | fleet | all five | Foundations | es | 5 | `a951f17891c9` |
| [`kleidos-ui-fleet-00-foundations-brand-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-brand-fr.svg) | fleet | all five | Foundations | fr | 5 | `414473c6b394` |
| [`kleidos-ui-fleet-00-foundations-brand-de`](svg/fleet/kleidos-ui-fleet-00-foundations-brand-de.svg) | fleet | all five | Foundations | de | 5 | `08a8dfe2da03` |
| [`kleidos-ui-fleet-00-foundations-brand-it`](svg/fleet/kleidos-ui-fleet-00-foundations-brand-it.svg) | fleet | all five | Foundations | it | 5 | `4c617923bde2` |
| [`kleidos-ui-fleet-00-foundations-header-en`](svg/fleet/kleidos-ui-fleet-00-foundations-header-en.svg) | fleet | all five | Foundations | en | 5 | `c9eb1331d105` |
| [`kleidos-ui-fleet-00-foundations-header-es`](svg/fleet/kleidos-ui-fleet-00-foundations-header-es.svg) | fleet | all five | Foundations | es | 5 | `81e8a9ef7972` |
| [`kleidos-ui-fleet-00-foundations-header-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-header-fr.svg) | fleet | all five | Foundations | fr | 5 | `c734f4f8b422` |
| [`kleidos-ui-fleet-00-foundations-header-de`](svg/fleet/kleidos-ui-fleet-00-foundations-header-de.svg) | fleet | all five | Foundations | de | 5 | `050055b2a319` |
| [`kleidos-ui-fleet-00-foundations-header-it`](svg/fleet/kleidos-ui-fleet-00-foundations-header-it.svg) | fleet | all five | Foundations | it | 5 | `a149a7a4f4d4` |
| [`kleidos-ui-fleet-00-foundations-action-bar-en`](svg/fleet/kleidos-ui-fleet-00-foundations-action-bar-en.svg) | fleet | all five | Foundations | en | 5 | `7ad021dbd4e5` |
| [`kleidos-ui-fleet-00-foundations-action-bar-es`](svg/fleet/kleidos-ui-fleet-00-foundations-action-bar-es.svg) | fleet | all five | Foundations | es | 5 | `8884d8b8d04b` |
| [`kleidos-ui-fleet-00-foundations-action-bar-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-action-bar-fr.svg) | fleet | all five | Foundations | fr | 5 | `cf3672f431c4` |
| [`kleidos-ui-fleet-00-foundations-action-bar-de`](svg/fleet/kleidos-ui-fleet-00-foundations-action-bar-de.svg) | fleet | all five | Foundations | de | 5 | `d034aa6470c5` |
| [`kleidos-ui-fleet-00-foundations-action-bar-it`](svg/fleet/kleidos-ui-fleet-00-foundations-action-bar-it.svg) | fleet | all five | Foundations | it | 5 | `365ff5668dbe` |
| [`kleidos-ui-fleet-00-foundations-tab-bar-en`](svg/fleet/kleidos-ui-fleet-00-foundations-tab-bar-en.svg) | fleet | all five | Foundations | en | 5 | `2eb716a72d4b` |
| [`kleidos-ui-fleet-00-foundations-tab-bar-es`](svg/fleet/kleidos-ui-fleet-00-foundations-tab-bar-es.svg) | fleet | all five | Foundations | es | 5 | `91b37325e591` |
| [`kleidos-ui-fleet-00-foundations-tab-bar-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-tab-bar-fr.svg) | fleet | all five | Foundations | fr | 5 | `5a179431baaf` |
| [`kleidos-ui-fleet-00-foundations-tab-bar-de`](svg/fleet/kleidos-ui-fleet-00-foundations-tab-bar-de.svg) | fleet | all five | Foundations | de | 5 | `c666b3e7ddb7` |
| [`kleidos-ui-fleet-00-foundations-tab-bar-it`](svg/fleet/kleidos-ui-fleet-00-foundations-tab-bar-it.svg) | fleet | all five | Foundations | it | 5 | `a433f79a5250` |
| [`kleidos-ui-fleet-00-foundations-icons-en`](svg/fleet/kleidos-ui-fleet-00-foundations-icons-en.svg) | fleet | all five | Foundations | en | 5 | `fc9b60071780` |
| [`kleidos-ui-fleet-00-foundations-icons-es`](svg/fleet/kleidos-ui-fleet-00-foundations-icons-es.svg) | fleet | all five | Foundations | es | 5 | `8694981d77a3` |
| [`kleidos-ui-fleet-00-foundations-icons-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-icons-fr.svg) | fleet | all five | Foundations | fr | 5 | `3c222ca53d07` |
| [`kleidos-ui-fleet-00-foundations-icons-de`](svg/fleet/kleidos-ui-fleet-00-foundations-icons-de.svg) | fleet | all five | Foundations | de | 5 | `71b3545c6c92` |
| [`kleidos-ui-fleet-00-foundations-icons-it`](svg/fleet/kleidos-ui-fleet-00-foundations-icons-it.svg) | fleet | all five | Foundations | it | 5 | `86364b2ec97d` |
| [`kleidos-ui-fleet-00-foundations-status-chips-en`](svg/fleet/kleidos-ui-fleet-00-foundations-status-chips-en.svg) | fleet | all five | Foundations | en | 5 | `f35074d3b058` |
| [`kleidos-ui-fleet-00-foundations-status-chips-es`](svg/fleet/kleidos-ui-fleet-00-foundations-status-chips-es.svg) | fleet | all five | Foundations | es | 5 | `3ad8afc8b5a3` |
| [`kleidos-ui-fleet-00-foundations-status-chips-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-status-chips-fr.svg) | fleet | all five | Foundations | fr | 5 | `90a2c90a5dd1` |
| [`kleidos-ui-fleet-00-foundations-status-chips-de`](svg/fleet/kleidos-ui-fleet-00-foundations-status-chips-de.svg) | fleet | all five | Foundations | de | 5 | `c9d8a150b0b8` |
| [`kleidos-ui-fleet-00-foundations-status-chips-it`](svg/fleet/kleidos-ui-fleet-00-foundations-status-chips-it.svg) | fleet | all five | Foundations | it | 5 | `f686bed15a9c` |
| [`kleidos-ui-fleet-00-foundations-pin-dial-en`](svg/fleet/kleidos-ui-fleet-00-foundations-pin-dial-en.svg) | fleet | all five | Foundations | en | 5 | `d36e3c657f2e` |
| [`kleidos-ui-fleet-00-foundations-pin-dial-es`](svg/fleet/kleidos-ui-fleet-00-foundations-pin-dial-es.svg) | fleet | all five | Foundations | es | 5 | `e671a2415693` |
| [`kleidos-ui-fleet-00-foundations-pin-dial-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-pin-dial-fr.svg) | fleet | all five | Foundations | fr | 5 | `4e06c7b74bab` |
| [`kleidos-ui-fleet-00-foundations-pin-dial-de`](svg/fleet/kleidos-ui-fleet-00-foundations-pin-dial-de.svg) | fleet | all five | Foundations | de | 5 | `3df4d2bd1b7c` |
| [`kleidos-ui-fleet-00-foundations-pin-dial-it`](svg/fleet/kleidos-ui-fleet-00-foundations-pin-dial-it.svg) | fleet | all five | Foundations | it | 5 | `c3f578a5f2d9` |
| [`kleidos-ui-fleet-00-foundations-typography-en`](svg/fleet/kleidos-ui-fleet-00-foundations-typography-en.svg) | fleet | all five | Foundations | en | 5 | `1b15512ab2c1` |
| [`kleidos-ui-fleet-00-foundations-typography-es`](svg/fleet/kleidos-ui-fleet-00-foundations-typography-es.svg) | fleet | all five | Foundations | es | 5 | `b6adc0555e9e` |
| [`kleidos-ui-fleet-00-foundations-typography-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-typography-fr.svg) | fleet | all five | Foundations | fr | 5 | `ef9ef660d7f5` |
| [`kleidos-ui-fleet-00-foundations-typography-de`](svg/fleet/kleidos-ui-fleet-00-foundations-typography-de.svg) | fleet | all five | Foundations | de | 5 | `f40cee7c1e15` |
| [`kleidos-ui-fleet-00-foundations-typography-it`](svg/fleet/kleidos-ui-fleet-00-foundations-typography-it.svg) | fleet | all five | Foundations | it | 5 | `c14546d731ec` |
| [`kleidos-ui-fleet-03-keychain-en`](svg/fleet/kleidos-ui-fleet-03-keychain-en.svg) | fleet | all five | Keychain | en | 5 | `bbd771b6232c` |
| [`kleidos-ui-fleet-03-keychain-es`](svg/fleet/kleidos-ui-fleet-03-keychain-es.svg) | fleet | all five | Keychain | es | 5 | `cabf0b3593d3` |
| [`kleidos-ui-fleet-03-keychain-fr`](svg/fleet/kleidos-ui-fleet-03-keychain-fr.svg) | fleet | all five | Keychain | fr | 5 | `d6a2338f9366` |
| [`kleidos-ui-fleet-03-keychain-de`](svg/fleet/kleidos-ui-fleet-03-keychain-de.svg) | fleet | all five | Keychain | de | 5 | `239e3ef9c422` |
| [`kleidos-ui-fleet-03-keychain-it`](svg/fleet/kleidos-ui-fleet-03-keychain-it.svg) | fleet | all five | Keychain | it | 5 | `eae5056cf1c5` |
| [`kleidos-ui-fleet-06-popups-decision-en`](svg/fleet/kleidos-ui-fleet-06-popups-decision-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `449d3d57c3c6` |
| [`kleidos-ui-fleet-06-popups-decision-es`](svg/fleet/kleidos-ui-fleet-06-popups-decision-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `ec97584b9364` |
| [`kleidos-ui-fleet-06-popups-decision-fr`](svg/fleet/kleidos-ui-fleet-06-popups-decision-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `723c0cc45b94` |
| [`kleidos-ui-fleet-06-popups-decision-de`](svg/fleet/kleidos-ui-fleet-06-popups-decision-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `4474cd2bac57` |
| [`kleidos-ui-fleet-06-popups-decision-it`](svg/fleet/kleidos-ui-fleet-06-popups-decision-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `e057f1fcd124` |
| [`kleidos-ui-fleet-06-popups-decision-hold-en`](svg/fleet/kleidos-ui-fleet-06-popups-decision-hold-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `fe39136e47b5` |
| [`kleidos-ui-fleet-06-popups-decision-hold-es`](svg/fleet/kleidos-ui-fleet-06-popups-decision-hold-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `cac7f072c947` |
| [`kleidos-ui-fleet-06-popups-decision-hold-fr`](svg/fleet/kleidos-ui-fleet-06-popups-decision-hold-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `430c452156cd` |
| [`kleidos-ui-fleet-06-popups-decision-hold-de`](svg/fleet/kleidos-ui-fleet-06-popups-decision-hold-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `c0f64b4db2cb` |
| [`kleidos-ui-fleet-06-popups-decision-hold-it`](svg/fleet/kleidos-ui-fleet-06-popups-decision-hold-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `35b5c054a0a7` |
| [`kleidos-ui-fleet-06-popups-acknowledge-en`](svg/fleet/kleidos-ui-fleet-06-popups-acknowledge-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `78aa356476fe` |
| [`kleidos-ui-fleet-06-popups-acknowledge-es`](svg/fleet/kleidos-ui-fleet-06-popups-acknowledge-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `d07f82a76163` |
| [`kleidos-ui-fleet-06-popups-acknowledge-fr`](svg/fleet/kleidos-ui-fleet-06-popups-acknowledge-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `1488445fcfa6` |
| [`kleidos-ui-fleet-06-popups-acknowledge-de`](svg/fleet/kleidos-ui-fleet-06-popups-acknowledge-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `31b8f0da685d` |
| [`kleidos-ui-fleet-06-popups-acknowledge-it`](svg/fleet/kleidos-ui-fleet-06-popups-acknowledge-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `0d66a267b33c` |
| [`kleidos-ui-fleet-06-popups-notice-en`](svg/fleet/kleidos-ui-fleet-06-popups-notice-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `d8c3e1a71560` |
| [`kleidos-ui-fleet-06-popups-notice-es`](svg/fleet/kleidos-ui-fleet-06-popups-notice-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `8d27911ac37f` |
| [`kleidos-ui-fleet-06-popups-notice-fr`](svg/fleet/kleidos-ui-fleet-06-popups-notice-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `e7109522675c` |
| [`kleidos-ui-fleet-06-popups-notice-de`](svg/fleet/kleidos-ui-fleet-06-popups-notice-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `9794f2c60594` |
| [`kleidos-ui-fleet-06-popups-notice-it`](svg/fleet/kleidos-ui-fleet-06-popups-notice-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `2d50e4db9f0f` |
| [`kleidos-ui-fleet-06-popups-toast-en`](svg/fleet/kleidos-ui-fleet-06-popups-toast-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `8ab0b6f86cc0` |
| [`kleidos-ui-fleet-06-popups-toast-es`](svg/fleet/kleidos-ui-fleet-06-popups-toast-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `03e3572b5828` |
| [`kleidos-ui-fleet-06-popups-toast-fr`](svg/fleet/kleidos-ui-fleet-06-popups-toast-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `f9d33fd6c30a` |
| [`kleidos-ui-fleet-06-popups-toast-de`](svg/fleet/kleidos-ui-fleet-06-popups-toast-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `6e5363c17f74` |
| [`kleidos-ui-fleet-06-popups-toast-it`](svg/fleet/kleidos-ui-fleet-06-popups-toast-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `37057cfa10f8` |
| [`kleidos-ui-fleet-06-popups-progress-en`](svg/fleet/kleidos-ui-fleet-06-popups-progress-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `6c03e88dff98` |
| [`kleidos-ui-fleet-06-popups-progress-es`](svg/fleet/kleidos-ui-fleet-06-popups-progress-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `d0a56ef809b2` |
| [`kleidos-ui-fleet-06-popups-progress-fr`](svg/fleet/kleidos-ui-fleet-06-popups-progress-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `e7dab77a0277` |
| [`kleidos-ui-fleet-06-popups-progress-de`](svg/fleet/kleidos-ui-fleet-06-popups-progress-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `2f13063def79` |
| [`kleidos-ui-fleet-06-popups-progress-it`](svg/fleet/kleidos-ui-fleet-06-popups-progress-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `971662f07636` |

<!-- END GENERATED: index -->
