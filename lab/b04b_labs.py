"""Isolated teaching experiments. Python stdlib, no production connections."""
import sqlite3, tempfile, sys, math
from pathlib import Path
from contextlib import closing

def internals():
    with tempfile.TemporaryDirectory() as d, closing(sqlite3.connect(Path(d)/'lab.db', timeout=0)) as a, closing(sqlite3.connect(Path(d)/'lab.db', timeout=0)) as b:
        assert a.execute('PRAGMA journal_mode=WAL').fetchone()[0]=='wal'
        a.execute('CREATE TABLE orders(id INTEGER PRIMARY KEY,seller_id INTEGER,created_at INTEGER)')
        a.executemany('INSERT INTO orders VALUES(?,?,?)',[(i,i%100,i) for i in range(20000)])
        a.commit()
        q='SELECT id,created_at FROM orders WHERE seller_id=7 AND created_at>=9000 ORDER BY created_at'
        before=a.execute('EXPLAIN QUERY PLAN '+q).fetchall(); result=a.execute(q).fetchall()
        a.execute('CREATE INDEX idx_seller_time ON orders(seller_id,created_at)');a.commit()
        after=a.execute('EXPLAIN QUERY PLAN '+q).fetchall()
        assert result==a.execute(q).fetchall() and len(result)==110
        assert any('SCAN' in r[-1] for r in before) and any('idx_seller_time' in r[-1] for r in after)
        a.execute('BEGIN'); old=a.execute('SELECT seller_id FROM orders WHERE id=7').fetchone()[0]
        b.execute('UPDATE orders SET seller_id=9 WHERE id=7'); b.commit()
        still_old=a.execute('SELECT seller_id FROM orders WHERE id=7').fetchone()[0];a.commit()
        new=a.execute('SELECT seller_id FROM orders WHERE id=7').fetchone()[0]
        assert (old,still_old,new)==(7,7,9)
        a.execute('BEGIN IMMEDIATE'); busy=False
        try: b.execute('BEGIN IMMEDIATE')
        except sqlite3.OperationalError as e: busy='locked' in str(e).lower()
        finally: a.rollback();b.rollback()
        assert busy
        return dict(before=[r[-1] for r in before],after=[r[-1] for r in after],matching_rows=len(result),snapshot=[old,still_old,new],second_writer_busy=busy)

def lifecycle():
    with tempfile.TemporaryDirectory() as d, closing(sqlite3.connect(Path(d)/'live.db')) as live, closing(sqlite3.connect(Path(d)/'backup.db')) as backup, closing(sqlite3.connect(Path(d)/'restore.db')) as restored:
        live.executescript("CREATE TABLE orders(id INTEGER PRIMARY KEY,total_cents INTEGER,source TEXT); INSERT INTO orders VALUES(1,10000,'verified_usd'),(2,2200,'unknown_import'); ALTER TABLE orders ADD COLUMN currency TEXT;")
        live.commit()
        q="UPDATE orders SET currency='USD' WHERE currency IS NULL AND source='verified_usd'"
        first=live.execute(q).rowcount; second=live.execute(q).rowcount; live.commit()
        assert (first,second)==(1,0)
        prior=live.execute('SELECT id,total_cents,currency FROM orders ORDER BY id').fetchall(); assert prior==[(1,10000,'USD'),(2,2200,None)]
        live.backup(backup)
        live.execute('UPDATE orders SET total_cents=99999 WHERE id=1');live.commit()
        backup.backup(restored)
        actual=restored.execute('SELECT id,total_cents,currency FROM orders ORDER BY id').fetchall()
        assert actual==prior and restored.execute('PRAGMA integrity_check').fetchone()==('ok',)
        return dict(backfill_changes=[first,second],unknown_currency=[r[0] for r in actual if r[2] is None],live_total=live.execute('SELECT SUM(total_cents) FROM orders').fetchone()[0],restored_rows=actual,integrity='ok')

def derivatives():
    authority={'A':(1,100)};cache={'A':authority['A']};search={'A':authority['A']}
    authority['A']=(2,120);stale=cache['A'][1];assert stale==100 and authority['A'][1]==120
    cache.pop('A');cache['A']=authority['A'];assert cache['A']==(2,120)
    def apply(event):
        key,version,amount=event
        if version>search.get(key,(0,None))[0]:search[key]=(version,amount)
    apply(('A',2,120));apply(('A',1,100));assert search['A']==authority['A']
    authority['B']=(1,80);missing=set(authority)-set(search);assert missing=={'B'}
    search=dict(authority);assert search==authority
    def cosine(a,b):return sum(x*y for x,y in zip(a,b))/(math.hypot(*a)*math.hypot(*b))
    sims=[cosine((1,0),v) for v in [(0.8,0.6),(0,1)]];assert all(math.isclose(a,b) for a,b in zip(sims,[.8,0]))
    exact=set(range(10));approx=set(range(8))|{10,11};recall=len(exact&approx)/len(exact);assert recall==.8
    return dict(stale_price=stale,authority_price=120,version_after_reorder=2,missing_before_rebuild=sorted(missing),rebuild_equal=True,cosine=sims,recall_at_10=recall)
LABS={'L18-01':internals,'L19-01':lifecycle,'L20-01':derivatives}
if __name__=='__main__':
    for k in (sys.argv[1:] or LABS):print(k,'PASS',LABS[k]())
