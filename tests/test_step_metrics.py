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
