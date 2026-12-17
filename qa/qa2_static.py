"""Full-book structural audit; does not claim semantic or browser validation."""
from pathlib import Path
from collections import Counter
from bs4 import BeautifulSoup
import base64,csv,hashlib,json,re
root=Path(__file__).resolve().parents[1]
def rows(name):
 with (root/'registry'/name).open() as f:return list(csv.DictReader(f,delimiter='\t'))
book=BeautifulSoup((root/'reader.html').read_text(),'html.parser')
ids=Counter(x['id'] for x in book.select('[id]'));assert not [x for x,n in ids.items() if n!=1]
links=book.select('a[href^="#"]');assert all(a['href'][1:] in ids for a in links)
assert len(book.select('article.chapter[data-id]'))==75
sources={r['url'] for r in rows('sources.tsv')}
assets={hashlib.sha256(f.read_bytes()).hexdigest() for f in (root/'assets').glob('*.svg')}
images=book.select('.zoomable img');assert len(images)==446
for im in images:
 assert im.get('alt') and im['src'].startswith('data:image/svg+xml;base64,')
 assert hashlib.sha256(base64.b64decode(im['src'].split(',',1)[1],validate=True)).hexdigest() in assets
qcounts={}
for lang in ['zh','en']:
 chapters=[]
 for f in sorted((root/'chapters'/lang).glob('*.md')):chapters+=re.findall(r'<summary>(Q\d+-\d+)',f.read_text())
 ans=re.findall(r'^\*\*(Q\d+-\d+)\b',(root/'appendices'/f'answers_{lang}.md').read_text(),re.M)
 shown=[re.match(r'Q\d+-\d+',x.get_text(strip=True)).group() for x in book.select(f'article[data-id] .{lang} summary') if re.match(r'Q\d+-\d+',x.get_text(strip=True))]
 assert len(chapters)==len(set(chapters))==433 and Counter(chapters)==Counter(ans)==Counter(shown)
 qcounts[lang]=len(chapters)
print(json.dumps(dict(chapters=75,unique_dom_ids=len(ids),internal_links=len(links),embedded_svg_instances=len(images),question_counts=qcounts),ensure_ascii=False))
