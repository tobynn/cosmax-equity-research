#!/usr/bin/env python3
"""Render integrated update followed by archived detailed industry analysis."""
import html,re
from pathlib import Path
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,PageBreak
p=Path(__file__).resolve().parent
pdfmetrics.registerFont(UnicodeCIDFont('HYSMyeongJo-Medium'));font='HYSMyeongJo-Medium'
body=ParagraphStyle('body',fontName=font,fontSize=9,leading=15,wordWrap='CJK',spaceAfter=5)
h1=ParagraphStyle('h1',parent=body,fontSize=17,leading=25,spaceBefore=10,spaceAfter=9,textColor=colors.HexColor('#233B50'))
h2=ParagraphStyle('h2',parent=body,fontSize=12,leading=18,spaceBefore=13,spaceAfter=7,textColor=colors.HexColor('#233B50'),keepWithNext=True)
h3=ParagraphStyle('h3',parent=body,fontSize=10.5,leading=16,spaceBefore=9,spaceAfter=4,textColor=colors.HexColor('#336B87'),keepWithNext=True)
small=ParagraphStyle('small',parent=body,fontSize=7,leading=10,spaceAfter=0)
def clean(s):
 s=re.sub(r'\[([^]]+)\]\((https?://[^)]+)\)',r'\1 (\2)',s);s=re.sub(r'\[([^]]+)\]\([^)]*\)',r'\1',s);s=s.replace('**','').replace('`','');s=s.translate(str.maketrans({'·':' / ','−':'-','×':'x','→':' -> ','–':'-','—':'-','①':'1.','②':'2.','③':'3.','④':'4.','⑤':'5.','≤':'<=','≥':'>='}));return html.escape(s)
def page(c,d):
 c.setFont(font,8);c.setFillColor(colors.grey);c.drawString(20*mm,12*mm,'COSMAX | 2026.12.23');c.drawRightString(190*mm,12*mm,str(d.page))
def render(src):
 lines=src.splitlines();story=[];i=0
 while i<len(lines):
  line=lines[i].strip()
  if not line:i+=1;continue
  if line.startswith('|'):
   rows=[]
   while i<len(lines) and lines[i].strip().startswith('|'):
    line=lines[i].strip();i+=1
    if re.match(r'^\|[\s:|\-]+\|$',line):continue
    rows.append([Paragraph(clean(t.strip()),small) for t in line.strip('|').split('|')])
   if rows:
    n=max(map(len,rows));rows=[r+[Paragraph('',small)]*(n-len(r)) for r in rows];t=Table(rows,colWidths=[174*mm/n]*n,repeatRows=1,hAlign='LEFT');t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#eaf0f4')),('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,0),.5,colors.HexColor('#8498a8')),('BOTTOMPADDING',(0,0),(-1,-1),4),('TOPPADDING',(0,0),(-1,-1),4)]));story.extend([t,Spacer(1,5)])
   continue
  if line.startswith('```'):
   i+=1
   while i<len(lines) and not lines[i].strip().startswith('```'):story.append(Paragraph(clean(lines[i]),small));i+=1
   i+=1;continue
  level=0
  for pre in ('### ','## ','# '):
   if line.startswith(pre):level=len(pre)-1;line=line[len(pre):];break
  line=line.lstrip('> ').strip();story.append(Paragraph(clean(line),{1:h1,2:h2,3:h3}.get(level,body)));i+=1
 return story
doc=SimpleDocTemplate(str(p/'COSMAX_Research_Updated.pdf'),pagesize=(210*mm,297*mm),rightMargin=18*mm,leftMargin=18*mm,topMargin=18*mm,bottomMargin=20*mm,title='COSMAX Equity Research - Integrated Valuation',author='Equity Research')
doc.build(render((p/'VALUATION_UPDATE.md').read_text())+[PageBreak()]+render((p/'FINAL_REPORT.md').read_text()),onFirstPage=page,onLaterPages=page)
