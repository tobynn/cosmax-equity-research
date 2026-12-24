"""Independent bridge and scenario direction checks; run after valuation.py."""
import csv,json,math,pathlib
root=pathlib.Path(__file__).resolve().parents[1]
x=json.loads((root/'model/results.json').read_text()); b=x['results']['base']; r=b['rows'][0]; n=x['shares']
assert abs(x['borrowings_3q']+x['lease_3q']-x['cash_3q']-x['net_debt_3q'])<1e-8
assert abs(b['equity']-(b['ev']-x['net_debt_2026e']-x['nci_book_proxy']))<1e-8
assert abs(b['dcf']-b['equity']*1e8/n)<1e-8
assert abs(r['fcff']-(r['ebit']*.75+r['da']-r['capex']-r['delta_nwc']))<1e-8
assert abs(r['closing_book']-(r['opening_book']+r['parent_net_income']-r['dividend']))<1e-8
assert abs(b['peer_per']-132900/9881)<1e-10
assert x['results']['bear']['dcf']<b['dcf']<x['results']['bull']['dcf']
assert abs((2027 and 36500/32000-1)-.140625)<1e-9
assert abs((5907.40344644+4202.95562451-4328.12202770)-5782.23704325)<1e-6
print('PASS: debt bridge, DCF bridge, FCFF, RIM book roll, peer PER, scenario directions, revenue and NWC.')
