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
['SRC-203','B','Martin Fowler: Technical Debt Quadrant','2009-10-14','https://martinfowler.com/bliki/TechnicalDebtQuadrant.html','opened_checked','classification and metaphor; original article; link only'],
['SRC-204','D','GitLab Handbook: Engineering Workflow, Technical debt','live handbook, accessed 2026-12-14','https://handbook.gitlab.com/handbook/engineering/workflow/#technical-debt','opened_checked','company workflow and propagation; no measured results'],
['SRC-205','D','GitLab Handbook: Cross Functional Prioritization','live handbook, accessed 2026-12-14','https://handbook.gitlab.com/handbook/product/product-processes/cross-functional-prioritization/','opened_checked','60/40 aspiration, team variation; no actual allocation or causal result']])
append_rows('cases.tsv',[['CASE-G045','2026-12-14 (access)','功能需求与长期产品健康同时规划','债务扩散及严重程度管理','产品与工程共同规划，跨组排序','opened_company_report','SRC-204,SRC-205','C57','动态手册；60/40为目标，实际工时、商业结果及因果证据未知']])
append_rows('claims.tsv',[
['CL-083','CASE-G045','现行工程手册将债务扩散、优先级、严重程度及整改计划纳入治理。','opened_company_report','SRC-204','公开规则而非执行结果；非固定历史版本。'],
['CL-084','CASE-G045','跨职能手册提出60/40产能目标，40包含优化维护、安全和缺陷，允许团队差异。','opened_company_report','SRC-205','目标非实测；非债务独占配额，不推断最优性。']])
append_rows('asset_rights.tsv',[['AS-C57-G045','GitLab and Fowler source materials','SRC-203,SRC-204,SRC-205','individual image rights not verified','link-only; C57 diagrams original']])
cards=r/'cards';fields=list(load(cards/'B10B2.tsv')[0]);new=[]
for line in (cards/'B11B2_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.32'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==5;save(cards/'B11B2.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B11B2_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');row=next(x for x in ch if x['id']=='C57');row['status']='EXPANDED_B11B2_AUTHOR_QA_PENDING_INDEPENDENT';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==304 and len({x['id'] for x in allcards})==304
sys.path.insert(0,str(p/'lab'));from b11b2_labs import lab57
observed=lab57()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B11B2' if z else 'Core knowledge cards · B01–B11B2')+'\n\n'+('已扩充304张；其他仍为索引。作者自检，未独立审查。' if z else '304 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C56','C02–C57').replace('299','304',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C57\n');end=s.index('## C58\n',start);qtext='## C57\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C57.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('精确债务经济模型及版本化退款规则实验。' if z else 'Exact debt economics and versioned refund rule experiment.');limit=('局限：合成成本、概率及纯函数；不验证真实支付、并发、授权或实际收益。' if z else 'Limitations: synthetic costs, probabilities and pure functions; no production payments, concurrency, authorization or realized returns.')
 f.write_text(s[:idx]+f'## L57-02\n\n{intro}\n\n`python lab/b11b2_labs.py L57-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();text=('CASE-G045/C57：当前动态手册[SRC-204], [SRC-205]。商业轨：功能需求与产品健康；技术轨：债务传播、优先级及严重度；组织轨：产品与工程共同规划，跨组排序。60/40为目标而非实测，40%包括优化、维护、安全和缺陷；实际收益未知。' if z else 'CASE-G045/C57: live handbook [SRC-204], [SRC-205]. Business: feature demand and product health; engineering: debt propagation, priority and severity; organization: product and engineering planning, cross-group prioritization. The 60/40 aspiration is not measured allocation; 40% includes optimization, maintenance, security and bugs. Realized returns unknown.');f.write_text(s+'\n## CASE-G045 · C57\n\n'+text+'\n')
 f=a/f'sources_{lang}.md';s=f.read_text();f.write_text(s+'\n- [SRC-203] Fowler, Technical Debt Quadrant (2009).\n- [SRC-204] GitLab engineering workflow (live).\n- [SRC-205] GitLab cross-functional prioritization (live).\n')
f=p/'draft/appendices.py';s=f.read_text();mark=" t+=('Java 17兼容标本：";idx=s.index(mark);s=s[:idx]+''' from b11b2_labs import LABS as B11B2_LABS
 for k,fn in B11B2_LABS.items():
  t+=f'## {k}\\n\\n'+('精确债务经济模型及版本化退款规则实验。' if zh else 'Exact debt economics and versioned refund rule experiment.')+f'\\n\\n`python lab/b11b2_labs.py {k}`\\n\\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\\n\\n'
  t+=('局限：合成成本、概率及纯函数。' if zh else 'Limitations: synthetic costs, probabilities and pure functions.')+'\\n\\n'
'''+s[idx:];s=s.replace('C02–C56','C02–C57').replace('299张','304张').replace('299 cards','304 cards');f.write_text(s)
print('PASS five cards, 304 total; new live handbook case, two claims; appendices incremented')
