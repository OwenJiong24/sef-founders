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
['SRC-212','D','Anthropic: Building effective agents','2024-12-19; opened 2026-12-15','https://www.anthropic.com/research/building-effective-agents','opened_checked','workflow/agent distinction and design advice, not universal standard'],
['SRC-213','D','GitLab Configure flow execution','live docs, accessed 2026-12-15','https://docs.gitlab.com/user/duo_agent_platform/flows/execution/','opened_checked','current documented execution boundaries; not retrospective deployment evidence']])
append_rows('claims.tsv',[
['CL-091','CASE-G021','2026-01-15 GA公告列出专用代理、AI目录和工作流。','opened_checked','SRC-022','历史公告，不证明实际采用率或收益。'],
['CL-092','CASE-G021','现行执行文档区分UI工作流CI/CD与IDE本地执行，默认分支配置控制CI运行，初始化脚本在特定沙箱之前执行。','opened_checked','SRC-213','当前文档合同，不推断GA时全部部署或安全实测。']])
append_rows('asset_rights.tsv',[['AS-C61-G021','GitLab Agent Platform announcement and execution documentation','SRC-022,SRC-213','individual image rights not verified','link-only; C61 diagrams original']])
cards=r/'cards';fields=list(load(cards/'B10B2.tsv')[0]);new=[]
for line in (cards/'B12B1_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.36'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==6;save(cards/'B12B1.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B12B1_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');row=next(x for x in ch if x['id']=='C61');row['status']='EXPANDED_B12B1_AUTHOR_QA_PENDING_INDEPENDENT';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==327 and len({x['id'] for x in allcards})==327
sys.path.insert(0,str(p/'lab'));from b12b1_labs import lab61
observed=lab61()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B12B1' if z else 'Core knowledge cards · B01–B12B1')+'\n\n'+('已扩充327张；其他仍为索引。作者自检，未独立审查。' if z else '327 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C60','C02–C61').replace('321','327',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C61\n');end=s.index('## C62\n',start);qtext='## C61\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C61.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('真实SQLite日志与外部服务模拟、代次检查及预算成本。' if z else 'Real SQLite journal and simulated external service, generation checks and budget costs.');limit=('局限：模拟中断与接管；无真实模型、并发租约或供应商。' if z else 'Limitations: simulated interruption and takeover; no real model, concurrent lease or provider.')
 f.write_text(s[:idx]+f'## L61-02\n\n{intro}\n\n`python lab/b12b1_labs.py L61-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();case=('CASE-G021 补充：2026-01-15 GA公告[SRC-022]与现行执行合同[SRC-213]分开。商业轨：软件交付中的代理；技术轨：UI工作流CI/CD与IDE本地执行；组织轨：默认分支配置、初始化责任和共享目录。内部调度、采用率、经济成效未知。' if z else 'CASE-G021 supplement: distinguish the 2026-01-15 GA announcement [SRC-022] from current execution contracts [SRC-213]. Business: agents in delivery; engineering: CI/CD for UI flows and local IDE execution; organization: default-branch configuration, setup responsibilities and shared catalog. Scheduling, adoption and economic outcomes unknown.');f.write_text(s+'\n## CASE-G021 · C61 supplement\n\n'+case+'\n')
 f=a/f'sources_{lang}.md';s=f.read_text();f.write_text(s+'\n- [SRC-212] Anthropic, Building effective agents (2024-12-19).\n- [SRC-213] GitLab Configure flow execution (live docs).\n')
f=p/'draft/appendices.py';s=f.read_text();idx=s.index(" t+=('Java 17兼容标本：");block=""" from b12b1_labs import LABS as B12B1_LABS
 for k,fn in B12B1_LABS.items():
  t+=f'## {k}\n\n'+('SQLite恢复、代次与预算成本。' if zh else 'SQLite recovery, generation checks and budget costs.')+f'\n\n`python lab/b12b1_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：模拟中断与接管，未调用真实模型。' if zh else 'Limitations: simulated interruption and takeover; no actual model.')+'\n\n'
""";s=s[:idx]+block+s[idx:];s=s.replace('C02–C60','C02–C61').replace('321张','327张').replace('321 cards','327 cards');f.write_text(s)
print('PASS six cards, 327 total; existing case supplemented, two claims; appendices incremented')
