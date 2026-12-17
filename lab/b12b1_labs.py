"""L61-02: deterministic recovery specimen, no network or real model.
Run with Python 3.10+; temporary SQLite files removed on exit.
"""
from contextlib import closing
from tempfile import TemporaryDirectory
from pathlib import Path
from fractions import Fraction as F
import hashlib, sqlite3, sys

def lab61():
    with TemporaryDirectory() as d:
        jpath, spath = Path(d)/'journal.db', Path(d)/'service.db'
        with closing(sqlite3.connect(jpath)) as j, j:
            j.execute('CREATE TABLE task(id TEXT PRIMARY KEY, fingerprint TEXT, state TEXT)')
            fp=hashlib.sha256(b'report for shop 1').hexdigest()
            j.execute('INSERT INTO task VALUES(?,?,?)',('op-1',fp,'prepared'))
        with closing(sqlite3.connect(spath)) as s, s:
            s.execute('CREATE TABLE reports(id TEXT PRIMARY KEY, fingerprint TEXT)')
            s.execute('CREATE TABLE resource(id INTEGER PRIMARY KEY, generation INTEGER, value TEXT)')
            s.execute("INSERT INTO resource VALUES(1,1,'initial')")
        def submit(op, fingerprint):
            with closing(sqlite3.connect(spath)) as s, s:
                s.execute('INSERT INTO reports VALUES(?,?) ON CONFLICT(id) DO NOTHING',(op,fingerprint))
                actual=s.execute('SELECT fingerprint FROM reports WHERE id=?',(op,)).fetchone()[0]
                return actual==fingerprint
        assert submit('op-1',fp)
        # Simulated interruption: no completion update; reopen both databases.
        with closing(sqlite3.connect(jpath)) as j, j:
            op, fingerprint, state=j.execute('SELECT * FROM task').fetchone()
            assert state=='prepared'
            assert submit(op,fingerprint)
            j.execute("UPDATE task SET state='done' WHERE id=?",(op,))
        assert not submit('op-1',hashlib.sha256(b'changed report').hexdigest())
        with closing(sqlite3.connect(spath)) as s, s:
            assert s.execute('SELECT COUNT(*) FROM reports').fetchone()[0]==1
            # Trusted takeover advances the generation at the resource.
            s.execute('UPDATE resource SET generation=2 WHERE id=1 AND generation=1')
            stale=s.execute("UPDATE resource SET value='stale' WHERE id=1 AND generation=1").rowcount
            current=s.execute("UPDATE resource SET value='current' WHERE id=1 AND generation=2").rowcount
            assert (stale,current)==(0,1)
            assert s.execute('SELECT value FROM resource WHERE id=1').fetchone()[0]=='current'
        with closing(sqlite3.connect(jpath)) as j, j: assert j.execute('SELECT state FROM task').fetchone()[0]=='done'
    def cost(cap):
        rounds=sum(p*min(n,cap) for p,n in [(F(1,2),2),(F(3,10),5),(F(1,5),8)])
        accepted=sum(p for p,n in [(F(1,2),2),(F(3,10),5)] if n<=cap)
        c=rounds*F(3,5)+2
        return tuple(float(x) for x in (rounds,c,c/accepted))
    assert cost(8)==(4.1,4.46,5.575) and cost(5)==(3.5,4.1,5.125)
    return {'reports':1,'journal':'done','changed_request_rejected':True,'stale_writes':stale,'current_writes':current,'8_rounds':cost(8),'5_rounds':cost(5)}
LABS={'L61-02':lab61}
if __name__=='__main__':
    for name in sys.argv[1:] or LABS:
        print(name,LABS[name]())
