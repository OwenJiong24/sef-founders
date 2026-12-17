from pathlib import Path
import csv
p=Path(__file__).resolve().parents[1]/'registry'
def append(name,data):
 f=p/name; rows=list(csv.reader(f.open(),delimiter='\t')); ids={r[0] for r in rows}
 with f.open('a',newline='') as out:
  w=csv.writer(out,delimiter='\t')
  for line in data.strip().splitlines():
   r=line.split('|'); assert len(r)==len(rows[0]),r
   if r[0] not in ids:w.writerow(r)
append('sources.tsv','''SRC-144|B|Alistair Cockburn: Hexagonal Architecture original article|2005-09-04 v0.9; opened 2026-12-13|https://alistair.cockburn.us/hexagonal-architecture|opened_checked|Intent and Nature of the Solution; ports, adapters and test isolation; not real-provider proof
SRC-145|B|Martin Fowler: Strangler Fig|2024-08-22 update; opened 2026-12-13|https://martinfowler.com/bliki/StranglerFigApplication.html|opened_checked|Incremental replacement, seams and transitional architecture; no universal cost guarantee''')
append('claims.tsv','''CL-041|CASE-G012|工作组记录2021-03-15成立、2022-07-18结束，横向分片和垂直分解验证列在退出条件表|reopened_checked|SRC-016|Attributes and Exit Criteria; retrospective record, not proof all details available at inception
CL-042|CASE-G015|2022-08-04文章回顾单主写入约束以及Main和CI两个独立数据库迁移完成|reopened_checked|SRC-018|How it began and introduction; company report, not application microservices evidence''')
