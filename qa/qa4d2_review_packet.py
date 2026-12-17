"""Produce chapter-specific evidence index and figure numeral triage, without marking independent review complete."""
from pathlib import Path
import csv,re,collections,xml.etree.ElementTree as E,hashlib
p=Path(__file__).resolve().parents[1]
def rows(n):
 with (p/'registry'/n).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
chs=rows('chapters.tsv'); concepts=rows('concepts.tsv'); labs=rows('labs.tsv'); cases=rows('cases.tsv');claims=rows('claims.tsv')
focus={1:'abstraction and resource contention; examples versus guarantees',2:'trust boundaries, request semantics and web delivery',3:'language and runtime semantics; code-reading scope',4:'data modeling, query, schema and migration correctness',5:'state invariants, concurrency, transaction and external effects',6:'architecture boundaries, coupling, evolvability and trade-offs',7:'requirements, workflow, versioning and delivery evidence',8:'testing, quality, human review and release gates',9:'authentication, authorization, security, privacy and rights',10:'performance, telemetry, resilience and recovery',11:'economic calculations, opportunity cost and technical governance',12:'AI evaluation, inference, model limitations and permission boundaries',13:'AI engineering governance, independent verification and organization',14:'integrated business decisions, financial safety, capstone transfer'}
with (p/'qa/QA4D2_INDEPENDENT_REVIEW_QUEUE.tsv').open('w',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['chapter','title_zh','title_en','prerequisites','source_paths','source_sha256_zh','source_sha256_en','knowledge_cards','figures','question_ids','lab_ids','registered_case_ids','claim_ids','source_ids','review_focus','review_status','reviewer','evidence','score','severity','disposition'])
 for r in chs:
  k=r['id']; z=p/'chapters/zh'/f'{k}.md';e=p/'chapters/en'/f'{k}.md';zt=z.read_text();et=e.read_text();ci=[c['id'] for c in cases if k in re.findall(r'C\d{2}',c['chapter'])]; cl=[c['id'] for c in claims if c['case_id'] in ci]
  w.writerow([k,r['title_zh'],r['title_en'],r['prereq'],f'chapters/zh/{k}.md;chapters/en/{k}.md',hashlib.sha256(z.read_bytes()).hexdigest(),hashlib.sha256(e.read_bytes()).hexdigest(),','.join(c['id'] for c in concepts if c['owner_chapter']==k),','.join(sorted(set(re.findall(r'assets/(F\d+-\d+)\.',zt)))),','.join(re.findall(r'<summary>(Q\d+-\d+)',zt)),','.join(x['id'] for x in labs if x['id'].startswith('L'+k[1:]+'-')),','.join(ci),','.join(cl),','.join(sorted(set(re.findall(r'\[(SRC-\d{3})\]',zt+'\n'+et)))),focus[int(r['part'])],'PENDING_INDEPENDENT','','','','',''])
# Literal digit differences flag candidates, not factual mismatches. Dispositions are scoped to the observed labels.
notes={
 'F05-02':'0 / zero; failure semantics match', 'F13-01':'5 / five comparisons; same scan', 'F15-02':'digits attached to English words; 5000,7000,2x,10000,14000 match', 'F33-01':'0 / zero in acceptance example', 'F33-02':'0 / zero valid override', 'F52-01':'100万 / 1M attempts; same numerator and budgets', 'F54-02':'0 / zero additional acceptances', 'F55-01':'两年 / 2 years; cash amounts match', 'F56-02':'千美元、千订单 / $000 and 000 orders', 'F57-02':'千美元 / $000; break-even labels match', 'F58-02':'千美元 / $000; valuations match', 'F63-02':'1000 / 1,000 synthetic requests', 'F63-03':'1000 = 900+100, English lists components; rates match', 'F64-03':'1小时 / one hour; optimal value 66', 'F65-02':'1–4月、3月1日 / English month words and March 1', 'F65-03':'8小时 / eight fixed hours; break-even labels match', 'F69-02':'80 repeated in Chinese label / English once; admission rate and outcomes match', 'F73-02':'commas, 万 / k notation; same monetary amounts and volumes', 'F74-02':'10、5日 / ten/five in prose; queue quantities match'}
def text(f):return ' | '.join(''.join(n.itertext()) for n in E.parse(f).iter() if n.tag.endswith('}text'))
def nums(s):return collections.Counter(re.findall(r'(?<![A-Za-z])\d+(?:\.\d+)?',s))
flags=[]
for f in sorted((p/'assets').glob('*.zh.svg')):
 a,b=text(f),text(f.with_name(f.name.replace('.zh.','.en.'))); k=f.name.split('.')[0]
 if nums(a)!=nums(b):flags.append(k)
assert set(flags)==set(notes),(flags,notes.keys())
with (p/'qa/QA4D2_FIGURE_NUMERAL_TRIAGE.tsv').open('w',encoding='utf8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['figure','disposition','scope']);w.writerows((k,notes[k],'author numeral-label triage only') for k in flags)
print('75 chapter-specific independent review rows (all pending); 223 figure pairs screened, 19 literal numeral flags dispositioned; no full diagram semantic or visual acceptance claimed.')
