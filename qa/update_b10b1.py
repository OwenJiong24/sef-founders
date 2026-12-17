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
['SRC-196','B','Google SRE Workbook: Example Error Budget Policy','2018-02-19 example','https://sre.google/workbook/error-budget-policy/','opened_checked','illustrative four-week release policy with exceptions'],
['SRC-197','B','AWS Well-Architected Reliability Pillar: Disaster Recovery objectives','live documentation','https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/disaster-recovery-dr-objectives.html','opened_checked','RPO and RTO definitions, distinct from availability and mean recovery']])
cases=load(r/'cases.tsv');c=next(x for x in cases if x['id']=='CASE-G005'); c['chapter']=c['chapter']+',C52';save(r/'cases.tsv',cases)
append_rows('claims.tsv',[
['CL-073','CASE-G005','2017复盘报告备用库重建期间主库误删除，计划逻辑备份失败，错误邮件未送达。','opened_company_report','SRC-015','历史公司报告；当前架构与整改效果未知。'],
['CL-074','CASE-G005','公司报告采用约六小时前的测试快照；数据复制约18小时。','opened_company_report','SRC-015','复制耗时不等同RTO或RPO；不推断财务影响。']])
append_rows('asset_rights.tsv',[['AS-C52-G005','GitLab incident and AWS recovery objective illustrations','SRC-015,SRC-197','individual image rights not verified','link-only; C52 diagrams original']])
cards=r/'cards';fields=list(load(cards/'B09B2b.tsv')[0]);new=[]
for line in (cards/'B10B1_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.27'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==6;save(cards/'B10B1.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B10B1_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');row=next(x for x in ch if x['id']=='C52');row['status']='EXPANDED_B10B1_AUTHOR_QA_PENDING_INDEPENDENT';row['prereq']='C19,C25,C49,C51';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==278 and len({x['id'] for x in allcards})==278
sys.path.insert(0,str(p/'lab'));from b10b1_labs import lab52
observed=lab52()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B10B1' if z else 'Core knowledge cards · B01–B10B1')+'\n\n'+('已扩充278张；其他仍为索引。作者自检，未独立审查。' if z else '278 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C51','C02–C52').replace('272','278',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C52\n');end=s.index('## C53\n',start);qtext='## C52\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C52.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('实际SQLite备份恢复与独立模拟渠道对账。' if z else 'Real SQLite backup and restore with simulated independent payment reconciliation.');limit=('局限：隔离SQLite及合成渠道、时钟；不是生产恢复或支付验证。' if z else 'Limitations: isolated SQLite and simulated channel and clock; no production recovery or payment validation.')
 f.write_text(s[:idx]+f'## L52-02\n\n{intro}\n\n`python lab/b10b1_labs.py L52-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'sources_{lang}.md';s=f.read_text();idx=s.index('## 外部图像' if z else '## External image');entries=''.join(f'**{v["id"]}** · [{v["title"]}]({v["url"]}) · {v["status"]}\n\n' for v in load(r/'sources.tsv')[-2:]);f.write_text(s[:idx]+entries+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();text=('C52 补充 [SRC-015]：备用库重建、逻辑备份失败、邮件通知未送达，测试快照约六小时前，复制约18小时。商业轨：客户工作与数据承诺；技术轨：真实恢复路径及瓶颈；组织轨：公开沟通、备份观测和责任改进。公司自报，不推断后续效果或损失。见 [C52](#C52)。' if z else 'C52 addendum [SRC-015]: standby rebuild, failed logical backup and failure notification; approximately six-hour-old test snapshot and eighteen-hour copy. Business: customer work and data promises; engineering: surviving restore path and bottleneck; organization: public updates, backup monitoring and ownership improvements. Company report; subsequent impact unknown. See [C52](#C52).');f.write_text(s+'\n## CASE-G005 · C52 addendum\n\n'+text+'\n')
# preserve generator entry for future full re-build
f=p/'draft/appendices.py';s=f.read_text();mark=" t+=('Java 17兼容标本：";idx=s.index(mark);s=s[:idx]+''' from b10b1_labs import LABS as B10B1_LABS
 for k,fn in B10B1_LABS.items():
  t+=f'## {k}\\n\\n'+('SQLite备份恢复与模拟渠道对账。' if zh else 'SQLite backup/restore and simulated channel reconciliation.')+f'\\n\\n`python lab/b10b1_labs.py {k}`\\n\\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\\n\\n'
  t+=('局限：隔离数据库及合成渠道和时钟。' if zh else 'Limitations: isolated database and simulated channel and clock.')+'\\n\\n'
'''+s[idx:];s=s.replace('C02–C51','C02–C52').replace('272张','278张').replace('272 cards','278 cards');f.write_text(s)
print('PASS six cards, 278 total; two sources; existing case and two claims; appendices incremented')
