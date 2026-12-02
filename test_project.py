import unittest
import run
class Tests(unittest.TestCase):
    def setUp(self):self.data=run.read(run.ROOT/'data.csv')
    def test_coverage(self):run.validate(self.data)
    def test_published_anchor(self):
        uk=next(r for r in self.data if r['code']=='K02000001')
        self.assertEqual((622.6,26.97,13660),(float(uk['total_gbp']),float(uk['impact_uniform_10pct_gbp']),int(uk['sample_households'])))
    def test_no_double_count(self):self.assertEqual(12,sum(r['code'] not in ('K02000001','E92000001') for r in self.data))
