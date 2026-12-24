#!/usr/bin/env python3
"""Integrated parent equity cash flow/RIM scenario; units KRW 100m except share values.
Estimated 2026-12-31 valuation, 2026-09-30 actual anchor. No market prediction.
"""
import csv,json,pathlib
P=pathlib.Path(__file__).resolve().parents[1]
x=json.loads((P/'model/results.json').read_text(encoding='utf-8')); base=x['inputs']['base']; S=x['shares']; tax=base['tax']; nci_rate=base['nci_profit']; ke=base['ke']; g=base['g']; debt_rate=.0632
book=x['book_3q']; nci=x['nci_book_proxy']; debt=x['net_debt_3q']; wc=5907.40344644+4202.95562451-4328.12202770
q4={'revenue':32000-23526.91685234,'ebit':800.,'da':230.,'capex':500.,'nwc_end':6300.,'pretax_net_interest':160.,'payout':0.}

def advance(year,revenue,ebit,da,capex,nwc_end,pretax_interest,payout):
 global book,nci,debt,wc
 nopat=ebit*(1-tax);fcff=nopat+da-capex-(nwc_end-wc)
 total_ni=(ebit-pretax_interest)*(1-tax);nci_ni=total_ni*nci_rate;parent_ni=total_ni-nci_ni
 parent_distribution=parent_ni*payout;nci_distribution=nci_ni
 after_tax_interest=pretax_interest*(1-tax)
 debt_end=debt-fcff+after_tax_interest+parent_distribution+nci_distribution
 new_book=book+parent_ni-parent_distribution;new_nci=nci+nci_ni-nci_distribution
 out={'year':year,'revenue':revenue,'ebit':ebit,'nopat':nopat,'da':da,'capex':capex,'nwc_begin':wc,'nwc_end':nwc_end,'fcff':fcff,'debt_begin':debt,'pretax_net_interest':pretax_interest,'aftertax_net_interest':after_tax_interest,'parent_income':parent_ni,'nci_income':nci_ni,'parent_distribution':parent_distribution,'nci_distribution':nci_distribution,'debt_end':debt_end,'parent_book_begin':book,'parent_book_end':new_book,'nci_book_begin':nci,'nci_book_end':new_nci}
 assert abs((fcff-after_tax_interest+(debt_end-debt)-nci_distribution)-parent_distribution)<1e-8
 assert abs(new_book-(book+parent_ni-parent_distribution))<1e-8
 book,nci,debt,wc=new_book,new_nci,debt_end,nwc_end
 return out
q4row=advance('2026Q4E',q4['revenue'],q4['ebit'],q4['da'],q4['capex'],q4['nwc_end'],q4['pretax_net_interest'],q4['payout'])
book0,debt0,nci0=book,debt,nci;rows=[]
for i in range(5):
 revenue=base['revenue'][i];ebit=revenue*base['margin'][i];interest=debt*debt_rate
 rows.append(advance(2027+i,revenue,ebit,base['da'][i],base['capex'][i],revenue*base['wc'],interest,base['payout']))
# At year-end 2031 assume terminal earnings on opening book at ROE and retained growth g.
# For clean surplus, sustainable payout = 1-g/ROE. This sets terminal equity directly.
roe=base['terminal_roe'];terminal_equity=book*(roe-g)/(ke-g)
pv_div=sum(r['parent_distribution']/(1+ke)**(i+1) for i,r in enumerate(rows))
dcf=(pv_div+terminal_equity/(1+ke)**5)*1e8/S
pv_ri=sum((r['parent_income']-ke*r['parent_book_begin'])/(1+ke)**(i+1) for i,r in enumerate(rows))
terminal_ri=(roe-ke)*book/(ke-g)/(1+ke)**5
rim=(book0+pv_ri+terminal_ri)*1e8/S
assert abs(dcf-rim)<1e-6
out={'basis':'2026-12-31 projected, 2026Q3 actual anchors','unit':'KRW 100m unless per share','share_count':S,'q4_assumptions':q4,'interest_rate_on_net_debt':debt_rate,'year_end_2026':{'net_debt':debt0,'parent_book':book0,'nci_book':nci0},'q4_bridge':q4row,'forecast':rows,'terminal_roe':roe,'cost_equity':ke,'terminal_growth':g,'terminal_equity_2031':terminal_equity,'dcf_equity':dcf,'rim':rim,'dcf_rim_difference':dcf-rim,'estimated_eps_2027':rows[0]['parent_income']*1e8/S,'peer_price':rows[0]['parent_income']*1e8/S*x['results']['base']['peer_per'],'limitations':['4Q values are assumptions, not filed figures','Net interest calculated on beginning net debt, not individual loan tranches','NCI profit 4%, NCI paid out fully; book-value proxy, not separate subsidiary valuation','Terminal 13% ROE assumes abrupt change after 2031; terminal equity is not independently estimated','Equity DCF equals RIM by clean surplus and identical terminal, so methods are not independent']}
(P/'model/integrated_results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
with (P/'model/integrated_forecast.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=q4row.keys());w.writeheader();w.writerows([q4row,*rows])
print(json.dumps({'2026e':out['year_end_2026'],'dcf':dcf,'rim':rim,'eps2027':out['estimated_eps_2027'],'peer':out['peer_price'],'q4_fcff':q4row['fcff'],'year2031_debt':debt},ensure_ascii=False,indent=2))
