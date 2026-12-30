import unittest
from build import ROOT,load,result,study,month,date
import csv,json

class TestEvent(unittest.TestCase):
    def test_sample(self):
        s=load(ROOT/'cases/uk-heat-pumps.json')
        a,_,p=s['series']
        self.assertEqual(a['points'][3]['current'],5666)
        self.assertEqual(p['points'][3]['prior'],2358)
        self.assertTrue(a['points'][3]['hit'])
        self.assertFalse(p['points'][3]['hit'])
        self.assertTrue(p['points'][2]['hit'])
    def test_zero(self):
        self.assertIsNone(result(10,0,20)['hit'])
        self.assertTrue(result(13,10,30)['hit'])
    def test_year(self):
        self.assertEqual(month(date(2023,1,5),-1),'2022-12')
    def test_quality(self):
        c=json.loads((ROOT/'cases/uk-heat-pumps.json').read_text())
        with (ROOT/'data/bus.csv').open(encoding='utf-8-sig') as f:
            rows=[r for r in csv.DictReader(f) if r['technology']==c['where']['technology']]
        with self.assertRaises(ValueError):study(c,rows[:-1])
        with self.assertRaises(ValueError):study(c,rows+rows[-1:])
        with self.assertRaises(ValueError):study(c,[dict(r,snapshot_published_at='2023-09-01') for r in rows])
        with self.assertRaises(ValueError):study(dict(c,event_url='javascript:bad'),rows)
