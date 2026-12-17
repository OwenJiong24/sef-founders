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
['SRC-222','A','Git worktree reference','live documentation accessed 2026-12-15','https://git-scm.com/docs/git-worktree','opened_checked','multiple working trees; shared references; no security sandbox claim'],
['SRC-223','D','Pipelines for the GitLab project','live docs accessed 2026-12-15','https://docs.gitlab.com/development/pipelines/','opened_checked','June 2024 adoption per project docs; current pre-merge checks distinct from full test pipelines']])
sources=load(r/'sources.tsv');next(x for x in sources if x['id']=='SRC-134')['status']='opened_checked_current';save(r/'sources.tsv',sources)
cases=load(r/'cases.tsv');case=next(x for x in cases if x['id']=='CASE-G027');case['sources']+=',SRC-223';case['unknown_or_next_research']+='；现行项目文档称2024年6月采用，当前列车非完整测试流水线';save(r/'cases.tsv',cases)
append_rows('claims.tsv',[
['CL-101','CASE-G027','现行产品文档描述队列前缀组合测试及前序候选失败后的重建。','opened_checked','SRC-134','产品机制不证明测试充分性或历史版本配置。'],
['CL-102','CASE-G027','项目现行文档称2024年6月使用列车，目前主要执行合并前检查，另要求近期完整合并结果流水线。','opened_checked','SRC-223','公司现行文档；未独立验证实际配置、执行或成效。']])
append_rows('asset_rights.tsv',[['AS-C66-G027','GitLab merge trains and project pipelines','SRC-134,SRC-223','individual image rights not verified','link-only; C66 diagrams original']])
cards=r/'cards';fields=list(load(cards/'B10B2.tsv')[0]);new=[]
for line in (cards/'B13B1_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.41'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==5;save(cards/'B13B1.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B13B1_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');row=next(x for x in ch if x['id']=='C66');row['status']='EXPANDED_B13B1_AUTHOR_QA_PENDING_INDEPENDENT';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==353 and len({x['id'] for x in allcards})==353
sys.path.insert(0,str(p/'lab'));from b13b1_labs import lab66
observed=lab66()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B13B1' if z else 'Core knowledge cards · B01–B13B1')+'\n\n'+('已扩充353张；其他仍为索引。作者自检，未独立审查。' if z else '353 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C65','C02–C66').replace('348','353',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C66\n');end=s.index('## C67\n',start);qtext='## C66\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C66.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('任务DAG、真实Git工作区与组合验收。' if z else 'Task DAG, actual Git worktrees and combined acceptance.');limit=('局限：本地Git、合成规则；无真实托管合并队列、Agent并发或生产验证。' if z else 'Limitations: local Git, synthetic rules; no hosted merge queue, agent concurrency or production verification.')
 f.write_text(s[:idx]+f'## L66-02\n\n{intro}\n\n`python lab/b13b1_labs.py L66-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();case=('商业轨：频繁合并需要组合兼容性。工程轨：产品队列验证候选前缀，失败后重建。组织轨：项目文档称2024年6月采用；现行列车主要执行合并前检查，另要求近期完整合并结果流水线。无独立收益证据。' if z else 'Business: frequent merges require combination compatibility. Engineering: product queues verify prefixes and rebuild after failures. Organization: project docs report June 2024 adoption; current trains mainly run pre-merge checks with a recent full merged-results pipeline required separately. Independent returns unknown.');f.write_text(s+'\n## CASE-G027 · C66 addendum\n\n'+case+' [SRC-134][SRC-223]\n')
 f=a/f'sources_{lang}.md';s=f.read_text();f.write_text(s+'\n- [SRC-222] Git worktree reference (live documentation).\n- [SRC-223] Pipelines for the GitLab project (live documentation).\n')
f=p/'draft/appendices.py';s=f.read_text();idx=s.index(" t+=('Java 17兼容标本：");block=r""" from b13b1_labs import LABS as B13B1_LABS
 for k,fn in B13B1_LABS.items():
  t+=f'## {k}\n\n'+('任务依赖、Git工作区与组合验收。' if zh else 'Dependencies, Git worktrees and combined acceptance.')+f'\n\n`python lab/b13b1_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：本地Git和合成规则；无真实Agent并发或生产操作。' if zh else 'Limitations: local Git and synthetic rules; no real agent concurrency or production action.')+'\n\n'
""";s=s[:idx]+block+s[idx:];s=s.replace('C02–C65','C02–C66').replace('348张','353张').replace('348 cards','353 cards');f.write_text(s)
print('PASS five cards, 353 total; case addendum, two claims; appendices incremented')
