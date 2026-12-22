// Monopress shade generator, for the browser. A port of scripts/mp_tokens.py's
// generate_shade() and of the build's shade CSS, so a page can make a shade live.
// scripts/build writes it to dist/monopress-generate.js with the constants filled in
// from tokens/ and mp_tokens.py; scripts/check holds it to the Python output exactly.
//
//   import { generateShade, shadeCss, slug } from "./monopress-generate.js";
//   const doc = generateShade(150, 0.1, "day", "Forest");  // the .tokens document
//   const css = shadeCss(doc);                            // [data-shade="forest"] { ... }

const DATA = __MONOPRESS_DATA__;

export const VERSION = DATA.version;
export const CONTRAST_PAIRS = DATA.contrastPairs;

// ------------------------------------------------------------- Python-compatible rounding

// Python's round(x): ties go to the even integer.
function roundHalfEven(x) {
  const f = Math.floor(x), d = x - f;
  if (d > 0.5) return f + 1;
  if (d < 0.5) return f;
  return f % 2 === 0 ? f : f + 1;
}

// Python's round(x, n): the nearest decimal, from the float's exact value.
function roundTo(x, n) {
  return Number(x.toFixed(n));
}

// Python's "%g": six significant digits, no trailing zeros.
function fmtG(x) {
  return String(Number(x.toPrecision(6)));
}

// ------------------------------------------------------------- colour maths

const toLinear = (c) => (c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4);
const toGamma = (c) => (c <= 0.0031308 ? 12.92 * c : 1.055 * c ** (1 / 2.4) - 0.055);
const DEG = Math.PI / 180;

export function hexToRgb(h) {
  return [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16) / 255);
}

export function rgbToHex(rgb) {
  return "#" + rgb.map((c) => roundHalfEven(Math.max(0, Math.min(1, c)) * 255).toString(16).padStart(2, "0")).join("");
}

export function oklchToRgb(L, C, H) {
  const a = C * Math.cos(H * DEG), b = C * Math.sin(H * DEG);
  const l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3;
  const m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3;
  const s = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3;
  const lin = [
    4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
    -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
    -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s,
  ];
  return lin.map((c) => (c < 0 ? -toGamma(-c) : toGamma(c)));
}

export const inGamut = (rgb, eps = 1e-6) => rgb.every((c) => c >= -eps && c <= 1 + eps);
export const oklchToHex = (L, C, H) => rgbToHex(oklchToRgb(L, C, H));

export function luminance(h) {
  const [r, g, b] = hexToRgb(h).map(toLinear);
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
}

// WCAG 2 contrast ratio between two hex colours.
export function contrast(a, b) {
  const [la, lb] = [luminance(a), luminance(b)].sort((x, y) => y - x);
  return (la + 0.05) / (lb + 0.05);
}

export function mix(a, b, t) {
  const ra = hexToRgb(a), rb = hexToRgb(b);
  return rgbToHex(ra.map((x, i) => x + (rb[i] - x) * t));
}

export function rgba(h, alpha) {
  const [r, g, b] = hexToRgb(h).map((c) => roundHalfEven(c * 255));
  return `rgba(${r}, ${g}, ${b}, ${fmtG(alpha)})`;
}

// Largest chroma <= want that stays in sRGB at this lightness and hue.
export function maxChroma(L, H, want) {
  if (inGamut(oklchToRgb(L, want, H))) return want;
  let lo = 0, hi = want;
  for (let i = 0; i < 30; i++) {
    const mid = (lo + hi) / 2;
    if (inGamut(oklchToRgb(L, mid, H))) lo = mid; else hi = mid;
  }
  return lo;
}

// A functional role's colour on this paper: [hex, subtle, line, chroma]. With no target it's a status
// role, legible as text on the paper and on its own tint; with one, a category role for marks, which
// meets that ratio against the paper (mp_tokens.solve_functional).
export function solveFunctional(hue, chroma, bg, night, target = null) {
  for (let i = 0; i <= 1000; i++) {
    const L = (night ? i : 1000 - i) / 1000;
    const c = maxChroma(L, hue, chroma);
    const h = oklchToHex(L, c, hue);
    const subtle = mix(bg, h, DATA.fnSubtleMix);
    const ok = target == null
      ? contrast(h, bg) >= DATA.fnMinContrast && contrast(h, subtle) >= DATA.fnMinContrast
      : contrast(h, bg) >= target
    if (ok) {
      return [h, subtle, mix(bg, h, DATA.fnLineMix), c];
    }
  }
  throw new Error(`no legible colour for hue ${hue} on ${bg}`);
}

// ------------------------------------------------------------- the generator

function step(L, C, H) {
  const c = maxChroma(L, H, C);
  const l4 = roundTo(L, 4), c4 = roundTo(c, 4), h2 = roundTo(H, 2);
  return { $value: { colorSpace: "oklch", components: [l4, c4, c > 0 ? h2 : "none"], hex: oklchToHex(l4, c4, c > 0 ? h2 : 0) } };
}

