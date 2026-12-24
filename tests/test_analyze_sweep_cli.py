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

    def analyze(self, kind, content, *args):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "capture.csv"
            path.write_text(content, encoding="utf-8")
            return subprocess.run(
                [sys.executable, str(ROOT / "analyze_sweep.py"), kind, str(path),
                 "--origin", "simulated", *args],
                capture_output=True, text=True,
            )

    def test_csv_errors_identify_bad_fields_without_partial_results(self):
        header = "input_V,output_V\n"
        cases = [
            ("input_V,input_V\n", "duplicate"),
            ("input_V,out\n", "missing column output_V"),
            (header, "two sample rows"),
            (header + "0,1\n1,nan\n", "line 3: expected a finite output_V"),
            (header + "0,1\n1\n", "line 3: wrong number"),
            (header + "0,1,2\n", "line 2: wrong number"),
        ]
        for data, error in cases:
            with self.subTest(data=data):
                run = self.analyze("dc", data)
                self.assertEqual(run.returncode, 2)
                self.assertIn(error, run.stderr)
                self.assertNotIn("Traceback", run.stderr)
                self.assertEqual(run.stdout, "")

    def test_ac_spreadsheet_with_bom_and_metadata(self):
        run = self.analyze("ac", "\ufeffid,amplitude_V,frequency_Hz\na,1,10\nb,0.5,1000\n")
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertAlmostEqual(json.loads(run.stdout)["bandwidth_Hz"], 100)

    def test_falling_step_with_declared_endpoints(self):
        run = self.analyze("step", "time_s,output_V\n5,1\n6,0.5\n7,0\n",
                           "--initial-v", "1", "--final-v", "0", "--fraction", "0.02")
        self.assertEqual(run.returncode, 0, run.stderr)
        result = json.loads(run.stdout)
        self.assertAlmostEqual(result["rise_s"], 1.6)
        self.assertEqual(result["settling_s"], 2)
        self.assertEqual(result["origin_declared"], "simulated")
        self.assertEqual(result["fraction"], 0.02)

    def test_partial_step_and_incompatible_arguments(self):
        data = "time_s,output_V\n0,0\n1,0.7\n"
        run = self.analyze("step", data, "--initial-v", "0", "--final-v", "1")
        self.assertIsNone(json.loads(run.stdout)["rise_s"])
        self.assertIsNone(json.loads(run.stdout)["settling_s"])
        self.assertEqual(self.analyze("step", data).returncode, 2)
        self.assertEqual(self.analyze("dc", data, "--fraction", "0.01").returncode, 2)
