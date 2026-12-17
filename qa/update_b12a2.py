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
['SRC-210','A','GitLab Code Suggestions contextual awareness','live docs, accessed 2026-12-15','https://docs.gitlab.com/user/project/repository/code_suggestions/context/','opened_checked','documented version history, user settings, language boundaries; not measured rollout'],
['SRC-211','C','Jimenez et al.: SWE-bench: Can Language Models Resolve Real-world Github Issues?','ICLR 2024 abstract accessed 2026-12-15','https://proceedings.iclr.cc/paper_files/paper/2024/hash/edac78c3e300629acfe6cbe9ca88fb84-Abstract-Conference.html','opened_abstract','repository-level benchmark design, not current scores or private repo success']])
append_rows('cases.tsv',[['CASE-G048','GitLab 17.1–18.6; live docs accessed 2026-12-15','项目上下文支持编码产品','可配置的打开文件上下文及版本、语言限制','分阶段特性开关、IDE扩展与客户配置边界','opened_checked','SRC-210','C60','具体团队分工、收益与历史部署实测未知']])
append_rows('claims.tsv',[
['CL-089','CASE-G048','文档记录打开文件上下文从17.1特性开关，经17.2及17.4启用，到18.6普遍可用。','opened_checked','SRC-210','当前文档中的版本历史，非每个部署实测。'],
['CL-090','CASE-G048','现行文档描述可调整打开文件上下文设置及语言、扩展限制。','opened_checked','SRC-210','不证明实际配置或商业效果。']])
append_rows('asset_rights.tsv',[['AS-C60-G048','GitLab Code Suggestions contextual awareness','SRC-210','individual image rights not verified','link-only; C60 diagrams original']])
cards=r/'cards';fields=list(load(cards/'B10B2.tsv')[0]);new=[]
for line in (cards/'B12A2_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.35'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==5;save(cards/'B12A2.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B12A2_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');row=next(x for x in ch if x['id']=='C60');row['status']='EXPANDED_B12A2_AUTHOR_QA_PENDING_INDEPENDENT';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==321 and len({x['id'] for x in allcards})==321
sys.path.insert(0,str(p/'lab'));from b12a2_labs import lab60
observed=lab60()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B12A2' if z else 'Core knowledge cards · B01–B12A2')+'\n\n'+('已扩充321张；其他仍为索引。作者自检，未独立审查。' if z else '321 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C59','C02–C60').replace('316','321',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C60\n');end=s.index('## C61\n',start);qtext='## C60\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C60.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('实际临时Python入口、检索和单位验收成本模型。' if z else 'Real temporary Python entry points, retrieval and acceptance-cost models.');limit=('局限：固定候选补丁与合成数据；无真实模型或生产仓库。' if z else 'Limitations: fixed candidate patches and synthetic data; no actual model or production repository.')
 f.write_text(s[:idx]+f'## L60-02\n\n{intro}\n\n`python lab/b12a2_labs.py L60-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();text=('现行文档[SRC-210]记录打开文件上下文17.1–18.6的演进。商业轨：项目上下文支持编码；技术轨：可配置材料及语言限制；组织轨：分阶段开关、IDE扩展和客户配置边界。具体分工与收益未知。' if z else 'Current documentation [SRC-210] records open-file context evolution in 17.1–18.6. Business: project context for coding; engineering: configurable material and language limits; organization: staged flags, IDE extensions and customer settings. Staffing and benefits unknown.');f.write_text(s+'\n## CASE-G048 · C60\n\n'+text+'\n')
 f=a/f'sources_{lang}.md';s=f.read_text();f.write_text(s+'\n- [SRC-210] GitLab Code Suggestions contextual awareness (live docs).\n- [SRC-211] SWE-bench (ICLR 2024), abstract.\n')
f=p/'draft/appendices.py';s=f.read_text();idx=s.index(" t+=('Java 17兼容标本：");block=""" from b12a2_labs import LABS as B12A2_LABS
 for k,fn in B12A2_LABS.items():
  t+=f'## {k}\n\n'+('临时Python入口与合成检索/成本模型。' if zh else 'Temporary Python entry points and synthetic retrieval/cost models.')+f'\n\n`python lab/b12a2_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：固定候选补丁，未调用真实模型。' if zh else 'Limitations: fixed candidate patches; no actual model.')+'\n\n'
""";s=s[:idx]+block+s[idx:];s=s.replace('C02–C59','C02–C60').replace('316张','321张').replace('316 cards','321 cards');f.write_text(s)
print('PASS five cards, 321 total; new case, two claims; appendices incremented')
