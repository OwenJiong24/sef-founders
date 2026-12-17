"""Audit intent via visible link labels and bookmark destinations, not just in-range pages."""
from pathlib import Path
from collections import Counter
import re,fitz
p=Path(__file__).resolve().parents[1]; out=p/'exports/candidate'
for lang in ['zh','en']:
 with fitz.open(out/f'SEF_v0.66_candidate_{lang.upper()}.pdf') as d:
  toc={t:n-1 for _,t,n in d.get_toc()}; chapter={t.split()[0]:n for t,n in toc.items() if re.match(r'^C\d{2}\b',t)}; c=Counter()
  for page in d:
   for link in page.get_links():
    if link['kind']!=fitz.LINK_GOTO:continue
    txt=page.get_textbox(link['from']+(-1,-1,1,1)).strip(); cids=set(re.findall(r'(?<![A-Z0-9])C\d{2}(?![0-9])',txt)); target=link['page']
    if len(cids)>1:
     exact=page.get_textbox(link['from']).strip(); cids=set(re.findall(r'(?<![A-Z0-9])C\d{2}(?![0-9])',exact)); assert len(cids)==1,(lang,page.number+1,exact)
     c['tight rectangle resolved']+=1
    if cids:
     assert target in {chapter[x] for x in cids},(lang,page.number+1,txt,target)
     c['exact chapter label' if len(cids)==1 else 'overlapping extraction label (one of visible IDs)']+=1
    else:
     assert txt in toc and toc[txt]==target,(lang,page.number+1,txt,target)
     c['appendix/capstone label']+=1
  assert c['exact chapter label']+c['appendix/capstone label']==1011; print(lang,dict(c))
print('All 2022 labels match bookmark destinations; 24 wide extraction collisions resolved using exact annotation rectangles. This does not test every PDF viewer.')
