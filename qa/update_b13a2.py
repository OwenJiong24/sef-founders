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
['SRC-220','D','GitLab Handbook Usage','live handbook accessed 2026-12-15','https://handbook.gitlab.com/handbook/about/handbook-usage/','opened_checked','current handbook guidance: ownership, linking, process change and information scope'],
['SRC-221','D','GitLab Improving Documentation','live handbook accessed 2026-12-15','https://handbook.gitlab.com/handbook/support/workflows/improving-documentation/','opened_checked','current support documentation workflow; no measured deflection result']])
append_rows('cases.tsv',[[ 'CASE-G050','live handbook accessed 2026-12-15','常见支持问题反馈至可复用文档','文档分支、技术准确性核验与合并请求','手册所有者、链接与规则变更流程','opened_checked','SRC-220,SRC-221','C65','当前公开指导；历史执行、实际知识检索成本和支持成本收益未知；非内部AI记忆架构' ]])
append_rows('claims.tsv',[
['CL-099','CASE-G050','现行手册指导减少重复内容、明确资料所有者，并通过合并请求变更流程。','opened_checked','SRC-220','仅当前公开指导；不证明所有历史执行。'],
['CL-100','CASE-G050','支持团队现行流程要求尽可能链接已有文档，缺失时提出文档任务或草稿变更；核验技术准确性。','opened_checked','SRC-221','目标与流程，非独立测量的支持成本下降。']])
append_rows('asset_rights.tsv',[['AS-C65-G050','GitLab handbook usage and support documentation','SRC-220,SRC-221','individual image rights not verified','link-only; C65 diagrams original']])
cards=r/'cards';fields=list(load(cards/'B10B2.tsv')[0]);new=[]
for line in (cards/'B13A2_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.40'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==5;save(cards/'B13A2.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B13A2_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');row=next(x for x in ch if x['id']=='C65');row['status']='EXPANDED_B13A2_AUTHOR_QA_PENDING_INDEPENDENT';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==348 and len({x['id'] for x in allcards})==348
sys.path.insert(0,str(p/'lab'));from b13a2_labs import lab65
observed=lab65()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B13A2' if z else 'Core knowledge cards · B01–B13A2')+'\n\n'+('已扩充348张；其他仍为索引。作者自检，未独立审查。' if z else '348 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C64','C02–C65').replace('343','348',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C65\n');end=s.index('## C66\n',start);qtext='## C65\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C65.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('规则选择、撤权、交接清单与上下文预算。' if z else 'Policy resolution, revocation, handoff inventory and context budget.');limit=('局限：本地SQLite、真实文件与合成规则；无真实IAM、签名、并发、模型或生产发布验证。' if z else 'Limitations: local SQLite, actual files and synthetic rules; no real IAM, signatures, concurrency, model or production release.')
 f.write_text(s[:idx]+f'## L65-02\n\n{intro}\n\n`python lab/b13a2_labs.py L65-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();case=('商业轨：复用文档回答常见支持问题；缺失时提出任务。工程轨：文档分支、技术准确性核验与合并请求。组织轨：手册所有者、链接与规则变更流程。现行公开指导不证明历史执行、实测收益或内部AI记忆架构。' if z else 'Business: reuse documentation for recurring support questions and raise missing-document tasks. Engineering: branches, technical accuracy checks and merge requests. Organization: handbook ownership, linking and process changes. Current published guidance does not prove historical implementation, measured returns or internal AI memory architecture.');f.write_text(s+'\n## CASE-G050 · C65\n\n'+case+' [SRC-220][SRC-221]\n')
 f=a/f'sources_{lang}.md';s=f.read_text();f.write_text(s+'\n- [SRC-220] GitLab Handbook Usage (live handbook).\n- [SRC-221] GitLab Improving Documentation (live handbook).\n')
f=p/'draft/appendices.py';s=f.read_text();idx=s.index(" t+=('Java 17兼容标本：");block=r""" from b13a2_labs import LABS as B13A2_LABS
 for k,fn in B13A2_LABS.items():
  t+=f'## {k}\n\n'+('规则选择、撤权、清单与预算。' if zh else 'Policy resolution, revocation, inventory and budget.')+f'\n\n`python lab/b13a2_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：本地SQLite、实际文件与合成规则；无实际IAM或生产操作。' if zh else 'Limitations: local SQLite, actual files and synthetic rules; no actual IAM or production action.')+'\n\n'
""";s=s[:idx]+block+s[idx:];s=s.replace('C02–C64','C02–C65').replace('343张','348张').replace('343 cards','348 cards');f.write_text(s)
print('PASS five cards, 348 total; new case, two claims; appendices incremented')
