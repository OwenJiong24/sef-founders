"""Resumable segmented full-book PDF rendering; run python publish_pdf.py all.
SEF_PDF_WORKERS controls parallelism. Each segment has a content fingerprint.
"""
from pathlib import Path
import concurrent.futures, hashlib, json, re, sys, html, os
import fitz
from urllib.parse import quote, unquote
from weasyprint import HTML
p=Path(__file__).resolve().parent
exec((p/'publish.py').read_text().split('import sys,tempfile')[0], globals())
VERSION='0.66'; cache=Path(os.environ.get('SEF_PDF_CACHE',str(p/'exports'/'pdf_segments')));cache.mkdir(parents=True,exist_ok=True)
css=css.replace('v0.62 candidate  |  " counter(page)','v0.66 candidate"').replace('@page:first{@bottom-center{content:none}}','').replace('break-inside:avoid}.question','}.question')
css+='body{overflow-wrap:anywhere} h1{bookmark-level:1} h2,h3{bookmark-level:none} .part-first{break-before:auto} .toc{break-after:auto}'
PREFIX='https://sef.invalid/destination/'
def sections(lang):
 zh=lang=='zh'; title='AI 时代非技术创始人的软件工程知识体系' if zh else 'Software Engineering for Non-Technical Founders in the AI Era'; subtitle='完整出版候选稿 v0.66' if zh else 'Complete publication candidate v0.66'; disclaimer='独立专业审查、版权清权及终版视觉验收仍待完成。练习解析见答案附录；实验代码见源工程。' if zh else 'Independent review, rights clearance and final visual acceptance remain open. Exercise explanations appear in the answer appendix; executable code is in the source package.'
 groups={};names={}
 for r in rows:
  k=r['id']; names[k]=k+' '+r['title_'+lang];groups.setdefault('part-'+r['part'].zfill(2),[]).append((k,render((p/'chapters'/lang/f'{k}.md').read_text(),lang,True)))
 for k,zhname,enname in [('cases','企业案例','Case studies'),('labs','教学实验','Labs'),('index','概念索引','Concept index'),('cards','知识卡','Knowledge cards'),('sources','参考来源','Sources'),('answers','答案及解析','Answers and explanations')]:
  id='app-'+k;names[id]=zhname if zh else enname;groups['appendix-'+k]=[(id,render((p/'appendices'/f'{k}_{lang}.md').read_text(),lang))]
 for track in ('A','B'):
  id='cap-'+track;names[id]=('毕业练习 '+track) if zh else ('Capstone '+track);groups['capstone-'+track]=[(id,render((p/'qa/capstone'/f'{track}_{lang}.md').read_text(),lang))]
 toc=''.join(f'<li><a href="#{k}">{html.escape(v)}</a></li>' for k,v in names.items())
 parts={'front':f'<div class="cover"><p class="kicker">SEF / FOUNDATIONS • SYSTEMS • JUDGMENT</p><h1>{title}</h1><h2>{subtitle}</h2><p>{disclaimer}</p><p>2026-12-16</p></div><nav class="toc"><h2>{"目录" if zh else "Contents"}</h2><ul>{toc}</ul></nav>'}
 for group,items in groups.items():parts[group]=''.join(f'<section class="chapter{" part-first" if i==0 else ""}" id="{k}">{body}</section>' for i,(k,body) in enumerate(items))
 return title,names,parts

