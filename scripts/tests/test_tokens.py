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
