"""Small regressions for examples, numeric excerpts and the opt-in grouping check."""
import json
from pathlib import Path
import unittest

from check_variants import check
from find_passages import lookup
from literal import contains, sentences

ROOT = Path(__file__).resolve().parents[1]


def example(name):
    return json.loads((ROOT / "examples" / name).read_text(encoding="utf-8"))


class GroupedResults(unittest.TestCase):
    def setUp(self):
        self.data = example("results.json")
        self.draft = self.data["versions"][0]

    def test_documented_answer(self):
        self.assertIn(self.draft["text"], (ROOT / "references/results.md").read_text(encoding="utf-8"))
        self.assertEqual(check(self.data)["errors"], [])

    def test_swapping_methods_is_visible_even_if_words_survive(self):
        text = self.draft["text"]
        self.draft["text"] = text.replace("initial model", "TEMP", 1).replace(
            "second model", "initial model", 1).replace("TEMP", "second model")
        self.assertIn("V01 check same sentence: 初筛分母", check(self.data)["errors"])
        del self.data["same_sentence"]
        self.assertFalse(check(self.data)["errors"])

    def test_outlier_denominator(self):
        self.draft["text"] = self.draft["text"].replace("six of the 12", "six of the seven")
        self.assertIn("V01 check same sentence: 异常观测的分母", check(self.data)["errors"])

    def test_separate_statements(self):
        self.data["same_sentence"] = {"unrelated": ["initial model", "five of the six outcomes"]}
        self.assertEqual(check(self.data)["errors"], ["V01 check same sentence: unrelated"])

    def test_malformed_rule(self):
        for bad in [None, [], {"x": "word"}, {"x": ["word"]}, {"x": ["a", " a "]},
                    {"x": ["café", "cafe\u0301"]}, {"x": ["a", None]}, {"": ["a", "b"]}]:
            with self.subTest(bad=bad):
                self.data["same_sentence"] = bad
                self.assertTrue(check(self.data)["errors"])

    def test_quoted_and_windows_breaks(self):
        for text in ["A\r\n\r\nB", "The signal was “A.” Then B failed.", "“A。”B"]:
            self.data["same_sentence"] = {"unrelated": ["A", "B"]}
            self.draft["text"] = text
            self.assertIn("V01 check same sentence: unrelated", check(self.data)["errors"])

    def test_basic_segmentation(self):
        text = "See Fig. 2 (P < 0.05). Dose vs. control?\n\nA\n\nB。两组均有事件。"
        self.assertEqual([s.strip() for s in sentences(text) if s.strip()],
                         ["See Fig. 2 (P < 0.05).", "Dose vs. control?", "A", "B。", "两组均有事件。"])


class Quantities(unittest.TestCase):
    def test_unsigned_part(self):
        for sign in ["−", "-", "+", "−\u202f", "± "]:
            text = f"Estimate {sign}0.23 in the subgroup."
            self.assertFalse(contains(text, "0.23"))
            self.assertTrue(contains(text, f"{sign}0.23"))

    def test_truncated_statistic(self):
        for suffix in [" × 10⁻⁷", " × 10⁷", " x 10^-7", "e-7", "E−7", " %", "％", "‰"]:
            text = "P = 3.2" + suffix
            self.assertFalse(contains(text, "P = 3.2"), text)
            self.assertTrue(contains(text, text))
        self.assertFalse(contains("P = 3.2 × 10⁻⁷", "P = 3.2 × 10"))
        self.assertFalse(contains("P = 3.2 × 10^-7", "P = 3.2 × 10"))

    def test_complete_value(self):
        self.assertTrue(contains("P = 0.05. Results", "P = 0.05"))
        self.assertTrue(contains("Estimate −0.36 (95% CI −0.44 to −0.28).", "−0.36"))
        self.assertTrue(contains("The rate was 4.5% in both.", "4.5%"))

    def test_quote_edges(self):
        data = example("passages.json")
        for text, part in [
            ("The estimate for the subgroup was 1.37.", "The estimate for the subgroup was 1."),
            ("0.23 over seven annual inspections in December", ".23 over seven annual inspections in December"),
            ("−.23 over seven annual inspections in December", ".23 over seven annual inspections in December"),
        ]:
            data["papers"][0]["blocks"][1]["text"] = text
            data["selected"][0]["quote"] = part
            self.assertTrue(lookup(data)["errors"])

    def test_passage_and_draft_share_checks(self):
        data = example("passages.json")
        quote = "The estimate for the subgroup was 1.3"
        data["selected"][0]["quote"] = quote
        block = data["papers"][0]["blocks"][1]
        for end in [" × 10⁻⁴", " %"]:
            block["text"] = quote + end + "."
            self.assertTrue(lookup(data)["errors"])
        data["selected"][0]["quote"] = quote + end
        self.assertFalse(lookup(data)["errors"])


if __name__ == "__main__":
    unittest.main()
