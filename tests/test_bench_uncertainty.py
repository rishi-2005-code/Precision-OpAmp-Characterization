import unittest
from bench_uncertainty import gain_uncertainty, combined_standard

class UncertaintyTests(unittest.TestCase):
    def test_zero_output(self):
        self.assertEqual(gain_uncertainty(2,0,.1,.2),(0,.1))
    def test_combination(self):
        self.assertAlmostEqual(combined_standard(3,4),5)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            gain_uncertainty(0,1,.1,.1)
        with self.assertRaises(ValueError):
            combined_standard(-1)

    def test_representable_terms_with_large_intermediate_product(self):
        gain, uncertainty = gain_uncertainty(1e200, 1e300, 1e250, 0)
        self.assertAlmostEqual(gain / 1e100, 1)
        self.assertAlmostEqual(uncertainty / 1e150, 1)

    def test_out_of_range_budget_is_never_reported_as_infinity(self):
        with self.assertRaises(ValueError):
            gain_uncertainty(1e-300, 1e300, 0, 0)
        with self.assertRaises(ValueError):
            combined_standard(1.7e308, 1.7e308)
