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
['SRC-214','D','GitLab: Securing AI together: GitLab’s partnership with security researchers','2025; pre-July beta mitigation reported; accessed 2026-12-15','https://about.gitlab.com/blog/securing-ai-together-gitlabs-partnership-with-security-researchers/','opened_checked','company report of external collaboration and mitigation timing; exact publication day not verified'],
['SRC-215','D','GitLab Security threats in agentic systems','live docs accessed 2026-12-15','https://docs.gitlab.com/user/duo_agent_platform/security_threats/','opened_checked','current documented safeguards and execution modes, not historical outcomes']])
append_rows('cases.tsv', [['CASE-G049','2025 pre-July public beta; live docs accessed 2026-12-15','客户采用AI开发工具的风险与信任','不可信开发内容与提示注入缓解','Persistent Security与GitLab产品安全响应团队协作','opened_company_report','SRC-214,SRC-215','C62','具体处置、独立验证、实际风险下降和经济收益未知；现行文档不代表历史配置']])
append_rows('claims.tsv',[
['CL-093','CASE-G049','公司报告外部研究者联系产品安全响应团队，缓解措施在2025年7月公开测试前部署。','opened_checked','SRC-214','公司自述；未核独立结果或精确文章发表日。'],
['CL-094','CASE-G049','现行文档列举身份、沙箱、审批与检测，并区分运行环境。','opened_checked','SRC-215','当前合同；具体部署及实测效果未知。']])
append_rows('asset_rights.tsv',[['AS-C62-G049','GitLab security research collaboration article and threat documentation','SRC-214,SRC-215','individual image rights not verified','link-only; C62 diagrams original']])
cards=r/'cards';fields=list(load(cards/'B10B2.tsv')[0]);new=[]
for line in (cards/'B12B2_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.37'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==5;save(cards/'B12B2.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B12B2_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');row=next(x for x in ch if x['id']=='C62');row['status']='EXPANDED_B12B2_AUTHOR_QA_PENDING_INDEPENDENT';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==332 and len({x['id'] for x in allcards})==332
sys.path.insert(0,str(p/'lab'));from b12b2_labs import lab62
observed=lab62()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B12B2' if z else 'Core knowledge cards · B01–B12B2')+'\n\n'+('已扩充332张；其他仍为索引。作者自检，未独立审查。' if z else '332 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C61','C02–C62').replace('327','332',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C62\n');end=s.index('## C63\n',start);qtext='## C62\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C62.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('共享错误规格、独立验收、受控模拟写入及相关概率模型。' if z else 'Shared erroneous specification, independent acceptance, controlled simulated write and correlated probabilities.');limit=('局限：固定教学数据；无真实模型、支付系统或实际攻击。' if z else 'Limitations: fixed teaching data; no actual model, payment system or attack.')
 f.write_text(s[:idx]+f'## L62-02\n\n{intro}\n\n`python lab/b12b2_labs.py L62-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();case=('商业轨：客户AI工具风险。技术轨：不可信输入与缓解措施。组织轨：外部研究者与产品安全响应团队。公司报告措施于2025年7月公开测试前部署[SRC-214]；现行文档[SRC-215]区分执行环境及控制。独立结果、具体成本及经济收益未知。' if z else 'Business: customer risk in AI tools. Engineering: untrusted input and mitigations. Organization: external researchers and product security response. Company reports mitigations before July 2025 public beta [SRC-214]; current docs [SRC-215] distinguish execution environments and controls. Independent outcomes, costs and returns unknown.');f.write_text(s+'\n## CASE-G049 · C62\n\n'+case+'\n')
 f=a/f'sources_{lang}.md';s=f.read_text();f.write_text(s+'\n- [SRC-214] GitLab, Securing AI together (2025 company report; exact publication day unverified).\n- [SRC-215] GitLab, Security threats in agentic systems (live docs).\n')
f=p/'draft/appendices.py';s=f.read_text();idx=s.index(" t+=('Java 17兼容标本：");block=""" from b12b2_labs import LABS as B12B2_LABS
 for k,fn in B12B2_LABS.items():
  t+=f'## {k}\n\n'+('共享错误、独立验收及受控写入。' if zh else 'Shared errors, independent acceptance and controlled writes.')+f'\n\n`python lab/b12b2_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：固定教学数据，未调用真实模型。' if zh else 'Limitations: fixed teaching data; no actual model.')+'\n\n'
""";s=s[:idx]+block+s[idx:];s=s.replace('C02–C61','C02–C62').replace('327张','332张').replace('327 cards','332 cards');f.write_text(s)
print('PASS five cards, 332 total; new case, two claims; appendices incremented')
