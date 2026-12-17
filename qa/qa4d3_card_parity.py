"""Compare all card metadata, in card order, across source and three current editions."""
from pathlib import Path
from zipfile import ZipFile
import fitz,re,json
from bs4 import BeautifulSoup
p=Path(__file__).resolve().parents[1]; out=p/'exports/candidate'; html=BeautifulSoup((p/'reader.html').read_text(),'html.parser')
def normalize(t):return re.sub(r'\s+','',t.replace('**','').replace('[','').replace(']',''))
def extract(text):
 t=normalize(text)
 return re.findall(r'K:K[1-4]·Prerequisites:.*?·Related:.*?·Sources:.*?·[A-Z]·v\d+\.\d+',t)
for lang in ('zh','en'):
 source=(p/'appendices'/f'cards_{lang}.md').read_text(); expected=extract(source);assert len(expected)==416,len(expected)
 ht=html.select_one('#app-cards .'+lang).get_text(' ',strip=True)
 with ZipFile(out/f'SEF_v0.66_candidate_{lang.upper()}.epub') as z:
  docs=[BeautifulSoup(z.read(n),'html.parser').get_text(' ',strip=True) for n in z.namelist() if n.endswith('.xhtml') and b'id="app-cards"' in z.read(n)]
  assert len(docs)==1
 with fitz.open(out/f'SEF_v0.66_candidate_{lang.upper()}.pdf') as d:
  toc=d.get_toc();start=toc[-5][2]-1;end=toc[-4][2]-1; pages=[]
  for i in range(start,end):
   page=d[i]
   text=page.get_text(); text=re.sub(r'SEF · v0\.66 candidate\s*\d+\s*$','',text);pages.append(text)
  pdf='\n'.join(pages)
 for fmt,t in [('HTML',ht),('EPUB',docs[0]),('PDF',pdf)]:
  observed=extract(t);assert len(observed)==416,(lang,fmt,len(observed)); diffs=[(i,a,b) for i,(a,b) in enumerate(zip(expected,observed)) if a!=b];assert not diffs,(lang,fmt,diffs[:3]);print(lang,fmt,len(observed),'metadata rows match source, including prerequisites, related IDs, sources and card edition')
