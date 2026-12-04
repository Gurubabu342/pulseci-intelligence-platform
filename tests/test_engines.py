import unittest
from pulseci.engines import cyber_priority, allocate_revenue, independent_crosscut
from pulseci.models import Evidence
from pulseci.app import build_demo

class TestEngines(unittest.TestCase):
    def test_priority_bounds(self):
        self.assertEqual(cyber_priority(1,1,1,1),100)
        self.assertEqual(cyber_priority(0,0,0,0),0)
        with self.assertRaises(ValueError): cyber_priority(2,0,0,0)
    def test_reconciliation(self):
        self.assertAlmostEqual(sum(allocate_revenue(100,{'a':.3,'b':.7}).values()),100)
        with self.assertRaises(ValueError): allocate_revenue(100,{'a':.3})
    def test_crosscut(self):
        rows=independent_crosscut(100,{'a':.4,'b':.6},{'x':1},{'y':1})
        self.assertAlmostEqual(sum(r['revenue_usd_m'] for r in rows),100)
        self.assertTrue(all(r['classification']=='estimated' for r in rows))
    def test_evidence(self):
        with self.assertRaises(ValueError): Evidence('demo','2026-12-04','synthetic',.5)
    def test_demo(self):
        d=build_demo(); self.assertEqual(d['source']['confidence'],0)
        self.assertTrue(all(x['classification']=='synthetic' for x in d['revenue']['crosscut']))
        self.assertAlmostEqual(sum(x['revenue_usd_m'] for x in d['revenue']['crosscut']),1000)

    def test_demo_geographic_scope(self):
        d=build_demo()
        self.assertEqual(set(d['revenue']['marginals']['geography']), {'USA','Europe','India'})
        self.assertAlmostEqual(sum(d['revenue']['marginals']['geography'].values()), d['revenue']['total_usd_m'])
