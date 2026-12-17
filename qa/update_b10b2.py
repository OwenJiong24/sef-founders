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
['SRC-198','B','Google SRE Workbook: Incident Response','2018','https://sre.google/workbook/incident-response/','opened_checked','incident roles and response drills'],
['SRC-199','B','GitLab: How our production team runs the weekly on-call handover','2018-03-14','https://about.gitlab.com/blog/the-on-call-handover-at-gitlab/','opened_checked','historical company account of on-call handover']])
append_rows('cases.tsv',[['CASE-G042','2018-03-14','分布式值班连续性及遗留任务交接','汇集PagerDuty、Grafana和GitLab信息生成报告','八人三时区，随太阳轮班，每周30分钟交接','opened_company_report','SRC-199','C53','实际经济收益、现行人员与可靠性未知']])
append_rows('claims.tsv',[
['CL-075','CASE-G042','2018文章描述八名生产工程师分布于三个时区，每周30分钟交接。','opened_company_report','SRC-199','历史自报；不推断当前安排。'],
['CL-076','CASE-G042','公司描述报告程序汇集PagerDuty、Grafana和GitLab的信息。','opened_company_report','SRC-199','不推断实际节约或可靠性增益。']])
append_rows('asset_rights.tsv',[['AS-C53-G042','GitLab handover article images','SRC-199','individual image rights not verified','link-only; C53 diagrams original']])
cards=r/'cards';fields=list(load(cards/'B09B2b.tsv')[0]);new=[]
for line in (cards/'B10B2_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.28'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==6;save(cards/'B10B2.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B10B2_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');row=next(x for x in ch if x['id']=='C53');row['status']='EXPANDED_B10B2_AUTHOR_QA_PENDING_INDEPENDENT';row['prereq']='C37,C42,C51,C52';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==284 and len({x['id'] for x in allcards})==284
sys.path.insert(0,str(p/'lab'));from b10b2_labs import lab53
observed=lab53()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B10B2' if z else 'Core knowledge cards · B01–B10B2')+'\n\n'+('已扩充284张；其他仍为索引。作者自检，未独立审查。' if z else '284 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C52','C02–C53').replace('278','284',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C53\n');end=s.index('## C54\n',start);qtext='## C53\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C53.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('实际SQLite条件更新、操作去重及合成恢复门禁。' if z else 'Real SQLite conditional update, operation deduplication and synthetic recovery gate.');limit=('局限：隔离SQLite与合成身份、时钟和业务证据；未验证云权限或分布式执行。' if z else 'Limitations: isolated SQLite and synthetic identity, clock and business evidence; no cloud IAM or distributed execution validation.')
 f.write_text(s[:idx]+f'## L53-02\n\n{intro}\n\n`python lab/b10b2_labs.py L53-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'sources_{lang}.md';s=f.read_text();idx=s.index('## 外部图像' if z else '## External image');entries=''.join(f'**{v["id"]}** · [{v["title"]}]({v["url"]}) · {v["status"]}\n\n' for v in load(r/'sources.tsv')[-2:]);f.write_text(s[:idx]+entries+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();text=('2018年3月14日 [SRC-199]：八名生产工程师、三个时区、每周30分钟交接，程序汇集值班与监控资料。商业轨：连续服务与遗留事项；技术轨：报告汇集；组织轨：轮班及责任承接。公司自报，不推断经济收益或现行安排。见 [C53](#C53)。' if z else 'March 14, 2018 [SRC-199]: eight production engineers, three time zones, weekly 30-minute handover and automated report collection. Business: continuity and outstanding work; engineering: report assembly; organization: rotation and ownership. Historical company report; economic outcomes and current arrangements unknown. See [C53](#C53).');f.write_text(s+'\n## CASE-G042 · C53\n\n'+text+'\n')
# preserve generator entry for future full re-build
f=p/'draft/appendices.py';s=f.read_text();mark=" t+=('Java 17兼容标本：";idx=s.index(mark);s=s[:idx]+''' from b10b2_labs import LABS as B10B2_LABS
 for k,fn in B10B2_LABS.items():
  t+=f'## {k}\\n\\n'+('SQLite条件更新与合成恢复门禁。' if zh else 'SQLite conditional update and synthetic recovery gate.')+f'\\n\\n`python lab/b10b2_labs.py {k}`\\n\\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\\n\\n'
  t+=('局限：隔离数据库及合成身份与时钟。' if zh else 'Limitations: isolated database and synthetic identity and clock.')+'\\n\\n'
'''+s[idx:];s=s.replace('C02–C52','C02–C53').replace('278张','284张').replace('278 cards','284 cards');f.write_text(s)
print('PASS six cards, 284 total; two sources; new case and two claims; appendices incremented')
