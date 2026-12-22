"""Run: python3 -m unittest discover -s scripts/tests"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import mp_tokens as mp  # noqa: E402


class ColourMaths(unittest.TestCase):
    def test_contrast_extremes(self):
        self.assertAlmostEqual(mp.contrast("#000000", "#ffffff"), 21.0, places=6)
        self.assertAlmostEqual(mp.contrast("#777777", "#777777"), 1.0, places=6)

    def test_oklch_round_trip(self):
        for h in ("#060e1c", "#fff1e5", "#3864b0", "#d9534f", "#0d0d0d", "#ffffff"):
            L, C, H = mp.hex_to_oklch(h)
            self.assertEqual(mp.oklch_to_hex(L, C, H), h)

    def test_white_is_oklch_one(self):
        L, C, _ = mp.hex_to_oklch("#ffffff")
        self.assertAlmostEqual(L, 1.0, places=3)
        self.assertLess(C, 1e-3)

    def test_mix(self):
        self.assertEqual(mp.mix("#000000", "#ffffff", 0.5), "#808080")
        self.assertEqual(mp.mix("#123456", "#abcdef", 0), "#123456")

    def test_max_chroma_stays_in_gamut(self):
        c = mp.max_chroma(0.6, 26, 0.4)
        self.assertLess(c, 0.4)
        self.assertTrue(mp.in_gamut(mp.oklch_to_rgb(0.6, c, 26)))


class Functional(unittest.TestCase):
    def test_solved_colours_read(self):
        for bg, night in (("#0a1628", True), ("#fff1e5", False), ("#0d0d0d", True), ("#f5f5f5", False)):
            for hue in (26, 65, 155):
                h, subtle, line, _ = mp.solve_functional(hue, 0.15, bg, night)
                self.assertGreaterEqual(mp.contrast(h, bg), mp.FN_MIN_CONTRAST)
                self.assertGreaterEqual(mp.contrast(h, subtle), mp.FN_MIN_CONTRAST)


class Tokens(unittest.TestCase):
    def test_every_shade_has_the_same_roles(self):
        roles = None
        for name in mp.shade_names():
            mine = {p for p, _, _ in mp.walk(mp.load_shade(name)["role"])}
            roles = roles or mine
            self.assertEqual(mine, roles, name)


if __name__ == "__main__":
    unittest.main()


class Generator(unittest.TestCase):
    """mp_tokens.generate_shade: a shade from one hue, a strength and a mode."""

    def ref_step(self, doc, role):
        return mp.REF.match(doc["role"][role]["$value"]).group(1).split(".")[1]

    def hexes(self, doc):
        return {k: v["$value"]["hex"] for k, v in doc["scale"].items() if not k.startswith("$")}

    def test_rebuilds_the_stock_shades(self):
        # From each stock shade's peak hue and chroma: same roles, every step within
        # 0.04 deltaEOK (about two just-visible steps) of the hand-made ramp.
        for name in mp.shade_names():
            stock = mp.load_shade(name)
            comps = [stock["scale"][str(i)]["$value"]["components"] for i in range(11)]
            L, C, H = max(comps, key=lambda c: c[1])
            gen = mp.generate_shade(H if C > 0 else 0, C, stock["$extensions"][mp.EXT]["mode"], name)
            for k in stock["role"]:
                if not k.startswith("$"):
                    self.assertEqual(stock["role"][k], gen["role"][k], (name, k))
            for i in range(11):
                d = mp.delta_e_ok(stock["scale"][str(i)]["$value"]["hex"], gen["scale"][str(i)]["$value"]["hex"])
                self.assertLess(d, 0.04, (name, i))

    def test_every_hue_and_strength_reads(self):
        fn = mp.load_core()["fn"]
        for mode in ("night", "day"):
            toward_ink = 1 if mode == "night" else -1
            for strength in (0, 0.02, 0.05, 0.1, 0.2, 0.4):
                for hue in range(0, 360, 15):
                    doc = mp.generate_shade(hue, strength, mode)
                    hx = self.hexes(doc)
                    for fg, bg, need in mp.CONTRAST_PAIRS:
                        c = mp.contrast(hx[self.ref_step(doc, fg)], hx[self.ref_step(doc, bg)])
                        self.assertGreaterEqual(c, need, (mode, strength, hue, fg, bg))
                    Ls = [doc["scale"][str(i)]["$value"]["components"][0] for i in range(11)]
                    for i in range(10):
                        self.assertGreater((Ls[i + 1] - Ls[i]) * toward_ink, 0, (mode, strength, hue, i))
                    if strength not in (0, 0.4) or hue % 45:
                        continue  # the functional solver is slow; sample its extremes
                    bg = hx[self.ref_step(doc, "bg")]
                    for spec in (v for k, v in fn.items() if not k.startswith("$")):
                        mp.solve_functional(*mp.fn_spec(spec)[:2], bg, mode == "night", target=mp.fn_spec(spec)[2])

    def test_categories_stay_apart(self):
        # The 0.4.0 set (all at 4.5:1, so one lightness) must fail; every stock shade's set must pass.
        self.assertTrue(mp.category_problems(["#3162b4", "#006e7c", "#824ea4", "#a24175"]))
        fn = {k: v for k, v in mp.load_core()["fn"].items() if k.startswith("cat-")}
        for mode, strength, hue in (("night", 0.13, 260), ("day", 0.09, 65), ("night", 0, 0), ("day", 0.3, 140)):
            doc = mp.generate_shade(hue, strength, mode)
            bg = self.hexes(doc)[self.ref_step(doc, "bg")]
            cats = [mp.solve_functional(*mp.fn_spec(s)[:2], bg, mode == "night", target=mp.fn_spec(s)[2])[0]
                    for s in fn.values()]
            self.assertEqual(mp.category_problems(cats), [], (mode, strength, hue))

    def test_stored_hex_matches_oklch(self):
        # scripts/check holds every token file to this; a generated file must pass it too.
        for mode, strength, hue in (("night", 0.13, 260), ("day", 0.4, 330), ("day", 0, 0)):
            for k, v in mp.generate_shade(hue, strength, mode)["scale"].items():
                if k.startswith("$"):
                    continue
                L, C, H = v["$value"]["components"]
                self.assertEqual(mp.oklch_to_hex(L, C, 0 if H == "none" else H), v["$value"]["hex"])

    def test_grey_has_no_hue(self):
        doc = mp.generate_shade(200, 0, "night")
        for k, v in doc["scale"].items():
            if not k.startswith("$"):
                self.assertEqual(v["$value"]["components"][1:], [0, "none"])
        self.assertEqual(self.ref_step(doc, "accent"), "9")  # grey shades take the ink accent

    def test_day_has_a_highlight_step_and_night_does_not(self):
        self.assertIn("hi", mp.generate_shade(150, 0.1, "day")["scale"])
        self.assertNotIn("hi", mp.generate_shade(150, 0.1, "night")["scale"])

    def test_adjustments_are_recorded(self):
        doc = mp.generate_shade(330, 0.4, "night")
        self.assertIn("6", doc["$extensions"][mp.EXT]["generated"]["adjusted"])

    def test_bad_mode(self):
        with self.assertRaises(ValueError):
            mp.generate_shade(0, 0.1, "dusk")
