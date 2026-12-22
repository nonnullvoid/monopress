"""Monopress token loading, colour maths and the functional-colour solver.

Standard library only. Used by scripts/build and scripts/check.
"""

import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOKENS = ROOT / "tokens"
EXT = "monopress"  # our $extensions key

# Functional colour: text meets this against --bg and against its own -subtle tint.
FN_MIN_CONTRAST = 4.5
FN_SUBTLE_MIX = 0.12  # share of the role colour in -subtle (the rest is --bg)
FN_LINE_MIX = 0.40    # share of the role colour in -line

# ---------------------------------------------------------------- colour maths


def _to_linear(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _to_gamma(c):
    return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055


def hex_to_rgb(h):
    return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))


def rgb_to_hex(rgb):
    return "#" + "".join("%02x" % round(max(0.0, min(1.0, c)) * 255) for c in rgb)


def hex_to_oklch(h):
    r, g, b = (_to_linear(c) for c in hex_to_rgb(h))
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l, m, s = (math.copysign(abs(x) ** (1 / 3), x) for x in (l, m, s))
    L = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s
    a = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    b2 = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    return L, math.hypot(a, b2), math.degrees(math.atan2(b2, a)) % 360


def oklch_to_rgb(L, C, H):
    """OKLCH to gamma-encoded sRGB, unclamped (values outside 0..1 are out of gamut)."""
    a, b = C * math.cos(math.radians(H)), C * math.sin(math.radians(H))
    l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    lin = (
        4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
        -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
        -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s,
    )
    return tuple(math.copysign(_to_gamma(abs(c)), c) for c in lin)


def in_gamut(rgb, eps=1e-6):
    return all(-eps <= c <= 1 + eps for c in rgb)


def oklch_to_hex(L, C, H):
    return rgb_to_hex(oklch_to_rgb(L, C, H))