const stepOf = (role) => role.$value.slice("{scale.".length, -1);

// A complete shade document, the same shape as tokens/shades/*.tokens.
// hue: OKLCH hue angle. strength: peak OKLCH chroma, 0 for grey. mode: "night" or "day".
export function generateShade(hue, strength, mode, name = "Custom") {
  const g = DATA.gen;
  if (!(mode in g.lightness)) throw new Error(`mode is night or day, not ${JSON.stringify(mode)}`);
  hue = ((Number(hue) % 360) + 360) % 360;
  strength = Math.max(0, Number(strength));
  const Ls = g.lightness[mode].slice();
  const shape = g.chromaShape[mode];
  const tinted = strength >= g.tintMin;
  const roles = JSON.parse(JSON.stringify(DATA.roles[`${mode}-${tinted ? "tinted" : "grey"}`]));
  const towardInk = mode === "night" ? 1 : -1;
  const adjusted = {};

  const buildScale = () => {
    const sc = {};
    Ls.forEach((L, i) => { sc[String(i)] = step(L, strength * shape[i], hue); });
    if (mode === "day") sc.hi = step(g.hi[0], strength * g.hi[1], hue);
    return sc;
  };

  let scale = buildScale();
  let solved = false;
  for (let n = 0; n < 200; n++) {
    let miss = null;
    for (const [fg, bg, need] of CONTRAST_PAIRS) {
      const a = stepOf(roles[fg]), b = stepOf(roles[bg]);
      if (contrast(scale[a].$value.hex, scale[b].$value.hex) < need) {
        const rank = (k) => (k === "hi" ? -1 : Number(k));
        miss = rank(b) > rank(a) ? b : a;
        break;
      }
    }
    if (miss === null) { solved = true; break; }
    const i = Number(miss);
    Ls[i] = Math.min(1, Math.max(0, Ls[i] + towardInk * g.nudge));
    for (let j = i + 1; j < 11; j++) {
      if ((Ls[j] - Ls[j - 1]) * towardInk < 0.005) Ls[j] = Ls[j - 1] + towardInk * 0.005;
    }
    adjusted[String(i)] = roundTo(Ls[i] - g.lightness[mode][i], 4);
    scale = buildScale();
  }
  if (!solved) throw new Error(`no legible shade for hue ${hue}, strength ${strength}, ${mode}`);

  const generated = { hue: roundTo(hue, 2), strength: roundTo(strength, 4) };
  if (Object.keys(adjusted).length) generated.adjusted = adjusted;
  return {
    $description: `${name}: a generated ${mode} shade, hue ${fmtG(roundTo(hue, 2))}, strength ${fmtG(roundTo(strength, 4))}.`,
    $extensions: { [DATA.ext]: { name, mode, generated } },
    scale: { $type: "color", $description: "Paper (0) to ink (10).", ...scale },
    role: roles,
  };
}

export function slug(name) {
  return name.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "") || "custom";
}

const dim = (v) => `${fmtG(v.value)}${v.unit}`;

// The shade's custom properties as [name, value] pairs, in the order the build writes them.
export function shadeVars(doc) {
  const rows = [];
  const ramp = {};
  for (const [k, t] of Object.entries(doc.scale)) {
    if (k.startsWith("$")) continue;
    ramp[k] = t.$value.hex;
    rows.push([`scale-${k}`, t.$value.hex]);
  }
  for (const [role, t] of Object.entries(doc.role)) {
    if (role.startsWith("$")) continue;
    const a = t.$extensions?.[DATA.ext]?.alpha;
    if (t.$type === "shadow") {
      const v = t.$value;
      const col = ramp[stepOf({ $value: v.color })];
      rows.push([role, `${dim(v.offsetX)} ${dim(v.offsetY)} ${dim(v.blur)} ${dim(v.spread)} ${rgba(col, a)}`]);
      continue;
    }
    const k = stepOf(t);
    rows.push([role, a == null ? `var(--scale-${k})` : rgba(ramp[k], a)]);
  }
  const bg = ramp[stepOf(doc.role.bg)];
  const night = doc.$extensions[DATA.ext].mode === "night";
  for (const [role, spec] of Object.entries(DATA.functional)) {
    const [h, subtle, line] = solveFunctional(spec.hue, spec.chroma, bg, night, spec.contrast);
    rows.push([`fn-${role}`, h], [`fn-${role}-subtle`, subtle], [`fn-${role}-line`, line]);
  }
  return rows;
}

// The CSS block for a shade: load it after monopress.css and set data-shade="<slug>".
export function shadeCss(doc, name = slug(doc.$extensions[DATA.ext].name)) {
  const body = shadeVars(doc).map(([k, v]) => `  --${k}: ${v};`).join("\n");
  return `[data-shade="${name}"] {\n${body}\n}\n`;
}
