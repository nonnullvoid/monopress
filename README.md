# Monopress

**A print style, made interactive.**

Monopress is a design system for editorial interfaces and printed pages. A Swiss-style grid meets a magazine's voice: a high-contrast serif for headlines, a quiet sans for reading, and small spaced-out mono capitals for facts about the thing. Each shade is one hue in tonal steps, so hierarchy comes from size, weight and position rather than colour.

Use it for tools, sites, apps and books. Plain CSS, no framework. MIT licensed.

> **Status: 0.4.1.** Usable, and still settling: names may change before 1.0, and every change is listed in the changelog.

---

## What's inside

- **[`SPEC.md`](SPEC.md):** the rules, covering principles, voice, colour, type, grid, shape, motion, icons and patterns.
- **`tokens/`:** the source of truth, in the [W3C Design Tokens format](https://www.designtokens.org/tr/2025.10/) (2025.10).
- **`css/`:** hand-written CSS that uses tokens only.
- **`js/`:** `generate.js`, the shade generator for browsers. The build fills in its constants and writes it to `dist/monopress-generate.js`.
- **`dist/`:** the built CSS, the resolved tokens and the browser shade generator. Copy these into your project.
- **`examples/`:** one page with every part, in every shade.
- **`scripts/`:** `build`, `check`, `generate` and `parity`, in Python 3 with no dependencies. Change a token or a CSS file, then run `scripts/build` and `scripts/check`. `scripts/generate` makes a shade of your own from a hue (see SPEC §3.4). `scripts/parity` runs the browser generator in a JS engine, if one is installed, and holds it to the Python one.

---

## Shades and moods

A **shade** is one hue as an 11-step ramp from paper to ink. A **mood** pairs a night shade with a day shade.

| Shade | `data-shade` | Mode |
|---|---|---|
| Deep Blue | `deepblue` | night |
| Newsprint | `newsprint` | day |
| Black | `black` | night |
| White | `white` | day |

The default mood is **Deep Blue · Newsprint**. Any night shade can pair with any day shade.

---

## Get started

1. **Copy** `dist/monopress.css` (and `dist/monopress-grid.css` if you want the grid) from a tagged release into your project.
2. **Load the fonts.** They're open source (SIL Open Font License), so link them from Google Fonts or self-host them: [DM Serif Display](https://fonts.google.com/specimen/DM+Serif+Display), [DM Sans](https://fonts.google.com/specimen/DM+Sans) and [DM Mono](https://fonts.google.com/specimen/DM+Mono).
3. **Pick a shade:** `<html class="mp-root" data-shade="deepblue">`. Leave `data-shade` off to follow the reader's system setting (Deep Blue at night, Newsprint by day).

See [`examples/index.html`](examples/index.html) for every part in use. To view it, run `python3 -m http.server` in the repo and open `/examples/`.

Pin a version. Copy a tagged release rather than tracking `main`.

---

## Versioning

[Semantic versioning](https://semver.org). Changes are listed in [`CHANGELOG.md`](CHANGELOG.md).

---

## License

[MIT](LICENSE). The fonts are under their own licence (OFL) and aren't included here.
