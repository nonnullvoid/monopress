# Monopress

Monopress is a design system for editorial interfaces and printed pages. It pairs a Swiss-style grid with a magazine's voice: a high-contrast serif for headlines, a quiet sans for reading, small spaced-out mono capitals for facts about the thing. Colour comes from a single hue per shade, in tonal steps, so hierarchy comes from size, weight and position rather than colour.

It works for interactive UI and for print: tools, sites, apps and books use the same rules.

---

## 1. Principles

**Let content lead.** Everything below serves this.

1. **Show, don't state.** The work is the evidence; the interface never claims a quality.
2. **White space is a material.** Emptiness is deliberate, and it gives the few things on a page their weight.
3. **Everything on the grid.** Nothing is placed by eye. Edges line up across the whole surface.
4. **Hierarchy by size, not colour.** Each shade has one hue, so importance comes from scale, weight and position.
5. **A readable measure.** Long text stays at about 45–75 characters a line (Bringhurst, *The Elements of Typographic Style*).
6. **An 8-pixel rhythm.** Every vertical space is a multiple of 8px.
7. **Three voices, three jobs.** Serif for the headline, sans for reading, mono for facts about the thing.
8. **No empty rooms.** A section appears only when it has something real in it.
9. **Permanent addresses.** Catalogue numbers and stable links never change, so anything shared keeps working.

---

## 2. Voice and copy

- **Tone:** quiet confidence. It never shouts and never over-explains.
- **Voice:** "you" over "we". Active voice and short sentences, with no jargon.
- **Casing:**
  - Headings and UI labels are in sentence case.
  - Capitals appear only in the mono metadata voice (folio lines, catalogue numbers, section numbers such as `04 COLOUR`).
- **Punctuation:** no exclamation marks. Use the Oxford comma, and em dashes only sparingly.
- **Numbers:**
  - Spell out numbers under ten and use numerals from 10 up.
  - Percentages always use `%`.
  - Catalogue numbers are always three digits: `No. 001`.
- **Emoji: functional only.** Like functional colour (§3.5), an emoji is allowed when it makes meaning clearer, such as a 🚀 for a breakout or a 🌙 for a long-term hold in a portfolio.
  - It carries meaning, never decoration or tone. No emoji in headings, buttons or brand copy.
  - It's never the only signal: pair it with a word, or give it an `aria-label`.
  - Each product keeps a short, fixed list of its emoji and what each means, so one emoji always means one thing.
- **Length:** each word earns its place, with no filler introductions.

| Good | Not this |
|---|---|
| "No results. Try adjusting your filters." | "Oops! We couldn't find anything 😔" |
| "Saved." | "Your changes have been saved successfully!" |
| "3 items selected" | "You've selected 3 awesome items!" |

---

## 3. Colour

### 3.1 The ramp

A **shade** is one hue in **11 tonal steps**, `--scale-0` to `--scale-10`.
- **Direction:** the ramp runs from **paper (0) to ink (10)**. In a night shade, `--scale-0` is the deepest dark and `--scale-10` is near-white. In a day shade it's the reverse.
- **Why:** roles are defined against paper and ink rather than dark and light, so the same role mapping works in both modes.
- **The optional highlight step:** a shade may define one step past its paper, `--scale-hi`. It's used for surfaces that sit lighter than the paper in a day shade, such as white cards on a light grey page.

### 3.2 Roles

Nothing picks a colour directly. It asks for a **role**, and each shade maps roles onto its ramp. These are design tokens in two tiers: ramp steps first, then semantic roles on top.

| Group | Roles |
|---|---|
| Paper | `--bg`, `--bg-subtle`, `--surface`, `--surface-raised` |
| Lines | `--border-subtle`, `--border`, `--border-strong` |
| Ink | `--fg`, `--fg-2`, `--fg-3`, `--fg-disabled`, `--fg-inverse` (text on accent) |
| Accent | `--accent`, `--accent-hover`, `--accent-active`, `--accent-subtle` |
| Depth | `--shadow-1`, `--shadow-2`, `--shadow-3`, `--overlay-bg`, `--blur-surface` |

**The accent is a step on the same ramp**, a high-contrast one, not a new hue.

