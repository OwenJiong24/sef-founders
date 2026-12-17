"""L23-01: local rollback vs independent side effect. No network or files."""
import sqlite3
import sys
print('Python',sys.version.split()[0], 'SQLite',sqlite3.sqlite_version)
db=sqlite3.connect(':memory:', isolation_level=None)
db.execute('CREATE TABLE accounts(id TEXT PRIMARY KEY, cents INTEGER NOT NULL)')
db.execute("INSERT INTO accounts VALUES ('A',10000),('B',0)")
def balance(): return dict(db.execute('SELECT id,cents FROM accounts'))
db.execute('BEGIN')
db.execute("UPDATE accounts SET cents=cents-4000 WHERE id='A'")
print('Uncommitted:',balance());assert balance()=={'A':6000,'B':0}
db.execute('ROLLBACK');print('After rollback:',balance());assert balance()=={'A':10000,'B':0}
db.execute('CREATE TABLE refunds(id TEXT PRIMARY KEY,cents INTEGER NOT NULL)')
provider={}
db.execute('BEGIN');db.execute("INSERT INTO refunds VALUES ('R1',4000)")
provider['R1']=4000  # simulated independent side effect, NOT a provider API
# Simulate unknown outcome and rollback local record.
db.execute('ROLLBACK')
count=db.execute('SELECT COUNT(*) FROM refunds').fetchone()[0]
print('Local records:',count,'Simulated provider:',provider)
assert count==0 and provider=={'R1':4000}
db.close(); print('PASS: local rollback does not roll back independent state')
