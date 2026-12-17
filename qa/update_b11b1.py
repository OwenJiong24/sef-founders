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
['SRC-201','A','Open Source Initiative: Open Source Definition','v1.9 (2007-03-22)','https://opensource.org/osd','opened_checked','definition criteria; link only'],
['SRC-202','D','GitLab Handbook: Our stewardship of GitLab','live handbook, accessed 2026-12-14','https://handbook.gitlab.com/handbook/company/stewardship/','opened_checked','current company policy, not retrospective; link only']])
append_rows('cases.tsv',[["CASE-G044","2021-10-13","开放核心、免费采用及付费订阅","自托管与SaaS部署及权利边界","内部研发与社区贡献、审核责任","opened_company_report","SRC-012,SRC-202","C56","历史转化率、反事实利润、外部贡献等效产能未知；现行手册非历史证据"]])
append_rows('claims.tsv',[
['CL-081','CASE-G044','2021招股书描述免费层、付费订阅、社区贡献及自托管/SaaS选项。','opened_company_report','SRC-012','历史公司披露；不推断转化或因果收益。'],
['CL-082','CASE-G044','现行stewardship手册区分开源代码承诺和托管服务限制。','opened_company_report','SRC-202','现行可变政策，不倒推2021实践。']])
append_rows('asset_rights.tsv',[['AS-C56-G044','GitLab original materials','SRC-012,SRC-202','individual image rights not verified','link-only; C56 diagrams original']])
cards=r/'cards';fields=list(load(cards/'B10B2.tsv')[0]);new=[]
for line in (cards/'B11B1_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.31'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==5;save(cards/'B11B1.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B11B1_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');row=next(x for x in ch if x['id']=='C56');row['status']='EXPANDED_B11B1_AUTHOR_QA_PENDING_INDEPENDENT';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==299 and len({x['id'] for x in allcards})==299
sys.path.insert(0,str(p/'lab'));from b11b1_labs import lab56
observed=lab56()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B11B1' if z else 'Core knowledge cards · B01–B11B1')+'\n\n'+('已扩充299张；其他仍为索引。作者自检，未独立审查。' if z else '299 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C55','C02–C56').replace('294','299',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C56\n');end=s.index('## C57\n',start);qtext='## C56\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C56.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('精确成本比较与SQLite/JSON迁移。' if z else 'Exact cost comparison and SQLite/JSON migration.');limit=('局限：合成成本和本地迁移；未测试实际供应商或许可合规。' if z else 'Limitations: synthetic costs and local migration; no real vendor or licensing compliance test.')
 f.write_text(s[:idx]+f'## L56-02\n\n{intro}\n\n`python lab/b11b1_labs.py L56-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();text=('CASE-G044/C56：2021-10-13招股说明书[SRC-012]。商业轨：免费采用及付费订阅；技术轨：自托管与SaaS；组织轨：社区贡献及内部研发。现行手册[SRC-202]另记，不倒推历史；反事实利润和转化未知。' if z else 'CASE-G044/C56: 2021-10-13 prospectus [SRC-012]. Business: free adoption and paid subscriptions; engineering: self-managed and SaaS; organization: community contribution and internal R&D. Current handbook [SRC-202] separate; counterfactual profits and conversions unknown.');f.write_text(s+'\n## CASE-G044 · C56\n\n'+text+'\n')
 f=a/f'sources_{lang}.md';s=f.read_text();f.write_text(s+'\n- [SRC-201] Open Source Definition v1.9.\n- [SRC-202] GitLab stewardship handbook (live).\n')
f=p/'draft/appendices.py';s=f.read_text();mark=" t+=('Java 17兼容标本：";idx=s.index(mark);s=s[:idx]+''' from b11b1_labs import LABS as B11B1_LABS
 for k,fn in B11B1_LABS.items():
  t+=f'## {k}\\n\\n'+('精确成本比较与SQLite/JSON迁移。' if zh else 'Exact cost comparison and SQLite/JSON migration.')+f'\\n\\n`python lab/b11b1_labs.py {k}`\\n\\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\\n\\n'
  t+=('局限：合成成本及本地迁移。' if zh else 'Limitations: synthetic costs and local migration.')+'\\n\\n'
'''+s[idx:];s=s.replace('C02–C55','C02–C56').replace('294张','299张').replace('294 cards','299 cards');f.write_text(s)
print('PASS five cards, 299 total; new historical case, two claims; appendices incremented')
