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
