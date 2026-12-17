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
['SRC-244','D','GitLab AI-Assisted Development Playbook','live handbook accessed 2026-12-15','https://handbook.gitlab.com/handbook/engineering/workflow/ai-assisted-development/','opened_checked','Review and risk; context in repository; current public guidance only']])
append_rows('claims.tsv',[
['CL-117','CASE-G021','2026年1月15日GitLab宣布Duo Agent Platform正式可用，面向Premium和Ultimate的GitLab.com及自管理部署客户，描述生命周期内的Agent编排。','opened_checked','SRC-022','历史公司公告；不证明客户采用率或实际效果。'],
['CL-118','CASE-G023','现行产品开发流程描述验证与构建；现行决策手册定义责任人；AI辅助开发手册将审查与风险等级、实现和审查分离相联系。','opened_checked','SRC-023,SRC-219,SRC-244','当前公开指导；不能倒推历史实施或推断实际执行、事故率或财务效果。']])
append_rows('asset_rights.tsv',[['AS-C74-G021','GitLab announcement and handbook images','SRC-022,SRC-023,SRC-219,SRC-244','individual image rights not verified','link-only; C74 diagrams original']])
# Extend prior case mappings; no new historical case count.
case_rows=load(r/'cases.tsv')
for row in case_rows:
 if row['id']=='CASE-G023':
  row['chapter']+=',C74';row['sources']+=',SRC-244';row['unknown_or_next_research']+=' 当前AI辅助开发指导已核，实际执行与因果结果未知。'
save(r/'cases.tsv',case_rows)
cards=r/'cards';fields=list(load(cards/'B14A1.tsv')[0]);new=[]
for line in (cards/'B14B2_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.49'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==5;save(cards/'B14B2.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B14B2_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');next(x for x in ch if x['id']=='C74')['status']='EXPANDED_B14B2_AUTHOR_QA_PENDING_INDEPENDENT';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==394 and len({x['id'] for x in allcards})==394
sys.path.insert(0,str(p/'lab'));from b14b2_labs import lab74
observed=lab74()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B14B2' if z else 'Core knowledge cards · B01–B14B2')+'\n\n'+('已扩充394张；其他仍为索引。作者自检，未独立审查。' if z else '394 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C73','C02–C74').replace('389','394',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C74\n');end=s.index('## C75\n',start+1);qtext='## C74\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C74.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('版本化升级事项、裁定容量与完整成本。' if z else 'Versioned escalation items, decision capacity and fully loaded cost.');limit=('局限：顺序本地SQLite与合成身份及证据，同作者预期和实现；不验证真实IAM、并发、模型或审批资格。' if z else 'Limitations: sequential local SQLite and synthetic identity and evidence, same-author oracle and implementation; no actual IAM, concurrency, model or reviewer competence verification.')
 f.write_text(s[:idx]+f'## L74-02\n\n{intro}\n\n`python lab/b14b2_labs.py L74-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();case=('C74补读：2026年1月产品发布与当前产品、决策及AI审查指导分时点；不推断实际执行、采用率或因果利润。' if z else 'C74 follow-up: distinguish January 2026 product launch and current product, decision and AI review guidance; no conclusion about actual adherence, adoption or causal profit.');f.write_text(s+'\n## CASE-G021 / CASE-G023 · C74 补读 / Follow-up\n\n'+case+' [SRC-022], [SRC-023], [SRC-219], [SRC-244]\n')
 f=a/f'sources_{lang}.md';s=f.read_text();f.write_text(s+'\n- [SRC-244] GitLab AI-Assisted Development Playbook (live).\n')
f=p/'draft/appendices.py';s=f.read_text();idx=s.index(" t+=('Java 17兼容标本：");block=r""" from b14b2_labs import LABS as B14B2_LABS
 for k,fn in B14B2_LABS.items():
  t+=f'## {k}\n\n'+('版本化升级事项、裁定容量与完整成本。' if zh else 'Versioned escalation items, decision capacity and fully loaded cost.')+f'\n\n`python lab/b14b2_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：顺序本地SQLite与合成身份及证据，同作者预期和实现；不验证真实IAM、并发、模型或审批资格。' if zh else 'Limitations: sequential local SQLite and synthetic identity and evidence, same-author oracle and implementation; no actual IAM, concurrency, model or reviewer competence verification.')+'\n\n'
""";s=s[:idx]+block+s[idx:];s=s.replace('C02–C73','C02–C74').replace('389张','394张').replace('389 cards','394 cards');f.write_text(s)
print('PASS five cards, 394 total; existing case reused, two claims; appendices incremented')
