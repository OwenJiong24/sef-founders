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
['SRC-207','C','Ainslie et al.: GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints','2023 arXiv v3; abstract opened 2026-12-15','https://arxiv.org/abs/2305.13245','opened_abstract','GQA architecture; no reproduced speed/quality result'],
['SRC-208','B','Developing GitLab Duo: How we validate and test AI models at scale','2024-05-09','https://about.gitlab.com/blog/developing-gitlab-duo-how-we-validate-and-test-ai-models-at-scale/','opened_company_report','historical model validation process; not independent outcome'],
['SRC-209','A','GitLab AI Gateway configuration and authentication','live docs, accessed 2026-12-15','https://docs.gitlab.com/administration/gitlab_duo_self_hosted/configuration_types/','opened_checked','current gateway alternatives, not historical configuration']])
append_rows('cases.tsv',[['CASE-G047','2024-05-09; live docs accessed 2026-12-15','多模型支持不同任务','产品特定评估集及基线；当前网关配置选项','模型验证团队与开发迭代','opened_company_report','SRC-208,SRC-209','C59','原始指标、实际费用、客户收益及独立成效未知']])
append_rows('claims.tsv',[
['CL-087','CASE-G047','2024文章描述产品特定评估资料、模型基线及聚焦和广范围验证。','opened_company_report','SRC-208','公司历史描述；不证明独立准确率或商业收益。'],
['CL-088','CASE-G047','现行文档描述GitLab管理与企业自托管网关路径。','opened_checked','SRC-209','当前配置文档；不倒推2024功能或证明具体实例隔离。']])
append_rows('asset_rights.tsv',[['AS-C59-G047','GitLab model validation and gateway diagrams','SRC-208,SRC-209','individual image rights not verified','link-only; C59 diagrams original']])
cards=r/'cards';fields=list(load(cards/'B10B2.tsv')[0]);new=[]
for line in (cards/'B12A1_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.34'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==6;save(cards/'B12A1.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B12A1_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');row=next(x for x in ch if x['id']=='C59');row['status']='EXPANDED_B12A1_AUTHOR_QA_PENDING_INDEPENDENT';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==316 and len({x['id'] for x in allcards})==316
sys.path.insert(0,str(p/'lab'));from b12a1_labs import lab59
observed=lab59()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B12A1' if z else 'Core knowledge cards · B01–B12A1')+'\n\n'+('已扩充316张；其他仍为索引。作者自检，未独立审查。' if z else '316 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C58','C02–C59').replace('310','316',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C59\n');end=s.index('## C60\n',start);qtext='## C59\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C59.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('概率、缓存和验收门禁的确定性模型。' if z else 'Deterministic model of probabilities, cache and acceptance gates.');limit=('局限：合成概率和任务结果；无真实模型或硬件压测。' if z else 'Limitations: synthetic probabilities and task outcomes; no actual model or hardware benchmark.')
 f.write_text(s[:idx]+f'## L59-02\n\n{intro}\n\n`python lab/b12a1_labs.py L59-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();text=('2024年5月9日公司文章[SRC-208]：商业轨为多任务产品支持；技术轨为场景评估基线及分层验证；组织轨为模型验证团队与开发协作。现行网关文档[SRC-209]另列；不证明具体部署隔离或商业收益。' if z else 'May 9, 2024 company account [SRC-208]: business, support for diverse product tasks; engineering, use-case baselines and layered validation; organization, model validation team and development collaboration. Current gateway documentation [SRC-209] is separate; no proof of deployment isolation or commercial gains.');f.write_text(s+'\n## CASE-G047 · C59\n\n'+text+'\n')
 f=a/f'sources_{lang}.md';s=f.read_text();f.write_text(s+'\n- [SRC-207] GQA (2023), abstract.\n- [SRC-208] GitLab Duo model validation (2024).\n- [SRC-209] GitLab AI Gateway configuration (live docs).\n')
f=p/'draft/appendices.py';s=f.read_text();mark=" t+=('Java 17兼容标本：";idx=s.index(mark);s=s[:idx]+''' from b12a1_labs import LABS as B12A1_LABS
 for k,fn in B12A1_LABS.items():
  t+=f'## {k}\\n\\n'+('概率、缓存和验收门禁的确定性模型。' if zh else 'Deterministic model of probabilities, cache and acceptance gates.')+f'\\n\\n`python lab/b12a1_labs.py {k}`\\n\\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\\n\\n'
  t+=('局限：合成概率与任务结果。' if zh else 'Limitations: synthetic probabilities and task outcomes.')+'\\n\\n'
'''+s[idx:];s=s.replace('C02–C58','C02–C59').replace('310张','316张').replace('310 cards','316 cards');f.write_text(s)
print('PASS six cards, 316 total; new model validation case, two claims; appendices incremented')
