"""Screen all 433 bilingual answer pairs for numeral-set differences. Not an equivalence proof; see disposition ledger."""
from pathlib import Path
import csv,re,unicodedata
root=Path(__file__).resolve().parents[1]
def get(l):
 t=(root/'appendices'/f'answers_{l}.md').read_text();return {m[0]:(m[1],m[2]) for m in re.findall(r'^\*\*(Q\d+-\d+) · (.*?)\*\*\s*\n(.*?)(?=^\*\*Q|^## C|\Z)',t,re.M|re.S)}
def nums(s):
 s=unicodedata.normalize('NFKC',s);s=re.sub(r'(?<=\d),(?=\d{3}(?:\D|$))','',s);return set(re.findall(r'(?<![A-Za-z0-9])\d+(?:\.\d+)?',s))
a,b=get('zh'),get('en');assert len(a)==len(b)==433 and a.keys()==b.keys();rows=[]
for k in a:
 x,y=nums(a[k][1]),nums(b[k][1]);rows.append((k,','.join(sorted(x-y)),','.join(sorted(y-x))))
with (root/'qa'/'QA4A_ANSWER_NUMERALS.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['question_id','zh_only_literals','en_only_literals']);w.writerows(rows)
print('answer pairs',len(rows),'flagged numeral differences',sum(bool(x or y) for _,x,y in rows))
for row in rows:
 if row[1] or row[2]:print(*row,sep=' | ')
