import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

class SweepCliTests(unittest.TestCase):
    def test_dc_csv(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"fixture.csv"
            path.write_text("input_V,output_V\n0,0.1\n1,2.1\n",encoding="utf-8")
            result=subprocess.run([sys.executable,str(ROOT/"analyze_sweep.py"),"dc",str(path),"--origin","simulated"],
                                  capture_output=True,text=True,check=True)
            data=json.loads(result.stdout)
            self.assertEqual(data["origin_declared"],"simulated")
            self.assertAlmostEqual(data["gain_V_per_V"],2)
            self.assertAlmostEqual(data["intercept_V"],.1)
