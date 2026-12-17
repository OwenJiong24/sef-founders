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
['SRC-238','D','How we used AI agents to migrate GitLab rate limiting','2026-07-08; accessed 2026-12-15','https://about.gitlab.com/blog/ai-agents-for-migrating-rate-limiting-system/','opened_checked','Setup, Where the loop missed, Where we are now; retrospective company report; application scope only'],
['SRC-239','D','GitLab Plan your upgrade path','live docs accessed 2026-12-15','https://docs.gitlab.com/update/upgrade_paths/','opened_checked','Required upgrade stops and background completion; self-managed current contract'],
['SRC-240','D','GitLab Batched background migrations','live docs accessed 2026-12-15','https://docs.gitlab.com/development/database/batched_background_migrations/','opened_checked','Failure, throttling, finalization and customer upgrade notes; current developer guidance']])
append_rows('cases.tsv',[
['CASE-G055','2026-05 to mid-06 events; 2026-07-08 retrospective','统一限流实现以改善可运营性；收益未独立量化','应用层121键；17键初期遗漏；影子差异未分类充分；公司称6批完成，另一层仍待迁移','三人小组；人掌范围、架构、发布、最终复核；AI受限工作','opened_company_retrospective','SRC-238','C71','未知独立ROI、完整实施质量、后续另一层进度；不是收购交割实证']])
append_rows('claims.tsv',[
['CL-111','CASE-G055','2026-07-08公司回顾称迁移初期漏17个应用限流键，影子监测中一处身份转换差异未被充分分类。','opened_checked','SRC-238','公司回顾，不是独立审计；未推断总体故障率。'],
['CL-112','CASE-G055','同一回顾描述三人小组及人类发布/最终审查职责；公司称6月中旬121个应用层键切至新框架，另一层仍待迁移。','opened_checked','SRC-238','仅当时所述应用层范围，不推断整个系统完成或经济收益。']])
append_rows('asset_rights.tsv',[['AS-C71-G055','GitLab rate limiting retrospective and migration documentation images','SRC-238,SRC-239,SRC-240','individual image rights not verified','link-only; C71 diagrams original']])
cards=r/'cards';fields=list(load(cards/'B14A1.tsv')[0]);new=[]
for line in (cards/'B14A2_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.46'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==5;save(cards/'B14A2.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B14A2_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');next(x for x in ch if x['id']=='C71')['status']='EXPANDED_B14A2_AUTHOR_QA_PENDING_INDEPENDENT';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==379 and len({x['id'] for x in allcards})==379
sys.path.insert(0,str(p/'lab'));from b14a2_labs import lab71
observed=lab71()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B14A2' if z else 'Core knowledge cards · B01–B14A2')+'\n\n'+('已扩充379张；其他仍为索引。作者自检，未独立审查。' if z else '379 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C70','C02–C71').replace('374','379',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C71\n');end=s.index('## C72\n',start);qtext='## C71\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C71.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('独立固定规格与行为基线、遗漏路径、陈旧写入及迁移成本。' if z else 'Separately fixed specification and behavior baseline, missed path, stale writes and migration cost.');limit=('局限：本地SQLite顺序标本；身份、规则、成本为合成；规格与实现同一作者；无并发、外部支付或分布式验证。' if z else 'Limitations: sequential local SQLite; synthetic identity, rules and cost; specification and implementation by the same author; no concurrency, external payment or distributed validation.')
 f.write_text(s[:idx]+f'## L71-02\n\n{intro}\n\n`python lab/b14a2_labs.py L71-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();case=('商业轨：统一限流以改善可运营性；技术轨：应用层121键、初期遗漏17，6月中旬公司称6批已切换，另一层仍待迁移；组织轨：三人小组，人掌架构和发布及最终审查。2026-07-08公司回顾；独立效果与后续状态未知。' if z else 'Business: unified rate-limiting implementation for operability. Engineering: 121 application keys, 17 initially missed; six cohorts reportedly switched by mid-June, another layer pending. Organization: three-person pod, human design, rollout and final review. July 8, 2026 company retrospective; independent impact and later state unknown.');f.write_text(s+'\n## CASE-G055 · C71\n\n'+case+' [SRC-238]\n')
 f=a/f'sources_{lang}.md';s=f.read_text();f.write_text(s+'\n- [SRC-238] GitLab rate limiting migration retrospective (2026-07-08).\n- [SRC-239] GitLab Plan your upgrade path (live).\n- [SRC-240] GitLab Batched background migrations (live).\n')
f=p/'draft/appendices.py';s=f.read_text();idx=s.index(" t+=('Java 17兼容标本：");block=r""" from b14a2_labs import LABS as B14A2_LABS
 for k,fn in B14A2_LABS.items():
  t+=f'## {k}\n\n'+('独立固定规格与行为基线、遗漏路径、陈旧写入及迁移成本。' if zh else 'Separately fixed specification and behavior baseline, missed path, stale writes and migration cost.')+f'\n\n`python lab/b14a2_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：本地SQLite顺序标本；身份、规则、成本为合成；规格与实现同一作者；无并发、外部支付或分布式验证。' if zh else 'Limitations: sequential local SQLite; synthetic identity, rules and cost; specification and implementation by the same author; no concurrency, external payment or distributed validation.')+'\n\n'
""";s=s[:idx]+block+s[idx:];s=s.replace('C02–C70','C02–C71').replace('374张','379张').replace('374 cards','379 cards');f.write_text(s)
print('PASS five cards, 379 total; new case, two claims; appendices incremented')
