from pathlib import Path
from bs4 import BeautifulSoup
import re,csv,html,subprocess,os
from weasyprint import HTML
from markdown_it import MarkdownIt
p=Path(__file__).resolve().parent;out=p/'exports'/'candidate';out.mkdir(parents=True,exist_ok=True);md=MarkdownIt('commonmark',{'html':True}).enable('table')
rows=list(csv.DictReader((p/'registry/chapters.tsv').open(),delimiter='\t'));src={r['id']:r['url'] for r in csv.DictReader((p/'registry/sources.tsv').open(),delimiter='\t')}
def render(text,lang,questions_only=False):
 text=re.sub(r'\[(SRC-\d{3})\]',lambda m:f'[{m[1]}]({src[m[1]]})',text)
 soup=BeautifulSoup(md.render(text),'html.parser')
 for im in soup.find_all('img'):im['src']=str((p/'chapters'/lang/im['src']).resolve())
 for a in soup.find_all('a',href=True):
  if re.fullmatch(r'#C\d{2}',a['href']) and a['href'][1:] not in {r['id'] for r in rows}: a.unwrap()
 for d in soup.find_all('details'):
  su=d.find('summary');su.name='p';su['class']='question'
  if questions_only and re.match(r"Q\d{2}-\d{2}",su.get_text(strip=True)): d.replace_with(su.extract())
  else: d.name='div';d['class']='exercise'
 return str(soup)
