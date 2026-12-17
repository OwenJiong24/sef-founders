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
['SRC-191','B','OpenTelemetry: Metrics','live documentation','https://opentelemetry.io/docs/concepts/signals/metrics/','opened_checked','aggregation and attribute cardinality; not all SDK versions identical'],
['SRC-192','B','OpenTelemetry: Sampling','last modified 2025-10-16','https://opentelemetry.io/docs/concepts/sampling/','opened_checked','head and tail sampling tradeoffs'],
['SRC-193','B','Google SRE Workbook: Alerting on SLOs','workbook chapter','https://sre.google/workbook/alerting-on-slos/','opened_checked','burn rate and multiwindow alerts; low traffic caveats'],
['SRC-194','D','GitLab: Prometheus and GitLab','2017-01-05','https://about.gitlab.com/blog/prometheus-and-gitlab/','opened_company_report','vision and proposed mockups, not evidence of completed rollout'],
['SRC-195','D','GitLab: How to integrate operation logs and metrics in GitLab','12.8 era article','https://about.gitlab.com/blog/unifylogsmetrics/','opened_company_report','historical company description of log aggregation and contextual navigation']])
append_rows('cases.tsv',[
['CASE-G041','2017-01-05 vision; subsequent 12.8 report','监控与开发生命周期集成，降低工具切换摩擦为目标','2017提出内部Prometheus应用到产品；后续12.8文章报告集中日志与指标到日志上下文导航','公开原型、议题及客户反馈；通知变更作者为愿景','opened_company_report','SRC-194,SRC-195','C51','完整实现、当前支持范围、客户影响、工时及商业收益未知']])
append_rows('claims.tsv',[
['CL-071','CASE-G041','2017年1月5日监控愿景初稿提出将内部使用的Prometheus纳入自托管产品，并连接发布与监控。','opened_company_report','SRC-194','愿景和演示不等于已交付功能。'],
['CL-072','CASE-G041','12.8时期公司文章描述集中日志收集与从指标图进入日志查询保留上下文，并邀请公开反馈。','opened_company_report','SRC-195','公司产品说明；无独立采纳、收益或现行支持证明。']])
append_rows('asset_rights.tsv',[['AS-C51-G041','GitLab monitoring article screenshots','SRC-194,SRC-195','individual image rights not verified','link-only; C51 diagrams original']])
cards=r/'cards';fields=list(load(cards/'B09B2b.tsv')[0]);new=[]
for line in (cards/'B10A2b_seed.txt').read_text().splitlines():
 vals=line.split('|')+['B','0.26'];assert len(vals)==len(fields),(vals[0],len(vals));new.append(dict(zip(fields,vals)))
assert len(new)==6;save(cards/'B10A2b.tsv',new)
concepts=load(r/'concepts.tsv');cmap={x['id']:x for x in concepts};smap={x['id'] for x in load(r/'sources.tsv')}
for x in new:
 assert x['id'] in cmap;assert set(x['prereq'].split(',')+x['related'].split(','))<=set(cmap);assert set(x['sources'].split(','))<=smap
 cmap[x['id']]['status']='CARD_B10A2b_AUTHOR_QA';cmap[x['id']]['individual_target_pending']=x['target']
save(r/'concepts.tsv',concepts)
ch=load(r/'chapters.tsv');row=next(x for x in ch if x['id']=='C51');row['status']='EXPANDED_B10A2b_AUTHOR_QA_PENDING_INDEPENDENT';row['prereq']='C09,C37,C49,C50';save(r/'chapters.tsv',ch)
allcards=[x for f in sorted(cards.glob('*.tsv')) for x in load(f)];assert len(allcards)==272 and len({x['id'] for x in allcards})==272
sys.path.insert(0,str(p/'lab'));from b10a2b_labs import lab51
observed=lab51()
for lang in ['zh','en']:
 z=lang=='zh';a=p/'appendices';out='# '+('核心知识卡 · B01–B10A2b' if z else 'Core knowledge cards · B01–B10A2b')+'\n\n'+('已扩充272张；其他仍为索引。作者自检，未独立审查。' if z else '272 expanded cards; others remain index entries. Author checks only; independent review pending.')+'\n\n'
 for c in sorted(allcards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {cmap[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"]} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 f=a/f'index_{lang}.md';f.write_text(f.read_text().replace('C02–C50','C02–C51').replace('266','272',1))
 f=a/f'answers_{lang}.md';s=f.read_text();start=s.index('## C51\n');end=s.index('## C52\n',start);qtext='## C51\n\n';soup=BeautifulSoup((p/'chapters'/lang/'C51.md').read_text(),'html.parser')
 for q in soup.find_all('details'):
  summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qtext+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 f.write_text(s[:start]+qtext+s[end:])
 f=a/f'labs_{lang}.md';s=f.read_text();idx=s.rindex('Java 17');intro=('合成业务结果、跨度并集、告警缺失判定与采样模型。' if z else 'Synthetic business outcomes, span union, missing-aware alerts and sampling.');limit=('局限：合成数据及确定性算术，不是生产观测平台验证。' if z else 'Limitations: synthetic inputs and deterministic arithmetic; no production observability validation.')
 f.write_text(s[:idx]+f'## L51-02\n\n{intro}\n\n`python lab/b10a2b_labs.py L51-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{observed!r}`\n\n{limit}\n\n'+s[idx:])
 f=a/f'sources_{lang}.md';s=f.read_text();idx=s.index('## 外部图像' if z else '## External image');entries=''.join(f'**{v["id"]}** · [{v["title"]}]({v["url"]}) · {v["status"]}\n\n' for v in load(r/'sources.tsv')[-5:]);f.write_text(s[:idx]+entries+s[idx:])
 f=a/f'cases_{lang}.md';s=f.read_text();text=('2017-01-05监控愿景初稿 [SRC-194]：内部Prometheus、产品集成和发布关联；后续12.8文章 [SRC-195] 报告集中日志与指标图到日志的上下文保留。商业轨：工具切换成本；技术轨：有界采集与关联；组织轨：公开反馈及拟通知改动作者。历史愿景非交付清单，未知工时、商业收益及现行支持。备选独立工具为教学推演；原图仅链接。见 [C51](#C51)。' if z else 'January 5, 2017 vision [SRC-194]: internal Prometheus, product integration and release correlation; subsequent 12.8 article [SRC-195] describes aggregated logs and contextual metric-to-log navigation. Business: switching cost; engineering: bounded collection and correlation; organization: public feedback and proposed notifications to change authors. Vision is not a shipped-feature inventory; labor, commercial gains and current support unknown. Separate tools are a teaching alternative; images link-only. See [C51](#C51).');f.write_text(s+'\n## CASE-G041 · C51\n\n'+text+'\n')
# preserve generator entry for future full re-build
f=p/'draft/appendices.py';s=f.read_text();mark=" t+=('Java 17兼容标本：";idx=s.index(mark);s=s[:idx]+''' from b10a2b_labs import LABS as B10A2b_LABS
 for k,fn in B10A2b_LABS.items():
  t+=f'## {k}\\n\\n'+('业务结果、跨度并集与告警判定。' if zh else 'Business outcomes, span union and alert classification.')+f'\\n\\n`python lab/b10a2b_labs.py {k}`\\n\\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\\n\\n'
  t+=('局限：合成数据和确定性算术。' if zh else 'Limitations: synthetic data and deterministic arithmetic.')+'\\n\\n'
'''+s[idx:];s=s.replace('C02–C50','C02–C51').replace('266张','272张').replace('266 cards','272 cards');f.write_text(s)
print('PASS six cards, 272 total; five sources; one new case, two claims; appendices incremented')
