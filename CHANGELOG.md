# Changelog

All notable changes are listed here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.4.1] - 2026-12-21

### Fixed
- The category colours didn't work in charts. Every role was solved to 4.5:1 text contrast, which pinned all four to nearly the same lightness. Neighbours were only about 9.5 apart (OKLab ΔE ×100), and violet and teal about 5 apart with colour blindness; teal read as grey on Newsprint and White.
  - **What they are now:** marks, not text. Each meets its own contrast target of at least 3:1 against the paper. The new set is plum, blue, sky and orange, and neighbours are at least 19 apart, and at least 11 apart with colour blindness, in every shade.
  - **`scripts/check` now tests category separation** (SPEC §3.5).
  - **Category badges** keep ink text on the category's tint.

### Changed
- A functional role in `tokens/functional.tokens` may carry a `contrast` target. With one, it's a category role, solved for marks; without one, it's a status role, solved for text as before. The browser generator follows (`solveFunctional`'s new `target` argument).

## [0.4.0] - 2026-12-21

### Added
- Category roles `cat-1` … `cat-4` (blue, teal, violet, magenta), solved per shade like the status roles. Each gives `--fn-cat-N`, `-subtle` and `-line`, and generated shades get them too (SPEC §3.5).
- Dense views (`css/data.css`, SPEC §10.1): `.mp-tabs`, `.mp-panel`, `.mp-filter`, `.mp-panes`, `.mp-table--dense` with a `<tfoot>` total row and `.mp-cell-sub`, `.mp-disclosure`, `.mp-meter`, `.mp-legend`, `.mp-dot`, `.mp-up` and `.mp-down`, and the `.mp-cat-N` classes.
- The example page has a dense screen: a ruled side panel, tabs, a legend, a dense table with totals, and panes with disclosures and a meter.

## [0.3.0] - 2026-12-21

### Added
- `scripts/generate` makes a new shade from a hue, a strength and a mode, as a `.tokens` file or a CSS block. Lightness follows the system's paper-to-ink curve, and every contrast pair is solved, not just checked (SPEC §3.4). From the stock shades' own hue and strength it rebuilds all four with the same roles, each step within 0.04 ΔEok.
- `mp_tokens.CONTRAST_PAIRS`: the contrast rules, now shared by `scripts/check` and the generator.
- `dist/monopress-generate.js`: the generator as an ES module for browsers (`generateShade`, `shadeCss`, `shadeVars`, `contrast`, `slug`). Its constants come from `tokens/` and `mp_tokens.py` at build time.
- `scripts/parity`, run by `scripts/check`: the JS generator must produce the same shade document and CSS as the Python one, character for character, over 126 cases. It uses node, deno, bun or macOS's `jsc`, whichever is installed, and is skipped with a note if none is. `--emit DIR` writes a page to run the cases in a browser.

## [0.2.1] - 2026-12-21

### Fixed
- `.mp-field` keeps its label, control and hint together at the top when a grid stretches it, so fields side by side line up.
- The lead card's cover and text sit on the grid's columns again: the card's own gap had replaced the gutter in its subgrid.

## [0.2.0] - 2026-12-21

### Added
- Forms (`css/forms.css`): `.mp-field`, `.mp-input`, `.mp-textarea`, `.mp-select`, `.mp-check`, `.mp-hint` and `.mp-error`, with hover, focus, invalid and disabled states.
- Apps (`css/app.css`): the `.mp-app` shell with `.mp-sidebar` and `.mp-nav` (which becomes a top bar on phones), and the `.mp-stat` figure with `.mp-stat-change--up` and `--down`.
- The example page shows a form, stats and an app screen.

## [0.1.0] - 2026-12-21

The first release.

### Added
- `SPEC.md`: principles, voice, colour, type, grid, shape, motion, icons and patterns.
- Tokens in the W3C Design Tokens format (2025.10): `base.tokens` (type, space, shape, motion, layout, grid), `functional.tokens` (role hues), one file per shade (Deep Blue, Newsprint, Black, White) holding its ramp and roles, and `monopress.resolver.json`.
- `dist/monopress.css`: base tokens, every shade under `data-shade`, the default mood (Deep Blue by night, Newsprint by day, following `prefers-color-scheme`), and the type, base and pattern classes. `dist/monopress-grid.css`: the grid. `dist/tokens.json`: every token resolved, per shade.
- Functional colours solved per shade from each role's hue, so `--fn-<role>` meets 4.5:1 against `--bg` and against its own `-subtle` tint.
- Patterns: masthead, band, folio and folio rail, feed, card and lead card, cover and typographic cover, action, button, facts, chip, badge, table, shade switcher and colophon, all with the press state.
- `scripts/build` and `scripts/check` (tokens, contrast, literal colours, fresh `dist/`, unit tests). Python 3, no dependencies.
- `examples/index.html`: every part in every shade.

### Compatibility
- `data-theme` is accepted as an alias of `data-shade`, and `deep-blue` as an alias of `deepblue`, through 0.x. Both go in 1.0.
