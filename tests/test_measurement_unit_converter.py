import unittest
from measurement_unit_converter import convert

class ConvertTests(unittest.TestCase):
    def test_length_metric(self): self.assertEqual(convert(100,"cm","m"),__import__("decimal").Decimal("1.000000"))
    def test_length_imperial(self): self.assertEqual(str(convert(1,"mi","km")),"1.609344")
    def test_mass(self): self.assertEqual(str(convert(1,"kg","g")),"1000.000000")
    def test_volume(self): self.assertEqual(str(convert(1,"l","ml")),"1000.000000")
    def test_fahrenheit_to_celsius(self): self.assertEqual(str(convert(32,"f","c")),"0.000000")
    def test_celsius_to_kelvin(self): self.assertEqual(str(convert(0,"c","k")),"273.150000")
    def test_negative_temperature_allowed(self): self.assertEqual(str(convert(-40,"c","f")),"-40.000000")
    def test_cross_category_rejected(self):
        with self.assertRaisesRegex(ValueError,"same category"): convert(1,"kg","l")
    def test_unknown_unit_rejected(self):
        with self.assertRaises(ValueError): convert(1,"parsec","m")
    def test_negative_length_rejected(self):
        with self.assertRaises(ValueError): convert(-1,"m","cm")
    def test_nonfinite_rejected(self):
        with self.assertRaises(ValueError): convert("NaN","c","f")
    def test_extreme_value_returns_clear_precision_error(self):
        with self.assertRaisesRegex(ValueError,"supported conversion precision"):
            convert("1e100","m","cm")

if __name__=="__main__": unittest.main()
