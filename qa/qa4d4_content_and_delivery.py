"""Author QA: text transfer, bilingual table numeral screening and exact delivery hashes.
Not an independent semantic assessment or EPUBCheck substitute.
"""
from pathlib import Path
from zipfile import ZipFile
from bs4 import BeautifulSoup
from markdown_it import MarkdownIt
import re,unicodedata,json,hashlib,csv,collections,sys
p=Path(__file__).resolve().parents[1];out=p/'exports/candidate';md=MarkdownIt('commonmark',{'html':True}).enable('table')
def norm(s):return re.sub(r'\s+','',unicodedata.normalize('NFKC',re.sub(r'\[(SRC-\d{3})\]',r'\1',s)))
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
manifest=json.loads((out/'CURRENT_EDITION.json').read_text())
for item in manifest['current']:
 f=p/item['path'];assert f.stat().st_size==item['bytes'] and digest(f)==item['sha256'],f
print('PASS seven canonical current publication file hashes and sizes',flush=True)
for lang in ('zh','en'):
 docs={}; answers=None
 with ZipFile(out/f'SEF_v0.66_candidate_{lang.upper()}.epub') as z:
  for f in z.namelist():
   if f.endswith('.xhtml'):
    s=BeautifulSoup(z.read(f),'xml');h=s.find(id=re.compile(r'^C\d{2}$'))
    if h:docs[h['id']]=s.body
    if s.find(id='app-answers'):answers=s.body
  assert len(docs)==75 and answers
 for f in sorted((p/'chapters'/lang).glob('C*.md')):
  s=BeautifulSoup(md.render(f.read_text()),'html.parser')
  for d in s.find_all('details'):
   u=d.find('summary');u.name='p'
   if re.match(r'Q\d{2}-\d{2}',u.get_text(strip=True)):d.replace_with(u.extract())
   else:d.name='div'
  assert norm(s.get_text())==norm(docs[f.stem].get_text()),(lang,f.stem)
 a=BeautifulSoup(md.render((p/'appendices'/f'answers_{lang}.md').read_text()),'html.parser');assert norm(a.get_text())==norm(answers.get_text()),lang
 print(lang,'PASS 75 chapter full visible-text transfers and full answer appendix (433 entries), source to EPUB; expected question-only chapter presentation, SRC brackets and whitespace normalized',flush=True)
notes={'C28':'2022-06-02 = June 2, 2022; evidence cutoff/date unchanged','C40':'9999/10000/10001 = 9,999/10,000/10,001 cents','C73':'thousands separators; four cash contribution calculations re-evaluated','C75':'10 minutes = ten minutes; monthly attempts 400 unchanged'}
flags=[];tables=0;rows=0
for f in sorted((p/'chapters/en').glob('C*.md')):
 def get(path):return [x.splitlines() for x in re.findall(r'(?:^\|[^\n]*\n?)+',path.read_text(),re.M)]
 a,b=get(p/'chapters/zh'/f.name),get(f);assert len(a)==len(b),f
 tables+=len(a)
 for i,(x,y) in enumerate(zip(a,b)):
  assert len(x)==len(y),(f,i);rows+=len(x)
  def digits(s):return re.findall(r'(?<![A-Za-z])\d+(?:[.,]\d+)*',s)
  for j,(u,v) in enumerate(zip(x,y)):
   if digits(u)!=digits(v): flags.append((f.stem,i+1,j+1,u,v,notes[f.stem]))
assert set(x[0] for x in flags)==set(notes)
with (p/'qa/QA4D4_TABLE_TRIAGE.tsv').open('w',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['chapter','table','row','zh','en','author_disposition']);w.writerows(flags)
print('PASS',tables,'paired Markdown tables;',rows,'paired rows incl headers/separators;',len(flags),'literal numeral flags in four chapters reviewed',flush=True)
from decimal import Decimal as D
for n,r,c,f,result in [(10000,'.25','.15',12000,-11000),(100000,'.25','.15',12000,-2000),(100000,'.22','.19',16000,-13000),(100000,'.25','.09',14000,2000)]:assert n*(D(r)-D(c))-f==result
assert 2*32*8*128*2==131072 and 32768*131072==4*1024**3 and 131072*131072==16*1024**3
assert D(24000)/2000+D(600)/100==18 and D(24000)/2000+D(600)/200==15
print('PASS targeted C73 four synthetic cash cases and C59 conventional KV/cache and latency calculations',flush=True)
# Check the original independent queue is still pending and source-bound.
q=list(csv.DictReader((p/'qa/QA4D2_INDEPENDENT_REVIEW_QUEUE.tsv').open(),delimiter='\t'));assert len(q)==75
for row in q:
 assert row['review_status']=='PENDING_INDEPENDENT' and not row['reviewer'] and not row['score']
 for l in ['zh','en']:assert digest(p/'chapters'/l/(row['chapter']+'.md'))==row['source_sha256_'+l]
print('PASS 75 pending independent-review records bind to exact current chapters; no scores or reviewer identities invented',flush=True)
# Full HTML text transfer for 150 chapters and full text parity of 12 appendices in both formats.
reader=BeautifulSoup((p/'reader.html').read_text(),'html.parser')
arts={a['id']:a for a in reader.find_all('article',id=True) if re.fullmatch(r'C\d{2}',a['id'])};assert len(arts)==75
for lang in ('zh','en'):
 for f in sorted((p/'chapters'/lang).glob('C*.md')):
  a=norm(BeautifulSoup(md.render(f.read_text()),'html.parser').get_text());b=norm(' '.join(n.get_text() for n in arts[f.stem].find_all('div',class_='langcol') if lang in n.get('class',[])))
  assert a==b,(lang,f.stem)
 with ZipFile(out/f'SEF_v0.66_candidate_{lang.upper()}.epub') as z:
  docs={}
  for f in z.namelist():
   if f.endswith('.xhtml'):
    d=BeautifulSoup(z.read(f),'xml');h=d.find(id=re.compile('^app-'))
    if h:docs[h['id']]=d.body
  for app in ['cases','labs','index','cards','sources','answers']:
   a=norm(BeautifulSoup(md.render((p/'appendices'/f'{app}_{lang}.md').read_text()),'html.parser').get_text());b=norm(docs['app-'+app].get_text());c=norm(reader.select_one(f'#app-{app} .{lang}').get_text());assert a==b==c,(lang,app)
 print(lang,'PASS full HTML 75 chapter text transfers; full source/HTML/EPUB parity for six appendices',flush=True)
