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
