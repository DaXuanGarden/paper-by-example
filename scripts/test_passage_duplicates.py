"""Regression tests for duplicate versions. All records are fictional."""
import json
import unittest
from itertools import permutations
from pathlib import Path

from find_passages import lookup


class TestDuplicates(unittest.TestCase):
    def setUp(self):
        source = Path(__file__).resolve().parents[1] / "examples/passages.json"
        self.data = json.loads(source.read_text(encoding="utf-8"))
        self.quote = self.data.pop("selected")[0]
        self.a, copy, _ = self.data["papers"]
        self.b = dict(copy, title="Version B", pmid="42424")
        self.c = dict(copy, title="Version C", id="C", doi=None, pmid=42424)

    def test_transitive_in_any_order(self):
        for papers in permutations([self.a, self.b, self.c]):
            rows = lookup(dict(self.data, papers=papers))["records"]
            self.assertEqual(sum(status == "candidate" for _, status in rows), 1)

    def test_supplied_excludes_every_link(self):
        result = lookup(dict(self.data, papers=[self.c, self.b], already_read=[self.a]))
        self.assertEqual({s for _, s in result["records"]}, {"already supplied"})

    def test_title_only_exclusion(self):
        prior = [{"title": self.a["title"].upper() + "."}]
        result = lookup(dict(self.data, papers=[self.a], already_read=prior))
        self.assertEqual(result["records"][0][1], "already supplied")
        with self.assertRaises(ValueError):
            lookup(dict(self.data, already_read=[{}]))

    def test_selected_version_wins_once(self):
        pick = dict(self.quote, id="C")
        data = dict(self.data, papers=[self.a, self.b, self.c], selected=[pick])
        result = lookup(data)
        self.assertFalse(result["errors"])
        self.assertEqual({h["id"] for h in result["candidates"]}, {"C"})
        self.assertTrue(lookup(dict(data, selected=[pick, self.quote]))["errors"])

    def test_resolver_tracking_does_not_create_new_article(self):
        copy = dict(self.b, doi=self.b["doi"] + "?ref=example#part")
        rows = lookup(dict(self.data, papers=[self.a, copy]))["records"]
        self.assertEqual(sum(status == "candidate" for _, status in rows), 1)


if __name__ == "__main__":
    unittest.main()
