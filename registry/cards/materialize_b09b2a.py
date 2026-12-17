from pathlib import Path
import csv
p=Path(__file__).resolve().parents[2]; r=p/'registry'; cards=r/'cards'
def read(f):
 with f.open(encoding='utf-8',newline='') as h:return list(csv.DictReader(h,delimiter='\t'))
fields=list(read(cards/'B01.tsv')[0]); new=[]
for line in (cards/'B09B2a_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.22'];assert len(vals)==len(fields),(vals[0],len(vals),len(fields));new.append(dict(zip(fields,vals)))
assert len(new)==6
with (cards/'B09B2a.tsv').open('w',encoding='utf-8',newline='') as h:
 w=csv.DictWriter(h,fields,delimiter='\t');w.writeheader();w.writerows(new)
concepts=read(r/'concepts.tsv'); cmap={x['id']:x for x in concepts}; smap={x['id'] for x in read(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap),x['id'];assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B09B2a_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
with (r/'concepts.tsv').open('w',encoding='utf-8',newline='') as h:
 w=csv.DictWriter(h,fieldnames=list(concepts[0]),delimiter='\t');w.writeheader();w.writerows(concepts)
ch=read(r/'chapters.tsv')
for x in ch:
 if x['id'] in ['C47']:x['status']='EXPANDED_B09B2a_AUTHOR_QA_PENDING_INDEPENDENT'
with (r/'chapters.tsv').open('w',encoding='utf-8',newline='') as h:
 w=csv.DictWriter(h,fieldnames=list(ch[0]),delimiter='\t');w.writeheader();w.writerows(ch)
allcards=read(cards/'B01.tsv')+read(cards/'B02.tsv')+read(cards/'B03.tsv')+read(cards/'B04A.tsv')+read(cards/'B04B.tsv')+read(cards/'B05A.tsv')+read(cards/'B05B.tsv')+read(cards/'B06A.tsv')+read(cards/'B06B.tsv')+read(cards/'B07A.tsv')+read(cards/'B07B.tsv')+read(cards/'B07B2.tsv')+read(cards/'B08A.tsv')+read(cards/'B08B1.tsv')+read(cards/'B08B2.tsv')+read(cards/'B09A1.tsv')+read(cards/'B09A2.tsv')+read(cards/'B09A2B.tsv')+read(cards/'B09B1.tsv')+new
for lang in ['zh','en']:
 z=lang=='zh';out='# '+('核心知识卡 · B01–B09B2a' if z else 'Core knowledge cards · B01–B09B2a')+'\n\n'+('已扩充248张；其他仍为索引。作者自检，未独立审查。' if z else '248 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in allcards:
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,a,b in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{a if z else b}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (p/'appendices'/f'cards_{lang}.md').write_text(out)
print('PASS 6 new cards, 248 total; prerequisites, related IDs and sources exist')
