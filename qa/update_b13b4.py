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
['SRC-230','C','Forsgren et al. The SPACE of Developer Productivity','ACM Queue 19(1), February 2021; landing page accessed 2026-12-15','https://www.microsoft.com/en-us/research/publication/the-space-of-developer-productivity-theres-more-to-it-than-you-think/','opened_abstract','Author-affiliated publication landing page; multidimensional framework; full paper not separately checked'],
['SRC-231','D','GitLab: How we reduced MR review time with Value Stream Management','2025-02-20; accessed 2026-12-15','https://about.gitlab.com/blog/how-we-reduced-mr-review-time-with-value-stream-management/','opened_checked','Custom interval from first reviewer assigned to merge; delays and qualitative outcome; effect size unknown'],
['SRC-232','D','GitLab Create handbook','live handbook accessed 2026-12-15','https://handbook.gitlab.com/handbook/engineering/devops/create/','opened_checked','What metrics do we focus on / How managers should use these metrics; current guidance only']])
append_rows('cases.tsv',[['CASE-G053','2025-02-20; live handbook accessed 2026-12-15','减少交付延迟与内部产品使用的潜在价值（教学解释）','首次分派评审者至合并的自定义阶段，个别异常分析','团队与工程经理诊断流程；现行Create手册约束指标用途','opened_company_report','SRC-231,SRC-232','C69','公司自述改善；完整前后数据、控制组、质量趋势、成本和财务因果未知；现行手册不代表2025制度']])
append_rows('claims.tsv',[
['CL-107','CASE-G053','2025-02-20文章报告团队定义首次评审分派至合并区间，识别排队、启动、反馈及批准后延迟。','opened_checked','SRC-231','公司报告；区间非纯劳动，未独立核验改善幅度。'],
['CL-108','CASE-G053','现行Create手册要求管理者将MR速率和评审周期作为团队诊断信号，结合工作及其他职责解释。','opened_checked','SRC-232','当前公开指导；不能倒推历史制度或实际执行。']])
append_rows('asset_rights.tsv',[['AS-C69-G053','GitLab review value-stream article and current handbook','SRC-231,SRC-232','individual image rights not verified','link-only; C69 diagrams original']])
cards=r/'cards';fields=list(load(cards/'B10B2.tsv')[0]);new=[]
for line in (cards/'B13B4_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.44'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==6;save(cards/'B13B4.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B13B4_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');row=next(x for x in ch if x['id']=='C69');row['status']='EXPANDED_B13B4_AUTHOR_QA_PENDING_INDEPENDENT';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==369 and len({x['id'] for x in allcards})==369
sys.path.insert(0,str(p/'lab'));from b13b4_labs import lab69
observed=lab69()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B13B4' if z else 'Core knowledge cards · B01–B13B4')+'\n\n'+('已扩充369张；其他仍为索引。作者自检，未独立审查。' if z else '369 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C68','C02–C69').replace('363','369',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C69\n');end=s.index('## C70\n',start);qtext='## C69\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C69.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('四工位队列、部署指标、返工与决策负荷、成本。' if z else 'Four-stage flow, deployment metrics, rework, decision load and cost.');limit=('局限：确定性合成数据及精确分数；无实际人员、随机到达、生产事件或安全控制。' if z else 'Limitations: deterministic synthetic data and exact fractions; no actual people, stochastic arrivals, production events or security controls.')
 f.write_text(s[:idx]+f'## L69-02\n\n{intro}\n\n`python lab/b13b4_labs.py L69-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();case=('商业轨：减少交付延迟及内部产品使用的潜在价值（教学推演）；工程轨：2025-02-20文章报告评审分派至合并的自定义区间及延迟诊断；组织轨：团队及工程经理使用诊断信息；现行手册要求团队指标结合上下文。公司自述改善，完整前后数据、因果及实际成效未知。' if z else 'Business: potential value from shorter delays and internal product use (teaching inference). Engineering: the 2025-02-20 account reports a reviewer-assignment-to-merge interval and delay investigation. Organization: team and manager used diagnostic information; current handbook calls for contextual team metrics. Company-reported improvement; complete before/after data, causality and effects unknown.');f.write_text(s+'\n## CASE-G053 · C69\n\n'+case+' [SRC-231][SRC-232]\n')
 f=a/f'sources_{lang}.md';s=f.read_text();f.write_text(s+'\n- [SRC-230] Forsgren et al., The SPACE of Developer Productivity (2021; author-affiliated abstract).\n- [SRC-231] GitLab review value-stream case (2025-02-20).\n- [SRC-232] GitLab Create handbook (live).\n')
f=p/'draft/appendices.py';s=f.read_text();idx=s.index(" t+=('Java 17兼容标本：");block=r""" from b13b4_labs import LABS as B13B4_LABS
 for k,fn in B13B4_LABS.items():
  t+=f'## {k}\n\n'+('四工位队列、部署指标、返工与决策负荷、成本。' if zh else 'Four-stage flow, deployment metrics, rework, decision load and cost.')+f'\n\n`python lab/b13b4_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：确定性合成数据及精确分数；无实际人员、随机到达、生产事件或安全控制。' if zh else 'Limitations: deterministic synthetic data and exact fractions; no actual people, stochastic arrivals, production events or security controls.')+'\n\n'
""";s=s[:idx]+block+s[idx:];s=s.replace('C02–C68','C02–C69').replace('363张','369张').replace('363 cards','369 cards');f.write_text(s)
print('PASS six cards, 369 total; new case, two claims; appendices incremented')
