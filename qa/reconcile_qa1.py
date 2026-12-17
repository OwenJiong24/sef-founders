"""Rebuild deterministic QA1 appendices; preserve curated lab output and case narrative."""
from pathlib import Path
import csv,re,ast,collections,hashlib,json
from bs4 import BeautifulSoup
from markdown_it import MarkdownIt
md=MarkdownIt("commonmark",{"html":True}).enable("table")
p=Path(__file__).resolve().parents[1]; a=p/'appendices'; r=p/'registry'
def load(f):
 with f.open(encoding='utf8',newline='') as h:return list(csv.DictReader(h,delimiter='\t'))
co={x['id']:x for x in load(r/'concepts.tsv')}; sources={x['id']:x for x in load(r/'sources.tsv')}; cases={x['id']:x for x in load(r/'cases.tsv')}
cards=[x for f in sorted((r/'cards').glob('*.tsv')) for x in load(f)]
assert len(cards)==len(co)==416 and {x['id'] for x in cards}==co.keys()
for c in cards:
 assert all(c[k].strip() for k in c if k!='prereq'),c['id']
 assert set(filter(None,(c['prereq']+','+c['related']).split(',')))<=co.keys(),c['id']
 assert set(c['sources'].split(','))<=sources.keys(),c['id']
# Alias groups by exact URL, retain every cited ID and its individual status.
groups=collections.defaultdict(list)
for s in sources.values():groups[s['url']].append(s['id'])
with (r/'source_url_aliases.tsv').open('w') as f:
 f.write('canonical_id\talias_id\turl\n')
 for u,ids in groups.items():
  for alias in ids[1:]:f.write(f'{ids[0]}\t{alias}\t{u}\n')
# Build registry of actual Python lab IDs without executing or changing specimens.
labmap={}
for f in sorted((p/'lab').glob('*.py')):
 keys=[]
 for n in ast.walk(ast.parse(f.read_text())):
  if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='LABS' for t in n.targets) and isinstance(n.value,ast.Dict):keys.extend(k.value for k in n.value.keys if isinstance(k,ast.Constant))
  if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=='lab' and n.args and isinstance(n.args[0],ast.Constant):keys.append(n.args[0].value)
 for k in keys:
  assert k not in labmap,k;labmap[k]=f'lab/{f.name}'
labmap.update({'L23-01':'lab/lab23.py','L28-01':'lab/lab28.py'})
assert len(labmap)==104
with (r/'labs.tsv').open('w') as f:
 f.write('id\tscript\n')
 for k,v in sorted(labmap.items()):f.write(f'{k}\t{v}\n')
