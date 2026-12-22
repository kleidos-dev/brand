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

Firmware 0.1.0, render manifest `c87704412250`.

| Page | Kind | Class | Area | Language | Scenes | Digest |
| --- | --- | --- | --- | --- | --- | --- |
| [`kleidos-ui-cover-stick-en`](svg/covers/kleidos-ui-cover-stick-en.svg) | cover | Sticks | all ten | en | 0 | `be2964719557` |
| [`kleidos-ui-cover-stick-es`](svg/covers/kleidos-ui-cover-stick-es.svg) | cover | Sticks | all ten | es | 0 | `31d6de827e42` |
| [`kleidos-ui-cover-stick-fr`](svg/covers/kleidos-ui-cover-stick-fr.svg) | cover | Sticks | all ten | fr | 0 | `e2b2379a214c` |
| [`kleidos-ui-cover-stick-de`](svg/covers/kleidos-ui-cover-stick-de.svg) | cover | Sticks | all ten | de | 0 | `c24c815ce7f3` |
| [`kleidos-ui-cover-stick-it`](svg/covers/kleidos-ui-cover-stick-it.svg) | cover | Sticks | all ten | it | 0 | `118c72844d41` |
| [`kleidos-ui-cover-core-en`](svg/covers/kleidos-ui-cover-core-en.svg) | cover | Core2 and CoreS3 | all ten | en | 0 | `635ed4b6a933` |
| [`kleidos-ui-cover-core-es`](svg/covers/kleidos-ui-cover-core-es.svg) | cover | Core2 and CoreS3 | all ten | es | 0 | `58a49b6ea3f2` |
| [`kleidos-ui-cover-core-fr`](svg/covers/kleidos-ui-cover-core-fr.svg) | cover | Core2 and CoreS3 | all ten | fr | 0 | `cc234e2e9eaa` |
| [`kleidos-ui-cover-core-de`](svg/covers/kleidos-ui-cover-core-de.svg) | cover | Core2 and CoreS3 | all ten | de | 0 | `5c7e0718b52b` |
| [`kleidos-ui-cover-core-it`](svg/covers/kleidos-ui-cover-core-it.svg) | cover | Core2 and CoreS3 | all ten | it | 0 | `08a5aeec554a` |
| [`kleidos-ui-cover-cardputer-en`](svg/covers/kleidos-ui-cover-cardputer-en.svg) | cover | Cardputer | all ten | en | 0 | `85de98dfbe03` |
| [`kleidos-ui-cover-cardputer-es`](svg/covers/kleidos-ui-cover-cardputer-es.svg) | cover | Cardputer | all ten | es | 0 | `fe47b53fd71e` |
| [`kleidos-ui-cover-cardputer-fr`](svg/covers/kleidos-ui-cover-cardputer-fr.svg) | cover | Cardputer | all ten | fr | 0 | `59c78330c028` |
| [`kleidos-ui-cover-cardputer-de`](svg/covers/kleidos-ui-cover-cardputer-de.svg) | cover | Cardputer | all ten | de | 0 | `dfc73e1f83f2` |
| [`kleidos-ui-cover-cardputer-it`](svg/covers/kleidos-ui-cover-cardputer-it.svg) | cover | Cardputer | all ten | it | 0 | `d29849032369` |
| [`kleidos-ui-cover-tdeck-en`](svg/covers/kleidos-ui-cover-tdeck-en.svg) | cover | T-Deck | all ten | en | 0 | `7c1c47ee0bde` |
| [`kleidos-ui-cover-tdeck-es`](svg/covers/kleidos-ui-cover-tdeck-es.svg) | cover | T-Deck | all ten | es | 0 | `5bf628c42177` |
| [`kleidos-ui-cover-tdeck-fr`](svg/covers/kleidos-ui-cover-tdeck-fr.svg) | cover | T-Deck | all ten | fr | 0 | `46bddcccd9d4` |
| [`kleidos-ui-cover-tdeck-de`](svg/covers/kleidos-ui-cover-tdeck-de.svg) | cover | T-Deck | all ten | de | 0 | `a3c4ceb69769` |
| [`kleidos-ui-cover-tdeck-it`](svg/covers/kleidos-ui-cover-tdeck-it.svg) | cover | T-Deck | all ten | it | 0 | `95a7f83a8765` |
| [`kleidos-ui-cover-coreink-en`](svg/covers/kleidos-ui-cover-coreink-en.svg) | cover | CoreInk | all ten | en | 0 | `1d076872a855` |
| [`kleidos-ui-cover-coreink-es`](svg/covers/kleidos-ui-cover-coreink-es.svg) | cover | CoreInk | all ten | es | 0 | `d365ad27c97a` |
| [`kleidos-ui-cover-coreink-fr`](svg/covers/kleidos-ui-cover-coreink-fr.svg) | cover | CoreInk | all ten | fr | 0 | `9e04f386e937` |
| [`kleidos-ui-cover-coreink-de`](svg/covers/kleidos-ui-cover-coreink-de.svg) | cover | CoreInk | all ten | de | 0 | `637feec29491` |
| [`kleidos-ui-cover-coreink-it`](svg/covers/kleidos-ui-cover-coreink-it.svg) | cover | CoreInk | all ten | it | 0 | `2808a386ef93` |
| [`kleidos-ui-00-foundations-stick-1-en`](svg/00-foundations/kleidos-ui-00-foundations-stick-1-en.svg) | area | Sticks | Foundations | en | 3 | `4aa7be1fc14c` |
| [`kleidos-ui-00-foundations-stick-1-es`](svg/00-foundations/kleidos-ui-00-foundations-stick-1-es.svg) | area | Sticks | Foundations | es | 3 | `350edb910204` |
| [`kleidos-ui-00-foundations-stick-1-fr`](svg/00-foundations/kleidos-ui-00-foundations-stick-1-fr.svg) | area | Sticks | Foundations | fr | 3 | `f2e3fc31ff54` |
| [`kleidos-ui-00-foundations-stick-1-de`](svg/00-foundations/kleidos-ui-00-foundations-stick-1-de.svg) | area | Sticks | Foundations | de | 3 | `e8171c93c8a8` |
| [`kleidos-ui-00-foundations-stick-1-it`](svg/00-foundations/kleidos-ui-00-foundations-stick-1-it.svg) | area | Sticks | Foundations | it | 3 | `b6eeb356e992` |
| [`kleidos-ui-00-foundations-stick-2-en`](svg/00-foundations/kleidos-ui-00-foundations-stick-2-en.svg) | area | Sticks | Foundations | en | 3 | `fb5cfb67d5ee` |
| [`kleidos-ui-00-foundations-stick-2-es`](svg/00-foundations/kleidos-ui-00-foundations-stick-2-es.svg) | area | Sticks | Foundations | es | 3 | `1879712b1ca4` |
| [`kleidos-ui-00-foundations-stick-2-fr`](svg/00-foundations/kleidos-ui-00-foundations-stick-2-fr.svg) | area | Sticks | Foundations | fr | 3 | `a79892acfc8e` |
| [`kleidos-ui-00-foundations-stick-2-de`](svg/00-foundations/kleidos-ui-00-foundations-stick-2-de.svg) | area | Sticks | Foundations | de | 3 | `b3bec8913157` |
| [`kleidos-ui-00-foundations-stick-2-it`](svg/00-foundations/kleidos-ui-00-foundations-stick-2-it.svg) | area | Sticks | Foundations | it | 3 | `ccd1b3783b56` |
| [`kleidos-ui-00-foundations-stick-3-en`](svg/00-foundations/kleidos-ui-00-foundations-stick-3-en.svg) | area | Sticks | Foundations | en | 2 | `3485d33cc323` |
| [`kleidos-ui-00-foundations-stick-3-es`](svg/00-foundations/kleidos-ui-00-foundations-stick-3-es.svg) | area | Sticks | Foundations | es | 2 | `1a4ca58bfa86` |
| [`kleidos-ui-00-foundations-stick-3-fr`](svg/00-foundations/kleidos-ui-00-foundations-stick-3-fr.svg) | area | Sticks | Foundations | fr | 2 | `eee2389d3a70` |
| [`kleidos-ui-00-foundations-stick-3-de`](svg/00-foundations/kleidos-ui-00-foundations-stick-3-de.svg) | area | Sticks | Foundations | de | 2 | `bff2a02e23b3` |
| [`kleidos-ui-00-foundations-stick-3-it`](svg/00-foundations/kleidos-ui-00-foundations-stick-3-it.svg) | area | Sticks | Foundations | it | 2 | `74b428f07c0c` |
| [`kleidos-ui-00-foundations-core-1-en`](svg/00-foundations/kleidos-ui-00-foundations-core-1-en.svg) | area | Core2 and CoreS3 | Foundations | en | 3 | `9e15e029b80c` |
| [`kleidos-ui-00-foundations-core-1-es`](svg/00-foundations/kleidos-ui-00-foundations-core-1-es.svg) | area | Core2 and CoreS3 | Foundations | es | 3 | `5f9595d87aa5` |
| [`kleidos-ui-00-foundations-core-1-fr`](svg/00-foundations/kleidos-ui-00-foundations-core-1-fr.svg) | area | Core2 and CoreS3 | Foundations | fr | 3 | `72f4b9814e22` |
| [`kleidos-ui-00-foundations-core-1-de`](svg/00-foundations/kleidos-ui-00-foundations-core-1-de.svg) | area | Core2 and CoreS3 | Foundations | de | 3 | `e729c9bff75d` |
| [`kleidos-ui-00-foundations-core-1-it`](svg/00-foundations/kleidos-ui-00-foundations-core-1-it.svg) | area | Core2 and CoreS3 | Foundations | it | 3 | `3b2e46e44e3a` |
| [`kleidos-ui-00-foundations-core-2-en`](svg/00-foundations/kleidos-ui-00-foundations-core-2-en.svg) | area | Core2 and CoreS3 | Foundations | en | 3 | `fb56f6f91a6e` |
| [`kleidos-ui-00-foundations-core-2-es`](svg/00-foundations/kleidos-ui-00-foundations-core-2-es.svg) | area | Core2 and CoreS3 | Foundations | es | 3 | `abac18cc2542` |
| [`kleidos-ui-00-foundations-core-2-fr`](svg/00-foundations/kleidos-ui-00-foundations-core-2-fr.svg) | area | Core2 and CoreS3 | Foundations | fr | 3 | `6a0f2faa87b1` |
| [`kleidos-ui-00-foundations-core-2-de`](svg/00-foundations/kleidos-ui-00-foundations-core-2-de.svg) | area | Core2 and CoreS3 | Foundations | de | 3 | `484ad9b0e6f7` |
| [`kleidos-ui-00-foundations-core-2-it`](svg/00-foundations/kleidos-ui-00-foundations-core-2-it.svg) | area | Core2 and CoreS3 | Foundations | it | 3 | `61920d737245` |
| [`kleidos-ui-00-foundations-core-3-en`](svg/00-foundations/kleidos-ui-00-foundations-core-3-en.svg) | area | Core2 and CoreS3 | Foundations | en | 2 | `82f839155db8` |
| [`kleidos-ui-00-foundations-core-3-es`](svg/00-foundations/kleidos-ui-00-foundations-core-3-es.svg) | area | Core2 and CoreS3 | Foundations | es | 2 | `cea0b4dc3ff9` |
| [`kleidos-ui-00-foundations-core-3-fr`](svg/00-foundations/kleidos-ui-00-foundations-core-3-fr.svg) | area | Core2 and CoreS3 | Foundations | fr | 2 | `8016b0de7cea` |
| [`kleidos-ui-00-foundations-core-3-de`](svg/00-foundations/kleidos-ui-00-foundations-core-3-de.svg) | area | Core2 and CoreS3 | Foundations | de | 2 | `aad7d3e3f483` |
| [`kleidos-ui-00-foundations-core-3-it`](svg/00-foundations/kleidos-ui-00-foundations-core-3-it.svg) | area | Core2 and CoreS3 | Foundations | it | 2 | `d56b24413390` |
| [`kleidos-ui-00-foundations-cardputer-1-en`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-1-en.svg) | area | Cardputer | Foundations | en | 4 | `17811e796704` |
| [`kleidos-ui-00-foundations-cardputer-1-es`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-1-es.svg) | area | Cardputer | Foundations | es | 4 | `5d3b4cc799af` |
| [`kleidos-ui-00-foundations-cardputer-1-fr`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-1-fr.svg) | area | Cardputer | Foundations | fr | 4 | `604c52eda820` |
| [`kleidos-ui-00-foundations-cardputer-1-de`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-1-de.svg) | area | Cardputer | Foundations | de | 4 | `633a05d7071c` |
| [`kleidos-ui-00-foundations-cardputer-1-it`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-1-it.svg) | area | Cardputer | Foundations | it | 4 | `cd356d4a247c` |
| [`kleidos-ui-00-foundations-cardputer-2-en`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-2-en.svg) | area | Cardputer | Foundations | en | 4 | `9291e05d3241` |
| [`kleidos-ui-00-foundations-cardputer-2-es`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-2-es.svg) | area | Cardputer | Foundations | es | 4 | `ee6cd86da398` |
| [`kleidos-ui-00-foundations-cardputer-2-fr`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-2-fr.svg) | area | Cardputer | Foundations | fr | 4 | `ce1abe272635` |
| [`kleidos-ui-00-foundations-cardputer-2-de`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-2-de.svg) | area | Cardputer | Foundations | de | 4 | `51e9f588568c` |
| [`kleidos-ui-00-foundations-cardputer-2-it`](svg/00-foundations/kleidos-ui-00-foundations-cardputer-2-it.svg) | area | Cardputer | Foundations | it | 4 | `f9c9f846427a` |
| [`kleidos-ui-00-foundations-tdeck-1-en`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-1-en.svg) | area | T-Deck | Foundations | en | 3 | `a3e818785b7d` |
| [`kleidos-ui-00-foundations-tdeck-1-es`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-1-es.svg) | area | T-Deck | Foundations | es | 3 | `3e9e7393c0ff` |
| [`kleidos-ui-00-foundations-tdeck-1-fr`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-1-fr.svg) | area | T-Deck | Foundations | fr | 3 | `0ecd7f043071` |
| [`kleidos-ui-00-foundations-tdeck-1-de`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-1-de.svg) | area | T-Deck | Foundations | de | 3 | `a8f9dd374765` |
| [`kleidos-ui-00-foundations-tdeck-1-it`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-1-it.svg) | area | T-Deck | Foundations | it | 3 | `fab1b8464ece` |
| [`kleidos-ui-00-foundations-tdeck-2-en`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-2-en.svg) | area | T-Deck | Foundations | en | 3 | `04e6bb503957` |
| [`kleidos-ui-00-foundations-tdeck-2-es`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-2-es.svg) | area | T-Deck | Foundations | es | 3 | `1e27799a8052` |
| [`kleidos-ui-00-foundations-tdeck-2-fr`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-2-fr.svg) | area | T-Deck | Foundations | fr | 3 | `703d2b578b88` |
| [`kleidos-ui-00-foundations-tdeck-2-de`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-2-de.svg) | area | T-Deck | Foundations | de | 3 | `c8650d7f0832` |
| [`kleidos-ui-00-foundations-tdeck-2-it`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-2-it.svg) | area | T-Deck | Foundations | it | 3 | `01ca895ea497` |
| [`kleidos-ui-00-foundations-tdeck-3-en`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-3-en.svg) | area | T-Deck | Foundations | en | 2 | `9fcd60f3f292` |
| [`kleidos-ui-00-foundations-tdeck-3-es`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-3-es.svg) | area | T-Deck | Foundations | es | 2 | `b6537f8c678e` |
| [`kleidos-ui-00-foundations-tdeck-3-fr`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-3-fr.svg) | area | T-Deck | Foundations | fr | 2 | `51940cce495d` |
| [`kleidos-ui-00-foundations-tdeck-3-de`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-3-de.svg) | area | T-Deck | Foundations | de | 2 | `9584dfdee0ca` |
| [`kleidos-ui-00-foundations-tdeck-3-it`](svg/00-foundations/kleidos-ui-00-foundations-tdeck-3-it.svg) | area | T-Deck | Foundations | it | 2 | `a39f7c2ce4d2` |
| [`kleidos-ui-00-foundations-coreink-1-en`](svg/00-foundations/kleidos-ui-00-foundations-coreink-1-en.svg) | area | CoreInk | Foundations | en | 5 | `c1d5739cbdc1` |
| [`kleidos-ui-00-foundations-coreink-1-es`](svg/00-foundations/kleidos-ui-00-foundations-coreink-1-es.svg) | area | CoreInk | Foundations | es | 5 | `c7bc4c0808fa` |
| [`kleidos-ui-00-foundations-coreink-1-fr`](svg/00-foundations/kleidos-ui-00-foundations-coreink-1-fr.svg) | area | CoreInk | Foundations | fr | 5 | `038a6718bf5a` |
| [`kleidos-ui-00-foundations-coreink-1-de`](svg/00-foundations/kleidos-ui-00-foundations-coreink-1-de.svg) | area | CoreInk | Foundations | de | 5 | `b56af3290619` |
| [`kleidos-ui-00-foundations-coreink-1-it`](svg/00-foundations/kleidos-ui-00-foundations-coreink-1-it.svg) | area | CoreInk | Foundations | it | 5 | `a865422479c2` |
| [`kleidos-ui-00-foundations-coreink-2-en`](svg/00-foundations/kleidos-ui-00-foundations-coreink-2-en.svg) | area | CoreInk | Foundations | en | 3 | `d296d135aa1c` |
| [`kleidos-ui-00-foundations-coreink-2-es`](svg/00-foundations/kleidos-ui-00-foundations-coreink-2-es.svg) | area | CoreInk | Foundations | es | 3 | `5d047a4007a8` |
| [`kleidos-ui-00-foundations-coreink-2-fr`](svg/00-foundations/kleidos-ui-00-foundations-coreink-2-fr.svg) | area | CoreInk | Foundations | fr | 3 | `91c1cda67392` |
| [`kleidos-ui-00-foundations-coreink-2-de`](svg/00-foundations/kleidos-ui-00-foundations-coreink-2-de.svg) | area | CoreInk | Foundations | de | 3 | `9b03a84c3f6f` |
| [`kleidos-ui-00-foundations-coreink-2-it`](svg/00-foundations/kleidos-ui-00-foundations-coreink-2-it.svg) | area | CoreInk | Foundations | it | 3 | `3785b587ba0d` |
| [`kleidos-ui-01-lock-stick-en`](svg/01-lock/kleidos-ui-01-lock-stick-en.svg) | area | Sticks | Lock | en | 3 | `7feee5145780` |
| [`kleidos-ui-01-lock-stick-es`](svg/01-lock/kleidos-ui-01-lock-stick-es.svg) | area | Sticks | Lock | es | 3 | `8bd0da9768da` |
| [`kleidos-ui-01-lock-stick-fr`](svg/01-lock/kleidos-ui-01-lock-stick-fr.svg) | area | Sticks | Lock | fr | 3 | `7a0a7ab5b9fc` |
| [`kleidos-ui-01-lock-stick-de`](svg/01-lock/kleidos-ui-01-lock-stick-de.svg) | area | Sticks | Lock | de | 3 | `2891b5458361` |
| [`kleidos-ui-01-lock-stick-it`](svg/01-lock/kleidos-ui-01-lock-stick-it.svg) | area | Sticks | Lock | it | 3 | `c3825c0655c6` |
| [`kleidos-ui-01-lock-coreink-en`](svg/01-lock/kleidos-ui-01-lock-coreink-en.svg) | area | CoreInk | Lock | en | 3 | `f42766af22b6` |
| [`kleidos-ui-01-lock-coreink-es`](svg/01-lock/kleidos-ui-01-lock-coreink-es.svg) | area | CoreInk | Lock | es | 3 | `b77b1a734ccd` |
| [`kleidos-ui-01-lock-coreink-fr`](svg/01-lock/kleidos-ui-01-lock-coreink-fr.svg) | area | CoreInk | Lock | fr | 3 | `32f086a24e75` |
| [`kleidos-ui-01-lock-coreink-de`](svg/01-lock/kleidos-ui-01-lock-coreink-de.svg) | area | CoreInk | Lock | de | 3 | `b58a05b91ed9` |
| [`kleidos-ui-01-lock-coreink-it`](svg/01-lock/kleidos-ui-01-lock-coreink-it.svg) | area | CoreInk | Lock | it | 3 | `045b737951ac` |
| [`kleidos-ui-03-keychain-stick-en`](svg/03-keychain/kleidos-ui-03-keychain-stick-en.svg) | area | Sticks | Keychain | en | 1 | `c67d459534ae` |
| [`kleidos-ui-03-keychain-stick-es`](svg/03-keychain/kleidos-ui-03-keychain-stick-es.svg) | area | Sticks | Keychain | es | 1 | `a0a1fab8ce88` |
| [`kleidos-ui-03-keychain-stick-fr`](svg/03-keychain/kleidos-ui-03-keychain-stick-fr.svg) | area | Sticks | Keychain | fr | 1 | `729b63ba040f` |
| [`kleidos-ui-03-keychain-stick-de`](svg/03-keychain/kleidos-ui-03-keychain-stick-de.svg) | area | Sticks | Keychain | de | 1 | `2fbbe5e0f4d8` |
| [`kleidos-ui-03-keychain-stick-it`](svg/03-keychain/kleidos-ui-03-keychain-stick-it.svg) | area | Sticks | Keychain | it | 1 | `ae3e1ad9c2c4` |
| [`kleidos-ui-03-keychain-core-en`](svg/03-keychain/kleidos-ui-03-keychain-core-en.svg) | area | Core2 and CoreS3 | Keychain | en | 1 | `f5f2c3076035` |
| [`kleidos-ui-03-keychain-core-es`](svg/03-keychain/kleidos-ui-03-keychain-core-es.svg) | area | Core2 and CoreS3 | Keychain | es | 1 | `16dcec002dfd` |
| [`kleidos-ui-03-keychain-core-fr`](svg/03-keychain/kleidos-ui-03-keychain-core-fr.svg) | area | Core2 and CoreS3 | Keychain | fr | 1 | `954db9cf0196` |
| [`kleidos-ui-03-keychain-core-de`](svg/03-keychain/kleidos-ui-03-keychain-core-de.svg) | area | Core2 and CoreS3 | Keychain | de | 1 | `ef02e1d495dc` |
| [`kleidos-ui-03-keychain-core-it`](svg/03-keychain/kleidos-ui-03-keychain-core-it.svg) | area | Core2 and CoreS3 | Keychain | it | 1 | `2de6b80178f9` |
| [`kleidos-ui-03-keychain-cardputer-en`](svg/03-keychain/kleidos-ui-03-keychain-cardputer-en.svg) | area | Cardputer | Keychain | en | 1 | `48abf8ad96d9` |
| [`kleidos-ui-03-keychain-cardputer-es`](svg/03-keychain/kleidos-ui-03-keychain-cardputer-es.svg) | area | Cardputer | Keychain | es | 1 | `7d4e6731c7bc` |
| [`kleidos-ui-03-keychain-cardputer-fr`](svg/03-keychain/kleidos-ui-03-keychain-cardputer-fr.svg) | area | Cardputer | Keychain | fr | 1 | `75455ff2ce4f` |
| [`kleidos-ui-03-keychain-cardputer-de`](svg/03-keychain/kleidos-ui-03-keychain-cardputer-de.svg) | area | Cardputer | Keychain | de | 1 | `de869a509f35` |
| [`kleidos-ui-03-keychain-cardputer-it`](svg/03-keychain/kleidos-ui-03-keychain-cardputer-it.svg) | area | Cardputer | Keychain | it | 1 | `935705f67618` |
| [`kleidos-ui-03-keychain-tdeck-en`](svg/03-keychain/kleidos-ui-03-keychain-tdeck-en.svg) | area | T-Deck | Keychain | en | 1 | `bd189e5bd7bb` |
| [`kleidos-ui-03-keychain-tdeck-es`](svg/03-keychain/kleidos-ui-03-keychain-tdeck-es.svg) | area | T-Deck | Keychain | es | 1 | `e2305767d281` |
| [`kleidos-ui-03-keychain-tdeck-fr`](svg/03-keychain/kleidos-ui-03-keychain-tdeck-fr.svg) | area | T-Deck | Keychain | fr | 1 | `894eaaae0fe2` |
| [`kleidos-ui-03-keychain-tdeck-de`](svg/03-keychain/kleidos-ui-03-keychain-tdeck-de.svg) | area | T-Deck | Keychain | de | 1 | `b429c1c723be` |
| [`kleidos-ui-03-keychain-tdeck-it`](svg/03-keychain/kleidos-ui-03-keychain-tdeck-it.svg) | area | T-Deck | Keychain | it | 1 | `c4d6cb7791e0` |
| [`kleidos-ui-03-keychain-coreink-en`](svg/03-keychain/kleidos-ui-03-keychain-coreink-en.svg) | area | CoreInk | Keychain | en | 1 | `3752d6c5688d` |
| [`kleidos-ui-03-keychain-coreink-es`](svg/03-keychain/kleidos-ui-03-keychain-coreink-es.svg) | area | CoreInk | Keychain | es | 1 | `a15dd5a823ab` |
| [`kleidos-ui-03-keychain-coreink-fr`](svg/03-keychain/kleidos-ui-03-keychain-coreink-fr.svg) | area | CoreInk | Keychain | fr | 1 | `ad5414b0dc5c` |
| [`kleidos-ui-03-keychain-coreink-de`](svg/03-keychain/kleidos-ui-03-keychain-coreink-de.svg) | area | CoreInk | Keychain | de | 1 | `a56dd874d72f` |
| [`kleidos-ui-03-keychain-coreink-it`](svg/03-keychain/kleidos-ui-03-keychain-coreink-it.svg) | area | CoreInk | Keychain | it | 1 | `a5d2485a0ff6` |
| [`kleidos-ui-06-popups-stick-1-en`](svg/06-popups/kleidos-ui-06-popups-stick-1-en.svg) | area | Sticks | Popups and dialogs | en | 3 | `490349e30f56` |
| [`kleidos-ui-06-popups-stick-1-es`](svg/06-popups/kleidos-ui-06-popups-stick-1-es.svg) | area | Sticks | Popups and dialogs | es | 3 | `0cc93c3c47aa` |
| [`kleidos-ui-06-popups-stick-1-fr`](svg/06-popups/kleidos-ui-06-popups-stick-1-fr.svg) | area | Sticks | Popups and dialogs | fr | 3 | `84dd162a3adb` |
| [`kleidos-ui-06-popups-stick-1-de`](svg/06-popups/kleidos-ui-06-popups-stick-1-de.svg) | area | Sticks | Popups and dialogs | de | 3 | `cf907c629ae7` |
| [`kleidos-ui-06-popups-stick-1-it`](svg/06-popups/kleidos-ui-06-popups-stick-1-it.svg) | area | Sticks | Popups and dialogs | it | 3 | `5e5c89cf3881` |
| [`kleidos-ui-06-popups-stick-2-en`](svg/06-popups/kleidos-ui-06-popups-stick-2-en.svg) | area | Sticks | Popups and dialogs | en | 3 | `e9b42a7de9e6` |
| [`kleidos-ui-06-popups-stick-2-es`](svg/06-popups/kleidos-ui-06-popups-stick-2-es.svg) | area | Sticks | Popups and dialogs | es | 3 | `1bd05aa3b685` |
| [`kleidos-ui-06-popups-stick-2-fr`](svg/06-popups/kleidos-ui-06-popups-stick-2-fr.svg) | area | Sticks | Popups and dialogs | fr | 3 | `be67bab7fe9c` |
| [`kleidos-ui-06-popups-stick-2-de`](svg/06-popups/kleidos-ui-06-popups-stick-2-de.svg) | area | Sticks | Popups and dialogs | de | 3 | `0e660793c912` |
| [`kleidos-ui-06-popups-stick-2-it`](svg/06-popups/kleidos-ui-06-popups-stick-2-it.svg) | area | Sticks | Popups and dialogs | it | 3 | `bff638a2ccf6` |
| [`kleidos-ui-06-popups-core-1-en`](svg/06-popups/kleidos-ui-06-popups-core-1-en.svg) | area | Core2 and CoreS3 | Popups and dialogs | en | 3 | `4b3f578a7762` |
| [`kleidos-ui-06-popups-core-1-es`](svg/06-popups/kleidos-ui-06-popups-core-1-es.svg) | area | Core2 and CoreS3 | Popups and dialogs | es | 3 | `ba729cb66a99` |
| [`kleidos-ui-06-popups-core-1-fr`](svg/06-popups/kleidos-ui-06-popups-core-1-fr.svg) | area | Core2 and CoreS3 | Popups and dialogs | fr | 3 | `5a54453eef63` |
| [`kleidos-ui-06-popups-core-1-de`](svg/06-popups/kleidos-ui-06-popups-core-1-de.svg) | area | Core2 and CoreS3 | Popups and dialogs | de | 3 | `2eec51c2d79b` |
| [`kleidos-ui-06-popups-core-1-it`](svg/06-popups/kleidos-ui-06-popups-core-1-it.svg) | area | Core2 and CoreS3 | Popups and dialogs | it | 3 | `dbe4e1d99736` |
| [`kleidos-ui-06-popups-core-2-en`](svg/06-popups/kleidos-ui-06-popups-core-2-en.svg) | area | Core2 and CoreS3 | Popups and dialogs | en | 3 | `3122a85f9508` |
| [`kleidos-ui-06-popups-core-2-es`](svg/06-popups/kleidos-ui-06-popups-core-2-es.svg) | area | Core2 and CoreS3 | Popups and dialogs | es | 3 | `1d340217ec61` |
| [`kleidos-ui-06-popups-core-2-fr`](svg/06-popups/kleidos-ui-06-popups-core-2-fr.svg) | area | Core2 and CoreS3 | Popups and dialogs | fr | 3 | `fb3c326441f8` |
| [`kleidos-ui-06-popups-core-2-de`](svg/06-popups/kleidos-ui-06-popups-core-2-de.svg) | area | Core2 and CoreS3 | Popups and dialogs | de | 3 | `4442ea81cdec` |
| [`kleidos-ui-06-popups-core-2-it`](svg/06-popups/kleidos-ui-06-popups-core-2-it.svg) | area | Core2 and CoreS3 | Popups and dialogs | it | 3 | `a699a7d55fea` |
| [`kleidos-ui-06-popups-cardputer-1-en`](svg/06-popups/kleidos-ui-06-popups-cardputer-1-en.svg) | area | Cardputer | Popups and dialogs | en | 4 | `1153c685649d` |
| [`kleidos-ui-06-popups-cardputer-1-es`](svg/06-popups/kleidos-ui-06-popups-cardputer-1-es.svg) | area | Cardputer | Popups and dialogs | es | 4 | `19dcdb6183de` |
| [`kleidos-ui-06-popups-cardputer-1-fr`](svg/06-popups/kleidos-ui-06-popups-cardputer-1-fr.svg) | area | Cardputer | Popups and dialogs | fr | 4 | `c8ae38008724` |
| [`kleidos-ui-06-popups-cardputer-1-de`](svg/06-popups/kleidos-ui-06-popups-cardputer-1-de.svg) | area | Cardputer | Popups and dialogs | de | 4 | `136406dab154` |
| [`kleidos-ui-06-popups-cardputer-1-it`](svg/06-popups/kleidos-ui-06-popups-cardputer-1-it.svg) | area | Cardputer | Popups and dialogs | it | 4 | `9450518f06f1` |
| [`kleidos-ui-06-popups-cardputer-2-en`](svg/06-popups/kleidos-ui-06-popups-cardputer-2-en.svg) | area | Cardputer | Popups and dialogs | en | 2 | `07498ba263ca` |
| [`kleidos-ui-06-popups-cardputer-2-es`](svg/06-popups/kleidos-ui-06-popups-cardputer-2-es.svg) | area | Cardputer | Popups and dialogs | es | 2 | `b0cda54e6f12` |
| [`kleidos-ui-06-popups-cardputer-2-fr`](svg/06-popups/kleidos-ui-06-popups-cardputer-2-fr.svg) | area | Cardputer | Popups and dialogs | fr | 2 | `5ac15d025f4b` |
| [`kleidos-ui-06-popups-cardputer-2-de`](svg/06-popups/kleidos-ui-06-popups-cardputer-2-de.svg) | area | Cardputer | Popups and dialogs | de | 2 | `67e8abdcbfad` |
| [`kleidos-ui-06-popups-cardputer-2-it`](svg/06-popups/kleidos-ui-06-popups-cardputer-2-it.svg) | area | Cardputer | Popups and dialogs | it | 2 | `37a21d58f9e2` |
| [`kleidos-ui-06-popups-tdeck-1-en`](svg/06-popups/kleidos-ui-06-popups-tdeck-1-en.svg) | area | T-Deck | Popups and dialogs | en | 3 | `e963e74c3bd6` |
| [`kleidos-ui-06-popups-tdeck-1-es`](svg/06-popups/kleidos-ui-06-popups-tdeck-1-es.svg) | area | T-Deck | Popups and dialogs | es | 3 | `b4fa010f2035` |
| [`kleidos-ui-06-popups-tdeck-1-fr`](svg/06-popups/kleidos-ui-06-popups-tdeck-1-fr.svg) | area | T-Deck | Popups and dialogs | fr | 3 | `6ca3d8a9d65c` |
| [`kleidos-ui-06-popups-tdeck-1-de`](svg/06-popups/kleidos-ui-06-popups-tdeck-1-de.svg) | area | T-Deck | Popups and dialogs | de | 3 | `ada275a28165` |
| [`kleidos-ui-06-popups-tdeck-1-it`](svg/06-popups/kleidos-ui-06-popups-tdeck-1-it.svg) | area | T-Deck | Popups and dialogs | it | 3 | `5418dfcee188` |
| [`kleidos-ui-06-popups-tdeck-2-en`](svg/06-popups/kleidos-ui-06-popups-tdeck-2-en.svg) | area | T-Deck | Popups and dialogs | en | 3 | `1365987df1a9` |
| [`kleidos-ui-06-popups-tdeck-2-es`](svg/06-popups/kleidos-ui-06-popups-tdeck-2-es.svg) | area | T-Deck | Popups and dialogs | es | 3 | `8c6a5f476c9d` |
| [`kleidos-ui-06-popups-tdeck-2-fr`](svg/06-popups/kleidos-ui-06-popups-tdeck-2-fr.svg) | area | T-Deck | Popups and dialogs | fr | 3 | `e2f3437d3f2e` |
| [`kleidos-ui-06-popups-tdeck-2-de`](svg/06-popups/kleidos-ui-06-popups-tdeck-2-de.svg) | area | T-Deck | Popups and dialogs | de | 3 | `a8638cd93b71` |
| [`kleidos-ui-06-popups-tdeck-2-it`](svg/06-popups/kleidos-ui-06-popups-tdeck-2-it.svg) | area | T-Deck | Popups and dialogs | it | 3 | `f74405f4d5e8` |
| [`kleidos-ui-06-popups-coreink-1-en`](svg/06-popups/kleidos-ui-06-popups-coreink-1-en.svg) | area | CoreInk | Popups and dialogs | en | 3 | `9ef203bb49a1` |
| [`kleidos-ui-06-popups-coreink-1-es`](svg/06-popups/kleidos-ui-06-popups-coreink-1-es.svg) | area | CoreInk | Popups and dialogs | es | 3 | `dde8b59d1285` |
| [`kleidos-ui-06-popups-coreink-1-fr`](svg/06-popups/kleidos-ui-06-popups-coreink-1-fr.svg) | area | CoreInk | Popups and dialogs | fr | 3 | `80f984a8df53` |
| [`kleidos-ui-06-popups-coreink-1-de`](svg/06-popups/kleidos-ui-06-popups-coreink-1-de.svg) | area | CoreInk | Popups and dialogs | de | 3 | `9b6b0d6e32cd` |
| [`kleidos-ui-06-popups-coreink-1-it`](svg/06-popups/kleidos-ui-06-popups-coreink-1-it.svg) | area | CoreInk | Popups and dialogs | it | 3 | `60a7afb0faae` |
| [`kleidos-ui-06-popups-coreink-2-en`](svg/06-popups/kleidos-ui-06-popups-coreink-2-en.svg) | area | CoreInk | Popups and dialogs | en | 3 | `cf9ab944eb7b` |
| [`kleidos-ui-06-popups-coreink-2-es`](svg/06-popups/kleidos-ui-06-popups-coreink-2-es.svg) | area | CoreInk | Popups and dialogs | es | 3 | `8ce40a0c55c4` |
| [`kleidos-ui-06-popups-coreink-2-fr`](svg/06-popups/kleidos-ui-06-popups-coreink-2-fr.svg) | area | CoreInk | Popups and dialogs | fr | 3 | `f5fab05ecc75` |
| [`kleidos-ui-06-popups-coreink-2-de`](svg/06-popups/kleidos-ui-06-popups-coreink-2-de.svg) | area | CoreInk | Popups and dialogs | de | 3 | `dc0ee4127941` |
| [`kleidos-ui-06-popups-coreink-2-it`](svg/06-popups/kleidos-ui-06-popups-coreink-2-it.svg) | area | CoreInk | Popups and dialogs | it | 3 | `d9137992a63a` |
| [`kleidos-ui-fleet-00-foundations-brand-en`](svg/fleet/kleidos-ui-fleet-00-foundations-brand-en.svg) | fleet | all five | Foundations | en | 5 | `cb65a9b8b2d6` |
| [`kleidos-ui-fleet-00-foundations-brand-es`](svg/fleet/kleidos-ui-fleet-00-foundations-brand-es.svg) | fleet | all five | Foundations | es | 5 | `2da28144bc59` |
| [`kleidos-ui-fleet-00-foundations-brand-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-brand-fr.svg) | fleet | all five | Foundations | fr | 5 | `d078439c36c3` |
| [`kleidos-ui-fleet-00-foundations-brand-de`](svg/fleet/kleidos-ui-fleet-00-foundations-brand-de.svg) | fleet | all five | Foundations | de | 5 | `e26943c25f1d` |
| [`kleidos-ui-fleet-00-foundations-brand-it`](svg/fleet/kleidos-ui-fleet-00-foundations-brand-it.svg) | fleet | all five | Foundations | it | 5 | `259868943c81` |
| [`kleidos-ui-fleet-00-foundations-header-en`](svg/fleet/kleidos-ui-fleet-00-foundations-header-en.svg) | fleet | all five | Foundations | en | 5 | `d65ad9b62098` |
| [`kleidos-ui-fleet-00-foundations-header-es`](svg/fleet/kleidos-ui-fleet-00-foundations-header-es.svg) | fleet | all five | Foundations | es | 5 | `ae4652f1cdb2` |
| [`kleidos-ui-fleet-00-foundations-header-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-header-fr.svg) | fleet | all five | Foundations | fr | 5 | `106263ba9568` |
| [`kleidos-ui-fleet-00-foundations-header-de`](svg/fleet/kleidos-ui-fleet-00-foundations-header-de.svg) | fleet | all five | Foundations | de | 5 | `1c6d3e864f99` |
| [`kleidos-ui-fleet-00-foundations-header-it`](svg/fleet/kleidos-ui-fleet-00-foundations-header-it.svg) | fleet | all five | Foundations | it | 5 | `4e0efc3dec98` |
| [`kleidos-ui-fleet-00-foundations-action-bar-en`](svg/fleet/kleidos-ui-fleet-00-foundations-action-bar-en.svg) | fleet | all five | Foundations | en | 5 | `a02d01e4c89b` |
| [`kleidos-ui-fleet-00-foundations-action-bar-es`](svg/fleet/kleidos-ui-fleet-00-foundations-action-bar-es.svg) | fleet | all five | Foundations | es | 5 | `c0957861ef3e` |
| [`kleidos-ui-fleet-00-foundations-action-bar-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-action-bar-fr.svg) | fleet | all five | Foundations | fr | 5 | `f027889db948` |
| [`kleidos-ui-fleet-00-foundations-action-bar-de`](svg/fleet/kleidos-ui-fleet-00-foundations-action-bar-de.svg) | fleet | all five | Foundations | de | 5 | `0f36a856fcb9` |
| [`kleidos-ui-fleet-00-foundations-action-bar-it`](svg/fleet/kleidos-ui-fleet-00-foundations-action-bar-it.svg) | fleet | all five | Foundations | it | 5 | `6e24bf7e6bf4` |
| [`kleidos-ui-fleet-00-foundations-tab-bar-en`](svg/fleet/kleidos-ui-fleet-00-foundations-tab-bar-en.svg) | fleet | all five | Foundations | en | 5 | `25152094dcd0` |
| [`kleidos-ui-fleet-00-foundations-tab-bar-es`](svg/fleet/kleidos-ui-fleet-00-foundations-tab-bar-es.svg) | fleet | all five | Foundations | es | 5 | `6984ac7c584b` |
| [`kleidos-ui-fleet-00-foundations-tab-bar-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-tab-bar-fr.svg) | fleet | all five | Foundations | fr | 5 | `b1e76aeff81f` |
| [`kleidos-ui-fleet-00-foundations-tab-bar-de`](svg/fleet/kleidos-ui-fleet-00-foundations-tab-bar-de.svg) | fleet | all five | Foundations | de | 5 | `271ce4e45f33` |
| [`kleidos-ui-fleet-00-foundations-tab-bar-it`](svg/fleet/kleidos-ui-fleet-00-foundations-tab-bar-it.svg) | fleet | all five | Foundations | it | 5 | `b8a5120d04a4` |
| [`kleidos-ui-fleet-00-foundations-icons-en`](svg/fleet/kleidos-ui-fleet-00-foundations-icons-en.svg) | fleet | all five | Foundations | en | 5 | `0ede30208f94` |
| [`kleidos-ui-fleet-00-foundations-icons-es`](svg/fleet/kleidos-ui-fleet-00-foundations-icons-es.svg) | fleet | all five | Foundations | es | 5 | `db9e6722b551` |
| [`kleidos-ui-fleet-00-foundations-icons-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-icons-fr.svg) | fleet | all five | Foundations | fr | 5 | `65fabd76d0a6` |
| [`kleidos-ui-fleet-00-foundations-icons-de`](svg/fleet/kleidos-ui-fleet-00-foundations-icons-de.svg) | fleet | all five | Foundations | de | 5 | `fbe1af69e6ca` |
| [`kleidos-ui-fleet-00-foundations-icons-it`](svg/fleet/kleidos-ui-fleet-00-foundations-icons-it.svg) | fleet | all five | Foundations | it | 5 | `2c0cfc537441` |
| [`kleidos-ui-fleet-00-foundations-status-chips-en`](svg/fleet/kleidos-ui-fleet-00-foundations-status-chips-en.svg) | fleet | all five | Foundations | en | 5 | `acc7a583b9da` |
| [`kleidos-ui-fleet-00-foundations-status-chips-es`](svg/fleet/kleidos-ui-fleet-00-foundations-status-chips-es.svg) | fleet | all five | Foundations | es | 5 | `e4a215a720c7` |
| [`kleidos-ui-fleet-00-foundations-status-chips-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-status-chips-fr.svg) | fleet | all five | Foundations | fr | 5 | `bfc26174f71b` |
| [`kleidos-ui-fleet-00-foundations-status-chips-de`](svg/fleet/kleidos-ui-fleet-00-foundations-status-chips-de.svg) | fleet | all five | Foundations | de | 5 | `4d9446685501` |
| [`kleidos-ui-fleet-00-foundations-status-chips-it`](svg/fleet/kleidos-ui-fleet-00-foundations-status-chips-it.svg) | fleet | all five | Foundations | it | 5 | `3a8e44580a90` |
| [`kleidos-ui-fleet-00-foundations-pin-dial-en`](svg/fleet/kleidos-ui-fleet-00-foundations-pin-dial-en.svg) | fleet | all five | Foundations | en | 5 | `632d020ab71a` |
| [`kleidos-ui-fleet-00-foundations-pin-dial-es`](svg/fleet/kleidos-ui-fleet-00-foundations-pin-dial-es.svg) | fleet | all five | Foundations | es | 5 | `b155bfa0ec66` |
| [`kleidos-ui-fleet-00-foundations-pin-dial-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-pin-dial-fr.svg) | fleet | all five | Foundations | fr | 5 | `38ffa1fcd08c` |
| [`kleidos-ui-fleet-00-foundations-pin-dial-de`](svg/fleet/kleidos-ui-fleet-00-foundations-pin-dial-de.svg) | fleet | all five | Foundations | de | 5 | `18b9e55830fe` |
| [`kleidos-ui-fleet-00-foundations-pin-dial-it`](svg/fleet/kleidos-ui-fleet-00-foundations-pin-dial-it.svg) | fleet | all five | Foundations | it | 5 | `64163c2561b2` |
| [`kleidos-ui-fleet-00-foundations-typography-en`](svg/fleet/kleidos-ui-fleet-00-foundations-typography-en.svg) | fleet | all five | Foundations | en | 5 | `6b2038bb7baf` |
| [`kleidos-ui-fleet-00-foundations-typography-es`](svg/fleet/kleidos-ui-fleet-00-foundations-typography-es.svg) | fleet | all five | Foundations | es | 5 | `11fed5ee9415` |
| [`kleidos-ui-fleet-00-foundations-typography-fr`](svg/fleet/kleidos-ui-fleet-00-foundations-typography-fr.svg) | fleet | all five | Foundations | fr | 5 | `32692527c385` |
| [`kleidos-ui-fleet-00-foundations-typography-de`](svg/fleet/kleidos-ui-fleet-00-foundations-typography-de.svg) | fleet | all five | Foundations | de | 5 | `f9d3193d659a` |
| [`kleidos-ui-fleet-00-foundations-typography-it`](svg/fleet/kleidos-ui-fleet-00-foundations-typography-it.svg) | fleet | all five | Foundations | it | 5 | `b7ee22d8d190` |
| [`kleidos-ui-fleet-03-keychain-en`](svg/fleet/kleidos-ui-fleet-03-keychain-en.svg) | fleet | all five | Keychain | en | 5 | `0e0c59b2cbf1` |
| [`kleidos-ui-fleet-03-keychain-es`](svg/fleet/kleidos-ui-fleet-03-keychain-es.svg) | fleet | all five | Keychain | es | 5 | `5c97e014d1e6` |
| [`kleidos-ui-fleet-03-keychain-fr`](svg/fleet/kleidos-ui-fleet-03-keychain-fr.svg) | fleet | all five | Keychain | fr | 5 | `9e0d0b7b86b0` |
| [`kleidos-ui-fleet-03-keychain-de`](svg/fleet/kleidos-ui-fleet-03-keychain-de.svg) | fleet | all five | Keychain | de | 5 | `4f722315ea8f` |
| [`kleidos-ui-fleet-03-keychain-it`](svg/fleet/kleidos-ui-fleet-03-keychain-it.svg) | fleet | all five | Keychain | it | 5 | `1fe0a8729f30` |
| [`kleidos-ui-fleet-06-popups-decision-en`](svg/fleet/kleidos-ui-fleet-06-popups-decision-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `a17bd25151ea` |
| [`kleidos-ui-fleet-06-popups-decision-es`](svg/fleet/kleidos-ui-fleet-06-popups-decision-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `d83ae6ff13a2` |
| [`kleidos-ui-fleet-06-popups-decision-fr`](svg/fleet/kleidos-ui-fleet-06-popups-decision-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `ea720996fa17` |
| [`kleidos-ui-fleet-06-popups-decision-de`](svg/fleet/kleidos-ui-fleet-06-popups-decision-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `c914663657ea` |
| [`kleidos-ui-fleet-06-popups-decision-it`](svg/fleet/kleidos-ui-fleet-06-popups-decision-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `8b6f0d3e74f2` |
| [`kleidos-ui-fleet-06-popups-decision-hold-en`](svg/fleet/kleidos-ui-fleet-06-popups-decision-hold-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `1ff50408aa55` |
| [`kleidos-ui-fleet-06-popups-decision-hold-es`](svg/fleet/kleidos-ui-fleet-06-popups-decision-hold-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `9f3a2fb670bf` |
| [`kleidos-ui-fleet-06-popups-decision-hold-fr`](svg/fleet/kleidos-ui-fleet-06-popups-decision-hold-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `7de12ea47c1e` |
| [`kleidos-ui-fleet-06-popups-decision-hold-de`](svg/fleet/kleidos-ui-fleet-06-popups-decision-hold-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `f3212fe1afdb` |
| [`kleidos-ui-fleet-06-popups-decision-hold-it`](svg/fleet/kleidos-ui-fleet-06-popups-decision-hold-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `701267729cbb` |
| [`kleidos-ui-fleet-06-popups-acknowledge-en`](svg/fleet/kleidos-ui-fleet-06-popups-acknowledge-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `cf064e8f22c1` |
| [`kleidos-ui-fleet-06-popups-acknowledge-es`](svg/fleet/kleidos-ui-fleet-06-popups-acknowledge-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `4328a6a747a7` |
| [`kleidos-ui-fleet-06-popups-acknowledge-fr`](svg/fleet/kleidos-ui-fleet-06-popups-acknowledge-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `f4b84eba2929` |
| [`kleidos-ui-fleet-06-popups-acknowledge-de`](svg/fleet/kleidos-ui-fleet-06-popups-acknowledge-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `5f3fa240a98e` |
| [`kleidos-ui-fleet-06-popups-acknowledge-it`](svg/fleet/kleidos-ui-fleet-06-popups-acknowledge-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `d95b6cd22fc3` |
| [`kleidos-ui-fleet-06-popups-notice-en`](svg/fleet/kleidos-ui-fleet-06-popups-notice-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `e49e1787c9bf` |
| [`kleidos-ui-fleet-06-popups-notice-es`](svg/fleet/kleidos-ui-fleet-06-popups-notice-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `5c2605e31223` |
| [`kleidos-ui-fleet-06-popups-notice-fr`](svg/fleet/kleidos-ui-fleet-06-popups-notice-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `9aaf7eb04cb6` |
| [`kleidos-ui-fleet-06-popups-notice-de`](svg/fleet/kleidos-ui-fleet-06-popups-notice-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `3258be508847` |
| [`kleidos-ui-fleet-06-popups-notice-it`](svg/fleet/kleidos-ui-fleet-06-popups-notice-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `0a6a60a7de11` |
| [`kleidos-ui-fleet-06-popups-toast-en`](svg/fleet/kleidos-ui-fleet-06-popups-toast-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `2c3d0ca83274` |
| [`kleidos-ui-fleet-06-popups-toast-es`](svg/fleet/kleidos-ui-fleet-06-popups-toast-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `0850c597568a` |
| [`kleidos-ui-fleet-06-popups-toast-fr`](svg/fleet/kleidos-ui-fleet-06-popups-toast-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `31469b8520b9` |
| [`kleidos-ui-fleet-06-popups-toast-de`](svg/fleet/kleidos-ui-fleet-06-popups-toast-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `95504dddf606` |
| [`kleidos-ui-fleet-06-popups-toast-it`](svg/fleet/kleidos-ui-fleet-06-popups-toast-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `1dc3d55f8c0f` |
| [`kleidos-ui-fleet-06-popups-progress-en`](svg/fleet/kleidos-ui-fleet-06-popups-progress-en.svg) | fleet | all five | Popups and dialogs | en | 5 | `613f1ea652ca` |
| [`kleidos-ui-fleet-06-popups-progress-es`](svg/fleet/kleidos-ui-fleet-06-popups-progress-es.svg) | fleet | all five | Popups and dialogs | es | 5 | `99684fdaf20a` |
| [`kleidos-ui-fleet-06-popups-progress-fr`](svg/fleet/kleidos-ui-fleet-06-popups-progress-fr.svg) | fleet | all five | Popups and dialogs | fr | 5 | `f409fbb48238` |
| [`kleidos-ui-fleet-06-popups-progress-de`](svg/fleet/kleidos-ui-fleet-06-popups-progress-de.svg) | fleet | all five | Popups and dialogs | de | 5 | `dd485ab2547e` |
| [`kleidos-ui-fleet-06-popups-progress-it`](svg/fleet/kleidos-ui-fleet-06-popups-progress-it.svg) | fleet | all five | Popups and dialogs | it | 5 | `93301428c9e1` |

<!-- END GENERATED: index -->
