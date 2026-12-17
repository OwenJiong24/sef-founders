from pathlib import Path
import csv,re,sys,json
from bs4 import BeautifulSoup
p=Path(__file__).resolve().parents[1];r=p/'registry'
def load(path):
 with path.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(path,items):
 with path.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(items[0]),delimiter='\t');w.writeheader();w.writerows(items)
def append_rows(name,rows):
 path=r/name;existing=load(path); fields=list(existing[0]); assert all(len(x)==len(fields) for x in rows); save(path,existing+[dict(zip(fields,x)) for x in rows])
append_rows('sources.tsv',[
['SRC-227','D','GitLab Deployment approvals','live docs accessed 2026-12-15','https://docs.gitlab.com/ci/environments/deployment_approvals/','opened_checked','Premium/Ultimate; protected environments; approval vs execution; self-approval configurable'],
['SRC-228','D','GitLab CI/CD job token','live docs accessed 2026-12-15','https://docs.gitlab.com/ci/jobs/ci_job_token/','opened_checked','project allowlist and endpoint scope; existing user permissions still matter'],
['SRC-229','D','GitLab infrastructure Change Management','live handbook accessed 2026-12-15','https://handbook.gitlab.com/handbook/engineering/infrastructure-platforms/change-management/','opened_checked','Criticality 2 database and platform-leadership review guidance; actual adherence unknown']])
append_rows('cases.tsv',[['CASE-G052','live docs and handbook accessed 2026-12-15','持续交付与服务暴露协调（教学解释）','受保护环境部署审批、作业令牌范围控制','生产变更分层、数据库专业审查与跨团队复核','opened_checked','SRC-227,SRC-228,SRC-229','C68','现行产品功能与公司指导分开；配置覆盖、实施成本、批准耗时、事故率与财务效果未知']])
append_rows('claims.tsv',[
['CL-105','CASE-G052','现行产品文档描述受保护环境审批门禁，默认触发者不能自行审批；审批后仍需启动部署。','opened_checked','SRC-227','功能及默认值；非所有实例实际配置。'],
['CL-106','CASE-G052','现行作业令牌文档描述项目允许列表和端点范围；公司基础设施变更手册对第二级数据库事项规定专家审查并要求跨团队平台领导复核。','opened_checked','SRC-228,SRC-229','产品功能与公司自身指导分别处理；不证明实际执行或历史成效。']])
append_rows('asset_rights.tsv',[['AS-C68-G052','GitLab current deployment and infrastructure governance documentation','SRC-227,SRC-228,SRC-229','individual image rights not verified','link-only; C68 diagrams original']])
cards=r/'cards';fields=list(load(cards/'B10B2.tsv')[0]);new=[]
for line in (cards/'B13B3_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.43'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==5;save(cards/'B13B3.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B13B3_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');row=next(x for x in ch if x['id']=='C68');row['status']='EXPANDED_B13B3_AUTHOR_QA_PENDING_INDEPENDENT';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==363 and len({x['id'] for x in allcards})==363
sys.path.insert(0,str(p/'lab'));from b13b3_labs import lab68
observed=lab68()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B13B3' if z else 'Core knowledge cards · B01–B13B3')+'\n\n'+('已扩充363张；其他仍为索引。作者自检，未独立审查。' if z else '363 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C67','C02–C68').replace('358','363',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C68\n');end=s.index('## C69\n',start);qtext='## C68\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C68.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('事务门禁、预算、审批绑定、撤销与审计。' if z else 'Transactional gate, budget, bound approvals, revocation and audit.');limit=('局限：本地SQLite顺序教学实验；无真实身份认证、外部令牌撤销、支付或并发测试。' if z else 'Limitations: sequential local SQLite teaching lab; no live identity, external token revocation, payment or concurrent test.')
 f.write_text(s[:idx]+f'## L68-02\n\n{intro}\n\n`python lab/b13b3_labs.py L68-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();case=('商业轨：持续交付与服务暴露协调（教学解释）；工程轨：受保护环境及作业令牌控制；组织轨：变更分层、专家审查及跨团队复核。产品功能与公司指导分开，实际成效未知。' if z else 'Business: coordinating delivery and service exposure (teaching inference). Engineering: protected environments and job-token scope. Organization: change tiers, specialist and cross-team review. Distinguish product capabilities from internal guidance; outcomes unknown.');f.write_text(s+'\n## CASE-G052 · C68\n\n'+case+' [SRC-227][SRC-228][SRC-229]\n')
 f=a/f'sources_{lang}.md';s=f.read_text();f.write_text(s+'\n- [SRC-227] GitLab Deployment approvals (live docs).\n- [SRC-228] GitLab CI/CD job token (live docs).\n- [SRC-229] GitLab infrastructure Change Management (live handbook).\n')
f=p/'draft/appendices.py';s=f.read_text();idx=s.index(" t+=('Java 17兼容标本：");block=r""" from b13b3_labs import LABS as B13B3_LABS
 for k,fn in B13B3_LABS.items():
  t+=f'## {k}\n\n'+('事务门禁、预算、审批绑定、撤销与审计。' if zh else 'Transactional gate, budget, bound approvals, revocation and audit.')+f'\n\n`python lab/b13b3_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：本地SQLite顺序教学实验；无真实身份认证、外部令牌撤销、支付或并发测试。' if zh else 'Limitations: sequential local SQLite teaching lab; no live identity, external token revocation, payment or concurrent test.')+'\n\n'
""";s=s[:idx]+block+s[idx:];s=s.replace('C02–C67','C02–C68').replace('358张','363张').replace('358 cards','363 cards');f.write_text(s)
print('PASS five cards, 363 total; new case, two claims; appendices incremented')
