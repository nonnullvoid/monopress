# Monopress repository

You are inside **monopress**, a design system: tokens, CSS and the rules for using them.

**What's here:**
- `SPEC.md`: the rules. Read it before changing anything visual.
- `tokens/`: the source of truth, as W3C Design Tokens (2025.10) files. Every value starts here.
- `css/`: hand-written CSS. It uses tokens only.
- `examples/index.html`: every part in every shade. Check visual changes here, in all four shades.
- `dist/`: built output. Never edit it by hand. Run `scripts/build`.
- `js/`: `generate.js`, a port of the Python shade generator for browsers. `scripts/build` fills in its constants (the `__MONOPRESS_DATA__` placeholder) from `tokens/` and `mp_tokens.py`, so change constants there, never in the JS.
- `scripts/`: `build` writes `dist/`. `check` validates tokens, contrast, literal colours, that `dist/` is fresh, runs `scripts/tests`, and runs `parity` (the JS generator must match the Python one exactly; skipped when no JS engine is installed). `generate` makes a shade from a hue. `mp_tokens.py` holds the colour maths and the functional-colour solver. `leak-scan.sh` is for maintainers: it checks for private text against a local, untracked patterns file.

**Rules that matter most:**
- **No literal colours** outside a shade's ramp in `tokens/shades/`. Anything else is a role or derived from the ramp (SPEC §3.3). `scripts/check` fails on a literal colour.
- **Functional colour** text meets 4.5:1 against `--bg` in every shade (SPEC §3.5).
- **Classes** take the `mp-` prefix. Tokens are unprefixed.
- **Every change to `tokens/`, `css/`, `js/` or the generator in `mp_tokens.py`** is followed by `scripts/build` and then `scripts/check`. Commit `dist/` with the source.
- **Releases:** the version lives in `VERSION` and goes into `dist/`. Breaking changes (a renamed token, class or shade) go in `CHANGELOG.md` and bump the version. A release is a git tag `vX.Y.Z` on a commit whose `dist/` was built from that version.

**Tools:** Python 3 standard library only. Add no dependencies.
