"""BUILD ONLY — writes new PDFs to a fresh external directory. NOT a validation script.
Minimal-delta synchronization of the verified v0.63 PDF to v0.65 source.
Only the known card line and edition digits are changed. Fail closed on any baseline drift.
A full fresh build remains available through publish_pdf.py (set edition there).
"""
from pathlib import Path
import argparse,fitz,re,json,hashlib,zipfile
P=Path(__file__).resolve().parents[1]; SOURCE=P/'exports/candidate'
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output-dir',type=Path,required=True,help='New directory outside the frozen project')
OUT=parser.parse_args().output_dir.resolve()
if OUT==P or P in OUT.parents: parser.error('Output must be outside the frozen project')
OUT.mkdir(parents=True,exist_ok=False)
OLD='K: K3 · Prerequisites: K59-02 · Related: K59-06 · Sources: SRC-044 · B · v0.34'
NEW='K: K3 · Prerequisites: — · Related: K59-02,K59-06 · Sources: SRC-044 · B · v0.65'
FOOT=b'[<0036>0<0028>0<0029>0<0003>0<00790003>0<0059>0<0013>0<00110019>0<0016>0<0003>0<0046>0<0044>0<0051>0<0047>0<004c>0<0047>0<0044>0<0057>0<0048>0] TJ'
for lang,pn in [('zh',638),('en',758)]:
 source=(P/'appendices'/f'cards_{lang}.md').read_text(); assert NEW in source.replace('**','').replace('[SRC-044]','SRC-044')
 old=SOURCE/f'SEF_v0.63_candidate_{lang.upper()}.pdf'; new=OUT/f'SEF_v0.66_candidate_{lang.upper()}.pdf'
 d=fitz.open(old); page=d[pn]; assert page.get_text().count(OLD)==1
 # All ordinary page footers share one exact glyph run; only its version digit changes.
 count=0; visited={}
 for pg in d:
  local=0
  for x in pg.get_contents():
   if x in visited:
    local+=visited[x];continue
   s=d.xref_stream(x); hits=s.count(FOOT); local+=hits;visited[x]=hits
   if hits: d.update_stream(x,s.replace(FOOT,FOOT.replace(b'<0016>0',b'<0019>0')))
  assert local==1,(lang,pg.number,local);count+=local
 # Cover subtitle: exact original glyph suffix, in its unique subtitle run.
 a=b'<0057>0<f6b1>0<000f>0<f6b7>0<f6b4>0] TJ' if lang=='en' else b'<0057>0<0011>0<000f>0<0017>0<0014>0] TJ'
 b=a.replace(b'<f6b4>0]',b'<f6b7>0]') if lang=='en' else a.replace(b'<0014>0]',b'<0017>0]')
 hits=0
 for x in d[0].get_contents():
  s=d.xref_stream(x); hits+=s.count(a)
  if a in s:d.update_stream(x,s.replace(a,b))
 assert hits==1
 # Card run: glyphs and widths taken from the original PDF's embedded CID font.
 pg=d[pn]; xfont=next(x for x,*a in pg.get_fonts() if a[2]=='TSPJMR+Noto-Sans-CJK-SC'); df=int(d.xref_get_key(xfont,'DescendantFonts')[1].strip('[]').split()[0]); wtxt=d.xref_get_key(df,'W')[1]; w={}
 for start,vals in re.findall(r'(\d+)\[([\d ]+)\]',wtxt):
  for j,v in enumerate(vals.split()):w[int(start)+j]=int(v)
 def advance(seq): return sum(w.get(int(c[i:i+4],16),1000) for c in re.findall(r'<([0-9a-f]+)>',seq) for i in range(0,len(c),4)) * .014
 id2='<002c>0<f6b6>0<f6ba>0<000e>0<f6b1>0<f6b3>0' if lang=='en' else '<002c>0<0016>0<001a>0<000e>0<0011>0<0013>0'
 id6=id2.replace('<f6b3>','<f6b7>') if lang=='en' else id2.replace('<0013>','<0017>')
 dash='<02d2>0'; comma='<000d>0'; delta1=advance(dash)-advance(id2); delta2=delta1+advance(id2+comma)
 y='423.178833' if lang=='en' else '828.2055'; found=0
 for x in pg.get_contents():
  s=d.xref_stream(x).decode('latin1'); lines=s.splitlines(); ix=[i for i,t in enumerate(lines) if re.fullmatch(r'1 0 0 -1 [\d.]+ '+re.escape(y)+r' Tm',t)]
  if not ix:continue
  assert len(ix)==9,(lang,ix); found+=1
  # Nine positioned runs: K, K3, Prerequisites, value, Related, value, Sources, URL, version.
  for j,i in enumerate(ix):
   if j==3:
    assert id2 in lines[i+2];lines[i+2]=lines[i+2].replace(id2,dash)
   if j==5:
    assert id6 in lines[i+2];lines[i+2]=lines[i+2].replace(id6,id2+comma+id6)
   if j==8:
    oldver='<f6b4>0<f6b5>0' if lang=='en' else '<0014>0<0015>0';newver='<f6b7>0<f6b6>0' if lang=='en' else '<0017>0<0016>0';assert oldver in lines[i+2];lines[i+2]=lines[i+2].replace(oldver,newver)
   if j>=4:
    parts=lines[i].split();parts[4]=f'{float(parts[4])+(delta1 if j<=5 else delta2):.6f}';lines[i]=' '.join(parts)
  d.update_stream(x,('\n'.join(lines)+'\n').encode('latin1'))
 assert found==1
 # Preserve the original SRC-044 URI and move its hit rectangle along with visible text.
 matches=[k for k in pg.get_links() if k.get('uri')=='https://arxiv.org/abs/1706.03762' and abs(k['from'].y0-float(y)*.75+13.24)<.1];assert len(matches)==1
 link=matches[0]; shift=delta2*.75; link['from']+= (shift,0,shift,0);pg.update_link(link)
 m=d.metadata;m['subject']='Publication candidate v0.66 — independent review and rights clearance pending';d.set_metadata(m)
 d.save(new,garbage=3,deflate=True);d.close()
 with fitz.open(new) as r:
  assert NEW in r[pn].get_text(),r[pn].get_text()
  assert 'v0.66' in r[0].get_text()
  r[pn].get_pixmap(matrix=fitz.Matrix(1.5,1.5)).save(str(OUT/f'SEF_QA4D3_{lang}_card.png'))
  r[0].get_pixmap(matrix=fitz.Matrix(1,1)).save(str(OUT/f'SEF_QA4D3_{lang}_cover.png'))
 print(json.dumps({'language':lang,'footers':count,'card_page':pn+1,'shift_pt':shift,'sha256':hashlib.sha256(new.read_bytes()).hexdigest()},ensure_ascii=False),flush=True)
