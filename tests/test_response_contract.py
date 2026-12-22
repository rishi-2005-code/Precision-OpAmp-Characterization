"""Behavioral model regression tests; no physical measurement claims."""
import unittest
import math
from characterize_opamp import response


class ResponseContract(unittest.TestCase):
    def test_invalid_conditions(self):
        for args in [(0, 1e7, 25), (1, 0, 25), (1, 1e7, math.nan),
                     (True, 1e7, 25), (1, math.inf, 25)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                response(*args)

    def test_gain_bandwidth_tradeoff(self):
        low = response(1, 1e7, 25)
        high = response(10, 1e7, 25)
        self.assertGreater(high["dc_gain"], low["dc_gain"])
        self.assertLess(high["bandwidth_Hz"], low["bandwidth_Hz"])

    def test_temperature_drift_is_offset_only(self):
        cold = response(10, 1e7, -40)
        hot = response(10, 1e7, 125)
        self.assertAlmostEqual(hot["input_offset_uV"] - cold["input_offset_uV"], 33)
        self.assertEqual(cold["bandwidth_Hz"], hot["bandwidth_Hz"])


if __name__ == "__main__":
    unittest.main()
