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
['SRC-243','D','GitLab Handbook: Product and Intellectual Property','live handbook accessed 2026-12-15','https://handbook.gitlab.com/handbook/legal/product/','opened_checked','Contributing to open source; possible CLA and legal communication; current guidance only']])
append_rows('claims.tsv',[
['CL-115','CASE-G046','FY2026 10-K披露开源分发、外部贡献及第三方技术相关风险；开源理念说明免费与付费功能划分逻辑。','opened_checked','SRC-020','公司披露，不证明风险已发生或采用策略的因果收益。'],
['CL-116','CASE-G044','当前治理说明区分开源代码与托管服务范围；产品知识产权手册说明代表公司贡献第三方项目可能涉及CLA和沟通。','opened_checked','SRC-202,SRC-243','当前公开指导，不证明历史执行或个别资产权利。']])
append_rows('asset_rights.tsv',[['AS-C73-G046','GitLab prospectus, 10-K and handbook images','SRC-012,SRC-020,SRC-202,SRC-243','individual image rights not verified','link-only; C73 diagrams original']])
# Reuse CASE-G046 and CASE-G044; append claims rather than double-counting historical case.
cards=r/'cards';fields=list(load(cards/'B14A1.tsv')[0]);new=[]
for line in (cards/'B14B1_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.48'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==5;save(cards/'B14B1.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B14B1_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');next(x for x in ch if x['id']=='C73')['status']='EXPANDED_B14B1_AUTHOR_QA_PENDING_INDEPENDENT';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==389 and len({x['id'] for x in allcards})==389
sys.path.insert(0,str(p/'lab'));from b14b1_labs import lab73
observed=lab73()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B14B1' if z else 'Core knowledge cards · B01–B14B1')+'\n\n'+('已扩充389张；其他仍为索引。作者自检，未独立审查。' if z else '389 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C72','C02–C73').replace('384','389',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C73\n');end=s.index('## C74\n',start+1);qtext='## C73\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C73.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('版本化证据门禁、复核容量与现金情景。' if z else 'Versioned evidence gates, review capacity and cash scenarios.');limit=('局限：顺序本地SQLite与合成证据，同作者预期和实现；不验证实际身份、合同权利、模型质量或企业财务。' if z else 'Limitations: sequential local SQLite and synthetic evidence, same-author oracle and implementation; no actual identity, legal rights, model quality or corporate financial verification.')
 f.write_text(s[:idx]+f'## L73-02\n\n{intro}\n\n`python lab/b14b1_labs.py L73-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();case=('C73补读：2021与FY2026披露及当前权利治理说明分时点；不推断实际权利、政策执行或因果利润。' if z else 'C73 follow-up: distinguish 2021, FY2026 and current rights guidance; no conclusion about actual rights, adherence or causal profit.');f.write_text(s+'\n## CASE-G046 / CASE-G044 · C73 补读 / Follow-up\n\n'+case+' [SRC-012], [SRC-020], [SRC-202], [SRC-243]\n')
 f=a/f'sources_{lang}.md';s=f.read_text();f.write_text(s+'\n- [SRC-243] GitLab Handbook: Product and Intellectual Property (live).\n')
f=p/'draft/appendices.py';s=f.read_text();idx=s.index(" t+=('Java 17兼容标本：");block=r""" from b14b1_labs import LABS as B14B1_LABS
 for k,fn in B14B1_LABS.items():
  t+=f'## {k}\n\n'+('版本化证据门禁、复核容量与现金情景。' if zh else 'Versioned evidence gates, review capacity and cash scenarios.')+f'\n\n`python lab/b14b1_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：顺序本地SQLite与合成证据，同作者预期和实现；不验证实际身份、合同权利、模型质量或企业财务。' if zh else 'Limitations: sequential local SQLite and synthetic evidence, same-author oracle and implementation; no actual identity, legal rights, model quality or corporate financial verification.')+'\n\n'
""";s=s[:idx]+block+s[idx:];s=s.replace('C02–C72','C02–C73').replace('384张','389张').replace('384 cards','389 cards');f.write_text(s)
print('PASS five cards, 389 total; existing case reused, two claims; appendices incremented')
