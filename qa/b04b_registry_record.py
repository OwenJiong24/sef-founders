from pathlib import Path
import csv
p=Path(__file__).resolve().parents[1]/'registry'
def append(name, data):
    f=p/name; old=list(csv.reader(f.open(),delimiter='\t')); ids={r[0] for r in old}
    with f.open('a',newline='') as out:
        w=csv.writer(out,delimiter='\t')
        for line in data.strip().splitlines():
            r=line.split('|');assert len(r)==len(old[0]),r
            if r[0] not in ids:w.writerow(r)
append('sources.tsv','''SRC-110|A|PostgreSQL 18 Multicolumn Indexes|18|https://www.postgresql.org/docs/18/indexes-multicolumn.html|search_checked_reference|Composite B-tree access patterns and skip scan caveats
SRC-111|A|SQLite EXPLAIN QUERY PLAN|live docs|https://www.sqlite.org/eqp.html|search_checked_reference|Plan scan and search output
SRC-112|A|PostgreSQL 18 MVCC introduction|18|https://www.postgresql.org/docs/18/mvcc-intro.html|search_checked_reference|Read visibility and locking
SRC-113|A|SQLite Write-Ahead Logging|live docs|https://www.sqlite.org/wal.html|search_checked_reference|Reader writer behavior and single writer
SRC-114|A|PostgreSQL 18 WAL configuration|18|https://www.postgresql.org/docs/18/runtime-config-wal.html|search_checked_reference|WAL durability configuration and checkpoints
SRC-115|A|PostgreSQL 18 Continuous Archiving and PITR|18|https://www.postgresql.org/docs/18/continuous-archiving.html|search_checked_reference|Base backup and continuous WAL sequence
SRC-116|A|SQLite Backup API|live docs|https://www.sqlite.org/backup.html|search_checked_reference|Online backup mechanism for teaching lab
SRC-117|A|Redis persistence|live docs|https://redis.io/docs/latest/manual/persistence/|search_checked_reference|Configurable persistence
SRC-118|B|Redis cache invalidation|live docs|https://redis.io/glossary/cache-invalidation/|search_checked_reference|Invalidating stale entries
SRC-119|A|Redis key eviction|live docs|https://redis.io/docs/latest/reference/eviction/|search_checked_reference|Memory eviction policies
SRC-120|A|MongoDB reference data in schema|live docs|https://www.mongodb.com/docs/manual/data-modeling/referencing/|search_checked_reference|Document modeling and references
SRC-121|A|Elastic near real-time search|live docs|https://www.elastic.co/docs/manage-data/data-store/near-real-time-search|search_checked_reference|Refresh and visibility
SRC-122|A|pgvector project README|live repository documentation|https://github.com/pgvector/pgvector|search_checked_reference|Exact versus approximate vector retrieval; version not pinned
SRC-123|A|BigQuery overview|live docs|https://docs.cloud.google.com/bigquery/docs/introduction|search_checked_reference|Columnar analytical storage''')
append('claims.tsv','''CL-030|CASE-G005|2017复盘指出测试环境存储速度是恢复瓶颈，借助测试数据副本恢复|checked|SRC-015|仅描述历史恢复路径；不推断收入影响
CL-031|CASE-G005|2017复盘记载公开恢复进展及对外沟通|checked|SRC-015|具体人员调度及客户留存未知''')
