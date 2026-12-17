"""Check published chapter prerequisites against registry and concept prerequisites for cycles.
Does not establish technical or semantic acceptance of every knowledge card.
"""
import csv,re,collections,sys,json
from pathlib import Path
p=Path(__file__).resolve().parents[1]
def rows(path):
 with path.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def split(v):return list(filter(None,v.split(',')))
chs=rows(p/'registry/chapters.tsv'); cards=[x for f in sorted((p/'registry/cards').glob('*.tsv')) for x in rows(f)]
assert len(chs)==75 and len(cards)==len({r['id'] for r in cards})==416
issues=[]; edges={r['id']:split(r['prereq']) for r in chs}; graph={r['id']:split(r['prereq']) for r in cards}
for r in chs:
 cid=r['id']; actual=[]
 for lang in ['zh','en']:
  t=(p/'chapters'/lang/(cid+'.md')).read_text().split('## S01',1)[0]
  if cid=='C01': a=[]
  elif cid in ('C23','C28'):
   m=re.search(r'(?:Prerequisites:|前置\s)([^。；.]+)',t);assert m,(cid,lang);a=re.findall(r'C\d{2}',m[1])
  else:
   m=re.search(r'^(?:Prerequisites?|前置(?:章节)?)[：:]\s*(.*)',t,re.M);assert m,(cid,lang);a=re.findall(r'#(C\d{2})',re.split(r'。|\.\s',m[1])[0])
  actual.append(a)
 if set(actual[0])!=set(actual[1]) or set(actual[0])!=set(edges[cid]):issues.append((cid,edges[cid],*actual))
 assert all(x in edges and x<cid for x in edges[cid]),cid
for k,parents in graph.items():assert len(parents)==len(set(parents)) and set(parents)<=graph.keys(),k
order=[];active=[];done=set();cycles=[]
def visit(k):
 if k in active:cycles.append(active[active.index(k):]+[k]);return
 if k in done:return
 active.append(k)
 for parent in graph[k]:visit(parent)
 active.pop();done.add(k);order.append(k)
for k in sorted(graph):visit(k)
print('Chapter mismatches:',json.dumps(issues,ensure_ascii=False));print('Concept cycles:',json.dumps(cycles));print('Chapter edges:',sum(map(len,edges.values())),'concept edges:',sum(map(len,graph.values())))
if issues or cycles:sys.exit(1)
assert all(order.index(x)<order.index(k) for k,parents in graph.items() for x in parents)
print('PASS: 75 bilingual chapter prerequisite sets, 416 concept nodes, acyclic dependency graph, complete topological order')
with (p/'qa/QA4D2_CONCEPT_ORDER.tsv').open('w',encoding='utf-8') as f:
 f.write('order\tconcept_id\tprerequisites\n');f.writelines(f'{i}\t{k}\t{",".join(graph[k])}\n' for i,k in enumerate(order,1))
