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
['SRC-188','B','GitLab: Why we spent the last month eliminating PostgreSQL subtransactions','2021-09-29','https://about.gitlab.com/blog/why-we-spent-the-last-month-eliminating-postgresql-subtransactions/','opened_company_report','historical stalls, diagnosis and options; no current-version or causal commercial claim']])
append_rows('cases.tsv',[['CASE-G040','2021-06 to 2021-09; article 2021-09-29','CI任务积压与用户错误影响开发流程','特定副本长事务与子事务条件下争用；报告选择消除保存点调用','应用、支持、外部数据库专家共同调查；维护自定义补丁成本纳入选择','opened_company_report','SRC-188','C49','后续版本、收入、客户影响与长期独立效果未知']])
append_rows('claims.tsv',[
['CL-067','CASE-G040','2021年文章报告间歇性数据库停滞、CI积压及副本复现实验。','opened_company_report','SRC-188','公司公开历史报告；非现行数据库所有版本结论。'],
['CL-068','CASE-G040','文章比较消除子事务、消除长事务及补丁方案，并选择第一种。','opened_company_report','SRC-188','公司描述的决策；不主张普遍消除保存点。']])
append_rows('asset_rights.tsv',[['AS-C49-G040','GitLab PostgreSQL subtransaction article figures','SRC-188','individual image rights not verified','link-only; original C49 diagrams independently authored']])
cards=r/'cards';fields=list(load(cards/'B09B2b.tsv')[0]);new=[]
for line in (cards/'B10A1_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.24'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==6;save(cards/'B10A1.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B10A1_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');next(x for x in ch if x['id']=='C49')['status']='EXPANDED_B10A1_AUTHOR_QA_PENDING_INDEPENDENT';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==260 and len({x['id'] for x in allcards})==260
sys.path.insert(0,str(p/'lab'));from b10a1_labs import lab49
observed=lab49()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B10A1' if z else 'Core knowledge cards · B01–B10A1')+'\n\n'+('已扩充260张；其他仍为索引。作者自检，未独立审查。' if z else '260 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C48','C02–C49').replace('254','260',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C49\n');end=s.index('## C50\n',start);qtext='## C49\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C49.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('确定性队列与延迟分位数模型。' if z else 'Deterministic queue and latency quantile model.');limit=('局限：合成时钟与负载，不是实测服务器或随机排队模型验证。' if z else 'Limitations: synthetic clock and workload; no server benchmark or stochastic queue validation.')
 f.write_text(s[:idx]+f'## L49-02\n\n{intro}\n\n`python lab/b10a1_labs.py L49-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'sources_{lang}.md';s=f.read_text();idx=s.index('## 外部图像' if z else '## External image');entries=''.join(f'**{v["id"]}** · [{v["title"]}]({v["url"]}) · {v["status"]}\n\n' for v in load(r/'sources.tsv')[-1:]);f.write_text(s[:idx]+entries+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();text=('历史报告 [SRC-188]：间歇停滞、CI积压；特定长事务与子事务组合影响副本；应用与外部数据库专家复现。商业轨：开发工作流与托管体验。技术轨：争用和事务边界；组织轨：跨团队取证及补丁维护负担。教学盲测：升级、定位、维护数据库分支。无后续独立结果，原图仅链接。见 [C49](#C49)。' if z else 'Historical report [SRC-188]: intermittent stalls and CI backlog; particular long-transaction and subtransaction conditions affected replicas; application and external database expertise contributed to reproduction. Business: developer workflows and hosted experience. Engineering: contention and transaction boundaries. Organization: cross-team evidence and patch maintenance. Classroom alternatives: upgrade, diagnose, or maintain a fork. No independent later outcomes; original imagery link-only. See [C49](#C49).');f.write_text(s+'\n## CASE-G040 · GitLab · 2021-09-29\n\n'+text+'\n')
# preserve generator entry for future full re-build
f=p/'draft/appendices.py';s=f.read_text();mark=" t+=('Java 17兼容标本：";idx=s.index(mark);s=s[:idx]+''' from b10a1_labs import LABS as B10A1_LABS
 for k,fn in B10A1_LABS.items():
  t+=f'## {k}\\n\\n'+('确定性排队及分位数。' if zh else 'Deterministic queue and quantiles.')+f'\\n\\n`python lab/b10a1_labs.py {k}`\\n\\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\\n\\n'
  t+=('局限：合成时钟和工作负载。' if zh else 'Limitations: synthetic clock and workload.')+'\\n\\n'
'''+s[idx:];s=s.replace('C02–C48','C02–C49').replace('254张','260张').replace('254 cards','260 cards');f.write_text(s)
print('PASS six cards, 260 total; one source; one case, two claims; appendices incremented')
