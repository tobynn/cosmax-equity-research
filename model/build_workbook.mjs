import fs from 'node:fs/promises';
import { Workbook, SpreadsheetFile } from '@oai/artifact-tool';
const root=process.cwd();
const data=JSON.parse(await fs.readFile(root+'/model/results.json','utf8'));
const c=data.inputs.base;
const wb=Workbook.create({defaultFont:'Helvetica Neue'});
const summary=wb.worksheets.add('Valuation');
const forecast=wb.worksheets.add('Forecast');
const inputs=wb.worksheets.add('Inputs');
for (const s of [summary,forecast,inputs]) {
 s.showGridLines=false; s.getRange('A:A').format.columnWidth=3; s.getRange('B:B').format.columnWidth=31; s.getRange('C:H').format.columnWidth=17;
 s.getRange('B2:H2').format.font.bold=true; s.getRange('B2:H2').format.font.size=14; s.getRange('B2:H2').format.borders={bottom:{style:'thin',color:'#336B87'}};
}
inputs.getRange('B2').values=[['COSMAX Base inputs']]; inputs.getRange('B3').values=[['Inputs']];
const records=[['Shares outstanding',data.shares],['Reference share price',data.price],['Net debt 2026E',data.net_debt_2026e],['NCI book proxy',data.nci_book_proxy],['Parent equity 2026E',data.book_2026e],['2026E working capital',6300],['Tax rate',c.tax],['WACC',c.wacc],['Cost of equity',c.ke],['Terminal growth',c.g],['Terminal ROIC',c.terminal_roic],['Terminal ROE',c.terminal_roe],['Net interest pretax',c.interest],['Minority share of net income',c.nci_profit],['Parent payout ratio',c.payout],['Working capital / revenue',c.wc],['Peer price 2026-12-23',132900],['Peer 2027E EPS, Nov 30',9881]];
inputs.getRange('B5:C22').values=records;inputs.getRange('C5:C22').format.font.color='#0000FF';
inputs.getRange('C11:C16').setNumberFormat('0.0%'); inputs.getRange('C18:C20').setNumberFormat('0.0%');
inputs.getRange('E5').values=[['DART 2026 Q3 filing']]; inputs.getRange('E6').values=[['https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261113001208']]; inputs.getRange('E8').values=[['Peer EPS: Hanwha, 2026-11-30']]; inputs.getRange('E9').values=[['https://consensus.hankyung.com/analysis/downpdf?report_idx=654638']];
forecast.getRange('B2').values=[['Forecast and residual income']];forecast.getRange('B3').values=[['Forecast']];forecast.getRange('C5:G5').values=[[2027,2028,2029,2030,2031]];
const labels=['Revenue','Operating margin','EBIT','Tax','NOPAT','D&A','CAPEX','Ending working capital','Working capital increase','FCFF','PV of FCFF','Net interest pretax','Parent income','Opening parent equity','Parent dividend','Residual income','Closing parent equity'];
forecast.getRange('B6:B22').values=labels.map(v=>[v]);
forecast.getRange('C6:G6').values=[c.revenue];forecast.getRange('C7:G7').values=[c.margin];forecast.getRange('C11:G11').values=[c.da];forecast.getRange('C12:G12').values=[c.capex];
forecast.getRange('C6:G7').format.font.color='#0000FF';forecast.getRange('C11:G12').format.font.color='#0000FF';
for(let i=0;i<5;i++){let col=String.fromCharCode(67+i),prev=String.fromCharCode(66+i),n=i+1;for(const [row,f] of Object.entries({8:`=${col}6*${col}7`,9:`=${col}8*Inputs!$C$11`,10:`=${col}8-${col}9`,13:`=${col}6*Inputs!$C$20`,14:i===0?`=${col}13-Inputs!$C$10`:`=${col}13-${prev}13`,15:`=${col}10+${col}11-${col}12-${col}14`,16:`=${col}15/(1+Inputs!$C$12)^${n}`,17:`=Inputs!$C$17`,18:`=(${col}8-${col}17)*(1-Inputs!$C$11)*(1-Inputs!$C$18)`,19:i===0?'=Inputs!$C$9':`=${prev}22`,20:`=${col}18*Inputs!$C$19`,21:`=${col}18-${col}19*Inputs!$C$13`,22:`=${col}19+${col}18-${col}20`})) forecast.getRange(`${col}${row}`).formulas=[[f]];}
forecast.getRange('C7:G7').setNumberFormat('0.0%');forecast.getRange('C8:G22').setNumberFormat('#,##0.0;(#,##0.0);-');
summary.getRange('B2').values=[['LEGACY valuation | See Integrated_Valuation.xlsx']];summary.getRange('B3').values=[['Valuation']];
summary.getRange('B5:B18').values=[['Reference share price'],['Forecast EPS 2027'],['Peer observed PER'],['Peer implied price'],['PV of 2027-31 FCFF'],['PV of terminal value'],['Enterprise value'],['Less net debt'],['Less NCI proxy'],['DCF value/share'],['RIM value/share'],['Dividend-discount check'],['RIM minus DDM'],['Decision']];
const sums={5:'=Inputs!C6',6:'=Forecast!C18*100000000/Inputs!C5',7:'=Inputs!C21/Inputs!C22',8:'=C6*C7',9:'=SUM(Forecast!C16:G16)',10:'=Forecast!G10*(1+Inputs!C14)*(1-Inputs!C14/Inputs!C15)/(Inputs!C12-Inputs!C14)/(1+Inputs!C12)^5',11:'=C9+C10',12:'=Inputs!C7',13:'=Inputs!C8',14:'=(C11-C12-C13)*100000000/Inputs!C5',15:'=(Inputs!C9+Forecast!C21/(1+Inputs!C13)+Forecast!D21/(1+Inputs!C13)^2+Forecast!E21/(1+Inputs!C13)^3+Forecast!F21/(1+Inputs!C13)^4+Forecast!G21/(1+Inputs!C13)^5+(Inputs!C16-Inputs!C13)*Forecast!G22/(Inputs!C13-Inputs!C14)/(1+Inputs!C13)^5)*100000000/Inputs!C5',16:'=(Forecast!C20/(1+Inputs!C13)+Forecast!D20/(1+Inputs!C13)^2+Forecast!E20/(1+Inputs!C13)^3+Forecast!F20/(1+Inputs!C13)^4+Forecast!G20/(1+Inputs!C13)^5+Forecast!G22*(Inputs!C16-Inputs!C14)/(Inputs!C13-Inputs!C14)/(1+Inputs!C13)^5)*100000000/Inputs!C5',17:'=C15-C16'};
for(const [r,f] of Object.entries(sums))summary.getRange(`C${r}`).formulas=[[f]];summary.getRange('C18').values=[['Rating withheld']];summary.getRange('C5:C17').setNumberFormat('#,##0.0;(#,##0.0);-');summary.getRange('C7').setNumberFormat('0.00');
summary.getRange('B20').values=[['2026E bridge and NCI are estimates; FCFF DCF and RIM financing are not yet reconciled.']];summary.getRange('B21').values=[['Units: KRW 100m, except per share KRW. Forecast is Base only.']];
wb.recalculate();
const before=summary.getRange('C14').values[0][0]; inputs.getRange('C12').values=[[0.10]]; wb.recalculate(); const stressed=summary.getRange('C14').values[0][0];
if(!(stressed<before))throw Error('WACC sensitivity did not lower DCF'); inputs.getRange('C12').values=[[c.wacc]];wb.recalculate();
console.log(`WACC check: ${before} -> ${stressed}; restored to ${summary.getRange('C14').values[0][0]}`);
console.log((await wb.inspect({kind:'table',range:'Valuation!B5:C18',include:'values,formulas',tableMaxRows:20,tableMaxCols:2})).ndjson);
const errors=await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!',options:{useRegex:true,maxResults:100}});console.log(errors.ndjson);
for(const s of [summary,forecast,inputs]){const img=await wb.render({sheetName:s.name,range:'B2:H22',scale:1,format:'png'});await fs.writeFile(root+'/model/'+s.name+'-preview.png',new Uint8Array(await img.arrayBuffer()));}
const out=await SpreadsheetFile.exportXlsx(wb);await out.save(root+'/model/COSMAX_Valuation.xlsx');
