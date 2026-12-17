# HISTORICAL RECORD ONLY: already applied; never re-run.
from pathlib import Path
import csv
p=Path('/mnt/data/b04a/SE_Founders');r=p/'registry'
def append(name,lines):
 with (r/name).open('a',encoding='utf-8',newline='') as f:
  for line in lines.strip().splitlines(): f.write(line.replace('|','\t')+'\n')
append('sources.tsv','''SRC-096|D|Decomposing the GitLab backend database, Part 1: Designing and planning|2022 retrospective|https://about.gitlab.com/blog/path-to-decomposing-gitlab-database-part1/|opened_checked|Cross-database dependencies, mirroring and loose foreign keys
SRC-097|A|PostgreSQL 18: Constraints|18|https://www.postgresql.org/docs/18/ddl-constraints.html|opened_reference|Primary keys, checks, NULL uniqueness, foreign keys
SRC-098|A|SQLite Foreign Key Support|live docs|https://www.sqlite.org/foreignkeys.html|opened_reference|Connection-specific enforcement, referential actions
SRC-099|A|SQLite Quirks, Caveats, and Gotchas|live docs|https://www.sqlite.org/quirks.html|opened_reference|Flexible typing, primary key exceptions
SRC-100|D|GitLab Loose foreign keys|live docs|https://docs.gitlab.com/development/database/loose_foreign_keys/|opened_reference|Asynchronous cleanup after decomposition
SRC-101|D|GitLab CI mirrored tables|live docs|https://docs.gitlab.com/development/database/ci_mirrored_tables/|search_checked_reference|Current mirroring technical documentation
SRC-102|D|GitLab Database Review Guidelines|live docs|https://docs.gitlab.com/development/database_review/|opened_reference|Review scope, orphan cleanup, query plans and evidence; not historic procedure
SRC-103|A|MySQL 8.0 Foreign Key Constraints|8.0|https://dev.mysql.com/doc/refman/8.0/en/create-table-foreign-keys.html|opened_reference|InnoDB index and referential requirements
SRC-104|A|MySQL 8.0 CHECK Constraints|8.0|https://dev.mysql.com/doc/refman/8.0/en/create-table-check-constraints.html|opened_reference|CHECK enforcement and SQL mode
SRC-105|A|SQLite SELECT|live docs|https://www.sqlite.org/lang_select.html|opened_reference|Logical query processing and joins
SRC-106|A|SQLite Built-in Aggregate Functions|live docs|https://www.sqlite.org/lang_aggfunc.html|opened_reference|COUNT, SUM, AVG and NULL
SRC-107|A|PostgreSQL 18 Table Expressions|18|https://www.postgresql.org/docs/18/queries-table-expressions.html|opened_reference|Joins, WHERE, grouping and HAVING
SRC-108|A|MySQL 8.0 Server SQL Modes|8.0|https://dev.mysql.com/doc/refman/8.0/en/sql-mode.html|opened_reference|Dialect and configuration differences''')
append('cases.tsv','''CASE-G026|2022 retrospective; live guidance separate|为容量扩展重新评价跨域依赖|Main与CI分解中镜像项目及命名空间必要字段，异步关联清理|公开工作组及现行数据库审查规则，实际调度未知|B04A_historical_article_checked|SRC-016,SRC-096,SRC-100,SRC-101,SRC-102|C15,C16,C17,C25,C28|具体成本、人员及收益未核验；现行指南不得回推历史''')
append('claims.tsv','''CL-027|CASE-G026|分解回顾描述CI对项目和命名空间依赖，保留必要列镜像并周期检查修复差异|checked|SRC-096,SRC-101|公司公开工程文章；不推断收益或当前运行细节
CL-028|CASE-G026|分解后普通外键不跨服务器；GitLab采用异步关联清理|checked|SRC-096,SRC-100|适用延迟一致性；不推广到强资金不变量
CL-029|CASE-G026|现行数据库审查指南要求旧表加外键前处理孤儿记录并审查查询与迁移证据|checked_current_only|SRC-102|现行指导非2022年实际组织执行证据''')
