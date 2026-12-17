from pathlib import Path
import csv
p=Path(__file__).resolve().parents[1]
def read(n):return list(csv.DictReader((p/'registry'/n).open(),delimiter='\t'))
def save(n,rows):
 with (p/'registry'/n).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
cases=read('cases.tsv')
for r in cases:
 if r['id']=='CASE-G018':r.update(engineering_track_zh='Duo Code Suggestions 宣布正式可用',status='anchor_checked',sources='SRC-020,SRC-046',unknown_or_next_research='采用、质量及组织资源未核')
 if r['id']=='CASE-G019':r.update(sources='SRC-021,SRC-047',engineering_track_zh='5月功能公告；8月22日宣布Duo Enterprise正式可用')
 if r['id']=='CASE-G020':r.update(engineering_track_zh='18.7版本公告AI自动化能力',status='anchor_checked',sources='SRC-020,SRC-048',unknown_or_next_research='采用、投资回报、资源调配未核')
save('cases.tsv',cases)
claims=read('claims.tsv');new=[('011','G007','2018年Gitaly v1.0公告描述消除NFS依赖的方向','019','发布说明；不表示所有部署立刻迁移'),('012','G018','2023年公司公告Duo Code Suggestions正式可用','046','公告不证明用户采用'),('013','G019','2024-08-22公司宣布Duo Enterprise正式可用','047','与5月公告分开，非业绩证据'),('014','G020','GitLab 18.7发布文章描述AI自动化功能','048','产品版本公告非内部人员调度证据'),('015','G023','现行产品流程说明产品、工程、设计合作与发现、交付过程','023,SRC-049','现行流程不能证明早年执行方式')]
for n,c,t,s,b in new:
 if not any(r['id']=='CL-'+n for r in claims):claims.append(dict(id='CL-'+n,case_id='CASE-'+c,claim_zh=t,evidence_status='source_anchor_checked',sources='SRC-'+s,boundary=b))
save('claims.tsv',claims)
english=[
('Open-source collaboration project begins','Initial GitLab project','Open-source contributors','Early customer requirements and commit history need study.'),
('Company formed','Productization details open','Legal entity founded','Do not infer the commercial motive from incorporation alone.'),
('YC and growth','CI contributions and integration','Public handbook and growing team','Exact dates and historical handbook versions need checking.'),
('Broader development workflow','Integrated SCM and CI (company disclosure)','Team-interface changes unverified','Inspect technical evidence before and after integration.'),
('Hosted service interruption and trust risk','Primary database deletion; incomplete data recovery','Recovery and prevention postmortem','Financial loss unknown.'),
('First $100k ARR customer (filing)','Enterprise needs unverified','Sales-engineering coordination unknown','Customer identity, needs and attribution unknown.'),
('Storage scaling and operations constraints','Gitaly v1.0 removes NFS requirement','Project coordination unknown','Inspect design and migration records.'),
('Ultimate tier introduced','Feature and authorization design open','Product roles unknown','Verify historical pricing and release records.'),
('First $1m ARR customer (filing)','Scale and compliance needs unknown','Support processes unknown','Do not attribute the milestone to a single technology.'),
('Platform competition','DevSecOps expansion to research','Historical product and engineering handbooks','Specific releases and organization facts not checked.'),
('Possible hosted scaling pressure','Possible read-scaling and performance constraints','Database ownership unknown','Do not backdate information from 2021.'),
('Future capacity, reliability and self-managed complexity goals','Horizontal sharding vs functional decomposition','Cross-functional database working group, blueprint and PoC','10m DAU is a goal, not actual traffic.'),
('IPO closed','No technical effect follows from listing alone','Capital structure changes (SEC)','Further review of risks and responsibilities.'),
('Capacity and stability goals','Main/CI split announced','Migration organization needs more study','Approximate doubling is forecast; outage duration planned.'),
('Headroom for growth','GitLab.com Main/CI decomposition completed','Working group exit criteria met','Measured impact needs independent quantification; not all installations split.'),
('Reduce cross-database change risk','Cross-join and transaction checks, query monitoring','Developer rules, testing and observation','Detection is not complete proof.'),
('Self-managed compatibility pressure','Migration and compatibility after decomposition','Follow-up work','Version-specific results need more evidence.'),
('AI-assisted development opportunity','Duo Code Suggestions GA announced','AI product staffing unverified','Adoption, quality, and resource allocation unverified.'),
('Enterprise AI monetization','May announcement; August 22 GA of Duo Enterprise','Enterprise controls need deeper study','Launch does not establish adoption or ROI.'),
('Agent capability expansion','18.7 release describes AI automation','Staffing and allocation unknown','Adoption, return and allocation unverified.'),
('Agent platform GA','Conversation, agents, workflows and enterprise controls (disclosed)','Internal scheduling unknown','Do not invent adoption or economic outcomes.'),
('Fiscal year platform strategy and reporting','Release cadence and AI platform (self-report)','Historical team process open','Check metric definitions in filings.'),
('Product value and user problem validation','Discovery and build collaboration','PM, design, engineering and quality collaboration','Current process cannot be projected into the past.'),
('Shopify developer productivity','Modular-monolith work and follow-up','Published architecture team / guild descriptions','Compare context; not a universal prescription.')]
assert len(cases)==len(english)
for lang in ['zh','en']:
 t='# GitLab 企业发展三轨案例库（含 Shopify 对照）\n\n' if lang=='zh' else '# GitLab longitudinal casebook (with Shopify comparison)\n\n'
 t+=('这是教学用事实索引；公开资料不能证明所有内部决策。`research_queue` 表示尚无充分同期证据。商业与技术的时间重合不证明因果；未知项保留。\n\n' if lang=='zh' else 'This is a teaching evidence index. Public disclosures cannot establish every internal decision. `research_queue` means adequate contemporaneous evidence is missing. Coincidence in time is not causation; unknowns remain explicit.\n\n')
 for r,e in zip(cases,english):
  t+=f'## {r["id"]} · {r["date"]}\n\n'
  labs=['商业轨','技术轨','组织轨','证据边界'] if lang=='zh' else ['Business','Engineering','Organization','Evidence boundary']
  vals=[r['business_track_zh'],r['engineering_track_zh'],r['organization_track_zh'],r['unknown_or_next_research']] if lang=='zh' else e
  for k,v in zip(labs,vals):t+=f'**{k}:** {v}\n\n'
  t+=f'**Status:** {r["status"]} · '+', '.join(f'[{s}]' for s in r['sources'].split(','))+' · '+', '.join(f'[{c}](#{c})' for c in r['chapter'].split(','))+'\n\n'
 (p/'appendices'/f'cases_{lang}.md').write_text(t)
