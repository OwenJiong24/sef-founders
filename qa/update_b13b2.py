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
['SRC-224','D','GitLab HackerOne Process','live handbook accessed 2026-12-15','https://handbook.gitlab.com/handbook/security/product-security/psirt/runbooks/hackerone-process/','opened_checked','current outside reporting, triage, verification, tracking; actual outcomes unknown'],
['SRC-225','D','GitLab Verifying Security Fixes','live handbook accessed 2026-12-15','https://handbook.gitlab.com/handbook/security/product-security/psirt/runbooks/verifying-security-fixes/','opened_checked','current PSIRT verification of GitLab fixes; different component and branch requirements'],
['SRC-226','B','OWASP Secure Code Review Cheat Sheet','live guidance accessed 2026-12-15','https://cheatsheetseries.owasp.org/cheatsheets/Secure_Code_Review_Cheat_Sheet.html','opened_checked','baseline and incremental reviews; human business logic analysis complements tools']])
append_rows('cases.tsv',[['CASE-G051','live handbook accessed 2026-12-15','外部报告发现产品风险；分诊与复核耗费资源','安全视角代码检查与构建产物本地验证','外部研究、平台分诊、实施团队与PSIRT验证职责','opened_checked','SRC-224,SRC-225','C67','当前指导；实际执行、漏报率、历史配置与经济成效未知']])
append_rows('claims.tsv',[
['CL-103','CASE-G051','现行手册描述外部报告经平台分诊后由GitLab验证、记录及跟进。','opened_checked','SRC-224','公司指导；不证明所有报告均如此处理或实际成效。'],
['CL-104','CASE-G051','现行修复验证手册规定安全工程师核验修复合并请求，并检查构建产物；其他组件及稳定分支要求有差异。','opened_checked','SRC-225','公司当前手册；不证明测试充分性、历史配置或独立效果。']])
append_rows('asset_rights.tsv',[['AS-C67-G051','GitLab PSIRT public process and verification runbooks','SRC-224,SRC-225','individual image rights not verified','link-only; C67 diagrams original']])
cards=r/'cards';fields=list(load(cards/'B10B2.tsv')[0]);new=[]
for line in (cards/'B13B2_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.42'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==5;save(cards/'B13B2.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B13B2_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');row=next(x for x in ch if x['id']=='C67');row['status']='EXPANDED_B13B2_AUTHOR_QA_PENDING_INDEPENDENT';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==358 and len({x['id'] for x in allcards})==358
sys.path.insert(0,str(p/'lab'));from b13b2_labs import lab67
observed=lab67()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B13B2' if z else 'Core knowledge cards · B01–B13B2')+'\n\n'+('已扩充358张；其他仍为索引。作者自检，未独立审查。' if z else '358 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C66','C02–C67').replace('353','358',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C67\n');end=s.index('## C68\n',start);qtext='## C67\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C67.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('独立样本、指定变异与证据绑定。' if z else 'Independent fixtures, specified mutants and evidence binding.');limit=('局限：纯函数教学标本；无真实模型、支付、并发或身份认证。' if z else 'Limitations: pure-function fixtures; no actual model, payment, concurrency or identity authentication.')
 f.write_text(s[:idx]+f'## L67-02\n\n{intro}\n\n`python lab/b13b2_labs.py L67-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();case=('商业轨：外部发现扩大风险渠道；工程轨：修复代码与构建产物验证；组织轨：研究者、平台分诊、实施团队与PSIRT验证职责分离。现行公开指导，不证明实际成效。' if z else 'Business: outside discovery broadens risk channels. Engineering: inspect fixes and verify built artifacts. Organization: external researchers, triage, implementers and PSIRT verification have distinct roles. Current published guidance, not evidence of measured outcomes.');f.write_text(s+'\n## CASE-G051 · C67\n\n'+case+' [SRC-224][SRC-225]\n')
 f=a/f'sources_{lang}.md';s=f.read_text();f.write_text(s+'\n- [SRC-224] GitLab HackerOne Process (live handbook).\n- [SRC-225] GitLab Verifying Security Fixes (live handbook).\n- [SRC-226] OWASP Secure Code Review Cheat Sheet (live guidance).\n')
f=p/'draft/appendices.py';s=f.read_text();idx=s.index(" t+=('Java 17兼容标本：");block=r""" from b13b2_labs import LABS as B13B2_LABS
 for k,fn in B13B2_LABS.items():
  t+=f'## {k}\n\n'+('独立样本、指定变异与证据绑定。' if zh else 'Independent fixtures, specified mutants and evidence binding.')+f'\n\n`python lab/b13b2_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：纯函数教学标本；无真实模型、支付、并发或身份认证。' if zh else 'Limitations: pure-function fixtures; no actual model, payment, concurrency or identity authentication.')+'\n\n'
""";s=s[:idx]+block+s[idx:];s=s.replace('C02–C66','C02–C67').replace('353张','358张').replace('353 cards','358 cards');f.write_text(s)
print('PASS five cards, 358 total; new case, two claims; appendices incremented')
