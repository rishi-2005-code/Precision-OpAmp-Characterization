import unittest
from characterize_opamp import SR, response

class TransientTests(unittest.TestCase):
    def test_slew_ceiling(self):
        for gain in (1, 10, 100):
            r = response(gain, 12e6, 25)
            self.assertGreater(r["peak_slew_V_per_us"], 0)
            self.assertLessEqual(r["peak_slew_V_per_us"], SR/1e6 + 1e-8)

    def test_slower_bandwidth_increases_settling(self):
        slow = response(100, 8e6, 25)
        fast = response(100, 12e6, 25)
        self.assertGreater(slow["settling_0p1_us"], fast["settling_0p1_us"])