missing_case={
'zh':'''## CASE-G029 · 2023-05-23 / 现行指导

**商业轨：** 应用紧耦合带来演进及协调问题；实际周期、成本与收益未知。

**技术轨：** MR !121520提出模块化单体设计文档；现行手册另述明确边界及在收益清晰时独立部署的方向。

**组织轨：** 公开MR链接先前讨论与风险审查清单；不证明清单均执行，资源分配未知。

**证据边界：** [SRC-141] 的提案不是实施或收益证据；[SRC-142]、[SRC-143] 为现行策略线索，固定提交原文加载失败，不能倒推历史。参见 [C27](#C27)、[C29](#C29)、[C30](#C30)、[C31](#C31)。

''',
'en':'''## CASE-G029 · 2023-05-23 / Current guidance

**Business:** Tight coupling creates evolution and coordination problems; actual lead time, costs and returns are unknown.

**Engineering:** MR !121520 proposed a modular-monolith design document; current guidance separately describes explicit boundaries and independent deployment where benefits are clear.

**Organization:** The public MR links prior discussion and a risk-review checklist; completion of the checks and resource allocation are unverified.

**Evidence boundary:** The proposal [SRC-141] is not evidence of implementation or returns. [SRC-142] and [SRC-143] are current policy leads; the fixed commit page failed to load, and present policy cannot establish past practice. See [C27](#C27), [C29](#C29), [C30](#C30), [C31](#C31).

'''}
report={}
for lang in ['zh','en']:
 z=lang=='zh'
 out='# '+('核心知识卡 · 全416张' if z else 'Core knowledge cards · All 416')+'\n\n'+('416张均具完整双语字段；作者自检，未独立审查。' if z else 'All 416 cards have complete bilingual fields; author checks only, independent review pending.')+'\n\n'
 for c in sorted(cards,key=lambda x:x['id']):
  out+=f'## {c["id"]} · {co[c["id"]]["term_"+lang]}\n\n'
  for f,zh,en in [('definition','定义','Definition'),('mechanism','机制','Mechanism'),('analogy','类比','Analogy'),('boundary','边界','Boundary'),('economics','经济影响','Economics'),('risk','风险','Risk'),('verification','核验','Verification'),('ai_failure','AI常见错误','Common AI failure')]:out+=f'**{zh if z else en}:** {c[f+"_"+lang]}\n\n'
  out+=f'**K:** {c["target"]} · **Prerequisites:** {c["prereq"] or "—"} · **Related:** {c["related"]} · **Sources:** '+', '.join('['+s+']' for s in c['sources'].split(','))+f' · {c["maturity"]} · v{c["version"]}\n\n'
 (a/f'cards_{lang}.md').write_text(out)
 out='# '+('术语与概念索引' if z else 'Concept and terminology index')+'\n\n'+('416条索引均有完整知识卡；深度目标未经独立考核。' if z else 'All 416 indexed concepts have full cards; depth targets have not been independently assessed.')+'\n\n|ID|中文|English|'+('主章|暂定层级' if z else 'Chapter|Provisional depth')+'|\n|---|---|---|---|---|\n'
 for x in co.values():out+=f'|{x["id"]}|{x["term_zh"]}|{x["term_en"]}|[{x["owner_chapter"]}](#{x["owner_chapter"]})|{x["provisional_ceiling"]}|\n'
 (a/f'index_{lang}.md').write_text(out)
 out='# '+('测验与解析汇编' if z else 'Questions and answer explanations')+'\n\n';qids=[]
 for file in sorted((p/'chapters'/lang).glob('C*.md')):
  out+=f'## {file.stem}\n\n'
  for q in BeautifulSoup(md.render(file.read_text()),'html.parser').find_all('details'):
   summary=q.find('summary');question=summary.get_text(' ',strip=True);summary.extract();qid=re.match(r'Q\d+-\d+',question);qids.extend([qid[0]] if qid else []);out+=f'**{question}**\n\n{q.get_text(" ",strip=True)}\n\n'
 assert len(qids)==len(set(qids))==433
 old=(a/f'answers_{lang}.md').read_text();report[f'answers_{lang}_identical']=old==out;(a/f'answers_{lang}.md').write_text(out)
 old=(a/f'sources_{lang}.md').read_text(); heading=re.search(r'^## .*$',old,re.M); assert heading; tail=old[heading.start():];tail=tail.split('\n\n- [SRC-',1)[0].rstrip()+'\n'
 out='# '+('参考资料与图像' if z else 'Sources and imagery')+'\n\n'+(f'{len(sources)}个引用ID、{len(groups)}个不同URL。相同URL的ID保留各自用途及核验状态；登记不构成独立核证。' if z else f'{len(sources)} citation IDs and {len(groups)} distinct URLs. IDs sharing a URL retain their uses and verification status; registration does not establish independent verification.')+'\n\n'
 for s in sources.values():
  alias=groups[s['url']][0];extra=(' · 同URL：' if z else ' · Same URL: ')+f'[{alias}]' if alias!=s['id'] else ''
  out+=f'**{s["id"]}** · [{s["title"]}]({s["url"]}) · {s["date_or_version"]} · {s["status"]}{extra}\n\n'
 (a/f'sources_{lang}.md').write_text(out+tail)
 f=a/f'cases_{lang}.md';text=f.read_text();marker='\n## CASE-REGISTRY-QA1';text=text.split(marker)[0].rstrip()+'\n'
 if '## CASE-G029 ' not in text:text=text.replace('## CASE-G030 ',missing_case[lang]+'## CASE-G030 ',1)
 # Replace outdated status/mapping fields for structured records without altering narrative.
 for cid,x in cases.items():
  pat=r'(^## '+re.escape(cid)+r' ·[^\n]*\n(?:(?!^## ).)*?^\*\*Status:\*\* )[^\n]+'
  replacement=x['status']+' · '+', '.join(f'[{s}]' for s in x['sources'].split(','))+' · '+', '.join(f'[{c}](#{c})' for c in x['chapter'].split(',') if re.fullmatch(r'C\d+',c))
  text=re.sub(pat,lambda m:m.group(1)+replacement,text,count=1,flags=re.M|re.S)
 text+=marker+' · '+('当前注册表对账' if z else 'Current registry crosswalk')+'\n\n'+('本表是当前日期、来源、章节与状态的权威映射。上面的历史叙述及补读保留，逐条语义复核尚未结束；状态为历史登记，非本轮联网重验。' if z else 'This table is the authoritative current mapping of dates, sources, chapters and status. Historical narratives and addenda are retained; item-level semantic review remains open. Status is inherited, not a fresh network check.')+'\n\n|ID|'+('日期|状态|来源|章节' if z else 'Date|Status|Sources|Chapters')+'|\n|---|---|---|---|---|\n'
 for x in cases.values():text+=f'|{x["id"]}|{x["date"]}|{x["status"]}|'+', '.join(f'[{s}]' for s in x['sources'].split(','))+'|'+', '.join(f'[{c}](#{c})' for c in x['chapter'].split(',') if re.fullmatch(r'C\d+',c))+'|\n'
 f.write_text(text)
 # All headings and commands match executable registry; chapter commands also checked.
 t=(a/f'labs_{lang}.md').read_text();entries=re.findall(r'^## (L\d+-\d+)\n(.*?)(?=^## |\Z)',t,re.M|re.S);assert len(entries)==104 and {k for k,_ in entries}==labmap.keys()
 for k,b in entries:
  assert f'`python {labmap[k]}' in b,(k,lang)
  if labmap[k] not in ('lab/lab23.py','lab/lab28.py'):assert f'`python {labmap[k]} {k}`' in b,(k,lang)
 for f in sorted((p/'chapters'/lang).glob('C*.md')):
  for path,k in re.findall(r'python (lab/\w+\.py) (L\d+-\d+)',f.read_text()):assert labmap[k]==path,(f,k,path)
 assert {x for x in re.findall(r'CASE-[GS]\d{3}',text)}==cases.keys()
 report[lang]={'cards':416,'questions':len(qids),'labs':len(entries),'cases':len(cases),'sources':len(sources)}
print(json.dumps(report,ensure_ascii=False,indent=2));print('PASS registry crosswalk, references, lab commands, complete cards, answer regeneration, source URL aliases; case narratives pending item-level semantic review')
