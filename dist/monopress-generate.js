// Monopress 0.4.1. Built from js/generate.js by scripts/build. Do not edit.
// Monopress shade generator, for the browser. A port of scripts/mp_tokens.py's
// generate_shade() and of the build's shade CSS, so a page can make a shade live.
// scripts/build writes it to dist/monopress-generate.js with the constants filled in
// from tokens/ and mp_tokens.py; scripts/check holds it to the Python output exactly.
//
//   import { generateShade, shadeCss, slug } from "./monopress-generate.js";
//   const doc = generateShade(150, 0.1, "day", "Forest");  // the .tokens document
//   const css = shadeCss(doc);                            // [data-shade="forest"] { ... }

const DATA = {
  "version": "0.4.1",
  "ext": "monopress",
  "contrastPairs": [
    [
      "fg",
      "bg",
      4.5
    ],
    [
      "fg",
      "surface",
      4.5
    ],
    [
      "fg",
      "surface-raised",
      4.5
    ],
    [
      "fg-2",
      "bg",
      4.5
    ],
    [
      "fg-2",
      "surface",
      4.5
    ],
    [
      "fg-3",
      "bg",
      4.5
    ],
    [
      "fg-inverse",
      "accent",
      4.5
    ],
    [
      "accent",
      "bg",
      3.0
    ]
  ],
  "fnMinContrast": 4.5,
  "fnSubtleMix": 0.12,
  "fnLineMix": 0.4,
  "functional": {
    "success": {
      "hue": 155,
      "chroma": 0.11,
      "contrast": null
    },
    "warning": {
      "hue": 65,
      "chroma": 0.12,
      "contrast": null
    },
    "destructive": {
      "hue": 26,
      "chroma": 0.17,
      "contrast": null
    },
    "cat-1": {
      "hue": 330,
      "chroma": 0.16,
      "contrast": 5.5
    },
    "cat-2": {
      "hue": 270,
      "chroma": 0.16,
      "contrast": 3.0
    },
    "cat-3": {
      "hue": 240,
      "chroma": 0.16,
      "contrast": 6.5
    },
    "cat-4": {
      "hue": 45,
      "chroma": 0.16,
      "contrast": 3.0
    }
  },
  "gen": {
    "lightness": {
      "night": [
        0.149,
        0.179,
        0.234,
        0.305,
        0.389,
        0.487,
        0.614,
        0.742,
        0.859,
        0.937,
        0.973
      ],
      "day": [
        0.968,
        0.94,
        0.904,
        0.837,
        0.743,
        0.636,
        0.525,
        0.412,
        0.307,
        0.23,
        0.177
      ]
    },
    "chromaShape": {
      "night": [
        0.249,
        0.309,
        0.495,
        0.668,
        0.853,
        1.0,
        0.781,
        0.501,
        0.29,
        0.131,
        0.066
      ],
      "day": [
        0.236,
        0.338,
        0.462,
        0.647,
        0.887,
        1.0,
        0.81,
        0.629,
        0.365,
        0.219,
        0.141
      ]
    },
    "hi": [
      0.99,
      0.1
    ],
    "tintMin": 0.03,
    "nudge": 0.005
  },
  "roles": {
    "night-tinted": {
      "$type": "color",
      "bg": {
        "$value": "{scale.1}"
      },
      "bg-subtle": {
        "$value": "{scale.0}"
      },
      "surface": {
        "$value": "{scale.2}"
      },
      "surface-raised": {
        "$value": "{scale.3}"
      },
      "border": {
        "$value": "{scale.3}"
      },
      "border-subtle": {
        "$value": "{scale.2}"
      },
      "border-strong": {
        "$value": "{scale.4}"
      },
      "fg": {
        "$value": "{scale.10}"
      },
      "fg-2": {
        "$value": "{scale.8}"
      },
      "fg-3": {
        "$value": "{scale.7}"
      },
      "fg-disabled": {
        "$value": "{scale.5}"
      },
      "fg-inverse": {
        "$value": "{scale.1}"
      },
      "accent": {
        "$value": "{scale.6}"
      },
      "accent-hover": {
        "$value": "{scale.7}"
      },
      "accent-active": {
        "$value": "{scale.5}"
      },
      "accent-subtle": {
        "$value": "{scale.5}",
        "$extensions": {
          "monopress": {
            "alpha": 0.15
          }
        }
      },
      "shadow-1": {
        "$type": "shadow",
        "$value": {
          "color": "{scale.0}",
          "offsetX": {
            "value": 0,
            "unit": "px"
          },
          "offsetY": {
            "value": 1,
            "unit": "px"
          },
          "blur": {
            "value": 3,
            "unit": "px"
          },
          "spread": {
            "value": 0,
            "unit": "px"
          }
        },
        "$extensions": {
          "monopress": {
            "alpha": 0.4
          }
        }
      },
      "shadow-2": {
        "$type": "shadow",
        "$value": {
          "color": "{scale.0}",
          "offsetX": {
            "value": 0,
            "unit": "px"
          },
          "offsetY": {
            "value": 4,
            "unit": "px"
          },
          "blur": {
            "value": 16,
            "unit": "px"
          },
          "spread": {
            "value": 0,
            "unit": "px"
          }
        },
        "$extensions": {
          "monopress": {
            "alpha": 0.5
          }
        }
      },
      "shadow-3": {
        "$type": "shadow",
        "$value": {
          "color": "{scale.0}",
          "offsetX": {
            "value": 0,
            "unit": "px"
          },
          "offsetY": {
            "value": 8,
            "unit": "px"
          },
          "blur": {
            "value": 32,
            "unit": "px"
          },
          "spread": {
            "value": 0,
            "unit": "px"
          }
        },
        "$extensions": {
          "monopress": {
            "alpha": 0.6
          }
        }
      },
      "overlay-bg": {
        "$value": "{scale.0}",
        "$extensions": {
          "monopress": {
            "alpha": 0.72
          }
        }
      },
      "blur-surface": {
        "$value": "{scale.1}",
        "$extensions": {
          "monopress": {
            "alpha": 0.85
          }
        }
      }
    },
    "night-grey": {
      "$type": "color",
      "bg": {
        "$value": "{scale.1}"
      },
      "bg-subtle": {
        "$value": "{scale.0}"
      },
      "surface": {
        "$value": "{scale.2}"
      },
      "surface-raised": {
        "$value": "{scale.3}"
      },
      "border": {
        "$value": "{scale.3}"
      },
      "border-subtle": {
        "$value": "{scale.2}"
      },
      "border-strong": {
        "$value": "{scale.4}"
      },
      "fg": {
        "$value": "{scale.10}"
      },
      "fg-2": {
        "$value": "{scale.8}"
      },
      "fg-3": {
        "$value": "{scale.6}"
      },
      "fg-disabled": {
        "$value": "{scale.5}"
      },
      "fg-inverse": {
        "$value": "{scale.1}"
      },
      "accent": {
        "$value": "{scale.9}"
      },
      "accent-hover": {
        "$value": "{scale.10}"
      },
      "accent-active": {
        "$value": "{scale.8}"
      },
      "accent-subtle": {
        "$value": "{scale.10}",
        "$extensions": {
          "monopress": {
            "alpha": 0.06
          }
        }
      },
      "shadow-1": {
        "$type": "shadow",
        "$value": {
          "color": "{scale.0}",
          "offsetX": {
            "value": 0,
            "unit": "px"
          },
          "offsetY": {
            "value": 1,
            "unit": "px"
          },
          "blur": {
            "value": 3,
            "unit": "px"
          },
          "spread": {
            "value": 0,
            "unit": "px"
          }
        },
        "$extensions": {
          "monopress": {
            "alpha": 0.6
          }
        }
      },
      "shadow-2": {
        "$type": "shadow",
        "$value": {
          "color": "{scale.0}",
          "offsetX": {
            "value": 0,
            "unit": "px"
          },
          "offsetY": {
            "value": 4,
            "unit": "px"
          },
          "blur": {
            "value": 16,
            "unit": "px"
          },
          "spread": {
            "value": 0,
            "unit": "px"
          }
        },
        "$extensions": {
          "monopress": {
            "alpha": 0.7
          }
        }
      },
      "shadow-3": {
        "$type": "shadow",
        "$value": {
          "color": "{scale.0}",
          "offsetX": {
            "value": 0,
            "unit": "px"
          },
          "offsetY": {
            "value": 8,
            "unit": "px"
          },
          "blur": {
            "value": 32,
            "unit": "px"
          },
          "spread": {
            "value": 0,
            "unit": "px"
          }
        },
        "$extensions": {
          "monopress": {
            "alpha": 0.8
          }
        }
      },
      "overlay-bg": {
        "$value": "{scale.0}",
        "$extensions": {
          "monopress": {
            "alpha": 0.8
          }
        }
      },
      "blur-surface": {
        "$value": "{scale.1}",
        "$extensions": {
          "monopress": {
            "alpha": 0.88
          }
        }
      }
    },
    "day-tinted": {
      "$type": "color",
      "bg": {
        "$value": "{scale.0}"
      },
      "bg-subtle": {
        "$value": "{scale.hi}"
      },
      "surface": {
        "$value": "{scale.hi}"
      },
      "surface-raised": {
        "$value": "{scale.0}"
      },
      "border": {
        "$value": "{scale.2}"
      },
      "border-subtle": {
        "$value": "{scale.1}"
      },
      "border-strong": {
        "$value": "{scale.3}"
      },
      "fg": {
        "$value": "{scale.10}"
      },
      "fg-2": {
        "$value": "{scale.7}"
      },
      "fg-3": {
        "$value": "{scale.6}"
      },
      "fg-disabled": {
        "$value": "{scale.4}"
      },
      "fg-inverse": {
        "$value": "{scale.0}"
      },
      "accent": {
        "$value": "{scale.9}"
      },
      "accent-hover": {
        "$value": "{scale.10}"
      },
      "accent-active": {
        "$value": "{scale.8}"
      },
      "accent-subtle": {
        "$value": "{scale.6}",
        "$extensions": {
          "monopress": {
            "alpha": 0.14
          }
        }
      },
      "shadow-1": {
        "$type": "shadow",
        "$value": {
          "color": "{scale.10}",
          "offsetX": {
            "value": 0,
            "unit": "px"
          },
          "offsetY": {
            "value": 1,
            "unit": "px"
          },
          "blur": {
            "value": 3,
            "unit": "px"
          },
          "spread": {
            "value": 0,
            "unit": "px"
          }
        },
        "$extensions": {
          "monopress": {
            "alpha": 0.12
          }
        }
      },
      "shadow-2": {
        "$type": "shadow",
        "$value": {
          "color": "{scale.10}",
          "offsetX": {
            "value": 0,
            "unit": "px"
          },
          "offsetY": {
            "value": 4,
            "unit": "px"
          },
          "blur": {
            "value": 16,
            "unit": "px"
          },
          "spread": {
            "value": 0,
            "unit": "px"
          }
        },
        "$extensions": {
          "monopress": {
            "alpha": 0.16
          }
        }
      },
      "shadow-3": {
        "$type": "shadow",
        "$value": {
          "color": "{scale.10}",
          "offsetX": {
            "value": 0,
            "unit": "px"
          },
          "offsetY": {
            "value": 8,
            "unit": "px"
          },
          "blur": {
            "value": 32,
            "unit": "px"
          },
          "spread": {
            "value": 0,
            "unit": "px"
          }
        },
        "$extensions": {
          "monopress": {
            "alpha": 0.2
          }
        }
      },
      "overlay-bg": {
        "$value": "{scale.9}",
        "$extensions": {
          "monopress": {
            "alpha": 0.45
          }
        }
      },
      "blur-surface": {
        "$value": "{scale.0}",
        "$extensions": {
          "monopress": {
            "alpha": 0.88
          }
        }
      }
    },
    "day-grey": {
      "$type": "color",
      "bg": {
        "$value": "{scale.0}"
      },
      "bg-subtle": {
        "$value": "{scale.hi}"
      },
      "surface": {
        "$value": "{scale.hi}"
      },
      "surface-raised": {
        "$value": "{scale.0}"
      },
      "border": {
        "$value": "{scale.2}"
      },
      "border-subtle": {
        "$value": "{scale.1}"
      },
      "border-strong": {
        "$value": "{scale.3}"
      },
      "fg": {
        "$value": "{scale.10}"
      },
      "fg-2": {
        "$value": "{scale.7}"
      },
      "fg-3": {
        "$value": "{scale.6}"
      },
      "fg-disabled": {
        "$value": "{scale.4}"
      },
      "fg-inverse": {
        "$value": "{scale.0}"
      },
      "accent": {
        "$value": "{scale.9}"
      },
      "accent-hover": {
        "$value": "{scale.10}"
      },
      "accent-active": {
        "$value": "{scale.8}"
      },
      "accent-subtle": {
        "$value": "{scale.10}",
        "$extensions": {
          "monopress": {
            "alpha": 0.05
          }
        }
      },
      "shadow-1": {
        "$type": "shadow",
        "$value": {
          "color": "{scale.10}",
          "offsetX": {
            "value": 0,
            "unit": "px"
          },
          "offsetY": {
            "value": 1,
            "unit": "px"
          },
          "blur": {
            "value": 3,
            "unit": "px"
          },
          "spread": {
            "value": 0,
            "unit": "px"
          }
        },
        "$extensions": {
          "monopress": {
            "alpha": 0.08
          }
        }
      },
      "shadow-2": {
        "$type": "shadow",
        "$value": {
          "color": "{scale.10}",
          "offsetX": {
            "value": 0,
            "unit": "px"
          },
          "offsetY": {
            "value": 4,
            "unit": "px"
          },
          "blur": {
            "value": 16,
            "unit": "px"
          },
          "spread": {
            "value": 0,
            "unit": "px"
          }
        },
        "$extensions": {
          "monopress": {
            "alpha": 0.1
          }
        }
      },
      "shadow-3": {
        "$type": "shadow",
        "$value": {
          "color": "{scale.10}",
          "offsetX": {
            "value": 0,
            "unit": "px"
          },
          "offsetY": {
            "value": 8,
            "unit": "px"
          },
          "blur": {
            "value": 32,
            "unit": "px"
          },
          "spread": {
            "value": 0,
            "unit": "px"
          }
        },
        "$extensions": {
          "monopress": {
            "alpha": 0.14
          }
        }
      },
      "overlay-bg": {
        "$value": "{scale.0}",
        "$extensions": {
          "monopress": {
            "alpha": 0.72
          }
        }
      },
      "blur-surface": {
        "$value": "{scale.hi}",
        "$extensions": {
          "monopress": {
            "alpha": 0.9
          }
        }
      }
    }
  }
};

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
