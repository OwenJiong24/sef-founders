from pathlib import Path
import csv
p=Path(__file__).parent
chapters=[]; concepts=[]
for line in (p/'chapter_seed.txt').read_text().splitlines():
    n,part,zh,en,k,pre,terms,outcome=line.split('|'); c='C'+n
    prereq=','.join('C'+i for i in pre.split(',')) if pre!='-' else ''
    status='LOCAL_QA' if n in ('01','23','28') else 'PLANNED'
    chapters.append([c,part,zh,en,'K'+k,prereq,outcome,status])
    for i,term in enumerate(terms.split(';'),1):
        a,b=term.split('/',1); concepts.append([f'K{n}-{i:02}',c,a,b,'K'+k,'', 'INDEX_ONLY'])
# The chapter K value is a provisional ceiling, not a requirement for every concept.
for name,header,rows in [('chapters.tsv',['id','part','title_zh','title_en','target_k_ceiling','prereq','learning_outcome_zh','status'],chapters),('concepts.tsv',['id','owner_chapter','term_zh','term_en','provisional_ceiling','individual_target_pending','status'],concepts)]:
    with (p/name).open('w',encoding='utf-8',newline='') as f: w=csv.writer(f,delimiter='\t');w.writerow(header);w.writerows(rows)
print(len(chapters),len(concepts))