def make_job(lang,group,body,title):
 soup=BeautifulSoup(body,'html.parser')
 for a in soup.find_all('a',href=True):
  if a['href'].startswith('#'):a['href']=PREFIX+quote(a['href'][1:],safe='')
 string=f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>{html.escape(title)}</title><style>{css}</style></head><body>{soup}</body></html>'
 # Include relevant SVG bytes, not only paths, in cache fingerprint.
 h=hashlib.sha256(string.encode());
 for img in soup.find_all('img'):h.update(Path(img['src']).read_bytes())
 fp=h.hexdigest(); stem=cache/f'{lang}-{group}'; pdf=stem.with_suffix('.pdf'); js=stem.with_suffix('.json')
 if pdf.exists() and js.exists():
  saved=json.loads(js.read_text())
  if saved.get('fingerprint')==fp and hashlib.sha256(pdf.read_bytes()).hexdigest()==saved['sha256']:return (group,saved['pages'],'cached')
 d=HTML(string=string,base_url=str(p)).render(); anchors={}
 for i,page in enumerate(d.pages):
  for k,v in page.anchors.items():anchors.setdefault(k,[i,v[0]*.75,v[1]*.75])
 d.write_pdf(pdf);js.write_text(json.dumps({'fingerprint':fp,'sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'pages':len(d.pages),'anchors':anchors},ensure_ascii=False));return (group,len(d.pages),'rendered')

def assemble(lang,title,names,parts):
 doc=fitz.open(); anchors={}; offset=0
 for group in parts:
  stem=cache/f'{lang}-{group}'; meta=json.loads(stem.with_suffix('.json').read_text());seg=fitz.open(stem.with_suffix('.pdf'));assert len(seg)==meta['pages'];doc.insert_pdf(seg,links=True);seg.close()
  for k,(i,x,y) in meta['anchors'].items():anchors.setdefault(k,(offset+i,x,y))
  offset+=meta['pages']
 assert set(names)<=set(anchors),set(names)-set(anchors)
 replaced=0;unresolved=[];bounds=[];empty=[];replacements=[]
 for i,page in enumerate(doc):
  for link in page.get_links():
   uri=link.get('uri','')
   if uri.startswith(PREFIX):
    k=unquote(uri[len(PREFIX):])
    if k in anchors:
     target,x,y=anchors[k];page.update_link({'kind':fitz.LINK_GOTO,'xref':link['xref'],'from':link['from'],'page':target,'to':fitz.Point(x,y)});replaced+=1
    else:unresolved.append((i+1,k));page.delete_link(link)
  page.insert_text((page.rect.width-72,page.rect.height-25),str(i+1),fontsize=8,color=(.32,.42,.45))
  text=page.get_text()
  if len(text.strip())<10:empty.append(i+1)
  if '\ufffd' in text:replacements.append(i+1)
  for block in page.get_text('blocks'):
   if block[0]<0 or block[1]<0 or block[2]>page.rect.width+.5 or block[3]>page.rect.height+.5:bounds.append((i+1,block[:4]))
 doc.set_toc([[1,name,anchors[k][0]+1] for k,name in names.items()]);doc.set_metadata({'title':title,'author':'SEF editorial project','subject':'Publication candidate v0.66 — independent review and rights clearance pending'})
 path=out/f'SEF_v{VERSION}_candidate_{lang.upper()}.pdf';doc.save(path,garbage=3,deflate=True);doc.close()
 result={'language':lang,'pages':offset,'destinations':len(anchors),'restored_links':replaced,'unresolved_links':unresolved,'empty_or_sparse_pages':empty,'replacement_character_pages':replacements,'out_of_page_text_blocks':bounds,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'bytes':path.stat().st_size}
 (out/f'PDF_QA_{lang}.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));print(json.dumps(result,ensure_ascii=False),flush=True)
if __name__=='__main__':
 languages=['zh','en'] if sys.argv[1]=='all' else [sys.argv[1]]; data={lang:sections(lang) for lang in languages}; workers=int(os.environ.get('SEF_PDF_WORKERS','4'))
 with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as pool:
  futures={pool.submit(make_job,lang,group,body,title):(lang,group) for lang,(title,names,parts) in data.items() for group,body in parts.items()}
  for f in concurrent.futures.as_completed(futures):print(futures[f],f.result(),flush=True)
 for lang,(title,names,parts) in data.items():assemble(lang,title,names,parts)
