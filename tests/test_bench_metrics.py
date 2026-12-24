import math
import unittest
from bench_metrics import dc_gain, bandwidth

class BenchMetricsTests(unittest.TestCase):
    def test_fit(self):
        gain, offset = dc_gain([-1,0,1], [-2.1,-0.1,1.9])
        self.assertAlmostEqual(gain,2)
        self.assertAlmostEqual(offset,-0.1)
    def test_crossing(self):
        self.assertAlmostEqual(bandwidth([10,100,1000],[1,1/math.sqrt(2),0.1]),100)
    def test_invalid(self):
        for f,a in [([1,2],[1,1]),([2,1],[1,.1]),([1,2],[1,0])]:
            with self.subTest(f=f,a=a), self.assertRaises(ValueError):
                bandwidth(f,a)
        with self.assertRaises(ValueError):
            dc_gain([1,1],[2,3])

    def test_dc_scale_does_not_change_gain(self):
        for scale in (1e-200, 1.0, 1e200):
            x = [-scale, 0, scale]
            y = [-2 * scale, 0, 2 * scale]
            self.assertEqual(dc_gain(x, y), (2, 0))
            self.assertEqual(dc_gain(reversed(x), reversed(y)), (2, 0))

    def test_dc_flat_output_and_extreme_slopes(self):
        self.assertEqual(dc_gain([1, 2], [0, 0]), (0, 0))
        self.assertEqual(dc_gain([-1e308, 1e308], [2, 2]), (0, 2))
        with self.assertRaises(ValueError):
            dc_gain([-1e-300, 1e-300], [-1e300, 1e300])
