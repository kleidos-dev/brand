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
| [`kleidos-ui-cover-stick-en`](svg/covers/kleidos-ui-cover-stick-en.svg) | cover | Sticks | all ten | en | 0 | `eefc88d1979e` |
| [`kleidos-ui-cover-stick-es`](svg/covers/kleidos-ui-cover-stick-es.svg) | cover | Sticks | all ten | es | 0 | `eb65f646493a` |
| [`kleidos-ui-cover-stick-fr`](svg/covers/kleidos-ui-cover-stick-fr.svg) | cover | Sticks | all ten | fr | 0 | `67a04c82687f` |
| [`kleidos-ui-cover-stick-de`](svg/covers/kleidos-ui-cover-stick-de.svg) | cover | Sticks | all ten | de | 0 | `c0effcd443f2` |
| [`kleidos-ui-cover-stick-it`](svg/covers/kleidos-ui-cover-stick-it.svg) | cover | Sticks | all ten | it | 0 | `f4c972f2059b` |
| [`kleidos-ui-cover-core-en`](svg/covers/kleidos-ui-cover-core-en.svg) | cover | Core2 and CoreS3 | all ten | en | 0 | `746d54d9df59` |
| [`kleidos-ui-cover-core-es`](svg/covers/kleidos-ui-cover-core-es.svg) | cover | Core2 and CoreS3 | all ten | es | 0 | `b7defd6162b4` |
| [`kleidos-ui-cover-core-fr`](svg/covers/kleidos-ui-cover-core-fr.svg) | cover | Core2 and CoreS3 | all ten | fr | 0 | `57f429a2b34c` |
| [`kleidos-ui-cover-core-de`](svg/covers/kleidos-ui-cover-core-de.svg) | cover | Core2 and CoreS3 | all ten | de | 0 | `c5ca636c06f6` |
| [`kleidos-ui-cover-core-it`](svg/covers/kleidos-ui-cover-core-it.svg) | cover | Core2 and CoreS3 | all ten | it | 0 | `71111344fd19` |
| [`kleidos-ui-cover-cardputer-en`](svg/covers/kleidos-ui-cover-cardputer-en.svg) | cover | Cardputer | all ten | en | 0 | `38a033f06c38` |
| [`kleidos-ui-cover-cardputer-es`](svg/covers/kleidos-ui-cover-cardputer-es.svg) | cover | Cardputer | all ten | es | 0 | `f863e0d9ade7` |
| [`kleidos-ui-cover-cardputer-fr`](svg/covers/kleidos-ui-cover-cardputer-fr.svg) | cover | Cardputer | all ten | fr | 0 | `42e63c7172f2` |
| [`kleidos-ui-cover-cardputer-de`](svg/covers/kleidos-ui-cover-cardputer-de.svg) | cover | Cardputer | all ten | de | 0 | `024e3aaea923` |
| [`kleidos-ui-cover-cardputer-it`](svg/covers/kleidos-ui-cover-cardputer-it.svg) | cover | Cardputer | all ten | it | 0 | `313720b96122` |
| [`kleidos-ui-cover-tdeck-en`](svg/covers/kleidos-ui-cover-tdeck-en.svg) | cover | T-Deck | all ten | en | 0 | `64969d0bee4b` |
| [`kleidos-ui-cover-tdeck-es`](svg/covers/kleidos-ui-cover-tdeck-es.svg) | cover | T-Deck | all ten | es | 0 | `715111fef7ac` |
| [`kleidos-ui-cover-tdeck-fr`](svg/covers/kleidos-ui-cover-tdeck-fr.svg) | cover | T-Deck | all ten | fr | 0 | `5f8434d183ec` |
| [`kleidos-ui-cover-tdeck-de`](svg/covers/kleidos-ui-cover-tdeck-de.svg) | cover | T-Deck | all ten | de | 0 | `be11bc9a3a74` |
| [`kleidos-ui-cover-tdeck-it`](svg/covers/kleidos-ui-cover-tdeck-it.svg) | cover | T-Deck | all ten | it | 0 | `a681354afc00` |
| [`kleidos-ui-cover-coreink-en`](svg/covers/kleidos-ui-cover-coreink-en.svg) | cover | CoreInk | all ten | en | 0 | `2e58830403e0` |
| [`kleidos-ui-cover-coreink-es`](svg/covers/kleidos-ui-cover-coreink-es.svg) | cover | CoreInk | all ten | es | 0 | `2c83f724d4ac` |
| [`kleidos-ui-cover-coreink-fr`](svg/covers/kleidos-ui-cover-coreink-fr.svg) | cover | CoreInk | all ten | fr | 0 | `765ac23e16fe` |
| [`kleidos-ui-cover-coreink-de`](svg/covers/kleidos-ui-cover-coreink-de.svg) | cover | CoreInk | all ten | de | 0 | `a370fd7dc394` |
| [`kleidos-ui-cover-coreink-it`](svg/covers/kleidos-ui-cover-coreink-it.svg) | cover | CoreInk | all ten | it | 0 | `9418dccb2ced` |
| [`kleidos-ui-00-foundations-stick-1-en`](svg/00-foundations/kleidos-ui-00-foundations-stick-1-en.svg) | area | Sticks | Foundations | en | 3 | `b03b47409fd6` |
| [`kleidos-ui-00-foundations-stick-1-es`](svg/00-foundations/kleidos-ui-00-foundations-stick-1-es.svg) | area | Sticks | Foundations | es | 3 | `2dd7167c1b46` |
| [`kleidos-ui-00-foundations-stick-1-fr`](svg/00-foundations/kleidos-ui-00-foundations-stick-1-fr.svg) | area | Sticks | Foundations | fr | 3 | `c5f785992b1c` |
| [`kleidos-ui-00-foundations-stick-1-de`](svg/00-foundations/kleidos-ui-00-foundations-stick-1-de.svg) | area | Sticks | Foundations | de | 3 | `6c28501599d8` |
| [`kleidos-ui-00-foundations-stick-1-it`](svg/00-foundations/kleidos-ui-00-foundations-stick-1-it.svg) | area | Sticks | Foundations | it | 3 | `4060e3c381c4` |
| [`kleidos-ui-00-foundations-stick-2-en`](svg/00-foundations/kleidos-ui-00-foundations-stick-2-en.svg) | area | Sticks | Foundations | en | 3 | `11793deb72e5` |
| [`kleidos-ui-00-foundations-stick-2-es`](svg/00-foundations/kleidos-ui-00-foundations-stick-2-es.svg) | area | Sticks | Foundations | es | 3 | `64610f44389b` |
| [`kleidos-ui-00-foundations-stick-2-fr`](svg/00-foundations/kleidos-ui-00-foundations-stick-2-fr.svg) | area | Sticks | Foundations | fr | 3 | `add21e5a02e4` |
| [`kleidos-ui-00-foundations-stick-2-de`](svg/00-foundations/kleidos-ui-00-foundations-stick-2-de.svg) | area | Sticks | Foundations | de | 3 | `b0fdd19da0e6` |
| [`kleidos-ui-00-foundations-stick-2-it`](svg/00-foundations/kleidos-ui-00-foundations-stick-2-it.svg) | area | Sticks | Foundations | it | 3 | `885eea24dec0` |
| [`kleidos-ui-00-foundations-stick-3-en`](svg/00-foundations/kleidos-ui-00-foundations-stick-3-en.svg) | area | Sticks | Foundations | en | 2 | `2b4992dbd682` |
| [`kleidos-ui-00-foundations-stick-3-es`](svg/00-foundations/kleidos-ui-00-foundations-stick-3-es.svg) | area | Sticks | Foundations | es | 2 | `660257e82859` |
| [`kleidos-ui-00-foundations-stick-3-fr`](svg/00-foundations/kleidos-ui-00-foundations-stick-3-fr.svg) | area | Sticks | Foundations | fr | 2 | `8032ad3105dc` |
| [`kleidos-ui-00-foundations-stick-3-de`](svg/00-foundations/kleidos-ui-00-foundations-stick-3-de.svg) | area | Sticks | Foundations | de | 2 | `8e8a8b964f4f` |
| [`kleidos-ui-00-foundations-stick-3-it`](svg/00-foundations/kleidos-ui-00-foundations-stick-3-it.svg) | area | Sticks | Foundations | it | 2 | `d205d2ff9dd0` |
| [`kleidos-ui-00-foundations-core-1-en`](svg/00-foundations/kleidos-ui-00-foundations-core-1-en.svg) | area | Core2 and CoreS3 | Foundations | en | 3 | `39b3f6e7cc3a` |
| [`kleidos-ui-00-foundations-core-1-es`](svg/00-foundations/kleidos-ui-00-foundations-core-1-es.svg) | area | Core2 and CoreS3 | Foundations | es | 3 | `573585bc3f65` |
| [`kleidos-ui-00-foundations-core-1-fr`](svg/00-foundations/kleidos-ui-00-foundations-core-1-fr.svg) | area | Core2 and CoreS3 | Foundations | fr | 3 | `5231357c0182` |
| [`kleidos-ui-00-foundations-core-1-de`](svg/00-foundations/kleidos-ui-00-foundations-core-1-de.svg) | area | Core2 and CoreS3 | Foundations | de | 3 | `aae2a642ce5e` |
| [`kleidos-ui-00-foundations-core-1-it`](svg/00-foundations/kleidos-ui-00-foundations-core-1-it.svg) | area | Core2 and CoreS3 | Foundations | it | 3 | `d1c0a6f319d4` |
| [`kleidos-ui-00-foundations-core-2-en`](svg/00-foundations/kleidos-ui-00-foundations-core-2-en.svg) | area | Core2 and CoreS3 | Foundations | en | 3 | `4963f270f52a` |
| [`kleidos-ui-00-foundations-core-2-es`](svg/00-foundations/kleidos-ui-00-foundations-core-2-es.svg) | area | Core2 and CoreS3 | Foundations | es | 3 | `a1f1c1100ab7` |
| [`kleidos-ui-00-foundations-core-2-fr`](svg/00-foundations/kleidos-ui-00-foundations-core-2-fr.svg) | area | Core2 and CoreS3 | Foundations | fr | 3 | `37cff9e0116c` |
| [`kleidos-ui-00-foundations-core-2-de`](svg/00-foundations/kleidos-ui-00-foundations-core-2-de.svg) | area | Core2 and CoreS3 | Foundations | de | 3 | `f15062decfec` |
| [`kleidos-ui-00-foundations-core-2-it`](svg/00-foundations/kleidos-ui-00-foundations-core-2-it.svg) | area | Core2 and CoreS3 | Foundations | it | 3 | `a02ae7c88a9c` |
| [`kleidos-ui-00-foundations-core-3-en`](svg/00-foundations/kleidos-ui-00-foundations-core-3-en.svg) | area | Core2 and CoreS3 | Foundations | en | 2 | `8b2d9e6dcca8` |
| [`kleidos-ui-00-foundations-core-3-es`](svg/00-foundations/kleidos-ui-00-foundations-core-3-es.svg) | area | Core2 and CoreS3 | Foundations | es | 2 | `72acd206b1c3` |
| [`kleidos-ui-00-foundations-core-3-fr`](svg/00-foundations/kleidos-ui-00-foundations-core-3-fr.svg) | area | Core2 and CoreS3 | Foundations | fr | 2 | `debe55fc21bd` |
| [`kleidos-ui-00-foundations-core-3-de`](svg/00-foundations/kleidos-ui-00-foundations-core-3-de.svg) | area | Core2 and CoreS3 | Foundations | de | 2 | `3e278d432e0d` |
| [`kleidos-ui-00-foundations-core-3-it`](svg/00-foundations/kleidos-ui-00-foundations-core-3-it.svg) | area | Core2 and CoreS3 | Foundations | it | 2 | `7a947eef45f3` |
| [`kleidos-ui-00-foundations-cardputer-1-en`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-1-en.svg) | area | Cardputer | Foundations | en | 4 | `f724b513add0` |
| [`kleidos-ui-00-foundations-cardputer-1-es`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-1-es.svg) | area | Cardputer | Foundations | es | 4 | `73d73d151022` |
| [`kleidos-ui-00-foundations-cardputer-1-fr`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-1-fr.svg) | area | Cardputer | Foundations | fr | 4 | `1407546db69e` |
| [`kleidos-ui-00-foundations-cardputer-1-de`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-1-de.svg) | area | Cardputer | Foundations | de | 4 | `296023f2427c` |
| [`kleidos-ui-00-foundations-cardputer-1-it`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-1-it.svg) | area | Cardputer | Foundations | it | 4 | `5ba05cac91f4` |
| [`kleidos-ui-00-foundations-cardputer-2-en`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-2-en.svg) | area | Cardputer | Foundations | en | 4 | `bf307c45b839` |
| [`kleidos-ui-00-foundations-cardputer-2-es`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-2-es.svg) | area | Cardputer | Foundations | es | 4 | `4290c1e5fb51` |
| [`kleidos-ui-00-foundations-cardputer-2-fr`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-2-fr.svg) | area | Cardputer | Foundations | fr | 4 | `442397aa364d` |
| [`kleidos-ui-00-foundations-cardputer-2-de`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-2-de.svg) | area | Cardputer | Foundations | de | 4 | `b57aaa61c087` |
| [`kleidos-ui-00-foundations-cardputer-2-it`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-2-it.svg) | area | Cardputer | Foundations | it | 4 | `e0286e8245ec` |
| [`kleidos-ui-00-foundations-tdeck-1-en`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-1-en.svg) | area | T-Deck | Foundations | en | 3 | `ff12f955a94e` |
| [`kleidos-ui-00-foundations-tdeck-1-es`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-1-es.svg) | area | T-Deck | Foundations | es | 3 | `1f45a110f1dc` |
| [`kleidos-ui-00-foundations-tdeck-1-fr`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-1-fr.svg) | area | T-Deck | Foundations | fr | 3 | `5269bb2e487c` |
| [`kleidos-ui-00-foundations-tdeck-1-de`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-1-de.svg) | area | T-Deck | Foundations | de | 3 | `5af55bcf9ac3` |
| [`kleidos-ui-00-foundations-tdeck-1-it`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-1-it.svg) | area | T-Deck | Foundations | it | 3 | `955929ef6838` |
| [`kleidos-ui-00-foundations-tdeck-2-en`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-2-en.svg) | area | T-Deck | Foundations | en | 3 | `e5695f88b724` |
| [`kleidos-ui-00-foundations-tdeck-2-es`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-2-es.svg) | area | T-Deck | Foundations | es | 3 | `d7f3714f036a` |
| [`kleidos-ui-00-foundations-tdeck-2-fr`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-2-fr.svg) | area | T-Deck | Foundations | fr | 3 | `57ffd913faec` |
| [`kleidos-ui-00-foundations-tdeck-2-de`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-2-de.svg) | area | T-Deck | Foundations | de | 3 | `58813f1d209f` |
| [`kleidos-ui-00-foundations-tdeck-2-it`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-2-it.svg) | area | T-Deck | Foundations | it | 3 | `10db6ef05623` |
| [`kleidos-ui-00-foundations-tdeck-3-en`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-3-en.svg) | area | T-Deck | Foundations | en | 2 | `b6727b239af9` |
| [`kleidos-ui-00-foundations-tdeck-3-es`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-3-es.svg) | area | T-Deck | Foundations | es | 2 | `79acb27ad572` |
| [`kleidos-ui-00-foundations-tdeck-3-fr`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-3-fr.svg) | area | T-Deck | Foundations | fr | 2 | `101ac42530d6` |
| [`kleidos-ui-00-foundations-tdeck-3-de`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-3-de.svg) | area | T-Deck | Foundations | de | 2 | `1ae00c826870` |
| [`kleidos-ui-00-foundations-tdeck-3-it`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-3-it.svg) | area | T-Deck | Foundations | it | 2 | `b1468610b992` |
| [`kleidos-ui-00-foundations-coreink-1-en`](svg/00-foundations/kleidos-ui-00-foundations-coreink-1-en.svg) | area | CoreInk | Foundations | en | 5 | `e40699e2b01b` |
| [`kleidos-ui-00-foundations-coreink-1-es`](svg/00-foundations/kleidos-ui-00-foundations-coreink-1-es.svg) | area | CoreInk | Foundations | es | 5 | `f616a8d0ad30` |
| [`kleidos-ui-00-foundations-coreink-1-fr`](svg/00-foundations/kleidos-ui-00-foundations-coreink-1-fr.svg) | area | CoreInk | Foundations | fr | 5 | `9ac3b81ef63b` |
| [`kleidos-ui-00-foundations-coreink-1-de`](svg/00-foundations/kleidos-ui-00-foundations-coreink-1-de.svg) | area | CoreInk | Foundations | de | 5 | `ea13ce107054` |
| [`kleidos-ui-00-foundations-coreink-1-it`](svg/00-foundations/kleidos-ui-00-foundations-coreink-1-it.svg) | area | CoreInk | Foundations | it | 5 | `ee59f3371851` |
| [`kleidos-ui-00-foundations-coreink-2-en`](svg/00-foundations/kleidos-ui-00-foundations-coreink-2-en.svg) | area | CoreInk | Foundations | en | 3 | `fadccfc19b9b` |
| [`kleidos-ui-00-foundations-coreink-2-es`](svg/00-foundations/kleidos-ui-00-foundations-coreink-2-es.svg) | area | CoreInk | Foundations | es | 3 | `a8fd67a05bc9` |
| [`kleidos-ui-00-foundations-coreink-2-fr`](svg/00-foundations/kleidos-ui-00-foundations-coreink-2-fr.svg) | area | CoreInk | Foundations | fr | 3 | `e97ee6618916` |
| [`kleidos-ui-00-foundations-coreink-2-de`](svg/00-foundations/kleidos-ui-00-foundations-coreink-2-de.svg) | area | CoreInk | Foundations | de | 3 | `2d8d1ba5a5e1` |
| [`kleidos-ui-00-foundations-coreink-2-it`](svg/00-foundations/kleidos-ui-00-foundations-coreink-2-it.svg) | area | CoreInk | Foundations | it | 3 | `c06867cd001c` |
| [`kleidos-ui-01-lock-stick-en`](svg/01-lock/kleidos-ui-01-lock-stick-en.svg) | area | Sticks | Lock | en | 3 | `6e9c43e318ea` |
| [`kleidos-ui-01-lock-stick-es`](svg/01-lock/kleidos-ui-01-lock-stick-es.svg) | area | Sticks | Lock | es | 3 | `21cfec13a119` |
| [`kleidos-ui-01-lock-stick-fr`](svg/01-lock/kleidos-ui-01-lock-stick-fr.svg) | area | Sticks | Lock | fr | 3 | `be04204f4f13` |
| [`kleidos-ui-01-lock-stick-de`](svg/01-lock/kleidos-ui-01-lock-stick-de.svg) | area | Sticks | Lock | de | 3 | `c342d6d3fbb5` |
| [`kleidos-ui-01-lock-stick-it`](svg/01-lock/kleidos-ui-01-lock-stick-it.svg) | area | Sticks | Lock | it | 3 | `c69289c4385c` |
| [`kleidos-ui-01-lock-coreink-en`](svg/01-lock/kleidos-ui-01-lock-coreink-en.svg) | area | CoreInk | Lock | en | 3 | `fa11a3d4c7c0` |
| [`kleidos-ui-01-lock-coreink-es`](svg/01-lock/kleidos-ui-01-lock-coreink-es.svg) | area | CoreInk | Lock | es | 3 | `62b7d7a0b3f0` |
| [`kleidos-ui-01-lock-coreink-fr`](svg/01-lock/kleidos-ui-01-lock-coreink-fr.svg) | area | CoreInk | Lock | fr | 3 | `0b3196835a01` |
| [`kleidos-ui-01-lock-coreink-de`](svg/01-lock/kleidos-ui-01-lock-coreink-de.svg) | area | CoreInk | Lock | de | 3 | `77974361178c` |
| [`kleidos-ui-01-lock-coreink-it`](svg/01-lock/kleidos-ui-01-lock-coreink-it.svg) | area | CoreInk | Lock | it | 3 | `9260e12e3635` |
| [`kleidos-ui-03-keychain-stick-en`](svg/03-keychain/kleidos-ui-03-keychain-stick-en.svg) | area | Sticks | Keychain | en | 1 | `f5c61b025f6a` |
| [`kleidos-ui-03-keychain-stick-es`](svg/03-keychain/kleidos-ui-03-keychain-stick-es.svg) | area | Sticks | Keychain | es | 1 | `93bb16fb1cc2` |
| [`kleidos-ui-03-keychain-stick-fr`](svg/03-keychain/kleidos-ui-03-keychain-stick-fr.svg) | area | Sticks | Keychain | fr | 1 | `474d96fc1ab6` |
| [`kleidos-ui-03-keychain-stick-de`](svg/03-keychain/kleidos-ui-03-keychain-stick-de.svg) | area | Sticks | Keychain | de | 1 | `c32cdc918056` |
| [`kleidos-ui-03-keychain-stick-it`](svg/03-keychain/kleidos-ui-03-keychain-stick-it.svg) | area | Sticks | Keychain | it | 1 | `54d216134113` |
| [`kleidos-ui-03-keychain-core-en`](svg/03-keychain/kleidos-ui-03-keychain-core-en.svg) | area | Core2 and CoreS3 | Keychain | en | 1 | `657bf484bf76` |
| [`kleidos-ui-03-keychain-core-es`](svg/03-keychain/kleidos-ui-03-keychain-core-es.svg) | area | Core2 and CoreS3 | Keychain | es | 1 | `49959db741a7` |
| [`kleidos-ui-03-keychain-core-fr`](svg/03-keychain/kleidos-ui-03-keychain-core-fr.svg) | area | Core2 and CoreS3 | Keychain | fr | 1 | `e8f16b6e01b7` |
| [`kleidos-ui-03-keychain-core-de`](svg/03-keychain/kleidos-ui-03-keychain-core-de.svg) | area | Core2 and CoreS3 | Keychain | de | 1 | `41f673cfb8d5` |
| [`kleidos-ui-03-keychain-core-it`](svg/03-keychain/kleidos-ui-03-keychain-core-it.svg) | area | Core2 and CoreS3 | Keychain | it | 1 | `6d0a51325937` |
| [`kleidos-ui-03-keychain-cardputer-en`](svg/03-keychain/kleidos-ui-03-keychain-cardputer-en.svg) | area | Cardputer | Keychain | en | 1 | `26617c43df1f` |
| [`kleidos-ui-03-keychain-cardputer-es`](svg/03-keychain/kleidos-ui-03-keychain-cardputer-es.svg) | area | Cardputer | Keychain | es | 1 | `d4b86d9cdcf4` |
| [`kleidos-ui-03-keychain-cardputer-fr`](svg/03-keychain/kleidos-ui-03-keychain-cardputer-fr.svg) | area | Cardputer | Keychain | fr | 1 | `132097f43a7e` |
| [`kleidos-ui-03-keychain-cardputer-de`](svg/03-keychain/kleidos-ui-03-keychain-cardputer-de.svg) | area | Cardputer | Keychain | de | 1 | `eb3aa4123e11` |
| [`kleidos-ui-03-keychain-cardputer-it`](svg/03-keychain/kleidos-ui-03-keychain-cardputer-it.svg) | area | Cardputer | Keychain | it | 1 | `bf5aed0a5f38` |
| [`kleidos-ui-03-keychain-tdeck-en`](svg/03-keychain/kleidos-ui-03-keychain-tdeck-en.svg) | area | T-Deck | Keychain | en | 1 | `768213f7b02a` |
| [`kleidos-ui-03-keychain-tdeck-es`](svg/03-keychain/kleidos-ui-03-keychain-tdeck-es.svg) | area | T-Deck | Keychain | es | 1 | `1ce313774df3` |
| [`kleidos-ui-03-keychain-tdeck-fr`](svg/03-keychain/kleidos-ui-03-keychain-tdeck-fr.svg) | area | T-Deck | Keychain | fr | 1 | `43fce666d01a` |
| [`kleidos-ui-03-keychain-tdeck-de`](svg/03-keychain/kleidos-ui-03-keychain-tdeck-de.svg) | area | T-Deck | Keychain | de | 1 | `1ce75e0b8a15` |
| [`kleidos-ui-03-keychain-tdeck-it`](svg/03-keychain/kleidos-ui-03-keychain-tdeck-it.svg) | area | T-Deck | Keychain | it | 1 | `6ffdd7306e89` |
| [`kleidos-ui-03-keychain-coreink-en`](svg/03-keychain/kleidos-ui-03-keychain-coreink-en.svg) | area | CoreInk | Keychain | en | 1 | `af25fc05feab` |
| [`kleidos-ui-03-keychain-coreink-es`](svg/03-keychain/kleidos-ui-03-keychain-coreink-es.svg) | area | CoreInk | Keychain | es | 1 | `5e5aa818f452` |
| [`kleidos-ui-03-keychain-coreink-fr`](svg/03-keychain/kleidos-ui-03-keychain-coreink-fr.svg) | area | CoreInk | Keychain | fr | 1 | `a545a4afb339` |
| [`kleidos-ui-03-keychain-coreink-de`](svg/03-keychain/kleidos-ui-03-keychain-coreink-de.svg) | area | CoreInk | Keychain | de | 1 | `fab04ca33aae` |
| [`kleidos-ui-03-keychain-coreink-it`](svg/03-keychain/kleidos-ui-03-keychain-coreink-it.svg) | area | CoreInk | Keychain | it | 1 | `76d25dcda5b0` |
| [`kleidos-ui-06-popups-stick-1-en`](svg/06-popups/kleidos-ui-06-popups-stick-1-en.svg) | area | Sticks | Popups and dialogs | en | 3 | `65f210bad464` |
| [`kleidos-ui-06-popups-stick-1-es`](svg/06-popups/kleidos-ui-06-popups-stick-1-es.svg) | area | Sticks | Popups and dialogs | es | 3 | `87c9324770f0` |
| [`kleidos-ui-06-popups-stick-1-fr`](svg/06-popups/kleidos-ui-06-popups-stick-1-fr.svg) | area | Sticks | Popups and dialogs | fr | 3 | `d956ff8ec3fe` |
| [`kleidos-ui-06-popups-stick-1-de`](svg/06-popups/kleidos-ui-06-popups-stick-1-de.svg) | area | Sticks | Popups and dialogs | de | 3 | `6f196a8bbebb` |
| [`kleidos-ui-06-popups-stick-1-it`](svg/06-popups/kleidos-ui-06-popups-stick-1-it.svg) | area | Sticks | Popups and dialogs | it | 3 | `9bf87c019725` |
| [`kleidos-ui-06-popups-stick-2-en`](svg/06-popups/kleidos-ui-06-popups-stick-2-en.svg) | area | Sticks | Popups and dialogs | en | 3 | `07b29fb454e1` |
| [`kleidos-ui-06-popups-stick-2-es`](svg/06-popups/kleidos-ui-06-popups-stick-2-es.svg) | area | Sticks | Popups and dialogs | es | 3 | `5931bb742f63` |
| [`kleidos-ui-06-popups-stick-2-fr`](svg/06-popups/kleidos-ui-06-popups-stick-2-fr.svg) | area | Sticks | Popups and dialogs | fr | 3 | `cc08b98b5abb` |
| [`kleidos-ui-06-popups-stick-2-de`](svg/06-popups/kleidos-ui-06-popups-stick-2-de.svg) | area | Sticks | Popups and dialogs | de | 3 | `424e3593a6f7` |
| [`kleidos-ui-06-popups-stick-2-it`](svg/06-popups/kleidos-ui-06-popups-stick-2-it.svg) | area | Sticks | Popups and dialogs | it | 3 | `b84e309e9345` |
| [`kleidos-ui-06-popups-core-1-en`](svg/06-popups/kleidos-ui-06-popups-core-1-en.svg) | area | Core2 and CoreS3 | Popups and dialogs | en | 3 | `3112abad9128` |
| [`kleidos-ui-06-popups-core-1-es`](svg/06-popups/kleidos-ui-06-popups-core-1-es.svg) | area | Core2 and CoreS3 | Popups and dialogs | es | 3 | `330f52dea491` |
| [`kleidos-ui-06-popups-core-1-fr`](svg/06-popups/kleidos-ui-06-popups-core-1-fr.svg) | area | Core2 and CoreS3 | Popups and dialogs | fr | 3 | `2529c0b30d9f` |
| [`kleidos-ui-06-popups-core-1-de`](svg/06-popups/kleidos-ui-06-popups-core-1-de.svg) | area | Core2 and CoreS3 | Popups and dialogs | de | 3 | `712a90e04bb1` |
| [`kleidos-ui-06-popups-core-1-it`](svg/06-popups/kleidos-ui-06-popups-core-1-it.svg) | area | Core2 and CoreS3 | Popups and dialogs | it | 3 | `74ac95e6a8fa` |
| [`kleidos-ui-06-popups-core-2-en`](svg/06-popups/kleidos-ui-06-popups-core-2-en.svg) | area | Core2 and CoreS3 | Popups and dialogs | en | 3 | `208ca9bddb2e` |
| [`kleidos-ui-06-popups-core-2-es`](svg/06-popups/kleidos-ui-06-popups-core-2-es.svg) | area | Core2 and CoreS3 | Popups and dialogs | es | 3 | `ac8ac35cbef3` |
| [`kleidos-ui-06-popups-core-2-fr`](svg/06-popups/kleidos-ui-06-popups-core-2-fr.svg) | area | Core2 and CoreS3 | Popups and dialogs | fr | 3 | `8853f37ceceb` |
| [`kleidos-ui-06-popups-core-2-de`](svg/06-popups/kleidos-ui-06-popups-core-2-de.svg) | area | Core2 and CoreS3 | Popups and dialogs | de | 3 | `87a4247bbf94` |
| [`kleidos-ui-06-popups-core-2-it`](svg/06-popups/kleidos-ui-06-popups-core-2-it.svg) | area | Core2 and CoreS3 | Popups and dialogs | it | 3 | `6d9f10b47456` |
| [`kleidos-ui-06-popups-cardputer-1-en`](svg/06-popups/kleidos-ui-06-popups-cardputer-1-en.svg) | area | Cardputer | Popups and dialogs | en | 4 | `a5fdd3fe299a` |
| [`kleidos-ui-06-popups-cardputer-1-es`](svg/06-popups/kleidos-ui-06-popups-cardputer-1-es.svg) | area | Cardputer | Popups and dialogs | es | 4 | `74b21a97fe64` |
| [`kleidos-ui-06-popups-cardputer-1-fr`](svg/06-popups/kleidos-ui-06-popups-cardputer-1-fr.svg) | area | Cardputer | Popups and dialogs | fr | 4 | `deb5235f31c2` |
| [`kleidos-ui-06-popups-cardputer-1-de`](svg/06-popups/kleidos-ui-06-popups-cardputer-1-de.svg) | area | Cardputer | Popups and dialogs | de | 4 | `2929c3d1cc1f` |
| [`kleidos-ui-06-popups-cardputer-1-it`](svg/06-popups/kleidos-ui-06-popups-cardputer-1-it.svg) | area | Cardputer | Popups and dialogs | it | 4 | `d6e586f07c73` |
| [`kleidos-ui-06-popups-cardputer-2-en`](svg/06-popups/kleidos-ui-06-popups-cardputer-2-en.svg) | area | Cardputer | Popups and dialogs | en | 2 | `6d8974b42d43` |
| [`kleidos-ui-06-popups-cardputer-2-es`](svg/06-popups/kleidos-ui-06-popups-cardputer-2-es.svg) | area | Cardputer | Popups and dialogs | es | 2 | `0ba454a0d503` |
| [`kleidos-ui-06-popups-cardputer-2-fr`](svg/06-popups/kleidos-ui-06-popups-cardputer-2-fr.svg) | area | Cardputer | Popups and dialogs | fr | 2 | `68fd4a1d2044` |
| [`kleidos-ui-06-popups-cardputer-2-de`](svg/06-popups/kleidos-ui-06-popups-cardputer-2-de.svg) | area | Cardputer | Popups and dialogs | de | 2 | `992a2e912970` |
| [`kleidos-ui-06-popups-cardputer-2-it`](svg/06-popups/kleidos-ui-06-popups-cardputer-2-it.svg) | area | Cardputer | Popups and dialogs | it | 2 | `b912f837e0f8` |
| [`kleidos-ui-06-popups-tdeck-1-en`](svg/06-popups/kleidos-ui-06-popups-tdeck-1-en.svg) | area | T-Deck | Popups and dialogs | en | 3 | `85a6d78926a7` |
| [`kleidos-ui-06-popups-tdeck-1-es`](svg/06-popups/kleidos-ui-06-popups-tdeck-1-es.svg) | area | T-Deck | Popups and dialogs | es | 3 | `9611ed6f7bed` |
| [`kleidos-ui-06-popups-tdeck-1-fr`](svg/06-popups/kleidos-ui-06-popups-tdeck-1-fr.svg) | area | T-Deck | Popups and dialogs | fr | 3 | `619b37c499a8` |
| [`kleidos-ui-06-popups-tdeck-1-de`](svg/06-popups/kleidos-ui-06-popups-tdeck-1-de.svg) | area | T-Deck | Popups and dialogs | de | 3 | `375d355d0781` |
| [`kleidos-ui-06-popups-tdeck-1-it`](svg/06-popups/kleidos-ui-06-popups-tdeck-1-it.svg) | area | T-Deck | Popups and dialogs | it | 3 | `4658b88582ee` |
| [`kleidos-ui-06-popups-tdeck-2-en`](svg/06-popups/kleidos-ui-06-popups-tdeck-2-en.svg) | area | T-Deck | Popups and dialogs | en | 3 | `fe1592c2ef19` |
| [`kleidos-ui-06-popups-tdeck-2-es`](svg/06-popups/kleidos-ui-06-popups-tdeck-2-es.svg) | area | T-Deck | Popups and dialogs | es | 3 | `3df7d1f8d8f0` |
| [`kleidos-ui-06-popups-tdeck-2-fr`](svg/06-popups/kleidos-ui-06-popups-tdeck-2-fr.svg) | area | T-Deck | Popups and dialogs | fr | 3 | `c26d60ce435d` |
| [`kleidos-ui-06-popups-tdeck-2-de`](svg/06-popups/kleidos-ui-06-popups-tdeck-2-de.svg) | area | T-Deck | Popups and dialogs | de | 3 | `7d44ed000407` |
| [`kleidos-ui-06-popups-tdeck-2-it`](svg/06-popups/kleidos-ui-06-popups-tdeck-2-it.svg) | area | T-Deck | Popups and dialogs | it | 3 | `e37b6f71aff8` |
| [`kleidos-ui-06-popups-coreink-1-en`](svg/06-popups/kleidos-ui-06-popups-coreink-1-en.svg) | area | CoreInk | Popups and dialogs | en | 3 | `d519de7c6dc4` |
| [`kleidos-ui-06-popups-coreink-1-es`](svg/06-popups/kleidos-ui-06-popups-coreink-1-es.svg) | area | CoreInk | Popups and dialogs | es | 3 | `f1d2736bdcc5` |
| [`kleidos-ui-06-popups-coreink-1-fr`](svg/06-popups/kleidos-ui-06-popups-coreink-1-fr.svg) | area | CoreInk | Popups and dialogs | fr | 3 | `34ad64c4942b` |
| [`kleidos-ui-06-popups-coreink-1-de`](svg/06-popups/kleidos-ui-06-popups-coreink-1-de.svg) | area | CoreInk | Popups and dialogs | de | 3 | `eb57efe21fd9` |
| [`kleidos-ui-06-popups-coreink-1-it`](svg/06-popups/kleidos-ui-06-popups-coreink-1-it.svg) | area | CoreInk | Popups and dialogs | it | 3 | `4e6733558a33` |
| [`kleidos-ui-06-popups-coreink-2-en`](svg/06-popups/kleidos-ui-06-popups-coreink-2-en.svg) | area | CoreInk | Popups and dialogs | en | 3 | `53659ebc696d` |
| [`kleidos-ui-06-popups-coreink-2-es`](svg/06-popups/kleidos-ui-06-popups-coreink-2-es.svg) | area | CoreInk | Popups and dialogs | es | 3 | `99219df58d9a` |
| [`kleidos-ui-06-popups-coreink-2-fr`](svg/06-popups/kleidos-ui-06-popups-coreink-2-fr.svg) | area | CoreInk | Popups and dialogs | fr | 3 | `429f8ff45867` |
| [`kleidos-ui-06-popups-coreink-2-de`](svg/06-popups/kleidos-ui-06-popups-coreink-2-de.svg) | area | CoreInk | Popups and dialogs | de | 3 | `e9113a1cb08a` |
| [`kleidos-ui-06-popups-coreink-2-it`](svg/06-popups/kleidos-ui-06-popups-coreink-2-it.svg) | area | CoreInk | Popups and dialogs | it | 3 | `5ed8522fc6bf` |
| [`kleidos-ui-fleet-00-foundations-brand-en`](svg/fleet/kleidos-ui-fleet-00-foundations-brand-en.svg) | fleet | all five | Foundations | en | 5 | `07812dabf57a` |
| [`kleidos-ui-fleet-00-foundations-brand-es`](svg/fleet/kleidos-ui-fleet-00-foundations-brand-es.svg) | fleet | all five | Foundations | es | 5 | `7c29e34afeae` |
| [`kleidos-ui-fleet-00-foundations-brand-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-brand-fr.svg) | fleet | all five | Foundations | fr | 5 | `651ace117760` |
| [`kleidos-ui-fleet-00-foundations-brand-de`](svg/fleet/kleidos-ui-fleet-00-foundations-brand-de.svg) | fleet | all five | Foundations | de | 5 | `66ef65073770` |
| [`kleidos-ui-fleet-00-foundations-brand-it`](svg/fleet/kleidos-ui-fleet-00-foundations-brand-it.svg) | fleet | all five | Foundations | it | 5 | `75c2ca74b56a` |
| [`kleidos-ui-fleet-00-foundations-header-en`](svg/fleet/kleidos-ui-fleet-00-foundations-header-en.svg) | fleet | all five | Foundations | en | 5 | `b84477510466` |
| [`kleidos-ui-fleet-00-foundations-header-es`](svg/fleet/kleidos-ui-fleet-00-foundations-header-es.svg) | fleet | all five | Foundations | es | 5 | `05215ea1fe05` |
| [`kleidos-ui-fleet-00-foundations-header-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-header-fr.svg) | fleet | all five | Foundations | fr | 5 | `d310f7e50885` |
| [`kleidos-ui-fleet-00-foundations-header-de`](svg/fleet/kleidos-ui-fleet-00-foundations-header-de.svg) | fleet | all five | Foundations | de | 5 | `7986003fd1bc` |
| [`kleidos-ui-fleet-00-foundations-header-it`](svg/fleet/kleidos-ui-fleet-00-foundations-header-it.svg) | fleet | all five | Foundations | it | 5 | `18d58d7cf790` |
| [`kleidos-ui-fleet-00-foundations-action-bar-en`](svg/fleet/kleidos-ui-fleet-00-foundations-action-bar-en.svg) | fleet | all five | Foundations | en | 5 | `5d87157c3e9c` |
| [`kleidos-ui-fleet-00-foundations-action-bar-es`](svg/fleet/kleidos-ui-fleet-00-foundations-action-bar-es.svg) | fleet | all five | Foundations | es | 5 | `4d340c68d533` |
| [`kleidos-ui-fleet-00-foundations-action-bar-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-action-bar-fr.svg) | fleet | all five | Foundations | fr | 5 | `2f97296179dc` |
| [`kleidos-ui-fleet-00-foundations-action-bar-de`](svg/fleet/kleidos-ui-fleet-00-foundations-action-bar-de.svg) | fleet | all five | Foundations | de | 5 | `64835bc83116` |
| [`kleidos-ui-fleet-00-foundations-action-bar-it`](svg/fleet/kleidos-ui-fleet-00-foundations-action-bar-it.svg) | fleet | all five | Foundations | it | 5 | `5526f6e7271e` |
| [`kleidos-ui-fleet-00-foundations-tab-bar-en`](svg/fleet/kleidos-ui-fleet-00-foundations-tab-bar-en.svg) | fleet | all five | Foundations | en | 5 | `1896c88ba1ad` |
| [`kleidos-ui-fleet-00-foundations-tab-bar-es`](svg/fleet/kleidos-ui-fleet-00-foundations-tab-bar-es.svg) | fleet | all five | Foundations | es | 5 | `2bd84ab08e7f` |
| [`kleidos-ui-fleet-00-foundations-tab-bar-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-tab-bar-fr.svg) | fleet | all five | Foundations | fr | 5 | `2385cfd4d2a3` |
| [`kleidos-ui-fleet-00-foundations-tab-bar-de`](svg/fleet/kleidos-ui-fleet-00-foundations-tab-bar-de.svg) | fleet | all five | Foundations | de | 5 | `2dcb5a1a2a39` |
| [`kleidos-ui-fleet-00-foundations-tab-bar-it`](svg/fleet/kleidos-ui-fleet-00-foundations-tab-bar-it.svg) | fleet | all five | Foundations | it | 5 | `e35f04004a46` |
| [`kleidos-ui-fleet-00-foundations-icons-en`](svg/fleet/kleidos-ui-fleet-00-foundations-icons-en.svg) | fleet | all five | Foundations | en | 5 | `1ebd0d914076` |
| [`kleidos-ui-fleet-00-foundations-icons-es`](svg/fleet/kleidos-ui-fleet-00-foundations-icons-es.svg) | fleet | all five | Foundations | es | 5 | `b1e2fcf72bff` |
| [`kleidos-ui-fleet-00-foundations-icons-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-icons-fr.svg) | fleet | all five | Foundations | fr | 5 | `e8aa73437729` |
| [`kleidos-ui-fleet-00-foundations-icons-de`](svg/fleet/kleidos-ui-fleet-00-foundations-icons-de.svg) | fleet | all five | Foundations | de | 5 | `50526f6e5f8c` |
| [`kleidos-ui-fleet-00-foundations-icons-it`](svg/fleet/kleidos-ui-fleet-00-foundations-icons-it.svg) | fleet | all five | Foundations | it | 5 | `4848f36e3f96` |
| [`kleidos-ui-fleet-00-foundations-status-chips-en`](svg/fleet/kleidos-ui-fleet-00-foundations-status-chips-en.svg) | fleet | all five | Foundations | en | 5 | `6c500c4bc5d8` |
| [`kleidos-ui-fleet-00-foundations-status-chips-es`](svg/fleet/kleidos-ui-fleet-00-foundations-status-chips-es.svg) | fleet | all five | Foundations | es | 5 | `45dc399223d6` |
| [`kleidos-ui-fleet-00-foundations-status-chips-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-status-chips-fr.svg) | fleet | all five | Foundations | fr | 5 | `cd8a70713e4d` |
| [`kleidos-ui-fleet-00-foundations-status-chips-de`](svg/fleet/kleidos-ui-fleet-00-foundations-status-chips-de.svg) | fleet | all five | Foundations | de | 5 | `7e2ac906d64b` |
| [`kleidos-ui-fleet-00-foundations-status-chips-it`](svg/fleet/kleidos-ui-fleet-00-foundations-status-chips-it.svg) | fleet | all five | Foundations | it | 5 | `846229fd09a1` |
| [`kleidos-ui-fleet-00-foundations-pin-dial-en`](svg/fleet/kleidos-ui-fleet-00-foundations-pin-dial-en.svg) | fleet | all five | Foundations | en | 5 | `0cc162b9b6cd` |
| [`kleidos-ui-fleet-00-foundations-pin-dial-es`](svg/fleet/kleidos-ui-fleet-00-foundations-pin-dial-es.svg) | fleet | all five | Foundations | es | 5 | `5778545ca7f3` |
| [`kleidos-ui-fleet-00-foundations-pin-dial-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-pin-dial-fr.svg) | fleet | all five | Foundations | fr | 5 | `ba7beb4c33da` |
| [`kleidos-ui-fleet-00-foundations-pin-dial-de`](svg/fleet/kleidos-ui-fleet-00-foundations-pin-dial-de.svg) | fleet | all five | Foundations | de | 5 | `bcb886e3d0ce` |
| [`kleidos-ui-fleet-00-foundations-pin-dial-it`](svg/fleet/kleidos-ui-fleet-00-foundations-pin-dial-it.svg) | fleet | all five | Foundations | it | 5 | `8d4b639fc61b` |
| [`kleidos-ui-fleet-00-foundations-typography-en`](svg/fleet/kleidos-ui-fleet-00-foundations-typography-en.svg) | fleet | all five | Foundations | en | 5 | `d5ed3161cddb` |
| [`kleidos-ui-fleet-00-foundations-typography-es`](svg/fleet/kleidos-ui-fleet-00-foundations-typography-es.svg) | fleet | all five | Foundations | es | 5 | `58f7f5ee6247` |
| [`kleidos-ui-fleet-00-foundations-typography-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-typography-fr.svg) | fleet | all five | Foundations | fr | 5 | `25bf06708b0a` |
| [`kleidos-ui-fleet-00-foundations-typography-de`](svg/fleet/kleidos-ui-fleet-00-foundations-typography-de.svg) | fleet | all five | Foundations | de | 5 | `419c54149105` |
| [`kleidos-ui-fleet-00-foundations-typography-it`](svg/fleet/kleidos-ui-fleet-00-foundations-typography-it.svg) | fleet | all five | Foundations | it | 5 | `2b4c809d771e` |
| [`kleidos-ui-fleet-03-keychain-en`](svg/fleet/kleidos-ui-fleet-03-keychain-en.svg) | fleet | all five | Keychain | en | 5 | `b33bbcb448bd` |
| [`kleidos-ui-fleet-03-keychain-es`](svg/fleet/kleidos-ui-fleet-03-keychain-es.svg) | fleet | all five | Keychain | es | 5 | `7a9c12a47166` |
| [`kleidos-ui-fleet-03-keychain-fr`](svg/fleet/kleidos-ui-fleet-03-keychain-fr.svg) | fleet | all five | Keychain | fr | 5 | `0fdb0a073eb3` |
| [`kleidos-ui-fleet-03-keychain-de`](svg/fleet/kleidos-ui-fleet-03-keychain-de.svg) | fleet | all five | Keychain | de | 5 | `da7497db608c` |
| [`kleidos-ui-fleet-03-keychain-it`](svg/fleet/kleidos-ui-fleet-03-keychain-it.svg) | fleet | all five | Keychain | it | 5 | `962e4cc88cb1` |
| [`kleidos-ui-fleet-06-popups-decision-en`](svg/fleet/kleidos-ui-fleet-06-popups-decision-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `f3b0d203f258` |
| [`kleidos-ui-fleet-06-popups-decision-es`](svg/fleet/kleidos-ui-fleet-06-popups-decision-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `554a52e0f2b9` |
| [`kleidos-ui-fleet-06-popups-decision-fr`](svg/fleet/kleidos-ui-fleet-06-popups-decision-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `0da90885039c` |
| [`kleidos-ui-fleet-06-popups-decision-de`](svg/fleet/kleidos-ui-fleet-06-popups-decision-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `422d9d60ddd3` |
| [`kleidos-ui-fleet-06-popups-decision-it`](svg/fleet/kleidos-ui-fleet-06-popups-decision-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `13bd71425c35` |
| [`kleidos-ui-fleet-06-popups-decision-hold-en`](svg/fleet/kleidos-ui-fleet-06-popups-decision-hold-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `e0a7216adaba` |
| [`kleidos-ui-fleet-06-popups-decision-hold-es`](svg/fleet/kleidos-ui-fleet-06-popups-decision-hold-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `a70a9cbc2dda` |
| [`kleidos-ui-fleet-06-popups-decision-hold-fr`](svg/fleet/kleidos-ui-fleet-06-popups-decision-hold-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `533476e03379` |
| [`kleidos-ui-fleet-06-popups-decision-hold-de`](svg/fleet/kleidos-ui-fleet-06-popups-decision-hold-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `82e0edc55ef8` |
| [`kleidos-ui-fleet-06-popups-decision-hold-it`](svg/fleet/kleidos-ui-fleet-06-popups-decision-hold-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `223e26e84760` |
| [`kleidos-ui-fleet-06-popups-acknowledge-en`](svg/fleet/kleidos-ui-fleet-06-popups-acknowledge-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `be642aada648` |
| [`kleidos-ui-fleet-06-popups-acknowledge-es`](svg/fleet/kleidos-ui-fleet-06-popups-acknowledge-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `f5fce9c4e392` |
| [`kleidos-ui-fleet-06-popups-acknowledge-fr`](svg/fleet/kleidos-ui-fleet-06-popups-acknowledge-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `d44a5c411e47` |
| [`kleidos-ui-fleet-06-popups-acknowledge-de`](svg/fleet/kleidos-ui-fleet-06-popups-acknowledge-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `1381950047ff` |
| [`kleidos-ui-fleet-06-popups-acknowledge-it`](svg/fleet/kleidos-ui-fleet-06-popups-acknowledge-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `4d86a3321937` |
| [`kleidos-ui-fleet-06-popups-notice-en`](svg/fleet/kleidos-ui-fleet-06-popups-notice-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `201a356bb2c7` |
| [`kleidos-ui-fleet-06-popups-notice-es`](svg/fleet/kleidos-ui-fleet-06-popups-notice-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `93c72be5a834` |
| [`kleidos-ui-fleet-06-popups-notice-fr`](svg/fleet/kleidos-ui-fleet-06-popups-notice-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `2b21b349e161` |
| [`kleidos-ui-fleet-06-popups-notice-de`](svg/fleet/kleidos-ui-fleet-06-popups-notice-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `2b81de5f5181` |
| [`kleidos-ui-fleet-06-popups-notice-it`](svg/fleet/kleidos-ui-fleet-06-popups-notice-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `938a1576598f` |
| [`kleidos-ui-fleet-06-popups-toast-en`](svg/fleet/kleidos-ui-fleet-06-popups-toast-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `ebd4c5d2584e` |
| [`kleidos-ui-fleet-06-popups-toast-es`](svg/fleet/kleidos-ui-fleet-06-popups-toast-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `c26cb69567ea` |
| [`kleidos-ui-fleet-06-popups-toast-fr`](svg/fleet/kleidos-ui-fleet-06-popups-toast-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `da1758cc7569` |
| [`kleidos-ui-fleet-06-popups-toast-de`](svg/fleet/kleidos-ui-fleet-06-popups-toast-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `f41c46731300` |
| [`kleidos-ui-fleet-06-popups-toast-it`](svg/fleet/kleidos-ui-fleet-06-popups-toast-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `c2765986d5cf` |
| [`kleidos-ui-fleet-06-popups-progress-en`](svg/fleet/kleidos-ui-fleet-06-popups-progress-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `667f3edade1d` |
| [`kleidos-ui-fleet-06-popups-progress-es`](svg/fleet/kleidos-ui-fleet-06-popups-progress-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `32a3e296fbcf` |
| [`kleidos-ui-fleet-06-popups-progress-fr`](svg/fleet/kleidos-ui-fleet-06-popups-progress-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `b9e703d33442` |
| [`kleidos-ui-fleet-06-popups-progress-de`](svg/fleet/kleidos-ui-fleet-06-popups-progress-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `8756070740e8` |
| [`kleidos-ui-fleet-06-popups-progress-it`](svg/fleet/kleidos-ui-fleet-06-popups-progress-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `00ae6ca617c0` |

<!-- END GENERATED: index -->
