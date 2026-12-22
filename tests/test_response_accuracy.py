import unittest
from characterize_opamp import A0, response

class AccuracyTests(unittest.TestCase):
    def test_dc_gain_and_bandwidth(self):
        for gain in (1, 10, 100):
            with self.subTest(gain=gain):
                r = response(gain, 1e7, 25)
                self.assertAlmostEqual(r["dc_gain"], A0 / (1 + A0/gain))
                self.assertAlmostEqual(r["bandwidth_Hz"], 1e7/A0*(1+A0/gain), delta=r["bandwidth_Hz"]*0.015)

    def test_output_offset_scaling(self):
        r = response(10, 1e7, 25)
        self.assertAlmostEqual(r["output_offset_uV"], r["input_offset_uV"]*r["dc_gain"])
