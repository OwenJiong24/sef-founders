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
append_rows('sources.tsv',[['SRC-200','B','OpenStax Principles of Finance §16.2 Net Present Value (NPV) Method','2022-03-24','https://openstax.org/books/principles-finance/pages/16-2-net-present-value-npv-method','opened_checked','basic discounted cash-flow definition and discount-rate sensitivity; link only']])
append_rows('claims.tsv',[
['CL-079','CASE-G012','工作组退出标准记录2021年春两种拆分方案的评估与PoC，并记录2022年7月2日完成Main/CI拆分。','opened_company_report','SRC-016','公司历史记录；不推断NPV或因果收益。'],
['CL-080','CASE-G012','2022年8月4日设计回顾称2021年8月PoC未合并，阻塞问题拆为更小的后续事项。','opened_company_report','SRC-018','回顾性公司记录；原型成本和反事实收益未知。']])
append_rows('asset_rights.tsv',[['AS-C55-G012','GitLab database design retrospective artwork','SRC-018','individual image rights not verified','link-only; C55 diagrams original']])
cards=r/'cards';fields=list(load(cards/'B10B2.tsv')[0]);new=[]
for line in (cards/'B11A2_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.30'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==5;save(cards/'B11A2.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B11A2_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');row=next(x for x in ch if x['id']=='C55');row['status']='EXPANDED_B11A2_AUTHOR_QA_PENDING_INDEPENDENT';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==294 and len({x['id'] for x in allcards})==294
sys.path.insert(0,str(p/'lab'));from b11a2_labs import lab55
observed=lab55()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B11A2' if z else 'Core knowledge cards · B01–B11A2')+'\n\n'+('已扩充294张；其他仍为索引。作者自检，未独立审查。' if z else '294 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C54','C02–C55').replace('289','294',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C55\n');end=s.index('## C56\n',start);qtext='## C55\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C55.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('确定性现金流、约束组合与条件投资策略。' if z else 'Deterministic cash flows, constrained portfolios and conditional investment policies.');limit=('局限：合成现金流及概率；无实际投资、账单或市场结果。' if z else 'Limitations: synthetic cash flows and probabilities; no actual investment, invoices or market outcomes.')
 f.write_text(s[:idx]+f'## L55-02\n\n{intro}\n\n`python lab/b11a2_labs.py L55-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();text=('补充 CASE-G012/C55：[SRC-016], [SRC-018]。2021年两类拆分评估与8月原型；2022年7月2日完成Main/CI拆分。商业轨：写入容量及可靠性；技术轨：未合并PoC发现阻塞；组织轨：分拆工作项及退出标准。历史公司自报，经济回报未知。' if z else 'Supplement to CASE-G012/C55: [SRC-016], [SRC-018]. 2021 evaluations and August prototype; Main/CI split completed July 2, 2022. Business: write capacity and reliability. Engineering: unmerged prototype exposed blockers. Organization: smaller work items and exit criteria. Historical company report; financial returns unknown.');f.write_text(s+'\n## CASE-G012 · C55 supplement\n\n'+text+'\n')
 f=a/f'sources_{lang}.md';s=f.read_text();f.write_text(s+'\n- [SRC-200] OpenStax Principles of Finance §16.2 (2022). '+('折现方法，链接引用。' if z else 'Discounting methodology; link only.')+'\n')
f=p/'draft/appendices.py';s=f.read_text();mark=" t+=('Java 17兼容标本：";idx=s.index(mark);s=s[:idx]+''' from b11a2_labs import LABS as B11A2_LABS
 for k,fn in B11A2_LABS.items():
  t+=f'## {k}\\n\\n'+('确定性现金流与条件投资。' if zh else 'Deterministic cash flows and conditional investment.')+f'\\n\\n`python lab/b11a2_labs.py {k}`\\n\\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\\n\\n'
  t+=('局限：合成现金流及概率。' if zh else 'Limitations: synthetic cash flows and probabilities.')+'\\n\\n'
'''+s[idx:];s=s.replace('C02–C54','C02–C55').replace('289张','294张').replace('289 cards','294 cards');f.write_text(s)
print('PASS five cards, 294 total; existing historical case supplemented, two claims; appendices incremented')
