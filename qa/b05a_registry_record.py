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
append('sources.tsv','''SRC-124|A|W3C State Chart XML (SCXML)|2015 Recommendation|https://www.w3.org/TR/scxml/|search_checked_reference|State charts, events, guards and transitions
SRC-125|A|PostgreSQL 18 constraints|18|https://www.postgresql.org/docs/18/ddl-constraints.html|search_checked_reference|Row-level CHECK boundary
SRC-126|A|PostgreSQL 18 transaction isolation|18|https://www.postgresql.org/docs/18/transaction-iso.html|search_checked_reference|Isolation semantics and serialization failure
SRC-127|A|MySQL 8.0 InnoDB locking reads|8.0|https://dev.mysql.com/doc/refman/8.0/en/innodb-locking-reads.html|search_checked_reference|Locking reads and counter updates
SRC-128|A|MySQL 8.0 InnoDB transaction isolation levels|8.0|https://dev.mysql.com/doc/refman/8.0/en/innodb-transaction-isolation-levels.html|search_checked_reference|Engine-specific isolation
SRC-129|A|MySQL 8.0 InnoDB deadlock handling|8.0|https://dev.mysql.com/doc/refman/8.0/en/innodb-deadlocks-handling.html|search_checked_reference|Deadlock prevention and retries
SRC-130|A|MySQL 8.0 InnoDB error handling|8.0|https://dev.mysql.com/doc/refman/8.0/en/innodb-error-handling.html|search_checked_reference|Statement versus transaction rollback
SRC-131|D|GitLab 12.0 DevSecOps press release|2019-06-20|https://about.gitlab.com/press/releases/2019-06-20-gitlab-12-devsecops-press-release/|search_checked_historical|Merge trains launch and product positioning
SRC-132|D|GitLab CI/CD look ahead|2019-08-07|https://about.gitlab.com/blog/a-look-ahead-for-gitlab-cicd/|search_checked_historical|12.1 parallel execution
SRC-133|D|GitLab all aboard merge trains|2020-01-30|https://about.gitlab.com/blog/all-aboard-merge-trains/|search_checked_historical|Internal adoption and feedback
SRC-134|A|GitLab merge trains documentation|live docs|https://docs.gitlab.com/ci/pipelines/merge_trains/|search_checked_reference|Current queue and failure mechanics; not historical proof''')
append('cases.tsv','''CASE-G027|2019 12.0–12.1; live documentation separate|DevSecOps产品协作与频繁合并；收益未知|合并列车，后续并行流水线验证组合变更|公开回顾称内部采用并收集反馈；人员和预算未知|B05A_search_checked_historical|SRC-131,SRC-132,SRC-133,SRC-134|C24,C36,C37,C66|内部决策过程、实际吞吐与财务收益未披露；当前文档不回推历史''')
append('claims.tsv','''CL-032|CASE-G027|2019年6月20日12.0发布材料列出Merge Trains|search_checked|SRC-131|产品公告不是实际使用率证据
CL-033|CASE-G027|2019年8月7日文章明确12.1交付并行合并列车|search_checked|SRC-132|不推断实际节省时长
CL-034|CASE-G027|公司回顾称12.0发布后内部使用并收集反馈|search_checked|SRC-133|自述；人员、预算和因果收益未知''')
