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

class TestCases(unittest.TestCase):
    def test_japan(self):
        case = load(ROOT/'cases/jp-travel.json')
        a, d = [v['points'][3] for v in case['series']]
        self.assertEqual((a['current'], a['prior']), (1433100, 42795))
        self.assertEqual((d['current'], d['prior']), (728757, 102615))
        self.assertTrue(a['hit'] and d['hit'])

    def test_us_pairs(self):
        case = load(ROOT/'cases/us-housing.json')
        self.assertEqual([r['released'] for r in case['sources']],
                         ['2020-03-18','2020-04-16','2020-05-19'])
        self.assertEqual([(p['current'], p['prior']) for p in
                          (v['points'][3] for v in case['series'])],
                         [(142100,145500),(64000,74300)])

    def test_us_missing_month(self):
        c=json.loads((ROOT/'cases/us-housing.json').read_text(encoding='utf-8'))
        with (ROOT/'data'/c['data']).open(encoding='utf-8-sig', newline='') as f:
            rows=list(csv.DictReader(f))
        study(c, rows)
        remaining=[r for r in rows if r['month']!='2019-03']
        self.assertEqual(len(remaining), len(rows)-1)
        with self.assertRaisesRegex(ValueError, '2019-03'):
            study(c, remaining)

    def test_integrity(self):
        c=json.loads((ROOT/'cases/us-housing.json').read_text())
        with (ROOT/'data'/c['data']).open() as f:
            rows=list(csv.DictReader(f))
        for override in [dict(release_mode='single'),dict(credit_url='javascript:x'),
                         dict(en=dict(c['en'], metrics={}))]:
            with self.assertRaises(ValueError):
                study(dict(c,**override),rows)
        with self.assertRaises(ValueError):
            study(c,[dict(rows[0],source_url='https://example.org'),*rows[1:]])
        with self.assertRaises(ValueError):
            study(c,[dict(r,snapshot_published_at='2020-02-25') for r in rows])
