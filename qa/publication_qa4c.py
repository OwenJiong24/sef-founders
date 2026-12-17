"""Check assembled candidate editions against source inventories and link map.
Optional --raster renders every page at 36dpi as a coarse smoke test, not visual acceptance.
"""
from pathlib import Path
from collections import Counter
import fitz,re,json,hashlib,sys,csv
p=Path(__file__).resolve().parents[1];out=p/'exports/candidate'; meta=p/'qa/pdf_segment_metadata'; meta=meta if meta.exists() else p/'exports/pdf_segments'
chapters=list(csv.DictReader((p/'registry/chapters.tsv').open(),delimiter='\t'))
for lang in ['zh','en']:
 path=out/f'SEF_v0.66_candidate_{lang.upper()}.pdf'; expected_q=set(re.findall(r'Q\d{2}-\d{2}',(p/'appendices'/f'answers_{lang}.md').read_text()));expected_k=set(re.findall(r'^## (K\d{2}-\d{2})', (p/'appendices'/f'cards_{lang}.md').read_text(),re.M))
 assert len(expected_q)==433 and len(expected_k)==416
 groups=['front']+[f'part-{i:02d}' for i in range(1,15)]+[f'appendix-{x}' for x in ('cases','labs','index','cards','sources','answers')]+['capstone-A','capstone-B'];anchors={};offset=0
 for group in groups:
  d=json.loads((meta/f'{lang}-{group}.json').read_text())
  for k,(i,x,y) in d['anchors'].items():anchors[k]=(offset+i,x,y)
  offset+=d['pages']
 with fitz.open(path) as doc:
  assert not doc.is_repaired and len(doc)==offset
  toc=doc.get_toc();assert len(toc)==83
  for (level,title,page),r in zip(toc[:75],chapters):assert title.startswith(r['id']+' ') and page==anchors[r['id']][0]+1 and r['id'] in doc[page-1].get_text()
  texts=[];bad=[];counts=Counter();raster_count=0;small=[];outside=[];unmapped=[]
  targets={i for i,x,y in anchors.values()}
  for i,page in enumerate(doc):
   txt=page.get_text();texts.append(txt)
   if len(txt.strip())<40:small.append(i+1)
   if '\ufffd' in txt:bad.append(i+1)
   for block in page.get_text('blocks'):
    if block[0]<0 or block[1]<0 or block[2]>page.rect.width+.5 or block[3]>page.rect.height+.5:outside.append(i+1)
   for l in page.get_links():
    counts[l['kind']]+=1
    if l['kind']==fitz.LINK_GOTO:
     assert 0<=l['page']<len(doc)
     if l['page'] not in targets:unmapped.append((i+1,l['page']+1))
    assert 'sef.invalid' not in l.get('uri','')
   if '--raster' in sys.argv:
    pix=page.get_pixmap(matrix=fitz.Matrix(.5,.5),colorspace=fitz.csGRAY,alpha=False)
    assert pix.width>0 and pix.height>0 and min(pix.samples)<240,(lang,i+1)
    raster_count+=1
  alltext='\n'.join(texts);assert expected_q<=set(re.findall(r'Q\d{2}-\d{2}',alltext));assert expected_k<=set(re.findall(r'K\d{2}-\d{2}',alltext));assert not small and not bad and not outside and not unmapped
  assert counts[fitz.LINK_GOTO]==1011
  result={'language':lang,'pages':len(doc),'chapter_starts_verified':75,'bookmarks':len(toc),'question_ids_verified':len(expected_q),'card_ids_verified':len(expected_k),'internal_links':counts[fitz.LINK_GOTO],'external_links':counts[fitz.LINK_URI],'out_of_page_text_blocks':len(outside),'replacement_character_pages':len(bad),'sparse_text_pages':len(small),'raster_pages':raster_count,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'bytes':path.stat().st_size};print(json.dumps(result,ensure_ascii=False),flush=True)
print('Scope: structural/extraction/coarse raster checks, not a page-by-page visual or independent editorial acceptance.')
