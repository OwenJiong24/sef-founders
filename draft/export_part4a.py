from pathlib import Path
from bs4 import BeautifulSoup
import re,csv,html,subprocess
from weasyprint import HTML
from markdown_it import MarkdownIt
p=Path(__file__).resolve().parents[1];out=Path('/mnt/data');md=MarkdownIt('commonmark',{'html':True}).enable('table')
rows=list(csv.DictReader((p/'registry/chapters.tsv').open(),delimiter='\t'))[14:17];src={r['id']:r['url'] for r in csv.DictReader((p/'registry/sources.tsv').open(),delimiter='\t')}
def render(text,lang):
 text=re.sub(r'\[(SRC-\d{3})\]',lambda m:f'[{m[1]}]({src[m[1]]})',text)
 soup=BeautifulSoup(md.render(text),'html.parser')
 for im in soup.find_all('img'):im['src']=str((p/'chapters'/lang/im['src']).resolve())
 for a in soup.find_all('a',href=True):
  if re.fullmatch(r'#C\d{2}',a['href']) and a['href'][1:] not in {r['id'] for r in rows}: a.unwrap()
 for d in soup.find_all('details'):
  d.name='div';d['class']='exercise';su=d.find('summary');su.name='p';su['class']='question'
 return str(soup)
css='''@page{size:A4;margin:18mm 18mm 20mm;@bottom-center{content:"SEF · v0.6  |  " counter(page);font-size:9pt;color:#546d74}} @page:first{@bottom-center{content:none}}*{box-sizing:border-box}body{font-family:"Noto Sans CJK SC", "DejaVu Sans",sans-serif;color:#173642;font-size:10.5pt;line-height:1.65}h1,h2,h3{line-height:1.35;break-after:avoid}h1{font-size:22pt;border-bottom:3pt solid #087e83;padding-bottom:10pt}h2{font-size:14pt;color:#087e83;margin-top:16pt}h3{font-size:12pt}p{orphans:3;widows:3}a{color:#087e83;text-decoration:none}blockquote{margin:8pt 0;padding:8pt 12pt;border-left:3pt solid #087e83;background:#eef6f3}img{max-width:100%;max-height:115mm;object-fit:contain;display:block;margin:8pt auto;break-inside:avoid}table{border-collapse:collapse;width:100%;font-size:9pt}th,td{padding:5pt;border:0.5pt solid #c5d4d0;vertical-align:top}th{background:#e3f1eb}tr{break-inside:avoid}pre{background:#edf4f2;padding:8pt;white-space:pre-wrap;overflow-wrap:anywhere;font-size:9pt}code{font-family:"DejaVu Sans Mono",monospace;font-size:.9em;overflow-wrap:anywhere}.chapter{break-before:page}.cover{break-after:page;padding-top:45mm}.cover h1{font-size:31pt;border:0}.kicker{font-size:12pt;letter-spacing:2pt;color:#087e83}.toc{break-after:page;columns:2;column-gap:12mm}.toc li{font-size:9.5pt;break-inside:avoid;margin:3pt 0;list-style:none}.toc ul{padding:0}.exercise{padding:8pt 10pt;background:#eef6f3;border-left:3pt solid #087e83;margin:8pt 0;break-inside:avoid}.question{font-weight:bold;margin:0 0 6pt}strong{color:#145f62}'''
for lang in ('zh','en'):
 zh=lang=='zh';title='AI 时代非技术创始人的软件工程知识体系' if zh else 'Software Engineering for Non-Technical Founders in the AI Era';subtitle='第四篇（上） · B04A 深化稿 v0.6' if zh else 'Part IV-A · Expanded draft v0.6';disclaimer='第四篇上半 C15–C17 独立阅读版。完整跨章导航、实验与知识卡见全书 HTML 及工程包；独立技术审查待完成。' if zh else 'Standalone reading edition of Part IV-A, C15–C17. Full cross-chapter navigation, labs and knowledge cards are available in the full reader and source package. Independent technical review remains open.'
 toc=''.join(f'<li><a href="#{r["id"]}">{r["id"]} {html.escape(r["title_"+lang])}</a></li>' for r in rows);chapters=[]
 for r in rows:chapters.append(f'<section class="chapter" id="{r["id"]}">{render((p/"chapters"/lang/f"{r["id"]}.md").read_text(),lang)}</section>')
 for name in ():chapters.append(f'<section class="chapter" id="app-{name}">{render((p/"appendices"/f"{name}_{lang}.md").read_text(),lang)}</section>')
 doc=f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>{title}</title><style>{css}</style></head><body><div class="cover"><p class="kicker">SEF / FOUNDATIONS • SYSTEMS • JUDGMENT</p><h1>{title}</h1><h2>{subtitle}</h2><p>{disclaimer}</p><p>2026-12-12</p></div><nav class="toc"><h2>{"目录" if zh else "Contents"}</h2><ul>{toc}</ul></nav>{"".join(chapters)}</body></html>'
 pdf=out/f'SEF_v0.6_Part4A_{lang.upper()}.pdf';HTML(string=doc,base_url=str(p)).write_pdf(pdf);print(pdf,pdf.stat().st_size,flush=True)
 ehtml=p/f'epub_{lang}.html';ehtml.write_text(f'<html lang="{lang}"><head><title>{title}</title></head><body><p>{subtitle}</p><p>{disclaimer}</p>{"".join(chapters)}</body></html>')
 epub=out/f'SEF_v0.6_Part4A_{lang.upper()}.epub';subprocess.run(['pandoc',str(ehtml),'-f','html','-t','epub3','--toc','--metadata',f'title={title}','--metadata',f'lang={"zh-CN" if zh else "en-US"}','--metadata','author=SEF editorial project','--epub-chapter-level=1','-o',str(epub)],check=True,cwd=p);ehtml.unlink();print(epub,epub.stat().st_size,flush=True)
