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
['SRC-189','B','Google SRE: Handling Overload','2016 edition','https://sre.google/sre-book/handling-overload/','opened_checked','resource demand, quotas and overload protection; context-specific practice'],
['SRC-190','D','GitLab database decomposition part 2: Final migration and results','2022-08-04','https://about.gitlab.com/blog/path-to-decomposing-gitlab-database-part2/','opened_company_report','historical migration and company-observed metrics, not independent causal results']])
append_rows('claims.tsv',[
['CL-069','CASE-G015','2022-08-04迁移回顾报告选择计划停机以降低回退复杂性；迁移实际耗时93分钟。','opened_company_report','SRC-190','公司历史报告；迁移耗时不等于所有业务不可用时间。'],
['CL-070','CASE-G015','公司报告迁移后两个数据库vacuum饱和度约15%；未证明整体容量恰好翻倍。','opened_company_report','SRC-190','局部观测，未独立量化整体吞吐或商业收益。']])
append_rows('asset_rights.tsv',[['AS-C50-G015','GitLab database decomposition part 2 figures','SRC-190','individual image rights not verified','link-only; original C50 diagrams independently authored']])
cases=load(r/'cases.tsv'); c=next(x for x in cases if x['id']=='CASE-G015'); c['sources']+=',SRC-190'; c['chapter']+=',C50'
save(r/'cases.tsv',cases)
cards=r/'cards';fields=list(load(cards/'B09B2b.tsv')[0]);new=[]
for line in (cards/'B10A2a_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.25'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==6;save(cards/'B10A2a.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B10A2a_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');next(x for x in ch if x['id']=='C50')['status']='EXPANDED_B10A2a_AUTHOR_QA_PENDING_INDEPENDENT';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==266 and len({x['id'] for x in allcards})==266
sys.path.insert(0,str(p/'lab'));from b10a2a_labs import lab50
observed=lab50()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B10A2a' if z else 'Core knowledge cards · B01–B10A2a')+'\n\n'+('已扩充266张；其他仍为索引。作者自检，未独立审查。' if z else '266 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C49','C02–C50').replace('260','266',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C50\n');end=s.index('## C51\n',start);qtext='## C50\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C50.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('共享容量、热点、冷缓存与队列积压模型。' if z else 'Shared capacity, hotspot, cold cache and backlog model.');limit=('局限：合成数据及确定性算术，不是云服务器压测或费用报价。' if z else 'Limitations: synthetic inputs and deterministic arithmetic; no cloud benchmark or invoice.')
 f.write_text(s[:idx]+f'## L50-02\n\n{intro}\n\n`python lab/b10a2a_labs.py L50-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'sources_{lang}.md';s=f.read_text();idx=s.index('## 外部图像' if z else '## External image');entries=''.join(f'**{v["id"]}** · [{v["title"]}]({v["url"]}) · {v["status"]}\n\n' for v in load(r/'sources.tsv')[-2:]);f.write_text(s[:idx]+entries+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();text=('2022-08-04公司迁移回顾 [SRC-190]：选择计划停机以控制回退复杂度；迁移用时93分钟，随后两个数据库清理饱和度约15%。商业轨：停机和数据损失权衡；技术轨：读写分离和回退准备；组织轨：预演及团队验证。不能推导容量恰好翻倍，未独立量化收益。原图仅链接。见 [C50](#C50)。' if z else 'Company migration retrospective, August 4 2022 [SRC-190]: planned downtime to simplify rollback; migration took 93 minutes, followed by vacuum saturation around 15% in both databases. Business: downtime versus data-loss risk; engineering: read/write separation and rollback; organization: rehearsals and team validation. No proof of exactly doubled capacity or independent returns. Original images link-only. See [C50](#C50).');f.write_text(s+'\n## CASE-G015 · C50 supplementary evidence / 补充证据\n\n'+text+'\n')
# preserve generator entry for future full re-build
f=p/'draft/appendices.py';s=f.read_text();mark=" t+=('Java 17兼容标本：";idx=s.index(mark);s=s[:idx]+''' from b10a2a_labs import LABS as B10A2a_LABS
 for k,fn in B10A2a_LABS.items():
  t+=f'## {k}\\n\\n'+('共享瓶颈及队列积压。' if zh else 'Shared bottleneck and backlog.')+f'\\n\\n`python lab/b10a2a_labs.py {k}`\\n\\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\\n\\n'
  t+=('局限：合成数据和确定性算术。' if zh else 'Limitations: synthetic data and deterministic arithmetic.')+'\\n\\n'
'''+s[idx:];s=s.replace('C02–C49','C02–C50').replace('260张','266张').replace('260 cards','266 cards');f.write_text(s)
print('PASS six cards, 266 total; two sources; existing case, two claims; appendices incremented')
