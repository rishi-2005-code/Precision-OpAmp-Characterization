import unittest
from step_metrics import timing

class StepMetricsTests(unittest.TestCase):
    def test_falling_step(self):
        r=timing([0,1,2],[1,.5,0],1,0)
        self.assertAlmostEqual(r["rise_s"],1.6)
        self.assertEqual(r["settling_s"],2)
    def test_ringing(self):
        self.assertEqual(timing([0,1,2,3],[0,1,1.1,1],0,1)["settling_s"],3)
    def test_unsettled(self):
        self.assertIsNone(timing([0,1],[0,.8],0,1)["settling_s"])

    def test_large_time_origin_does_not_round_crossings_to_endpoints(self):
        for offset in (0, 1e16):
            metrics = timing([offset, offset + 2], [0, 1], 0, 1)
            self.assertAlmostEqual(metrics["rise_s"], 1.6)
            self.assertEqual(metrics["observed_until_s"], 2)

    def test_reject_unrepresentable_observation_span(self):
        with self.assertRaises(ValueError):
            timing([-1e308, 1e308], [0, 1], 0, 1)
