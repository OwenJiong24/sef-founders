from pathlib import Path
import csv,re,html,textwrap,math
p=Path(__file__).resolve().parents[1]
def rows(n):
 with (p/'registry'/n).open(encoding='utf8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(n,r):
 with (p/'registry'/n).open('w',encoding='utf8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(r[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(r)
source=rows('sources.tsv'); new='''032|MDN: HTTP overview|https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview
033|MDN: How browsers load websites|https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_browsers_load_websites
034|MDN: Critical rendering path|https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Critical_rendering_path
035|Python tutorial: control flow|https://docs.python.org/3/tutorial/controlflow.html
036|PostgreSQL 18 constraints|https://www.postgresql.org/docs/18/ddl-constraints.html
037|PostgreSQL 18 indexes|https://www.postgresql.org/docs/18/indexes.html
038|Python sqlite3|https://docs.python.org/3/library/sqlite3.html
039|PostgreSQL 18 MVCC|https://www.postgresql.org/docs/18/mvcc.html
040|PostgreSQL 18 EXPLAIN|https://www.postgresql.org/docs/18/using-explain.html
041|Gilbert and Lynch: CAP (2002)|https://doi.org/10.1145/564585.564601
042|Pro Git: branching and merging|https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging
043|Google SRE: service level objectives|https://sre.google/sre-book/service-level-objectives/
044|Vaswani et al.: Attention Is All You Need (2017)|https://arxiv.org/abs/1706.03762
045|NIST Generative AI Profile|https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence
046|GitLab Duo Code Suggestions GA|https://about.gitlab.com/blog/gitlab-duo-code-suggestions-is-generally-available/
047|GitLab Duo Enterprise GA|https://ir.gitlab.com/news/news-details/2024/GitLab-Announces-the-General-Availability-of-GitLab-Duo-Enterprise/default.aspx
048|GitLab 18.7 AI automation|https://about.gitlab.com/blog/gitlab-18-7-advancing-ai-automation/
049|GitLab product processes|https://handbook.gitlab.com/handbook/product/product-processes/
050|Google SRE: cascading failures|https://sre.google/sre-book/addressing-cascading-failures/'''
known={r['id'] for r in source}
for line in new.splitlines():
 n,t,u=line.split('|'); sid='SRC-'+n
 if sid not in known: source.append(dict(id=sid,type='D' if n in ['046','047','048','049'] else 'C' if n in ['041','044'] else 'B',title=t,date_or_version='reference accessed 2026-12-12',url=u,status='abstract_checked' if n=='041' else 'search_checked_reference',use='Further reading; chapter-level claims require review'))
for r in source:
 if r['id'] in ('SRC-030','SRC-031'):r['status']='checked'
save('sources.tsv',source)
chap=rows('chapters.tsv'); by={r['id']:r for r in chap}; seen=set()
for f in sorted((p/'draft').glob('b*.txt')):
 for block in re.split(r'(?m)(?=^@\d{2}\|)',f.read_text()):
  if not block.strip():continue
  lines=block.strip().splitlines(); num,principles,refs=lines[0][1:].split('|'); cid='C'+num;r=by[cid]; assert cid not in seen; seen.add(cid)
  d={}
  for line in lines[1:]:
   if not line.strip():continue
   k,v=line.split(': ',1); d[k]=v
  assert set(d)=={'Z','E','FZ','FE','QZ','QE'},(cid,d.keys())
  for lang,tag in [('zh','Z'),('en','E')]:
   paras=d[tag].split('|||');qs=d['Q'+tag].split('|||'); labels=d['F'+tag].split('→'); assert len(paras)==4 and len(qs)==2,(cid,len(paras),len(qs))
   fid=f'F{num}-01'; boxes=[]; width=960; gap=35; w=(width-48-gap*(len(labels)-1))/len(labels)
   for i,label in enumerate(labels):
    x=24+i*(w+gap); wrap=max(5,int(w/(16 if lang=='zh' else 8)))
    if lang=='zh': ls=[label[j:j+wrap] for j in range(0,len(label),wrap)]
    else: ls=textwrap.wrap(label,width=wrap,break_long_words=False)
    y=101-11*(len(ls)-1)
    boxes.append(f'<rect x="{x:.2f}" y="56" width="{w:.2f}" height="94" rx="10" fill="#e8f3f0" stroke="#448480" stroke-width="1.5"/>')
    for j,l in enumerate(ls):boxes.append(f'<text x="{x+w/2:.2f}" y="{y+j*22}" text-anchor="middle" font-size="16" fill="#173642">{html.escape(l)}</text>')
    if i+1<len(labels):boxes.append(f'<path d="M{x+w+3:.2f} 103 H{x+w+gap-5:.2f}" stroke="#63847e" stroke-width="2" marker-end="url(#a)"/>')
   cap='概念阅读顺序（箭头不必然代表运行时数据流）' if lang=='zh' else 'Conceptual reading order (arrows need not represent runtime data flow)'
   svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="200" viewBox="0 0 960 200"><title>{html.escape(r["title_"+lang])}</title><defs><marker id="a" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7Z" fill="#63847e"/></marker></defs><rect width="960" height="200" rx="12" fill="#f7faf8"/><g font-family="Noto Sans CJK SC, Arial, sans-serif"><text x="24" y="30" font-size="16" font-weight="bold" fill="#087e83">{fid} · {html.escape(r["title_"+lang])}</text>{"".join(boxes)}<text x="24" y="178" font-size="13" fill="#526c72">{cap}</text></g></svg>'
   (p/'assets'/f'{fid}.{lang}.svg').write_text(svg)
   headings=['现实问题','原理与因果','商业案例与边界','判断与验证'] if lang=='zh' else ['The practical problem','Mechanism and causality','Business case and limits','Judgment and verification']
   subtitle=f'第{r["part"]}篇 · 全章覆盖稿 · {r["target_k_ceiling"]} · 原理 {principles}' if lang=='zh' else f'Part {r["part"]} · Full-coverage draft · {r["target_k_ceiling"]} · Principles {principles}'
   text=f'# {cid} {r["title_"+lang]}\n\n> {subtitle}\n\n'
   if lang=='zh':text+=f'**学习目标：** {r["learning_outcome_zh"]}。\n\n'
   else:text+=f'**Learning target:** explain and apply the chapter concepts at the stated K level.\n\n'
   text+=('前置章节：' if lang=='zh' else 'Prerequisites: ')+', '.join(f'[{x}](#{x})' for x in r['prereq'].split(',') if x)+'\n\n'
   for i,para in enumerate(paras):
    text+=f'## S{i+1:02d} · {headings[i]}\n\n{para}\n\n'
    if i==1:text+=f'![{cap}](../../assets/{fid}.{lang}.svg)\n\n'
    if i in (1,3):
     q,a=qs[0 if i==1 else 1].split('|',1);text+=f'<details><summary>Q{num}-{1 if i==1 else 2:02d} · {html.escape(q)}</summary>{html.escape(a)}</details>\n\n'
   text+=('**参考与进阶阅读：** ' if lang=='zh' else '**References and further reading:** ')+', '.join(f'[SRC-{n}]' for n in refs.split(','))+'\n'
   (p/'chapters'/lang/f'{cid}.md').write_text(text)
  r['status']='COMPACT_DRAFT_LOCAL_QA_PENDING'
assert len(seen)==72 and set(by)-seen=={'C01','C23','C28'}
save('chapters.tsv',chap)
print('materialized 72 bilingual chapters')
