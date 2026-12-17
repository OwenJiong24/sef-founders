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
append('sources.tsv','''SRC-135|C|CAP theorem summary, MathWorld|accessed 2026-12-13|https://mathworld.wolfram.com/CAPTheorem.html|search_checked_reference|Gilbert and Lynch theorem statement; primary DOI SRC-041
SRC-136|D|GitLab planned maintenance incident issue 28|2018-06-12; WIP issue|https://gitlab.com/gitlab-com/gl-infra/production/-/work_items/28|opened_checked_historical|Context and themes; proposed actions not proof of completion
SRC-137|B|AWS transactional outbox pattern|live guidance|https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html|search_checked_reference|Local atomic write and duplicate delivery
SRC-138|B|AWS retry with backoff pattern|live guidance|https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/retry-backoff.html|search_checked_reference|Backoff guidance; numerical example original''')
append('cases.tsv','''CASE-G028|2018-06-12|GitLab.com在线协作站点500错误与性能影响；收入未知|计划维护失败、副本损坏、路由与连接池/积压问题|事故工单提出分批维护、脚本测试、第二人审查|B05B_opened_checked_historical|SRC-136|C25,C49,C53|WIP记录；实际整改、收入、预算及人员调度未核实''')
append('claims.tsv','''CL-035|CASE-G028|工单描述计划维护失败后副本损坏，查询转主库且站点出现500|opened_checked|SRC-136|公司WIP工单；不推断确切根因
CL-036|CASE-G028|工单讨论连接池争用和请求积压，并质疑主库机器过载证据|opened_checked|SRC-136|候选解释非独立根因确认
CL-037|CASE-G028|工单提出逐副本维护、测试脚本及第二人审查等问题|opened_checked|SRC-136|提问不是整改完成证据''')
