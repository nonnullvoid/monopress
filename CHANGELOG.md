# Changelog

All notable changes are listed here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- `SPEC.md`: the Monopress rules.
- The repository's top-level files: README, AGENTS, licence and changelog.
- Tokens in the W3C Design Tokens format (2025.10): `base.tokens` (type, space, shape, motion, layout, grid), `functional.tokens` (role hues), one file per shade (Deep Blue, Newsprint, Black, White) holding its ramp and roles, and `monopress.resolver.json`.
- `scripts/build`: writes `dist/monopress.css` (base tokens, the grid's per-width tokens, every shade under `data-shade`, and the default mood, Deep Blue by night and Newsprint by day, following `prefers-color-scheme`), `dist/monopress-grid.css` and `dist/tokens.json`.
- Functional colours are solved per shade from each role's hue: `--fn-<role>` meets 4.5:1 against `--bg` and against its own `-subtle` tint.
- `scripts/check`: tokens, contrast, literal colours, fresh `dist/`, unit tests.
- `css/`: `base.css` (page, links, focus, disabled, reduced motion, `.mp-num`), `type.css` (`.mp-display` … `.mp-code`, with `.mp-label` in mono), `grid.css` (`.mp-frame`, `.mp-grid`, regions and modules) and `patterns.css`: masthead, band, folio and folio rail, feed, card and lead card, cover and typographic cover, action, button, facts, chip, badge, table, shade switcher and colophon, all with the press state.
- `examples/index.html`: every part in every shade, including a section scoped to its own shade.

### Changed
- `--fg-3` in Newsprint and White moves from step 5 to step 6, so small metadata text meets 4.5:1 (it was about 3:1).

### Deprecated
- `data-theme` (use `data-shade`) and the shade name `deep-blue` (use `deepblue`). Both still work in 0.x.

