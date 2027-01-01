import unittest
from scripts.stamp_sizing_cli import calc_arbor_tonnage, calc_ice_fit, generate_1to1_svg


class TestStampSizingCLI(unittest.TestCase):
    def test_ice_cube_82mm_glass_selects_38mm(self):
        r = calc_ice_fit(82, "cube", material="brass")
        self.assertEqual(r["ice_width_mm"], 52.3)
        self.assertEqual(r["recommended_stamp_mm"], 38.1)
        self.assertEqual(r["dwell_seconds"], "2-3")

    def test_ice_cube_92mm_glass_selects_50mm_steel(self):
        r = calc_ice_fit(92, "cube", material="steel")
        self.assertEqual(r["recommended_stamp_mm"], 50.8)
        self.assertEqual(r["dwell_seconds"], "4-5")

    def test_arbor_press_tonnage_50mm_heavy_veg_tan(self):
        r = calc_arbor_tonnage(50.8, 50.8, "10-12oz", 50.0)
        self.assertGreater(r["peak_tons"], 1.0)
        self.assertIn("2-ton", r["recommended_press"])

    def test_svg_1to1_exact_mm_units(self):
        svg = generate_1to1_svg(50.8, 50.8, "round", "a4", "TEST")
        self.assertIn('width="210.0mm" height="297.0mm"', svg)
        self.assertIn("85.6", svg)
        self.assertIn("25.4", svg)


if __name__ == "__main__":
    unittest.main()