### 3.3 No literal colours

**Literal colour values (hex, rgb, named colours) appear in exactly one place: a shade's ramp definition.** Every other colour is a role, or derived from the ramp. The build computes derived roles into each shade's values; hand-written CSS derives with `color-mix()`, which has worked in all major browsers since May 2023 ([MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/color-mix)).

Examples:
- `--accent-subtle: color-mix(in srgb, var(--scale-5) 15%, transparent)`
- A shadow mixes the shade's darkest step at low opacity. That's `--scale-0` in a night shade and `--scale-10` in a day shade.

**When a literal is unavoidable**, these are the only allowed cases:

1. **Places CSS can't reach:** `<meta name="theme-color">`, the web app manifest, favicons and app icons, email HTML, and social preview images. These values are **generated from the shade definitions at build time**, never typed by hand.
2. **Showing another shade.** A preview of another shade, such as a swatch in the shade switcher, sets `data-shade` on that element so it reads that shade's own roles. It never copies the shade's values.
3. **A browser or platform bug.**
   - The literal carries the comment `/* mp-literal: <reason>, <issue link> */`.
   - It's listed in the repo's single exceptions file, `LITERALS.md`.
   - It's removed when the bug is fixed.

`scripts/check` fails on any literal colour outside the shade definitions that isn't on that list.

### 3.4 Shades and moods

- **A shade** is one ramp, applied with `data-shade` on `<html>` or on any container.
- **A mood** is a pair of shades: one for night and one for day. The two may use different hues.
  - A mood is named by its shades. It has no separate name.
  - Anyone can pair any two shades into a mood of their own.
- **The mode** (night or day) is the reader's choice, and it persists. If nothing is saved, follow `prefers-color-scheme`.
- **Scoping:** a section can carry its own shade or mood inside a page, the way a magazine runs one section on different paper.

| Shade | `data-shade` | Mode | Paper | Ink |
|---|---|---|---|---|
| Deep Blue | `deepblue` | night | `#0a1628` | `#f4f7fd` |
| Newsprint | `newsprint` | day | `#fff1e5` | `#1a1310` |
| Black | `black` | night | `#0d0d0d` | `#f5f5f5` |
| White | `white` | day | `#f5f5f5` | `#0d0d0d` |

The two standard moods are **Deep Blue · Newsprint**, which is the default, and **Black · White**.

**Making a shade.** `scripts/generate` makes a new shade from three inputs: a hue, a strength (the peak OKLCH chroma; 0 is grey) and a mode.
- **Lightness is not an input.** Every shade of a mode shares one paper-to-ink curve, taken from the stock shades, so the roles keep their contrast whatever the hue.
- **Chroma** follows the stock ramp's shape: strongest mid-ramp, tapering toward paper and ink. Each step is pulled back into sRGB at its own lightness and hue.
- **Roles** map the way the stock shade of the same mode does: Deep Blue's or Newsprint's when tinted, Black's or White's when grey.
- **Contrast is solved, not just checked.** If one of the contrast pairs `scripts/check` tests misses (text roles at 4.5:1, the accent at 3:1), the step nearer the ink moves toward the ink until it passes, and the file records the move.
- **Output:** a `.tokens` file in the same shape as the stock shades, or a CSS block to load after `monopress.css`.
- **In a browser:** `dist/monopress-generate.js` does the same, as an ES module (`generateShade`, `shadeCss`), for pages that make a shade live. It produces exactly what the Python generator does; `scripts/check` holds it to that.

### 3.5 Functional colour

A second hue is allowed only when it carries meaning that tonal steps can't. There are three uses:
1. **Status:** success, warning and destructive.
2. **Data that needs categories:** chart series, tags and signals.
3. **Identity looks:** a project's own palette, shown only when the reader asks for it (§3.6).

It's never allowed for hierarchy, decoration or navigation.

