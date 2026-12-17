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
['SRC-218','D','GitLab Product Development Roles and Responsibilities','live handbook accessed 2026-12-15','https://handbook.gitlab.com/handbook/product-development/how-we-work/roles-and-responsibilities/','opened_checked','responsibilities may be combined; current company guidance'],
['SRC-219','D','GitLab Making Decisions','live handbook accessed 2026-12-15','https://handbook.gitlab.com/handbook/leadership/making-decisions/','opened_checked','DRI decision role and consultation; current company guidance']])
cases=load(r/'cases.tsv'); row=next(x for x in cases if x['id']=='CASE-G023');row['sources']+=',SRC-218,SRC-219';row['unknown_or_next_research']+='；当前职责与DRI手册已核，实际执行一致性及收益未知。';save(r/'cases.tsv',cases)
append_rows('claims.tsv',[
['CL-097','CASE-G023','现行职责手册说明一个人可承担多类职责，团队需明确责任归属。','opened_checked','SRC-218','公司治理描述；不证明具体团队实际分工。'],
['CL-098','CASE-G023','现行决策手册描述每项决定有指定DRI，收集输入并作出决定。','opened_checked','SRC-219','不能推断AI组织效果或覆盖法定审批。']])
append_rows('asset_rights.tsv',[['AS-C64-G023','GitLab product development and decision handbook','SRC-023,SRC-218,SRC-219','individual image rights not verified','link-only; C64 diagrams original']])
cards=r/'cards';fields=list(load(cards/'B10B2.tsv')[0]);new=[]
for line in (cards/'B13A1_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.39'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==5;save(cards/'B13A1.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B13A1_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');row=next(x for x in ch if x['id']=='C64');row['status']='EXPANDED_B13A1_AUTHOR_QA_PENDING_INDEPENDENT';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==343 and len({x['id'] for x in allcards})==343
sys.path.insert(0,str(p/'lab'));from b13a1_labs import lab64
observed=lab64()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B13A1' if z else 'Core knowledge cards · B01–B13A1')+'\n\n'+('已扩充343张；其他仍为索引。作者自检，未独立审查。' if z else '343 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C63','C02–C64').replace('338','343',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C64\n');end=s.index('## C65\n',start);qtext='## C64\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C64.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('双资源组合与角色隔离、版本及发布门禁。' if z else 'Dual-resource portfolios, role segregation, version and release gates.');limit=('局限：本地SQLite与合成角色；无真实IAM、签名、并发或外部发布验证。' if z else 'Limitations: local SQLite and synthetic identities; no real IAM, signatures, concurrency or external release.')
 f.write_text(s[:idx]+f'## L64-02\n\n{intro}\n\n`python lab/b13a1_labs.py L64-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();case=('商业轨：用户问题、指标及优先级。工程轨：实现、完成定义及发布后验证。组织轨：可合并职责，明确责任；DRI收集信息并裁定。现行手册不证明历史实践、实际执行或AI组织成效。' if z else 'Business: user problems, metrics and prioritization. Engineering: implementation, completion criteria and verification. Organization: combined responsibilities with clear accountability; DRI collects input and decides. Current guidance does not establish historical practice, actual execution or AI organization outcomes.');f.write_text(s+'\n## CASE-G023 · C64 supplement\n\n'+case+' [SRC-023][SRC-218][SRC-219]\n')
 f=a/f'sources_{lang}.md';s=f.read_text();f.write_text(s+'\n- [SRC-218] GitLab Product Development Roles and Responsibilities (live handbook).\n- [SRC-219] GitLab Making Decisions (live handbook).\n')
f=p/'draft/appendices.py';s=f.read_text();idx=s.index(" t+=('Java 17兼容标本：");block=""" from b13a1_labs import LABS as B13A1_LABS
 for k,fn in B13A1_LABS.items():
  t+=f'## {k}\n\n'+('双资源组合与角色、版本、发布门禁。' if zh else 'Dual-resource portfolios and role, version and release gates.')+f'\n\n`python lab/b13a1_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：本地SQLite与合成身份；无实际IAM或生产操作。' if zh else 'Limitations: local SQLite and synthetic identities; no actual IAM or production action.')+'\n\n'
""";s=s[:idx]+block+s[idx:];s=s.replace('C02–C63','C02–C64').replace('338张','343张').replace('338 cards','343 cards');f.write_text(s)
print('PASS five cards, 343 total; existing cases supplemented, two claims; appendices incremented')