def luminance(h):
    r, g, b = (_to_linear(c) for c in hex_to_rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    """WCAG 2 contrast ratio between two hex colours."""
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def mix(a, b, t):
    """Mix hex a toward hex b by t (0..1), in sRGB, like color-mix(in srgb, a, b t)."""
    ra, rb = hex_to_rgb(a), hex_to_rgb(b)
    return rgb_to_hex(tuple(x + (y - x) * t for x, y in zip(ra, rb)))


def rgba(h, alpha):
    r, g, b = (round(c * 255) for c in hex_to_rgb(h))
    return "rgba(%d, %d, %d, %s)" % (r, g, b, ("%g" % alpha))


# ---------------------------------------------------------------- loading


def load(path):
    return json.loads(Path(path).read_text())


def walk(group, prefix=()):
    """Yield (path tuple, token dict, inherited $type) for every token in a group."""

    def rec(node, path, typ):
        typ = node.get("$type", typ)
        if "$value" in node:
            yield path, node, typ
            return
        for k, v in node.items():
            if not k.startswith("$") and isinstance(v, dict):
                yield from rec(v, path + (k,), typ)

    yield from rec(group, prefix, None)


def resolver():
    return load(TOKENS / "monopress.resolver.json")


def shade_names():
    return list(resolver()["modifiers"]["shade"]["contexts"])


def default_shade():
    return resolver()["modifiers"]["shade"]["default"]


def load_core():
    """The core set (base + functional), merged in resolver order."""
    merged = {}
    for src in resolver()["sets"]["core"]["sources"]:
        merged.update(load(TOKENS / src["$ref"]))
    return merged


def load_shade(name):
    ctx = resolver()["modifiers"]["shade"]["contexts"][name]
    merged = {}
    for src in ctx:
        merged.update(load(TOKENS / src["$ref"]))
    return merged


REF = re.compile(r"^\{([^{}]+)\}$")


def resolve_ref(doc, ref):
    node = doc
    for part in REF.match(ref).group(1).split("."):
        node = node[part]
    val = node["$value"]
    return resolve_ref(doc, val) if isinstance(val, str) and REF.match(val) else val


def alpha_of(tok):
    return tok.get("$extensions", {}).get(EXT, {}).get("alpha")


# ---------------------------------------------------------------- functional colour


def max_chroma(L, H, want):
    """Largest chroma <= want that stays in sRGB at this lightness and hue."""
    if in_gamut(oklch_to_rgb(L, want, H)):
        return want
    lo, hi = 0.0, want
    for _ in range(30):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if in_gamut(oklch_to_rgb(L, mid, H)) else (lo, mid)
    return lo


def fn_spec(spec):
    """A functional role's token as (hue, chroma, contrast target or None).

    No target: a status role, used as text, so it meets FN_MIN_CONTRAST on --bg and on its own
    -subtle tint. A target: a category role, used for marks (lines, dots, fills) beside text in the
    ink colours, so it meets only that ratio against --bg (3 is WCAG's minimum for graphics). Each
    category has its own target, so the four sit at different lightnesses and stay apart.
    """
    t = spec.get("contrast")
    return spec["hue"]["$value"], spec["chroma"]["$value"], (t["$value"] if t else None)


def solve_functional(hue, chroma, bg, night, target=None):
    """Find the role colour nearest the paper that still reads.

    Walk lightness from the paper's end toward the ink's end and take the first colour that meets
    the role's contrast: for a status role (target None), FN_MIN_CONTRAST against --bg and against
    its own -subtle tint; for a category role, target against --bg. Returns (hex, subtle hex,
    line hex, chroma used).
    """
    steps = [i / 1000 for i in range(1001)]
    if not night:
        steps.reverse()  # day: start light, walk toward dark
    for L in steps:
        c = max_chroma(L, hue, chroma)
        h = oklch_to_hex(L, c, hue)
        subtle = mix(bg, h, FN_SUBTLE_MIX)
        if target is None:
            ok = contrast(h, bg) >= FN_MIN_CONTRAST and contrast(h, subtle) >= FN_MIN_CONTRAST
        else:
            ok = contrast(h, bg) >= target
        if ok:
            return h, subtle, mix(bg, h, FN_LINE_MIX), c
    raise ValueError("no legible colour for hue %s on %s" % (hue, bg))


# ---------------------------------------------------------------- category separation

# Chart colours have to stay apart for everyone, not just meet contrast. These follow common
# data-viz practice: OKLab deltaE x100 between neighbouring categories (cat-1/cat-2, cat-2/cat-3 ...)
# of at least CAT_MIN_DE with normal vision, and CAT_MIN_CVD under simulated protanopia and
# deuteranopia (Machado, Oliveira and Fernandes 2009, severity 1); and chroma of at least
# CAT_MIN_CHROMA, below which a colour reads as grey. scripts/check holds the stock shades to them.
CAT_MIN_DE = 15.0
CAT_MIN_CVD = 8.0
CAT_MIN_CHROMA = 0.10
MACHADO = {
    "protan": ((0.152286, 1.052583, -0.204868), (0.114503, 0.786281, 0.099216), (-0.003882, -0.048116, 1.051998)),
    "deutan": ((0.367322, 0.860646, -0.227968), (0.280085, 0.672501, 0.047413), (-0.011820, 0.042940, 0.968881)),
}


def _oklab_of_linear(r, g, b):
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l, m, s = (math.copysign(abs(x) ** (1 / 3), x) for x in (l, m, s))
    return (0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s,
            1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
            0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s)


def separation(h1, h2, kind=None):
    """OKLab deltaE x100 between two hex colours, as seen normally or with kind 'protan'/'deutan'."""
    def lab(h):
        lin = [_to_linear(c) for c in hex_to_rgb(h)]
        if kind:
            lin = [sum(MACHADO[kind][i][j] * lin[j] for j in range(3)) for i in range(3)]
            lin = [_to_linear(_to_gamma(max(0.0, min(1.0, c)))) for c in lin]  # clamp to sRGB, as a screen would
        return _oklab_of_linear(*lin)
    return 100 * math.dist(lab(h1), lab(h2))


def category_problems(colours):
    """What keeps an ordered list of category colours from working in a chart, as messages."""
    out = []
    for h in colours:
        if hex_to_oklch(h)[1] < CAT_MIN_CHROMA:
            out.append("%s reads as grey (chroma %.3f)" % (h, hex_to_oklch(h)[1]))
    for a, b in zip(colours, colours[1:]):
        d = separation(a, b)
        if d < CAT_MIN_DE:
            out.append("%s and %s are %.1f apart, need %.0f" % (a, b, d, CAT_MIN_DE))
        cvd = min(separation(a, b, "protan"), separation(a, b, "deutan"))
        if cvd < CAT_MIN_CVD:
            out.append("%s and %s are %.1f apart with colour blindness, need %.0f" % (a, b, cvd, CAT_MIN_CVD))
    return out


# ---------------------------------------------------------------- contrast pairs

# (foreground role, background role, minimum). 4.5 is WCAG AA for body text; 3 is AA for
# large text and UI parts. --fg-3 is small metadata text, so it's held to 4.5 too.
# scripts/check tests every shade against these; generate_shade() solves for them.
CONTRAST_PAIRS = [
    ("fg", "bg", 4.5), ("fg", "surface", 4.5), ("fg", "surface-raised", 4.5),
    ("fg-2", "bg", 4.5), ("fg-2", "surface", 4.5),
    ("fg-3", "bg", 4.5),
    ("fg-inverse", "accent", 4.5),
    ("accent", "bg", 3.0),
]


# ---------------------------------------------------------------- shade generator
#
# A new shade from one hue, a strength (peak OKLCH chroma) and a mode. Lightness never
# comes from the input: every shade of a mode shares one paper-to-ink curve, so the
# roles keep their contrast. The curves and chroma shapes are the stock shades' own:
# night is the mean of Deep Blue and Black, day the mean of Newsprint and White; the
# chroma shape is Deep Blue's (night) or Newsprint's (day), scaled to the strength.

GEN_LIGHTNESS = {
    "night": [0.149, 0.179, 0.234, 0.305, 0.389, 0.487, 0.614, 0.742, 0.859, 0.937, 0.973],
    "day": [0.968, 0.94, 0.904, 0.837, 0.743, 0.636, 0.525, 0.412, 0.307, 0.23, 0.177],
}
GEN_CHROMA_SHAPE = {
    "night": [0.249, 0.309, 0.495, 0.668, 0.853, 1.0, 0.781, 0.501, 0.29, 0.131, 0.066],
    "day": [0.236, 0.338, 0.462, 0.647, 0.887, 1.0, 0.81, 0.629, 0.365, 0.219, 0.141],
}
GEN_HI = (0.99, 0.1)          # day only: the step past the paper (lightness, share of strength)
GEN_TINT_MIN = 0.03           # below this strength a shade is grey and takes the grey roles
GEN_NUDGE = 0.005             # lightness moved per try when a contrast pair misses

_S = lambda n: {"$value": "{scale.%s}" % n}  # noqa: E731


def _alpha(ref, a):
    return {"$value": ref["$value"], "$extensions": {EXT: {"alpha": a}}}


def _shadow(step, y, blur, a):
    px = lambda v: {"value": v, "unit": "px"}  # noqa: E731
    return {"$type": "shadow", "$value": {"color": "{scale.%s}" % step, "offsetX": px(0), "offsetY": px(y),
                                          "blur": px(blur), "spread": px(0)},
            "$extensions": {EXT: {"alpha": a}}}


def gen_roles(mode, tinted):
    """The role map for a generated shade: the stock shade of the same mode and tint
    (Deep Blue, Newsprint, Black or White), step for step and alpha for alpha."""
    night = mode == "night"
    paper, deep = ("0", "0") if night else ("0", "10")
    if night:
        bg, sub, srf, srf2, b, bs, bst = "1", "0", "2", "3", "3", "2", "4"
        fg2, fg3, dis, inv = "8", "7" if tinted else "6", "5", "1"
        acc, hov, act, accs = ("6", "7", "5", "5") if tinted else ("9", "10", "8", "10")
        a = dict(accs=0.15, s=(0.4, 0.5, 0.6), ov=0.72, blur=0.85) if tinted else \
            dict(accs=0.06, s=(0.6, 0.7, 0.8), ov=0.8, blur=0.88)
        ov, blur = "0", "1"
    else:
        bg, sub, srf, srf2, b, bs, bst = "0", "hi", "hi", "0", "2", "1", "3"
        fg2, fg3, dis, inv = "7", "6", "4", "0"
        acc, hov, act = "9", "10", "8"
        accs = "6" if tinted else "10"
        a = dict(accs=0.14, s=(0.12, 0.16, 0.2), ov=0.45, blur=0.88) if tinted else \
            dict(accs=0.05, s=(0.08, 0.1, 0.14), ov=0.72, blur=0.9)
        ov, blur = ("9", "0") if tinted else ("0", "hi")
    shadow = "0" if night else "10"
    return {
        "$type": "color",
        "bg": _S(bg), "bg-subtle": _S(sub), "surface": _S(srf), "surface-raised": _S(srf2),
        "border": _S(b), "border-subtle": _S(bs), "border-strong": _S(bst),
        "fg": _S("10"), "fg-2": _S(fg2), "fg-3": _S(fg3), "fg-disabled": _S(dis), "fg-inverse": _S(inv),
        "accent": _S(acc), "accent-hover": _S(hov), "accent-active": _S(act),
        "accent-subtle": _alpha(_S(accs), a["accs"]),
        "shadow-1": _shadow(shadow, 1, 3, a["s"][0]),
        "shadow-2": _shadow(shadow, 4, 16, a["s"][1]),
        "shadow-3": _shadow(shadow, 8, 32, a["s"][2]),
        "overlay-bg": _alpha(_S(ov), a["ov"]),
        "blur-surface": _alpha(_S(blur), a["blur"]),
    }


def _step(L, C, H):
    c = max_chroma(L, H, C)
    return {"$value": {"colorSpace": "oklch",
                       "components": [round(L, 4), round(c, 4), round(H, 2) if c > 0 else "none"],
                       "hex": oklch_to_hex(round(L, 4), round(c, 4), round(H, 2) if c > 0 else 0)}}


def _step_hex(scale, k):
    return scale[k]["$value"]["hex"]


def generate_shade(hue, strength, mode, name="Custom"):
    """A complete shade document (the same DTCG shape as tokens/shades/*.tokens).

    hue: OKLCH hue angle. strength: peak OKLCH chroma, 0 for grey; each step is pulled
    back into sRGB at its own lightness. mode: "night" or "day".
    Every CONTRAST_PAIRS pair is met: when one misses, the step nearer the ink is moved
    toward the ink until it passes (on the final hex), and the move is listed in
    $extensions.monopress.generated.adjusted.
    """
    if mode not in GEN_LIGHTNESS:
        raise ValueError("mode is night or day, not %r" % mode)
    hue, strength = float(hue) % 360, max(0.0, float(strength))
    Ls = list(GEN_LIGHTNESS[mode])
    shape = GEN_CHROMA_SHAPE[mode]
    tinted = strength >= GEN_TINT_MIN
    roles = gen_roles(mode, tinted)
    toward_ink = 1 if mode == "night" else -1
    adjusted = {}

    def build_scale():
        sc = {str(i): _step(L, strength * shape[i], hue) for i, L in enumerate(Ls)}
        if mode == "day":
            sc["hi"] = _step(GEN_HI[0], strength * GEN_HI[1], hue)
        return sc

    scale = build_scale()
    for _ in range(200):
        miss = None
        for fg, bg, need in CONTRAST_PAIRS:
            a, b = (roles[r]["$value"][len("{scale."):-1] for r in (fg, bg))
            if contrast(_step_hex(scale, a), _step_hex(scale, b)) < need:
                miss = max((a, b), key=lambda k: -1 if k == "hi" else int(k))
                break
        if miss is None:
            break
        i = int(miss)
        Ls[i] = min(1.0, max(0.0, Ls[i] + toward_ink * GEN_NUDGE))
        for j in range(i + 1, 11):  # keep the ramp in order
            if (Ls[j] - Ls[j - 1]) * toward_ink < 0.005:
                Ls[j] = Ls[j - 1] + toward_ink * 0.005
        adjusted[str(i)] = round(Ls[i] - GEN_LIGHTNESS[mode][i], 4)
        scale = build_scale()
    else:
        raise ValueError("no legible shade for hue %s, strength %s, %s" % (hue, strength, mode))

    meta = {"name": name, "mode": mode,
            "generated": {"hue": round(hue, 2), "strength": round(strength, 4)}}
    if adjusted:
        meta["generated"]["adjusted"] = adjusted
    return {
        "$description": "%s: a generated %s shade, hue %g, strength %g." % (name, mode, round(hue, 2), round(strength, 4)),
        "$extensions": {EXT: meta},
        "scale": dict({"$type": "color", "$description": "Paper (0) to ink (10)."}, **scale),
        "role": roles,
    }


def delta_e_ok(h1, h2):
    """Euclidean distance in OKLab between two hex colours (deltaEOK; ~0.02 is a just-visible step)."""
    def lab(h):
        L, C, H = hex_to_oklch(h)
        return L, C * math.cos(math.radians(H)), C * math.sin(math.radians(H))
    return math.dist(lab(h1), lab(h2))
