#!/usr/bin/env python3
"""RIM/DDM clean-surplus identity and FCFF DCF sensitivity diagnostics."""
import csv, json, pathlib
p=pathlib.Path(__file__).resolve().parents[1]
x=json.loads((p/'model/results.json').read_text(encoding='utf-8')); c=x['inputs']['base'];r=x['results']['base']; rows=r['rows']; book=x['book_2026e']; ke=c['ke'];g=c['g']; terminal_roe=c['terminal_roe']; shares=x['shares']
pv_div=sum(t['dividend']/(1+ke)**(i+1) for i,t in enumerate(rows))
lastbook=rows[-1]['closing_book']; terminal_equity=lastbook*(terminal_roe-g)/(ke-g)
ddm=(pv_div+terminal_equity/(1+ke)**5)*1e8/shares
rim=r['rim']; residual=rim-ddm
assert abs(residual)<1e-6, 'RIM and DDM must agree under identical clean-surplus assumptions'
with (p/'model/sensitivity.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['wacc','g','dcf_per_share_krw','terminal_ev_share'])
 for cost in [.085,.09,.095,.10,.105,.11]:
  for growth in [.015,.02,.025,.03]:
   pv=sum(row['fcff']/(1+cost)**(i+1) for i,row in enumerate(rows))
   nop=rows[-1]['nopat'];terminal=nop*(1+growth)*(1-growth/c['terminal_roic'])/(cost-growth)/(1+cost)**5
   ev=pv+terminal; equity=ev-x['net_debt_2026e']-x['nci_book_proxy'];w.writerow([cost,growth,round(equity*1e8/shares,2),round(terminal/ev,6)])
print(f'RIM {rim:,.2f} KRW; dividend-discount equivalent {ddm:,.2f} KRW; difference {residual:.10f} KRW')
print('RIM/DDM identity alone does not reconcile FCFF DCF financing, minority claims, or 2026 Q4 assumptions.')
