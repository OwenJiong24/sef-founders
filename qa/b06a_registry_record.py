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
append('sources.tsv','''SRC-139|B|Martin Fowler: Bounded Context|2014-01-15; opened 2026-12-13|https://martinfowler.com/bliki/BoundedContext.html|opened_checked|Context semantics and mappings; original Evans book not read in full
SRC-140|B|Martin Fowler: DDD Aggregate|2013-04-23; opened 2026-12-13|https://martinfowler.com/bliki/DDD_Aggregate.html|opened_checked|Aggregate root and consistency guidance, not a database theorem
SRC-141|D|GitLab modular monolith design MR !121520|2023-05-23; edited 2023-06-28|https://gitlab.com/gitlab-org/gitlab/-/merge_requests/121520.html|opened_checked_historical|Overview, date, purpose and checklist; no implementation or measured benefit inferred
SRC-142|D|GitLab Rails Monolith Decomposition|live handbook; accessed 2026-12-13|https://handbook.gitlab.com/handbook/engineering/architecture/design-documents/modular_monolith/|search_checked_reference|Current stated decomposition goals; not 2023 policy
SRC-143|D|GitLab defining bounded contexts|live handbook; accessed 2026-12-13|https://handbook.gitlab.com/handbook/engineering/architecture/design-documents/modular_monolith/bounded_contexts/|search_checked_reference|Current guidance; fixed historical commit page returned loading only''')
append('cases.tsv','''CASE-G029|2023-05-23; 2026-12-13 current policy separate|紧耦合应用的演进与开发协调问题；具体周期和财务影响未知|MR !121520提出模块化单体设计文档；现行Handbook另述分解方向|公开MR、先前讨论链接和审查清单；资源分配未知|B06A_opened_MR_current_search_checked|SRC-141,SRC-142,SRC-143|C27,C29,C30,C31|提案不证明实施或收益；固定提交原文加载失败；现行策略不可倒推''')
append('claims.tsv','''CL-038|CASE-G029|MR !121520于2023-05-23提出模块化单体设计文档，描述降低现有紧耦合的方向|opened_checked|SRC-141|Overview lines 34–48; proposal only
CL-039|CASE-G029|MR链接先前讨论并有风险审查清单|opened_checked|SRC-141|Overview lines 48–53; not proof all checks performed
CL-040|CASE-G029|现行Handbook描述明确边界及在收益明确时独立部署的演进目标|search_checked_reference|SRC-142,SRC-143|Live policy, no historical inference''')