**The system.** A functional colour is a named **role with a hue**, not a fixed swatch. There's no limit on how many roles a product defines.
- **Per shade, each role produces three tokens:** `--fn-<role>`, `--fn-<role>-subtle` and `--fn-<role>-line`. These are the ink or icon colour, a background tint, and a border.
- **They're tuned per shade,** so the role stays legible in every shade.
- **Built-in roles:**
  - **Status:** `success`, `warning` and `destructive`.
  - **Categories:** `cat-1` … `cat-4` (plum, blue, sky, orange). They're for things that need telling apart but have no order or rank: chart series, account types, tags. Use them in order, and pair each with a label.
- **Custom roles:** a product adds its own, such as `--fn-gain` or `--fn-loss`, or a fifth category.

**Rules:**
- **Contrast, status roles:** `--fn-<role>` is used as text, so it meets 4.5:1 against `--bg`, and against its own `-subtle` tint, in every shade (WCAG AA for text). The build solves each role's lightness to meet this, and `scripts/check` enforces it.
- **Contrast, category roles:** a category colours marks (lines, dots, fills, swatches), and the text beside it stays in the ink colours. So it meets 3:1 against `--bg` (WCAG's minimum for graphics), never less. Each category has its own target (`contrast` in `functional.tokens`), so the four sit at different lightnesses.
- **Categories stay apart:** neighbouring categories (`cat-1` and `cat-2`, `cat-2` and `cat-3` …) are at least 15 apart (OKLab ΔE ×100) with normal vision, and at least 8 apart under simulated protanopia and deuteranopia. Each has chroma of at least 0.10, so none reads as grey. `scripts/check` holds every shade to this. Hue alone can't do it, which is why the lightness differs.
- **Never colour alone:** colour is never the only signal. Pair it with a label, an icon or a position.
- **Restraint:**
  - Functional colour sits inside charts, tags, badges and status text.
  - It never fills large areas.
  - The `-subtle` tints are the only backgrounds it may use.

### 3.6 Looks

A **look** is a set of values for the roles.
- **The mono look** is the default. It maps every role to the current shade, so the page follows all shades and keeps to one hue.
- **An identity look** is a second set of values for the same roles, such as a project's own palette and typeface. It's applied with `data-look="identity"`, and only when the reader asks for it.

This is how a project with its own identity lives inside a Monopress page without breaking its rules.

---

## 4. Type

Three faces from one family, the DM family by Colophon Foundry, all under the SIL Open Font Licence. One foundry drew them together, so their proportions agree.

| Face | Job | Rules |
|---|---|---|
| **DM Serif Display** (400) | Display | 32px and up only: titles, names, big numbers. Never body or UI. |
| **DM Sans** (300–600) | Reading | Body, descriptions, navigation, buttons. Everything people read. |
| **DM Mono** (300–500) | Metadata | The metadata voice: 11px, uppercase, tracked `0.12em`, in `--fg-3`. Catalogue numbers, kinds, dates, status, labels, rails. Also code and data. |

**Scale** (`--text-*`):

| Token | Size |
|---|---|
| `xs` | 11px |
| `sm` | 13px |
| `base` | 15px |
| `md` | 17px |
| `lg` | 20px |
| `xl` | 24px |
| `2xl` | 32px |
| `3xl` | 44px |
| `4xl` | 60px |
| `5xl` | 80px |

**Leading:**
- 1.1 for display (`--leading-tight`)
- 1.3 for UI text (`--leading-snug`)
- 1.5 for body (`--leading-normal`)
- 1.7 for captions and code (`--leading-relaxed`)

**Tracking:**
- −0.02em on display
- 0.12em on uppercase mono (`--tracking-wider`)

**Hierarchy** comes from size, weight and position, never from colour.

**Classes:**

| Class | Face and size |
|---|---|
| `.mp-display` / `.mp-h1` | serif, 60px |
| `.mp-h2` | serif, 44px |
| `.mp-h3` | sans semibold, 24px |
| `.mp-h4` | sans medium, 20px |
| `.mp-label` | **mono**, 11px, uppercase, tracked |
| `.mp-body` | sans, 15px |
| `.mp-body-sm` | sans, 13px |
| `.mp-caption` | sans, 11px |
| `.mp-code` | mono, 13px |
| `.mp-root` | base settings for a page |

---

## 5. Space and grid

**Spacing.** The base unit is 8px. The scale, in pixels, runs 4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 128 (`--space-1` … `--space-32`). Every vertical space is a multiple of 8.

**The 4 · 8 · 12 grid.** It follows the Material Design responsive pattern.

| Width | Columns | Gutter | Margin |
|---|---|---|---|
| ≥ 1024px | 12 | 24px | 40px |
| 640–1023px | 8 | 20px | 32px |
| < 640px | 4 | 16px | 20px |

- **Width:** content is capped at **1440px** (`--grid-max`) and centred. Media may bleed past it.
- **Section gaps:** 96px, or 64px on phones (`--section-gap`).
- **Structure:** use `.mp-frame` (the centred band) and `.mp-grid` (the columns). Never hand-roll layouts.

**Regions on 12 columns:**

| Region | Class | Columns | Use |
|---|---|---|---|
| Rail | `.mp-rail` | 1–2 | Mono metadata stack (the folio rail) |
| After rail | `.mp-after-rail` | 3–12 | Content beside the rail |
| Measure | `.mp-measure` | 3–8 | Long text, ≤ 680px (`--content-max`) |
| Aside | `.mp-aside` | 10–12 | Side column |

- **Tablet:** the measure and aside run from column 3 to the end.
- **Phones:** the rail folds into one line above the heading, and every region goes full width.

**Modules** are the page templates for feeds:

| Module | Class | Desktop span | Use |
|---|---|---|---|
| Lead | `.mp-lead` | 12 (media 8 + text 4) | The newest or most important piece; one per page |
| Feature | `.mp-feature` | 6 | Two side by side |
| Standard | `.mp-standard` | 4 | Three across; the workhorse |
| Brief | `.mp-brief` | 3 | Four across, text only |
| Line | `.mp-line` | 12, one line | A dated one-liner in the rail style |

- **Tablet:** Feature, Standard and Brief become 4 of 8.
- **Phones:** every module is full width.
- **Proportion:** spans keep their proportion until there's no room, then stack.
- **Varied sizes** are what make a feed read like a magazine. Never reflow a desktop feed into a uniform card grid.

**Media ratios:**
- **Lead:** 16:10.
- **Feature and Standard:** 4:3.
- **Phone screenshots:** 9:19.5 inside the same frame.

---

## 6. Shape and depth

**Radii:**

| Token | Size | Used for |
|---|---|---|
| `--radius-sm` | 2px | Tags, badges, **cards**, the shade switcher |
| `--radius-md` | 4px | Inputs |
| `--radius-lg` | 8px | Modals and sheets |
| `--radius-xl` | 16px | Large containers, rarely |
| `--radius-full` | — | Avatars and chips only |

**Borders:**
- 1px solid, always a role: `--border-subtle`, `--border` or `--border-strong`.
- No double borders, no decorative borders, and no coloured edge accents.

**Shadows** are only for things that float: menus, popovers and dialogs. Cards and panels are flat.

| Token | Use | Strength |
|---|---|---|
| `--shadow-1` | tooltips and small popovers | small |
| `--shadow-2` | dropdowns | medium |
| `--shadow-3` | modals | large |

A shadow is the shade's darkest step at low opacity.

**Backgrounds:**
- Flat fills only: no gradients, no textures, no images behind UI chrome.
- **Blur** is for overlays and sticky headers only: `backdrop-filter: blur(8px)` over `--blur-surface`.

---

## 7. Motion and states

**Timing:**

| Token | Value | Used for |
|---|---|---|
| `--transition-fast` | 150ms ease-out | UI feedback |
| `--transition-base` | 250ms ease | Overlays entering and leaving |
| `--transition-slow` | 400ms ease | Slow drawn motion |

- No bounces and no spring physics. Nothing animates unless it has to.
- **Reduced motion:** under `prefers-reduced-motion: reduce`, everything is still, including drawn covers.

**States:**
- **Hover:** colour moves up the ramp toward ink (e.g. `--fg-3` → `--fg`). Titles underline (1px, offset 6px), and borders strengthen to `--border-strong`. Nothing moves.
- **Press:** interactive controls (buttons, chips, swatches, actions) take `--accent-active` and `transform: scale(0.98)`. That's the felt press.
- **Focus:** `focus-visible` shows a 2px `--accent` outline. Focus is never removed without a replacement.
- **Disabled:** `--fg-disabled`, with no hover or press.

---

## 8. Icons and imagery

**Icons: [Lucide](https://lucide.dev).**
- **Version:** pin an exact version, installed with the project. Never load `@latest` from a CDN.
- **Stroke and canvas:**
  - Stroke only, never filled.
  - Round caps and joins, which is Lucide's own rule ([guide](https://lucide.dev/guide/design/icon-design-guide)).
  - **1.5px stroke.** Lucide's default is 2px ([source](https://lucide.dev/guide/react/basics/stroke-width)), so set it explicitly.
  - 24 × 24 canvas.
- **Sizes:** 16px inline with text, 20px in UI chrome, 24px standalone.
- **Colour:** `currentColor`, so an icon always matches the text around it.
- **One-off drawings:** inline SVG is fine, under the same stroke rules.
- **Never:** emoji, Unicode symbols or icon fonts in place of icons in UI chrome. Functional emoji in content follow §2.

**Imagery:**
- **Photos:** where used, desaturated or tinted toward the shade, and high contrast. Never lifestyle stock photos.
- **Drawn covers:** inline SVG drawn in the shade's own ink, so they follow every shade.
- **Typographic cover:** when an item has no image, its catalogue number is set huge in the display serif on `--surface`, with the kind label top-left in mono. The page never needs stock imagery and never looks unfinished.

---

## 9. Patterns

- **Masthead:** 56px tall, blurred over `--blur-surface`. The name sits left in the display serif; section links sit right in sans.
- **Folio line:** a row of mono metadata above a title, such as `NO. 001 · SOFTWARE · LIVE`.
- **Catalogue number:** `No. 001` in mono, on every card and piece. It's permanent.
- **Folio rail:** the mono metadata stack in the rail of a header.
- **Card:**
  - **Content:** cover, folio line, serif title, dek.
  - **Link:** the whole card is one link.
  - **Style:** 1px `--border-subtle`, `--radius-sm`, no shadow.
  - **Hover:** underlines the title and strengthens the cover's border.
  - **Rows:** cards in a row share a top edge, so a longer dek never shifts a neighbour's cover.
  - **Lead card:** media across eight columns and text across four, on the page's own grid.
- **Action:** a link that does something, in mono with a bottom border and a trailing `→`.
- **Button:** a plain bordered control in sans, for actions inside a tool.
- **Facts:** a label/value list, with labels in the mono voice.
- **Chip:** a pill-shaped toggle in sans with a mono count. The chosen chip is filled with the ink colour.
- **Badge:** a small mono label for status or category. It takes a functional role's three tokens (§3.5), or stays neutral.
- **Table:** mono headers in the metadata voice, hairline rows, and figures right-aligned in tabular numerals.
- **Form field:** a mono label, the control, then a hint in caption size. Inputs, text areas and selects are 40px tall, with a 1px `--border`, `--radius-md` and `--surface` fill, and the 2px `--accent` focus outline. An invalid field takes a `--fn-destructive` border, and its message says what to do. Checkboxes and radios are native controls in `--accent`.
- **Shade switcher:**
  - **Layout:** one strip of 20px squares touching edge to edge, inside a `--radius-sm` frame with a 1px `--border` ring.
  - **Each square** carries its own `data-shade` and shows that shade's paper with a serif "A" in its ink.
  - **The active square** is outlined in its own ink.
  - **Hover** moves nothing.
  - **Grouping:** squares are grouped by mood.
- **Colophon:** the footer. It's one slim line, and the shade switcher lives in it.

---

## 10. In apps

- **Sidebar:** where an app needs one, use a fixed 240px sidebar (`--sidebar-width`) on `--bg-subtle`, with the nav in groups under mono labels. The current item is `--fg` on `--surface`. On phones the sidebar becomes a top bar and the nav scrolls sideways.
- **Stat:** a figure in the display serif with a mono label above it, and an optional change below in mono. A change may take a functional role, but it always carries its sign (+ or −), so colour is never the only signal.
- **Data:** numbers in tables and figures use tabular numerals (`font-variant-numeric: tabular-nums`). Columns of figures align right.
- **Status and categories** use functional colour (§3.5): `--fn-*` roles, never literals.
- **Density** may tighten inside data views. The 8px rhythm still governs the spaces between components, and type never goes below `--text-xs`.

### 10.1 Dense views

Parts for screens that hold a lot at once, such as dashboards and portfolios (`css/data.css`).

- **Tabs** (`.mp-tabs`, `.mp-tab`): an underlined row under a hairline. The chosen tab is ink with a 2px `--accent` underline.
  - **Tabs that switch panels in place** use `role="tablist"`, `role="tab"` and `aria-selected`. The arrow keys move between them.
  - **Tabs that go to another page** are links with `aria-current="page"`.
  - **Too many to fit:** the row scrolls sideways.
- **Panel** (`.mp-panel`): a column of sections ruled by hairlines, for a side panel or a pane.
  - **A scrolling section** (`--scroll`) takes the spare height and scrolls on its own, so the head and foot stay put. On phones the page scrolls instead.
  - **Groups** inside a section are spaced, not boxed, and each starts with a mono label.
  - **A figure** (`.mp-panel-figure`) is set in the display serif.
- **Filter rows** (`.mp-filter`, `.mp-filter-row`): a category dot, a label, a value and a share, both in mono.
  - **The chosen row** sits on `--accent-subtle`.
  - **Choosing several at once:** each row is a `<label>` around a native checkbox.
- **Panes** (`.mp-panes`, `.mp-pane`): columns that scroll on their own, split by hairlines.
  - **A narrow pane** keeps a fixed width (`--pane-width`, 360px by default).
  - **Below 1024px** the panes stack and the page scrolls.
- **Dense table** (`.mp-table--dense`): the table at `--text-xs`, with figures in mono and tighter rows.
  - **A total row** goes in `<tfoot>`, ruled above in `--border` and set in `--fg`.
  - **A second line** in a cell (`.mp-cell-sub`) carries a share or a note, in `--fg-3`.
  - **Gains and losses** take `.mp-up` and `.mp-down`, and always carry their sign.
- **Disclosure** (`.mp-disclosure`): a row that opens to show more, built on native `<details>`. A mono `+` or `−` marks it, and rows are ruled by hairlines.
- **Meter** (`.mp-meter`): a range bar.
  - **What it holds:** zones, a fill in the category colour, a hatched slice, marks, and labels underneath.
  - **Positions** are percentages, passed as custom properties (`--from`, `--to`, `--at`), never as colours.
  - **Accessibility:** it carries `role="img"` and an `aria-label` that says what it shows.
- **Legend** (`.mp-legend`): what each line or colour in a chart means. A swatch is a line, a dashed line (for something implied or projected), or a dot.
- **Category colour:** `.mp-cat-1` … `.mp-cat-4` sets `--cat` for whatever sits inside it: a dot, a legend swatch, a meter, or a badge.

---

## 11. Token reference

**Classes** take the `mp-` prefix. **Tokens** are short and unprefixed, so they're easy to theme.

| Tier | Tokens |
|---|---|
| Ramp (per shade) | `--scale-0` … `--scale-10` (paper → ink), optional `--scale-hi` |
| Roles (per shade) | Paper, lines, ink, accent and depth, as in §3.2 |
| Functional (per shade) | `--fn-<role>`, `--fn-<role>-subtle`, `--fn-<role>-line`, for `success`, `warning`, `destructive` and `cat-1` … `cat-4` |
| Type | `--font-display`, `--font-ui`, `--font-mono`; `--text-xs` … `--text-5xl`; `--weight-light` … `--weight-semibold`; `--leading-*`; `--tracking-*` |
| Space | `--space-1` … `--space-32` |
| Shape | `--radius-sm`, `--radius-md`, `--radius-lg`, `--radius-xl`, `--radius-full` |
| Motion | `--transition-fast`, `--transition-base`, `--transition-slow` |
| Layout | `--grid-cols`, `--grid-gutter`, `--grid-margin`, `--grid-max`, `--baseline`, `--section-gap`, `--content-max`, `--sidebar-width` |

Each shade's ramp values live in the token source. The spec defines the roles and rules, and the source defines the values.
