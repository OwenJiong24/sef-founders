"""Offline Chromium text-box screen: viewport escape and pairwise glyph box overlaps. Heuristic, not semantic acceptance."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import csv, json
root=Path(__file__).resolve().parents[1]
files=sorted((root/'assets').glob('*.svg'))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'],timeout=12000)
 try:
  p=b.new_page();p.set_content('<div id="fixture"></div>');p.evaluate('document.fonts.ready')
  rows=[]
  for f in files:
   result=p.evaluate('''s => {const div=document.querySelector('#fixture');div.innerHTML=s;const svg=div.querySelector('svg');const vb=svg.viewBox.baseVal;let bounds=[],overlap=[],els=[...svg.querySelectorAll('text')];for(let i=0;i<els.length;i++){let el=els[i],r=el.getBoundingClientRect(),sr=svg.getBoundingClientRect(); if(r.left<sr.left-1||r.top<sr.top-1||r.right>sr.right+1||r.bottom>sr.bottom+1)bounds.push(el.textContent);for(let j=0;j<i;j++){let q=els[j].getBoundingClientRect();let w=Math.min(r.right,q.right)-Math.max(r.left,q.left),h=Math.min(r.bottom,q.bottom)-Math.max(r.top,q.top);if(w>3&&h>3&&w*h>0.1*Math.min(r.width*r.height,q.width*q.height))overlap.push([els[j].textContent,el.textContent]);}}return {text:els.length,bounds,overlap};}''',f.read_text())
   rows.append((f.name,result['text'],json.dumps(result['bounds'],ensure_ascii=False),json.dumps(result['overlap'],ensure_ascii=False)))
  with (root/'qa'/'QA4A_SVG_GEOMETRY.tsv').open('w') as h:
   w=csv.writer(h,delimiter='\t');w.writerow(['file','text_elements','outside_viewport','overlapping_text_boxes']);w.writerows(rows)
  print('SVGs',len(rows),'text elements',sum(r[1] for r in rows),'bounds flags',sum(r[2]!='[]' for r in rows),'overlap flags',sum(r[3]!='[]' for r in rows));
  for r in rows:
   if r[2]!='[]' or r[3]!='[]':print(*r,sep=' | ')
 finally:b.close()
