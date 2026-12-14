"""Regression cases for evidence-preserving alternatives."""
import json
from pathlib import Path
import unittest

from check_variants import check, contains

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


class Transfer(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((EXAMPLES / "transfer.json").read_text(encoding="utf-8"))
        self.first = self.data["versions"][0]

    def test_examples(self):
        for name in ("two.json", "transfer.json"):
            self.assertFalse(check(json.loads((EXAMPLES / name).read_text(encoding="utf-8")))["errors"])

    def test_wrong_source(self):
        self.first["uses"][0]["quote"] = "At a nominal P value"
        self.assertIn("check source excerpt", check(self.data)["errors"][0])

    def test_missing_link(self):
        del self.first["uses"]
        self.assertIn("missing transfer", check(self.data)["errors"][0])

    def test_old_target(self):
        self.first["uses"][0]["target"] = "In all four experiments"
        self.assertIn("check draft excerpt", check(self.data)["errors"][0])

    def test_threshold(self):
        draft = self.data["versions"][1]
        text = draft["text"]
        for replacement in ["FDR ≤ 0.01", "FDR < 0.015", "FDR < 0.01%", "FDR < 0.01 %", "FDR < 0.01\u202f%"]:
            draft["text"] = text.replace("FDR < 0.01", replacement)
            self.assertTrue(any("check fact" in err for err in check(self.data)["errors"]))

    def test_punctuation(self):
        self.first["uses"][0].update(quote=",", target=",")
        self.assertTrue(check(self.data)["errors"])

    def test_digit_groups(self):
        self.assertFalse(contains("1 012 markers", "012 markers"))
        self.assertFalse(contains("1 012 markers", "1"))

    def test_unit(self):
        self.first["text"] = self.first["text"].replace("12 markers", "12 experiments")
        self.assertIn("check fact", check(self.data)["errors"][0])

    def test_boundaries(self):
        self.assertFalse(contains("112 markers", "12 markers"))
        self.assertFalse(contains("1,012 markers", "012 markers"))
        self.assertTrue(contains("12  markers.", "12 markers"))

    def test_original(self):
        self.data["versions"][1]["sources"] = ["A2"]
        self.assertIn("missing transfer", check(self.data)["errors"][0])


if __name__ == "__main__":
    unittest.main()
