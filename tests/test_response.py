import unittest
from characterize_opamp import A0, SR, response


class ResponseTests(unittest.TestCase):
    def test_closed_loop_gain_and_bandwidth(self):
        for gain in (1, 10, 100):
            with self.subTest(gain=gain):
                row = response(gain, 10e6, 25)
                expected_gain = A0 / (1 + A0 / gain)
                expected_bw = 10e6 / A0 * (1 + A0 / gain)
                self.assertAlmostEqual(row["dc_gain"], expected_gain)
                self.assertAlmostEqual(row["bandwidth_Hz"] / expected_bw, 1, places=8)

    def test_temperature_only_changes_offset(self):
        cold = response(10, 10e6, -40)
        hot = response(10, 10e6, 125)
        self.assertAlmostEqual(hot["input_offset_uV"] - cold["input_offset_uV"], 33)
        self.assertAlmostEqual(hot["output_offset_uV"] - cold["output_offset_uV"],
                               33 * cold["dc_gain"])
        for key in ("dc_gain", "bandwidth_Hz", "peak_slew_V_per_us", "settling_0p1_us"):
            self.assertEqual(cold[key], hot[key])

    def test_slew_limit_and_settling(self):
        row = response(1, 12e6, 25)
        self.assertGreater(row["peak_slew_V_per_us"], 0)
        self.assertLessEqual(row["peak_slew_V_per_us"], SR / 1e6 * (1 + 1e-10))
        self.assertGreater(row["settling_0p1_us"], 0)

    def test_bandwidth_corner_ordering(self):
        slow = response(10, 8e6, 25)
        fast = response(10, 12e6, 25)
        self.assertGreater(fast["bandwidth_Hz"], slow["bandwidth_Hz"])
        self.assertLess(fast["settling_0p1_us"], slow["settling_0p1_us"])

    def test_invalid_model_inputs(self):
        for args in ((0, 10e6, 25), (0.5, 10e6, 25), (True, 10e6, 25),
                     (10, 0, 25), (10, -1, 25), (10, float("inf"), 25),
                     (10, 10e6, float("nan")), (10, "10e6", 25),
                     (10**1000, 10e6, 25), (1, 1e15, 25)):
            with self.subTest(args=args[:2]):
                with self.assertRaises(ValueError):
                    response(*args)
