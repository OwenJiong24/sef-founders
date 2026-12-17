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
['SRC-206','A','IFRS Foundation: IAS 38 Intangible Assets overview','live standard overview, accessed 2026-12-15','https://www.ifrs.org/issued-standards/list-of-standards/ias-38-intangible-assets/','opened_checked','recognition overview; specific accounting application requires review']])
append_rows('cases.tsv',[['CASE-G046','2021-10-13; FY ended 2026-01-31','公开发行条件及平台经营叙事','开源组件及外部贡献依赖，权利保护','成果归属协议与关键人员风险','opened_company_report','SRC-012,SRC-020','C58','披露不证明合同完备、独立交接能力或技术资产独立价格']])
append_rows('claims.tsv',[
['CL-085','CASE-G046','2021招股说明书列出发行条件及统一平台经营叙事。','opened_company_report','SRC-012','历史披露；不归因发行价格于架构。'],
['CL-086','CASE-G046','FY2026年度报告描述知识产权安排、开源依赖和人员留任风险。','opened_company_report','SRC-020','公司披露；未验证个别合同、接管能力或商业因果。']])
append_rows('asset_rights.tsv',[['AS-C58-G046','GitLab filings and IFRS overview','SRC-012,SRC-020,SRC-206','individual image rights not verified','link-only; C58 diagrams original']])
cards=r/'cards';fields=list(load(cards/'B10B2.tsv')[0]);new=[]
for line in (cards/'B11B3_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.33'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==6;save(cards/'B11B3.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B11B3_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');row=next(x for x in ch if x['id']=='C58');row['status']='EXPANDED_B11B3_AUTHOR_QA_PENDING_INDEPENDENT';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==310 and len({x['id'] for x in allcards})==310
sys.path.insert(0,str(p/'lab'));from b11b3_labs import lab58
observed=lab58()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B11B3' if z else 'Core knowledge cards · B01–B11B3')+'\n\n'+('已扩充310张；其他仍为索引。作者自检，未独立审查。' if z else '310 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C57','C02–C58').replace('304','310',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C58\n');end=s.index('## C59\n',start);qtext='## C58\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C58.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('精确条件现金流及独立交接实验。' if z else 'Exact conditional cash flows and independent handover experiment.');limit=('局限：合成权利标记及本地运行；不验证法律所有权或生产接管。' if z else 'Limitations: synthetic rights markers and local execution; no legal ownership or production takeover validation.')
 f.write_text(s[:idx]+f'## L58-02\n\n{intro}\n\n`python lab/b11b3_labs.py L58-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();text=('CASE-G046/C58：2021招股说明书[SRC-012]及FY2026年度报告[SRC-020]。商业轨：发行条件及统一平台叙事；技术轨：开源依赖与权利保护；组织轨：成果归属协议与关键人员风险。公开披露不证明逐项权利、接管能力或架构的估值因果。' if z else 'CASE-G046/C58: 2021 prospectus [SRC-012] and FY2026 annual report [SRC-020]. Business: offering terms and unified platform narrative; engineering: open source dependencies and IP protection; organization: assignment agreements and key-person risks. Disclosure does not establish component-level rights, takeover capability or architecture valuation causality.');f.write_text(s+'\n## CASE-G046 · C58\n\n'+text+'\n')
 f=a/f'sources_{lang}.md';s=f.read_text();f.write_text(s+'\n- [SRC-206] IFRS Foundation, IAS 38 Intangible Assets overview.\n')
f=p/'draft/appendices.py';s=f.read_text();mark=" t+=('Java 17兼容标本：";idx=s.index(mark);s=s[:idx]+''' from b11b3_labs import LABS as B11B3_LABS
 for k,fn in B11B3_LABS.items():
  t+=f'## {k}\\n\\n'+('精确条件现金流及独立交接实验。' if zh else 'Exact conditional cash flows and independent handover experiment.')+f'\\n\\n`python lab/b11b3_labs.py {k}`\\n\\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\\n\\n'
  t+=('局限：合成权利标记及本地运行。' if zh else 'Limitations: synthetic rights markers and local execution.')+'\\n\\n'
'''+s[idx:];s=s.replace('C02–C57','C02–C58').replace('304张','310张').replace('304 cards','310 cards');f.write_text(s)
print('PASS six cards, 310 total; new filing case, two claims; appendices incremented')
