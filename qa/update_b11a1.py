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
append_rows('cases.tsv',[['CASE-G043','2021-10-13','历史财年毛利率约88%且仍有研发等支出；免费与付费订阅','开发多阶段产品能力；自托管及SaaS','公司描述内部研发和社区贡献的组合及迭代策略','opened_sec_company_filing','SRC-012','C54','各功能因果收益、反事实成本、现行人员及边际成本未知']])
append_rows('claims.tsv',[
['CL-077','CASE-G043','截至2020与2021年1月31日的财年研发费用分别为5936.4万和10664.3万美元；2021财年毛利13371.3万美元，两个财年毛利率约88%。','opened_sec_company_filing','SRC-012','公司历史财务披露；不等同现金支出或边际成本。'],
['CL-078','CASE-G043','2021年招股说明书报告平均研发人数增长87%，描述内部研发与开源社区贡献共同推进产品的策略。','opened_sec_company_filing','SRC-012','不推断社区贡献的美元价值或因果商业效果。']])
append_rows('asset_rights.tsv',[['AS-C54-G043','GitLab prospectus artwork','SRC-012','individual image rights not verified','link-only; C54 diagrams original']])
cards=r/'cards';fields=list(load(cards/'B10B2.tsv')[0]);new=[]
for line in (cards/'B11A1_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.29'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==5;save(cards/'B11A1.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B11A1_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');row=next(x for x in ch if x['id']=='C54');row['status']='EXPANDED_B11A1_AUTHOR_QA_PENDING_INDEPENDENT';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==289 and len({x['id'] for x in allcards})==289
sys.path.insert(0,str(p/'lab'));from b11a1_labs import lab54
observed=lab54()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B11A1' if z else 'Core knowledge cards · B01–B11A1')+'\n\n'+('已扩充289张；其他仍为索引。作者自检，未独立审查。' if z else '289 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C53','C02–C54').replace('284','289',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C54\n');end=s.index('## C55\n',start);qtext='## C54\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C54.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('确定性分段成本、六周审查队列及TCO。' if z else 'Deterministic piecewise costs, six-week review queue and TCO.');limit=('局限：合成需求与成本；无真实模型、账单或市场结果。' if z else 'Limitations: synthetic demand and cost; no real model, invoice or market outcomes.')
 f.write_text(s[:idx]+f'## L54-02\n\n{intro}\n\n`python lab/b11a1_labs.py L54-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();text=('2021年10月13日招股说明书 [SRC-012]：研发费用由5936.4万增至10664.3万美元（截至2020/2021年1月31日的财年）；毛利率约88%。商业轨：免费与付费、托管与自托管；技术轨：多阶段产品研发；组织轨：内部研发与社区贡献。公司历史披露，不推断边际成本或因果收益。见 [C54](#C54)。' if z else 'October 13, 2021 prospectus [SRC-012]: R&D expense rose from $59.364m to $106.643m in fiscal years ended January 31, 2020/2021; gross margin about 88%. Business: free and paid, hosted and self-managed offerings. Engineering: multi-stage product development. Organization: internal R&D and community input. Historical company disclosure, not a measurement of marginal cost or causal returns. See [C54](#C54).');f.write_text(s+'\n## CASE-G043 · C54\n\n'+text+'\n')
f=p/'draft/appendices.py';s=f.read_text();mark=" t+=('Java 17兼容标本：";idx=s.index(mark);s=s[:idx]+''' from b11a1_labs import LABS as B11A1_LABS
 for k,fn in B11A1_LABS.items():
  t+=f'## {k}\\n\\n'+('确定性分段成本及审查队列。' if zh else 'Deterministic piecewise costs and review queue.')+f'\\n\\n`python lab/b11a1_labs.py {k}`\\n\\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\\n\\n'
  t+=('局限：合成需求和成本。' if zh else 'Limitations: synthetic demand and costs.')+'\\n\\n'
'''+s[idx:];s=s.replace('C02–C53','C02–C54').replace('284张','289张').replace('284 cards','289 cards');f.write_text(s)
print('PASS five cards, 289 total; one new historical case, two claims; appendices incremented')
