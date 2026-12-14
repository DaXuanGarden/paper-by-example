"""Run locally with python3 scripts/test_passages.py. Only fictional examples."""
from pathlib import Path
import json
from find_passages import lookup
import unittest


class TestPassages(unittest.TestCase):
    def setUp(self):
        self.data=json.loads((Path(__file__).resolve().parents[1]/'examples/passages.json').read_text())
        self.first=self.data['papers'][0]
        self.quote=self.data['selected'][0]

    def test_duplicates_and_nonbody(self):
        out=lookup(self.data)
        self.assertEqual({h['id'] for h in out['candidates']},{'A1'})
        self.assertFalse(out['errors'])
        self.assertEqual(len(out['records']),3)
        self.assertNotIn('Fig. 1',str(out))

    def test_missing_first_version(self):
        self.data['papers'][1]['blocks'][1]['text']='Other paragraph.'
        self.data['papers'].reverse()
        self.assertFalse(lookup(self.data)['errors'])

    def test_exclusion(self):
        for key,value in [('journals',['Other Journal']),('already_read',[self.first]),('section','Methods')]:
            self.assertTrue(lookup(dict(self.data,**{key:value}))['errors'])

    def test_wrong_place(self):
        self.quote['location']='Discussion'
        self.assertTrue(lookup(self.data)['errors'])

    def test_wrong_number(self):
        self.quote['quote']=self.quote['quote'].replace('32','31')
        self.assertTrue(lookup(self.data)['errors'])

    def test_partial_number(self):
        self.quote['quote']='The total was 32 of 80'
        for end in [',000','.8',' 000','%']:
            self.first['blocks'][1]['text']=self.quote['quote']+end+' also for the same trait pair.'
            self.assertTrue(lookup(self.data)['errors'])

    def test_unmatched(self):
        self.data['tasks']['extra']=['absent']
        self.assertEqual(lookup(self.data)['unmatched_tasks'],['extra'])


if __name__=='__main__':
    unittest.main()
