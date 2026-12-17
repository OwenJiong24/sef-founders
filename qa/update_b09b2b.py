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
['SRC-183','A','Regulation (EU) 2016/679 (GDPR)','2016-04-27; official text','https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/','opened_checked','Arts 5,6,17,33,34; conditional duties; not legal advice'],
['SRC-184','A','California Privacy Protection Agency FAQ','live; accessed 2026-12-14','https://cppa.ca.gov/faq','opened_checked','rights and exceptions; applicability varies'],
['SRC-185','A','PCI SSC FAQ: merchants outsourcing payment processing','live; accessed 2026-12-14','https://www.pcisecuritystandards.org/faqs/does-pci-dss-apply-to-merchants-who-outsource-all-payment-processing-operations-and-never-store-process-or-transmit-cardholder-data/','opened_checked','scope and remaining merchant responsibility'],
['SRC-186','B','GitLab: New GitLab.com Terms of Service: Coming soon','2018; announced May 23 enforcement','https://about.gitlab.com/blog/new-gitlab-com-terms-of-service/','opened_company_report','historical announced rollout, not verified implementation'],
['SRC-187','B','GitLab Handbook: Account Deletion & Data Access Requests - Workflows','live; accessed 2026-12-14','https://handbook.gitlab.com/handbook/support/workflows/account_deletion_access_request_workflows/','opened_company_guidance','current workflow distinctions; not historical implementation']])
append_rows('cases.tsv',[['CASE-G039','2018-05; current guidance separate','合规切换可能影响客户持续使用与自动化','公告计划显式接受及Web先行、5月23日覆盖API/Git；实际执行未独立核验','公告面向自动化账户的提前确认；现行支持手册区分请求类型','opened_company_report_and_guidance','SRC-186,SRC-187','C48','实际代码、执行日期、接受率、故障、成本和内部组织决策未知；当前手册不可倒推2018']])
append_rows('claims.tsv',[
['CL-065','CASE-G039','2018公告拟采用显式接受；Web先行，计划5月23日扩展至API及Git访问。','opened_company_report','SRC-186','公告第26–38行；仅计划，不证明已实际执行或法律同意。'],
['CL-066','CASE-G039','当前支持手册按请求类型区分流程，含隐私中心、GitLab账户与营销数据等范围。','opened_company_guidance','SRC-187','现行公开指导；不倒推2018或推断真实完成率。']])
append_rows('asset_rights.tsv',[['AS-C48-G039','GitLab terms announcement cover image','SRC-186','individual image rights not verified','link-only; original C48 diagrams independently authored']])
cards=r/'cards';fields=list(load(cards/'B09B2a.tsv')[0]);new=[]
for line in (cards/'B09B2b_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.23'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
# IP teaching card links to governance only, not a legal license assertion.
new[-1]['sources']='SRC-004'
assert len(new)==6;save(cards/'B09B2b.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B09B2b_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');next(x for x in ch if x['id']=='C48')['status']='EXPANDED_B09B2b_AUTHOR_QA_PENDING_INDEPENDENT';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==254 and len({x['id'] for x in allcards})==254
sys.path.insert(0,str(p/'lab'));from b09b2b_labs import lab48
observed=lab48()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B09B2b' if z else 'Core knowledge cards · B01–B09B2b')+'\n\n'+('已扩充254张；其他仍为索引。作者自检，未独立审查。' if z else '254 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C47','C02–C48').replace('248','254',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C48\n');end=s.index('## C49\n',start);qtext='## C48\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C48.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('实际SQLite备份恢复、删除决定重放、合法保留模型与合成供应商确认。' if z else 'Actual SQLite backup/restore, disposition replay, restricted retention model and synthetic supplier confirmation.');limit=('局限：本地合成数据，无真实认证、供应商协议、法律裁定或加密备份。' if z else 'Limitations: synthetic local data; no actual authentication, provider protocol, legal determination or encrypted backup.')
 f.write_text(s[:idx]+f'## L48-02\n\n{intro}\n\n`python lab/b09b2b_labs.py L48-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'sources_{lang}.md';s=f.read_text();idx=s.index('## 外部图像' if z else '## External image');entries=''.join(f'**{v["id"]}** · [{v["title"]}]({v["url"]}) · {v["status"]}\n\n' for v in load(r/'sources.tsv')[-5:]);f.write_text(s[:idx]+entries+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();text=('历史公告 [SRC-186]：拟显式确认、Web先行、计划2018-05-23覆盖API与Git。商业轨：客户连续使用与自动化迁移；技术轨：跨入口版本状态及拒绝行为（教学推演）；组织轨：提前通知与政策、产品、运营协调。实际结果未知。现行请求处理手册 [SRC-187] 单独登记，不能倒推2018。教学盲测：全量切换、分段执行、预告加版本状态三方案。原图仅链接。见 [C48](#C48)。' if z else 'Historical announcement [SRC-186]: explicit acceptance, web-first, planned May 23, 2018 API and Git enforcement. Business: continuity and automation migration; engineering: cross-interface version state and rejection behavior (teaching inference); organization: advance notice and policy/product/operations coordination. Outcomes unknown. Current request handbook [SRC-187] is separate, not evidence of 2018 implementation. Classroom alternatives: immediate cutoff, staged enforcement, advance notice and version state. Original imagery link-only. See [C48](#C48).');f.write_text(s+'\n## CASE-G039 · GitLab · 2018-05 / current guidance\n\n'+text+'\n')
# preserve generator entry for future full re-build
f=p/'draft/appendices.py';s=f.read_text();mark=" t+=('Java 17兼容标本：";idx=s.index(mark);s=s[:idx]+''' from b09b2b_labs import LABS as B09B2B_LABS
 for k,fn in B09B2B_LABS.items():
  t+=f'## {k}\\n\\n'+('SQLite备份恢复、处置重放、受限保留及合成回执。' if zh else 'SQLite backup/restore, disposition replay, restricted retention and synthetic acknowledgment.')+f'\\n\\n`python lab/b09b2b_labs.py {k}`\\n\\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\\n\\n'
  t+=('局限：本地合成数据；无真实认证、供应商或法律验证。' if zh else 'Limitations: synthetic local data; no real authentication, supplier or legal validation.')+'\\n\\n'
'''+s[idx:];s=s.replace('C02–C47','C02–C48').replace('248张','254张').replace('248 cards','254 cards');f.write_text(s)
print('PASS six cards, 254 total; five sources; one case, two claims; appendices incremented')
