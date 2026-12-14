"""Regression examples for the offline research planner."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

from journal_plan import JOURNALS, PROFILES, plan, resolve

ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / 'examples/journal-review.json'


class Priority(unittest.TestCase):
    def setUp(self):
        self.r = json.loads(DEMO.read_text(encoding="utf-8"))
        self.r.pop("supplied")
        self.r["selected"][0].pop("also")

    def test_all_profiles(self):
        self.assertEqual(len(PROFILES), 12)
        used = set()
        for code, rec in PROFILES.items():
            first = plan(code)
            self.assertEqual([len(x) for x in first['stages']], [5, 3, 2])
            self.assertEqual(sum(first['stages'], []), rec['journals'])
            self.assertEqual(len(set(rec['journals'])), 10)
            used.update(rec['journals'])
            self.assertEqual([len(x) for x in plan(code, start=3)['stages']], [3, 2, 3, 2])
            self.assertEqual(first['pubmed_filter'].count('[ta]'), 5)
        self.assertEqual(used, set(JOURNALS))
        self.assertEqual(len({j["id"] for j in JOURNALS.values()}), len(used))

    def test_reference_table(self):
        guide = (ROOT / 'references/journal-order.md').read_text(encoding="utf-8")
        for code, rec in PROFILES.items():
            journals = rec['journals']
            row = ' | '.join(' → '.join(part) for part in
                             (journals[:5], journals[5:8], journals[8:]))
            self.assertIn(f"{rec['name']} `{code}` | {row} |", guide)

    def test_synonyms(self):
        for name, rec in JOURNALS.items():
            self.assertTrue(rec['id'] and rec['issn'] and rec['focus'])
            self.assertEqual(resolve([name, rec['title'], rec['nlm'], *rec["aliases"],
                                      *rec['issn']]), [name])
        self.assertEqual(resolve(["EHJ", "Eur. Heart J.", "European Heart Journal"]),
                         ["Eur Heart J"])

    def test_author_preference(self):
        self.assertEqual(plan("cv-genetics", prefer=["EHJ", "Eur Heart J"], start=3)['next_journals'],
                         ["Eur Heart J", "Nat Genet", "Nat Commun"])
        self.assertEqual(plan("diabetes", only=["EHJ"])['stages'], [["Eur Heart J"]])
        for x in [dict(only=["Heart Journal"]), dict(start=4), dict(target=0),
                  dict(prefer=["JAMA"], only=["Lancet"]), dict(only=list(JOURNALS)[:11])]:
            with self.assertRaises(ValueError):
                plan('cardiology', **x)

    def test_new_journals_only(self):
        codes = PROFILES["diabetes"]['journals']
        for n, end in [(0, 5), (2, 5), (3, 5), (5, 8), (8, 10), (9, 10), (10, 10)]:
            r = dict(self.r, searched=codes[:n], selected=[])
            res = plan("diabetes", review=r)
            self.assertEqual(res["next_journals"], codes[n:end])
            self.assertEqual(res['status'], 'search' if n < 10 else 'report_gap')
        self.assertEqual(plan("diabetes", review=self.r, only=codes[:3])['status'], 'report_gap')

    def test_coverage_required(self):
        r = plan("diabetes", review=self.r, target=1)
        self.assertEqual((r["verified_articles"], r["verified_examples"]), (1, 1))
        self.assertEqual(r["uncovered_tasks"], ["事件数", "观察时长"])
        self.assertEqual(r["status"], "search")
        del self.r["tasks"]["观察时长"]
        self.r['searched'] = PROFILES['diabetes']['journals']
        self.assertEqual(plan('diabetes', review=self.r, target=1)['status'], 'report_gap')
        self.r['supplied'] = [dict(id=str(n), text=f"Event sentence {n}", note="read",
                                   links={"事件数": "timing"}) for n in range(2)]
        r = plan("diabetes", review=self.r, target=1)
        self.assertEqual((r["status"], r["pubmed_filter"]), ("complete", ""))
        self.assertEqual(r["below_goal"], ["事件数"])
        self.assertEqual(plan('diabetes', review=self.r, target=1, minimum=2)['status'], 'report_gap')

    def test_invalid_scope(self):
        for update in [dict(searched=["Diabetologia"]), dict(journals=["Diabetes"]),
                       dict(tasks={}), dict(section="abstract")]:
            with self.assertRaises(ValueError):
                plan('diabetes', review=dict(self.r, **update))

    def test_reject_unchecked_material(self):
        p = self.r['papers'][0]
        block = p["blocks"][0]
        for update in [dict(checked=False), dict(in_scope=False), dict(status='preprint'),
                       dict(journal="Diabetes"), dict(blocks=[dict(block, kind="caption")]),
                       dict(blocks=[dict(block, section='Introduction')])]:
            r = dict(self.r, papers=[dict(p, **update)])
            with self.assertRaises(ValueError):
                plan('diabetes', review=r)
            r['selected'] = []
            self.assertEqual(plan('diabetes', review=r)['verified_articles'], 0)

    def test_human_read_no_phrase_match(self):
        r = dict(self.r, selected=[], tasks={"回访": ["impossible phrase"]})
        res = plan("diabetes", review=r, target=1)
        self.assertEqual((res['verified_articles'], res['verified_examples']), (1, 0))

    def test_deduplication(self):
        p = self.r['papers'][0]
        self.r['papers'].append(dict(p, id="B", journal="Diabetes Care"))
        self.assertEqual(plan("diabetes", review=self.r)["verified_articles"], 1)
        self.r['already_read'] = [{"doi": p['doi']}]
        self.r['selected'] = []
        self.assertEqual(plan("diabetes", review=self.r)["verified_articles"], 0)

    def test_reject_invented_quote(self):
        self.r['selected'][0]['quote'] = 'An invented phrase absent from the source article'
        with self.assertRaises(ValueError):
            plan('diabetes', review=self.r)

    def test_distinct_targets(self):
        self.r["selected"][0]["also"] = {"观察时长": "time before events"}
        r = plan('diabetes', review=self.r)
        self.assertEqual(r['verified_examples'], 1)
        self.assertEqual(r['sentence_sources'], {"事件数": ["E/D1"], "观察时长": ["E/D1"]})
        for links in [{"事件数": "double"}, {"missing": "invalid"}, {"观察时长": " "}]:
            self.r["selected"][0]["also"] = links
            with self.assertRaises(ValueError):
                plan('diabetes', review=self.r)

    def test_read_every_sentence(self):
        one = dict(id="1", text="A sentence", note="time first", links={"观察时长": "time"})
        self.r["supplied"] = [one, dict(one, id="2", text=" A sentence "), dict(one, id="3", note="")]
        r = plan("diabetes", review=self.r)
        self.assertEqual(r["sentence_sources"]["观察时长"], ["A/1"])
        self.assertEqual((r["status"], r["next_journals"], r["unread_supplied"]),
                         ("read_supplied", [], ["3"]))
        self.r["supplied"].append(one)
        with self.assertRaises(ValueError):
            plan("diabetes", review=self.r)

    def test_no_early_stop_or_scope_escape(self):
        self.r['supplied'] = [dict(id=str(n), text=f"Sentence {n}", note="read",
                                   links={"事件数": "events", "观察时长": "duration"})
                              for n in range(5)]
        r = plan("diabetes", review=self.r, target=1, start=3)
        self.assertEqual((r["status"], len(r["next_journals"])), ("search", 2))
        strict = plan("diabetes", review=self.r, target=1, only=self.r["searched"])
        self.assertEqual(strict['status'], 'complete')
        self.r["searched"] = PROFILES['diabetes']['journals'][:5]
        self.assertEqual(plan('diabetes', review=self.r, target=1)['status'], 'complete')
        self.r["supplied"].pop()
        self.assertEqual(plan('diabetes', review=self.r, target=1)['below_goal'], ['观察时长'])
        self.assertEqual(plan('diabetes', review=self.r, target=1)['status'], 'search')

    def test_same_example_with_different_punctuation(self):
        self.r['supplied'] = [dict(id=str(n), text=s, note="read", links={"观察时长": "time"})
                              for n, s in enumerate(["Follow-up was 2.5 years",
                                                     "“Follow-up was 2.5 years.”",
                                                     "Follow-up was 2.5 years。",
                                                     "Follow-up was 25 years"])]
        r = plan("diabetes", review=self.r)
        self.assertEqual(r["sentence_sources"]["观察时长"], ["A/0", "A/3"])
        self.assertIn("观察时长", r["uncovered_tasks"])

    def test_cli(self):
        out = subprocess.check_output([sys.executable, "-B", str(ROOT / 'scripts/journal_plan.py'),
                                       "diabetes", "--review", str(DEMO), "--target", "2"])
        self.assertEqual(json.loads(out)['next_journals'], ["Diabetes", "Diabetes Obes Metab"])


if __name__ == '__main__':
    unittest.main()
