#!/usr/bin/env python3
"""COSMAX scenario model; KRW 100 million, except per-share KRW. Pure Python 3."""
import csv, json, pathlib
P=pathlib.Path(__file__).resolve().parents[1]
shares=11345662
spot=351500
cash=2160.06769929
borrowings=(7407.17307403+603.24137991+3538.06205239)
lease=728.31968181
nci=588.64881083
q4_fcff=120.0
q4_aftertax_interest=120.0
q4_distributions=0.0
net_debt_3q=borrowings+lease-cash
net_debt_end=net_debt_3q-q4_fcff+q4_aftertax_interest+q4_distributions
book_3q=6385.22374108
q4_parent_earnings=450.0
book=book_3q+q4_parent_earnings
peer_price=132900
peer_eps=9881
benchmark=peer_price/peer_eps

def calc(case):
    revenue=case['revenue']; margin=case['margin']; capex=case['capex']; da=case['da']; wc=6300.0
    rows=[]; pv=0; b=book; pvr=0
    for i,year in enumerate(range(2027,2032)):
        s=revenue[i]; op=s*margin[i]; nop=op*(1-case['tax']); target_wc=s*case['wc']; d_wc=target_wc-wc; wc=target_wc
        fcf=nop+da[i]-capex[i]-d_wc; discount=(1+case['wacc'])**(i+1); pv+=fcf/discount
        pretax=op-case['interest']; consni=pretax*(1-case['tax']); ni=consni*(1-case['nci_profit']); div=ni*case['payout']; ri=ni-case['ke']*b; pvr+=ri/(1+case['ke'])**(i+1); b+=ni-div
        rows.append(dict(year=year,revenue=s,ebit=op,nopat=nop,da=da[i],capex=capex[i],nwc=wc,delta_nwc=d_wc,fcff=fcf,fcff_pv=fcf/discount,parent_net_income=ni,dividend=div,opening_book=b-ni+div,ri=ri,closing_book=b))
    g=case['g']; w=case['wacc']; roic=case['terminal_roic']; term=nop*(1+g)*(1-g/roic)/(w-g); termpv=term/(1+w)**5
    ev=pv+termpv; equity=ev-net_debt_end-nci; dcf=equity*1e8/shares
    terminal_ri=(case['terminal_roe']-case['ke'])*b
    rim= (book+pvr+terminal_ri/(case['ke']-g)/(1+case['ke'])**5)*1e8/shares
    eps=rows[0]['parent_net_income']*1e8/shares
    return {'rows':rows,'pv_fcff':pv,'pv_terminal':termpv,'ev':ev,'equity':equity,'dcf':dcf,'rim':rim,'eps2027':eps,'peer_per':benchmark,'per_reference':eps*benchmark,'per_adjusted':eps*benchmark*(1+case['premium']),'terminal_share':termpv/ev,'book_end':b}
common={'tax':.25,'interest':600.,'nci_profit':.04,'payout':.2,'ke':.115,'terminal_roe':.13,'g':.025,'terminal_roic':.14,'wacc':.095,'wc':.20,'premium':0.0}
cases={
'base':dict(common,revenue=[36500,40500,44200,47500,50350],margin=[.095,.097,.096,.094,.093],capex=[2500,2200,2000,1900,1900],da=[1050,1200,1300,1400,1500]),
'bear':dict(common,revenue=[34000,36040,37842,39356,40930],margin=[.085,.087,.088,.087,.087],capex=[2800,2500,2300,2100,2000],da=[1050,1200,1300,1400,1500],wc=.22,wacc=.11,ke=.13,g=.02,terminal_roic=.11,terminal_roe=.11,interest=700),
'bull':dict(common,revenue=[38000,43320,48518,52885,57116],margin=[.10,.105,.105,.102,.10],capex=[2400,2200,2100,2000,2000],da=[1050,1200,1300,1400,1500],wc=.18,wacc=.09,ke=.105,g=.025,terminal_roic=.16,terminal_roe=.15,interest=500,premium=.15)}
assert all(x['wacc']>x['g'] and x['ke']>x['g'] and x['terminal_roic']>x['g'] for x in cases.values())
result={k:calc(v) for k,v in cases.items()}
out={'units':'KRW 100 million; share prices KRW','price_date':'2026-12-23','price':spot,'asof':'2026-12-31 forecast bridge','shares':shares,'cash_3q':cash,'borrowings_3q':borrowings,'lease_3q':lease,'net_debt_3q':net_debt_3q,'net_debt_2026e':net_debt_end,'nci_book_proxy':nci,'book_3q':book_3q,'book_2026e':book,'inputs':cases,'results':result}
(P/'model'/'results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
with (P/'model'/'forecast.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,fieldnames=['case']+list(result['base']['rows'][0])); w.writeheader()
 for name,data in result.items():
  for row in data['rows']:w.writerow({'case':name,**row})
for name,res in result.items(): print(name, 'DCF',round(res['dcf']), 'RIM',round(res['rim']),'EPS',round(res['eps2027']),'PER',round(res['per_reference']),'EV',round(res['ev']), 'terminal%',round(res['terminal_share']*100,1))
print('net_debt',net_debt_end,'NCI',nci,'peer',benchmark)
