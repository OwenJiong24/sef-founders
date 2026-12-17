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
['SRC-216','C','Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks','2020-05-22; revised 2021-04-12','https://arxiv.org/abs/2005.11401','opened_abstract_checked','original research abstract, not validation of this product architecture'],
['SRC-217','D','GitLab Duo data usage','live docs accessed 2026-12-15','https://docs.gitlab.com/user/gitlab_duo/data_usage/','opened_checked','progressive enhancement and separate retention, training and telemetry descriptions; not deployment verification']])
cases=load(r/'cases.tsv'); row=next(x for x in cases if x['id']=='CASE-G021');row['sources']+=',SRC-217';row['unknown_or_next_research']+='；当前数据使用文档与历史发布分离，实际客户配置未核。';save(r/'cases.tsv',cases)
append_rows('claims.tsv',[
['CL-095','CASE-G019','2024年5月16日公告介绍Duo Enterprise增值能力，正式可用计划在随后数月。','opened_checked','SRC-021','公告不是当天GA或客户采用证明。'],
['CL-096','CASE-G021','现行数据使用文档称AI功能按渐进增强设计，并分别描述模型子处理商与平台历史、日志的数据保留。','opened_checked','SRC-217','当前公司描述；不证明具体部署、实际降级成功或独立效果。']])
append_rows('asset_rights.tsv',[['AS-C63-G021','GitLab Duo data usage and announcements','SRC-021,SRC-022,SRC-217','individual image rights not verified','link-only; C63 diagrams original']])
cards=r/'cards';fields=list(load(cards/'B10B2.tsv')[0]);new=[]
for line in (cards/'B12B3_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.38'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==6;save(cards/'B12B3.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B12B3_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');row=next(x for x in ch if x['id']=='C63');row['status']='EXPANDED_B12B3_AUTHOR_QA_PENDING_INDEPENDENT';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==338 and len({x['id'] for x in allcards})==338
sys.path.insert(0,str(p/'lab'));from b12b3_labs import lab63
observed=lab63()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B12B3' if z else 'Core knowledge cards · B01–B12B3')+'\n\n'+('已扩充338张；其他仍为索引。作者自检，未独立审查。' if z else '338 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C62','C02–C63').replace('332','338',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C63\n');end=s.index('## C64\n',start);qtext='## C63\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C63.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('授权检索、事实版本与发布门禁、路由成本及分层回归。' if z else 'Authorized retrieval, fact version and publication gates, routing cost and sliced regression.');limit=('局限：真实本地SQLite与合成数据；无真实模型、向量索引、并发或生产授权验证。' if z else 'Limitations: local SQLite and synthetic data; no real model, vector index, concurrent or production authorization test.')
 f.write_text(s[:idx]+f'## L63-02\n\n{intro}\n\n`python lab/b12b3_labs.py L63-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();case=('商业轨：2024-05-16 Duo Enterprise增值能力公告（当日非GA）；2026-01-15 Agent平台GA。技术轨：项目上下文与渐进增强；组织轨：工程与安全责任延伸。现行数据使用文档分别描述子处理商保留、平台历史和日志[SRC-217]。客户配置、采用及ROI未知。' if z else 'Business: May 16 2024 Duo Enterprise add-on announcement (not GA that day); Jan 15 2026 agent platform GA. Engineering: project context and progressive enhancement. Organization: engineering and security responsibilities. Current data-usage docs distinguish subprocessor retention, platform history and logs [SRC-217]. Customer configurations, adoption and ROI unknown.');f.write_text(s+'\n## CASE-G019 / CASE-G021 · C63 supplement\n\n'+case+' [SRC-021][SRC-022]\n')
 f=a/f'sources_{lang}.md';s=f.read_text();f.write_text(s+'\n- [SRC-216] Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (2020, revised 2021; abstract checked).\n- [SRC-217] GitLab Duo data usage (live docs).\n')
f=p/'draft/appendices.py';s=f.read_text();idx=s.index(" t+=('Java 17兼容标本：");block=""" from b12b3_labs import LABS as B12B3_LABS
 for k,fn in B12B3_LABS.items():
  t+=f'## {k}\n\n'+('授权检索、版本与发布门禁、路由和分层回归。' if zh else 'Authorized retrieval, versioned publication gates, routing and sliced regression.')+f'\n\n`python lab/b12b3_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：本地SQLite与合成数据；未调用真实模型或向量索引。' if zh else 'Limitations: local SQLite and synthetic data; no actual model or vector index.')+'\n\n'
""";s=s[:idx]+block+s[idx:];s=s.replace('C02–C62','C02–C63').replace('332张','338张').replace('332 cards','338 cards');f.write_text(s)
print('PASS six cards, 338 total; existing cases supplemented, two claims; appendices incremented')
