import json, pathlib, unittest
P=pathlib.Path(__file__).resolve().parents[1]
class BridgeTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.x=json.loads((P/'model/integrated_results.json').read_text(encoding='utf-8'))
 def test_quarter_values_and_all_years(self):
  x=self.x;rows=[x['q4_bridge'],*x['forecast']];self.assertAlmostEqual(rows[0]['debt_begin'],10116.72848885,places=4)
  for i,r in enumerate(rows):
   self.assertAlmostEqual(r['fcff'],r['nopat']+r['da']-r['capex']-(r['nwc_end']-r['nwc_begin']),places=7)
   self.assertAlmostEqual(r['debt_end'],r['debt_begin']-r['fcff']+r['aftertax_net_interest']+r['parent_distribution']+r['nci_distribution'],places=7)
   self.assertAlmostEqual(r['parent_book_end'],r['parent_book_begin']+r['parent_income']-r['parent_distribution'],places=7)
   self.assertAlmostEqual(r['nci_book_end'],r['nci_book_begin']+r['nci_income']-r['nci_distribution'],places=7)
   if i:self.assertAlmostEqual(r['debt_begin'],rows[i-1]['debt_end'],places=7)
 def test_terminal_valuation_identity(self):
  x=self.x;k=x['cost_equity'];g=x['terminal_growth'];b=x['forecast'][-1]['parent_book_end'];roe=x['terminal_roe'];self.assertGreater(k,g);self.assertGreater(roe,g)
  ri=sum((r['parent_income']-k*r['parent_book_begin'])/(1+k)**(i+1) for i,r in enumerate(x['forecast']))
  rim=(x['year_end_2026']['parent_book']+ri+(roe-k)*b/(k-g)/(1+k)**5)*1e8/x['share_count']
  self.assertAlmostEqual(rim,x['rim'],places=6);self.assertAlmostEqual(rim,x['dcf_equity'],places=6)
 def test_eps_and_peer(self):
  x=self.x;self.assertAlmostEqual(x['estimated_eps_2027'],x['forecast'][0]['parent_income']*1e8/x['share_count'],places=6)
  self.assertAlmostEqual(x['peer_price'],x['estimated_eps_2027']*132900/9881,places=6)
if __name__=='__main__':unittest.main()