css='''@page{size:A4;margin:18mm 18mm 20mm;@bottom-center{content:"SEF · v0.62 candidate  |  " counter(page);font-size:9pt;color:#546d74}} @page:first{@bottom-center{content:none}}*{box-sizing:border-box}body{font-family:"Noto Sans CJK SC", "DejaVu Sans",sans-serif;color:#173642;font-size:10.5pt;line-height:1.65}h1,h2,h3{line-height:1.35;break-after:avoid}h1{font-size:22pt;border-bottom:3pt solid #087e83;padding-bottom:10pt}h2{font-size:14pt;color:#087e83;margin-top:16pt}h3{font-size:12pt}p{orphans:3;widows:3}a{color:#087e83;text-decoration:none;overflow-wrap:anywhere}blockquote{margin:8pt 0;padding:8pt 12pt;border-left:3pt solid #087e83;background:#eef6f3}img{max-width:100%;max-height:115mm;object-fit:contain;display:block;margin:8pt auto;break-inside:avoid}table{border-collapse:collapse;width:100%;font-size:9pt;table-layout:fixed}th,td{padding:5pt;border:0.5pt solid #c5d4d0;vertical-align:top;overflow-wrap:anywhere}th{background:#e3f1eb}tr{break-inside:avoid}pre{background:#edf4f2;padding:8pt;white-space:pre-wrap;overflow-wrap:anywhere;font-size:9pt}code{font-family:"DejaVu Sans Mono",monospace;font-size:.9em;overflow-wrap:anywhere}.chapter{break-before:page}.cover{break-after:page;padding-top:45mm}.cover h1{font-size:31pt;border:0}.kicker{font-size:12pt;letter-spacing:2pt;color:#087e83}.toc{break-after:page;columns:2;column-gap:12mm}.toc li{font-size:9.5pt;break-inside:avoid;margin:3pt 0;list-style:none}.toc ul{padding:0}.exercise{padding:8pt 10pt;background:#eef6f3;border-left:3pt solid #087e83;margin:8pt 0;break-inside:avoid}.question{font-weight:bold;margin:0 0 6pt}strong{color:#145f62}'''
import sys,tempfile
for lang in (sys.argv[1],):
 zh=lang=='zh';title='AI 时代非技术创始人的软件工程知识体系' if zh else 'Software Engineering for Non-Technical Founders in the AI Era';subtitle='完整出版候选稿 v0.62' if zh else 'Complete publication candidate v0.62';disclaimer='独立专业审查、版权清权及终版视觉验收仍待完成。练习解析见答案附录；实验代码见源工程。' if zh else 'Independent review, rights clearance and final visual acceptance remain open. Exercise explanations appear in the answer appendix; executable code is in the source package.'
 toc=''.join(f'<li><a href="#{r["id"]}">{r["id"]} {html.escape(r["title_"+lang])}</a></li>' for r in rows);chapters=[]
 for r in rows:chapters.append(f'<section class="chapter" id="{r["id"]}">{render((p/"chapters"/lang/f"{r["id"]}.md").read_text(),lang,True)}</section>')
 for name in ('cases','labs','index','cards','sources','answers'):
  chapters.append(f'<section class="chapter" id="app-{name}">{render((p/"appendices"/f"{name}_{lang}.md").read_text(),lang)}</section>');toc+=f'<li><a href="#app-{name}">{name}</a></li>'
 for track in ('A','B'):
  chapters.append(f'<section class="chapter" id="cap-{track}">{render((p/"qa/capstone"/f"{track}_{lang}.md").read_text(),lang)}</section>');toc+=f'<li><a href="#cap-{track}">Capstone {track}</a></li>'
 def doc(t,b,nav):
  return f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>{t}</title><style>{css}</style></head><body><div class="cover"><p class="kicker">SEF / FOUNDATIONS • SYSTEMS • JUDGMENT</p><h1>{t}</h1><h2>{subtitle}</h2><p>{disclaimer}</p><p>2026-12-16</p></div><nav class="toc"><h2>{"目录" if zh else "Contents"}</h2><ul>{nav}</ul></nav>{b}</body></html>'
 edition=os.environ.get('SEF_EPUB_VERSION','0.62'); epub_subtitle=subtitle.replace('v0.62','v'+edition); stem=f'SEF_v{edition}_candidate_{lang.upper()}'
 with tempfile.TemporaryDirectory() as temp:
  ehtml=Path(temp)/'book.html'; flat=BeautifulSoup(''.join(chapters),'html.parser')
  for section in flat.find_all('section',class_='chapter'):
   h=section.find('h1'); assert h is not None; h['id']=section['id']; section.unwrap()
  ehtml.write_text(f'<html lang="{lang}"><head><title>{title}</title></head><body><p>{epub_subtitle}</p><p>{disclaimer}</p>{flat}</body></html>')
  epub=out/(stem+'.epub');subprocess.run(['pandoc',str(ehtml),'-f','html','-t','epub3','--toc','--metadata',f'title={title}','--metadata',f'lang={"zh-CN" if zh else "en-US"}','--metadata','author=SEF editorial project','--split-level=1','-o',str(epub)],check=True,cwd=p);print(epub,epub.stat().st_size,flush=True)
 if '--epub-only' in sys.argv: continue
 answers=render((p/'appendices'/f'answers_{lang}.md').read_text(),lang)+render((p/'qa/capstone/GRADING.md').read_text(),lang)
 soup=BeautifulSoup(answers,'html.parser')
 for a in soup.find_all('a',href=True):
  if a['href'].startswith('#'):a.unwrap()
 ans_nav=[]
 for heading in soup.find_all('h2'):
  cid=heading.get_text(strip=True)
  if re.fullmatch(r'C\d{2}',cid):
   heading['id']='answer-'+cid;ans_nav.append(f'<li><a href="#answer-{cid}">{cid}</a></li>')
 assert len(ans_nav)==75
 adoc=doc('SEF 测验答案及评分合同' if zh else 'SEF Answers and grading contract',str(soup),''.join(ans_nav))
 (out/f'SEF_v0.62_answers_{lang.upper()}.html').write_text(adoc)
 HTML(string=adoc,base_url=str(p)).write_pdf(out/f'SEF_v0.62_answers_{lang.upper()}.pdf');print('Answer PDF',lang,flush=True)
 if '--answers-only' in sys.argv: continue
 pdf=out/(stem+'.pdf');HTML(string=doc(title,''.join(chapters),toc),base_url=str(p)).write_pdf(pdf);print(pdf,pdf.stat().st_size,flush=True)
