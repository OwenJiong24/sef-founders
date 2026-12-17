"""Full page text, link and raster differential, excluding only intended edit regions."""
from pathlib import Path
import fitz,hashlib,json,numpy as np
from collections import Counter
P=Path(__file__).resolve().parents[1]; OUT=P/'exports/candidate'
oldline='K: K3 · Prerequisites: K59-02 · Related: K59-06 · Sources: SRC-044 · B · v0.34'
newline='K: K3 · Prerequisites: — · Related: K59-02,K59-06 · Sources: SRC-044 · B · v0.65'
for lang,card in [('zh',638),('en',758)]:
 with fitz.open(OUT/f'SEF_v0.63_candidate_{lang.upper()}.pdf') as a,fitz.open(OUT/f'SEF_v0.66_candidate_{lang.upper()}.pdf') as b:
  assert len(a)==len(b) and a.get_toc()==b.get_toc() and not b.is_repaired
  links=Counter(); diff_pages=0; body_diff=0; raster=0
  def sig(l):
   return (l['kind'],tuple(round(float(x),3) for x in l['from']),l.get('page'),l.get('uri'),tuple(round(float(x),3) for x in l.get('to',[])) if l.get('to') is not None and not isinstance(l.get('to'),str) else l.get('to'))
  for i,(pa,pb) in enumerate(zip(a,b)):
   ta=pa.get_text(); tb=pb.get_text(); expected=ta.replace('SEF · v0.63 candidate','SEF · v0.66 candidate')
   if i==0:expected=expected.replace('v0.63','v0.66')
   if i==card:expected=expected.replace(oldline,newline)
   assert expected==tb,(lang,i+1,'text differs');assert '\ufffd' not in tb and len(tb.strip())>=40
   la=pa.get_links();lb=pb.get_links()
   if i==card:
    for l in la:
     if l.get('uri')=='https://arxiv.org/abs/1706.03762' and abs(l['from'].y0-(607.913635 if lang=='zh' else 304.143615))<.1:l['from']+=(12.306,0,12.306,0)
   assert Counter(map(sig,la))==Counter(map(sig,lb)),(lang,i+1,'link difference')
   links.update(l['kind'] for l in lb)
   for l in lb:
    if l['kind']==fitz.LINK_GOTO:assert 0<=l['page']<len(b)
   for block in pb.get_text('blocks'):assert block[0]>=0 and block[1]>=0 and block[2]<=pb.rect.width+.5 and block[3]<=pb.rect.height+.5
   # 36dpi pixel diff, mask exact edited line / cover subtitle and running footer.
   mat=fitz.Matrix(.5,.5); xa=pa.get_pixmap(matrix=mat,colorspace=fitz.csGRAY,alpha=False);xb=pb.get_pixmap(matrix=mat,colorspace=fitz.csGRAY,alpha=False)
   aa=np.frombuffer(xa.samples,dtype=np.uint8).reshape(xa.height,xa.width);bb=np.frombuffer(xb.samples,dtype=np.uint8).reshape(xb.height,xb.width); assert bb.min()<240
   diff=aa!=bb;diff_pages+=bool(diff.any());raster+=1
   diff[402:412,123:174]=False
   if i==0:
    y=350 if lang=='zh' else 392;diff[int(y*.5)-2:int((y+24)*.5)+2,25:165]=False
   if i==card:
    y=608 if lang=='zh' else 305;diff[int(y*.5)-2:int((y+18)*.5)+2,27:245]=False
   assert not diff.any(),(lang,i+1,'unexpected pixel difference',np.argwhere(diff)[:5].tolist())
  result={'language':lang,'pages':len(b),'raster_pages':raster,'pages_with_expected_changes':diff_pages,'unexpected_body_pixel_differences':body_diff,'internal_links':links[fitz.LINK_GOTO],'external_links':links[fitz.LINK_URI],'bookmarks':len(b.get_toc()),'sha256':hashlib.sha256(Path(b.name).read_bytes()).hexdigest()}
  print(json.dumps(result,ensure_ascii=False),flush=True)
