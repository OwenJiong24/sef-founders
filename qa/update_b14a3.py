from pathlib import Path
import csv,sys,re
from bs4 import BeautifulSoup
p=Path(__file__).resolve().parents[1];r=p/'registry'
def load(path):
 with path.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(path,items):
 with path.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(items[0]),delimiter='\t');w.writeheader();w.writerows(items)
def append_rows(name,rows):
 path=r/name;existing=load(path); fields=list(existing[0]); assert all(len(x)==len(fields) for x in rows); assert not ({x[0] for x in rows}&{x[fields[0]] for x in existing});save(path,existing+[dict(zip(fields,x)) for x in rows])
append_rows('sources.tsv',[
['SRC-241','D','GitLab Incident Management','live handbook accessed 2026-12-15','https://handbook.gitlab.com/handbook/engineering/infrastructure-platforms/incident-management/','opened_checked','Lifecycle, Incident Management Structure, Detailed Role Responsibilities; current guidance only'],
['SRC-242','D','GitLab Incident Roles - Communications Lead','live handbook accessed 2026-12-15','https://handbook.gitlab.com/handbook/engineering/infrastructure-platforms/incident-management/roles/communications-lead/','opened_checked','Communication Timing, Coordination Requirements, Customer Call Management; current guidance only']])
append_rows('claims.tsv',[
['CL-113','CASE-G005','当前GitLab事故管理手册区分事件负责人、技术响应者与沟通负责人，描述反馈生命周期及解决声明责任。','opened_checked','SRC-241','当前公开指导，不能倒推2017年职责或实际执行。'],
['CL-114','CASE-G005','当前沟通负责人指导强调及时更新、技术角色协调及客户影响和行动。','opened_checked','SRC-242','公开治理指导，不证明具体事故沟通效果或法律合规。']])
append_rows('asset_rights.tsv',[['AS-C72-G005','GitLab historical postmortem and current incident handbook images','SRC-015,SRC-241,SRC-242','individual image rights not verified','link-only; C72 diagrams original']])
# Existing CASE-G005 reused; case historical source remains unchanged. Current sources are separate claims.
cards=r/'cards';fields=list(load(cards/'B14A1.tsv')[0]);new=[]
for line in (cards/'B14A3_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.47'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==5;save(cards/'B14A3.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B14A3_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');next(x for x in ch if x['id']=='C72')['status']='EXPANDED_B14A3_AUTHOR_QA_PENDING_INDEPENDENT';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==384 and len({x['id'] for x in allcards})==384
sys.path.insert(0,str(p/'lab'));from b14a3_labs import lab72
observed=lab72()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B14A3' if z else 'Core knowledge cards · B01–B14A3')+'\n\n'+('已扩充384张；其他仍为索引。作者自检，未独立审查。' if z else '384 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C71','C02–C72').replace('379','384',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C72\n');end=s.index('## C73\n',start+1);qtext='## C72\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C72.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('隔离恢复与合成渠道事实分类、授权补录及积压模型。' if z else 'Isolated restoration, synthetic provider classification, authorized repair and backlog model.');limit=('局限：顺序本地SQLite，订单证据与规则为合成，同作者预期和实现；无真实渠道、并发、备份加密或合规验证。' if z else 'Limitations: sequential local SQLite; synthetic order evidence and rules, same-author oracle and implementation; no actual provider, concurrency, backup encryption or compliance validation.')
 f.write_text(s[:idx]+f'## L72-02\n\n{intro}\n\n`python lab/b14a3_labs.py L72-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();case=('C72补读：2017复盘与当前事故角色及客户沟通指导时间截点分离；不推断历史角色或整改成效。' if z else 'C72 follow-up: distinguish the 2017 retrospective from current incident roles and communications guidance; historical roles and effectiveness remain unknown.');f.write_text(s+'\n## CASE-G005 · C72 补读 / Follow-up\n\n'+case+' [SRC-015], [SRC-241], [SRC-242]\n')
 f=a/f'sources_{lang}.md';s=f.read_text();f.write_text(s+'\n- [SRC-241] GitLab Incident Management (live).\n- [SRC-242] GitLab Incident Roles - Communications Lead (live).\n')
f=p/'draft/appendices.py';s=f.read_text();idx=s.index(" t+=('Java 17兼容标本：");block=r""" from b14a3_labs import LABS as B14A3_LABS
 for k,fn in B14A3_LABS.items():
  t+=f'## {k}\n\n'+('隔离恢复与合成渠道事实分类、授权补录及积压模型。' if zh else 'Isolated restoration, synthetic provider classification, authorized repair and backlog model.')+f'\n\n`python lab/b14a3_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：顺序本地SQLite，订单证据与规则为合成，同作者预期和实现；无真实渠道、并发、备份加密或合规验证。' if zh else 'Limitations: sequential local SQLite; synthetic order evidence and rules, same-author oracle and implementation; no actual provider, concurrency, backup encryption or compliance validation.')+'\n\n'
""";s=s[:idx]+block+s[idx:];s=s.replace('C02–C71','C02–C72').replace('379张','384张').replace('379 cards','384 cards');f.write_text(s)
print('PASS five cards, 384 total; existing case reused, two claims; appendices incremented')
