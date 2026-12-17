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
['SRC-233','A','Stripe Supported currencies','live docs accessed 2026-12-15','https://docs.stripe.com/currencies','opened_checked','Provider-specific presentment and settlement, minor units and exceptions'],
['SRC-234','A','Stripe Connect separate charges and transfers','live hosted Checkout variant accessed 2026-12-15','https://docs.stripe.com/connect/separate-charges-and-transfers.md?platform=web&integration=checkout&ui=stripe-hosted','opened_checked','Provider-specific charge and transfer separation, platform balance liability and regional restrictions'],
['SRC-235','D','GitLab introduces updates to paid tiers for improved billing and subscription management','2021-07-20; accessed 2026-12-15','https://about.gitlab.com/blog/improved-billing-and-subscription-management/','opened_checked','Announcement and planned applicability from 2021-08-01; not measured implementation'],
['SRC-236','D','GitLab Quote to Cash','live handbook accessed 2026-12-15','https://handbook.gitlab.com/handbook/company/quote-to-cash/','opened_checked','Overview, teams, systems and equivalent data objects; current stated practices'],
['SRC-237','D','GitLab Billing Operations','live handbook accessed 2026-12-15','https://handbook.gitlab.com/handbook/finance/accounting/finance-ops/billing-ops/','opened_checked','Standard Operating Process and functional responsibilities; no measured execution']])
append_rows('cases.tsv',[['CASE-G054','2021-07-20 announcement; planned 2021-08-01 applicability; live handbook accessed 2026-12-15','增加席位收费时点改变客户预期成本','公告包含云许可证数据同步；现行手册区分同名Order对象与系统职责','现行手册区分业务流程与系统所有者，计费运营日常对账','opened_company_announcement_and_live_handbook','SRC-235,SRC-236,SRC-237','C70','未知实施完整性、成本、客户流失、收益及历史组织结构；SaaS非手作市场']])
append_rows('claims.tsv',[
['CL-109','CASE-G054','2021-07-20公告计划对符合条件的新购和续订客户自8月1日起实行季度订阅核对及云许可证相关变更。','opened_checked','SRC-235','公司公告；不证明全面实施或因果收益；渠道与版本例外。'],
['CL-110','CASE-G054','现行Quote to Cash手册区分系统和流程所有权，提示CustomersDot与Zuora的Order对象语义不同；计费运营手册描述每日对账。','opened_checked','SRC-236,SRC-237','当前公开流程描述，非2021配置或实测执行。']])
append_rows('asset_rights.tsv',[['AS-C70-G054','GitLab subscription announcement and Q2C handbook images','SRC-235,SRC-236,SRC-237','individual image rights not verified','link-only; C70 diagrams original']])
cards=r/'cards';fields=list(load(cards/'B10B2.tsv')[0]);new=[]
for line in (cards/'B14A1_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.45'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==5;save(cards/'B14A1.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B14A1_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');row=next(x for x in ch if x['id']=='C70');row['status']='EXPANDED_B14A1_AUTHOR_QA_PENDING_INDEPENDENT';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==374 and len({x['id'] for x in allcards})==374
sys.path.insert(0,str(p/'lab'));from b14a1_labs import lab70
observed=lab70()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B14A1' if z else 'Core knowledge cards · B01–B14A1')+'\n\n'+('已扩充374张；其他仍为索引。作者自检，未独立审查。' if z else '374 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C69','C02–C70').replace('369','374',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C70\n');end=s.index('## C71\n',start);qtext='## C70\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C70.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('订单快照、重复事件、退款与逐项对账。' if z else 'Order snapshot, replayed events, refunds and item-level reconciliation.');limit=('局限：本地SQLite顺序标本与合成渠道记录；无实际支付、签名、并发、银行流水或税务验证。' if z else 'Limitations: sequential local SQLite with synthetic provider records; no real payment, signature, concurrency, bank or tax verification.')
 f.write_text(s[:idx]+f'## L70-02\n\n{intro}\n\n`python lab/b14a1_labs.py L70-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();case=('商业轨：2021-07-20付费订阅变更公告；技术轨：许可证数据同步，现行Q2C手册区分两个Order对象；组织轨：现行系统/业务所有权与日常计费对账。历史公告与现行指导分开，未知实施完整性、收益及历史组织。' if z else 'Business: 2021-07-20 paid subscription announcement. Engineering: license data synchronization; current Q2C handbook distinguishes Order semantics. Organization: current system/process ownership and daily billing reconciliation. Historical announcement and current guidance are separate; implementation, benefits and historical organization unknown.');f.write_text(s+'\n## CASE-G054 · C70\n\n'+case+' [SRC-235][SRC-236][SRC-237]\n')
 f=a/f'sources_{lang}.md';s=f.read_text();f.write_text(s+'\n- [SRC-233] Stripe Supported currencies (live).\n- [SRC-234] Stripe Connect separate charges and transfers (live).\n- [SRC-235] GitLab paid tier changes (2021-07-20).\n- [SRC-236] GitLab Quote to Cash (live).\n- [SRC-237] GitLab Billing Operations (live).\n')
f=p/'draft/appendices.py';s=f.read_text();idx=s.index(" t+=('Java 17兼容标本：");block=r""" from b14a1_labs import LABS as B14A1_LABS
 for k,fn in B14A1_LABS.items():
  t+=f'## {k}\n\n'+('订单快照、重复事件、退款与逐项对账。' if zh else 'Order snapshot, replayed events, refunds and item-level reconciliation.')+f'\n\n`python lab/b14a1_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：本地SQLite顺序标本与合成渠道记录；无实际支付、签名、并发、银行流水或税务验证。' if zh else 'Limitations: sequential local SQLite with synthetic provider records; no real payment, signature, concurrency, bank or tax verification.')+'\n\n'
""";s=s[:idx]+block+s[idx:];s=s.replace('C02–C69','C02–C70').replace('369张','374张').replace('369 cards','374 cards');f.write_text(s)
print('PASS five cards, 374 total; new case, two claims; appendices incremented')
