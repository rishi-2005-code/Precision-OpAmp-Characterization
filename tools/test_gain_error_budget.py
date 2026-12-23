import unittest
from gain_error_budget import gain_bounds

class GainBoundsTests(unittest.TestCase):
    def test_ideal(self):
        self.assertEqual(gain_bounds(9,1,0,0),(10,10,10))
    def test_corner(self):
        nominal, low, high = gain_bounds(9,1,.01,.02)
        self.assertAlmostEqual(low,1+9*.99/1.02)
        self.assertAlmostEqual(high,1+9*1.01/.98)
        self.assertLess(low,nominal)
        self.assertGreater(high,nominal)
    def test_invalid(self):
        for values in ((0,1,0,0),(9,1,1,0),(9,1,-.1,0)):
            with self.assertRaises(ValueError):
                gain_bounds(*values)

if __name__ == "__main__":
    unittest.main()
