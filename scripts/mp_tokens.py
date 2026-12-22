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


def solve_functional(hue, chroma, bg, night):
    """Find the role colour nearest the middle of the ramp that still reads.

    Walk lightness from the paper's end toward the ink's end and take the first
    colour whose text meets FN_MIN_CONTRAST against --bg and against its own
    -subtle tint. Returns (hex, subtle hex, line hex, chroma used).
    """
    steps = [i / 1000 for i in range(1001)]
    if not night:
        steps.reverse()  # day: start light, walk toward dark
    for L in steps:
        c = max_chroma(L, hue, chroma)
        h = oklch_to_hex(L, c, hue)
        subtle = mix(bg, h, FN_SUBTLE_MIX)
        if contrast(h, bg) >= FN_MIN_CONTRAST and contrast(h, subtle) >= FN_MIN_CONTRAST:
            return h, subtle, mix(bg, h, FN_LINE_MIX), c
    raise ValueError("no legible colour for hue %s on %s" % (hue, bg))
