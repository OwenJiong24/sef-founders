"""L74-02: synthetic decision ledger, queue and fully loaded cost; sequential local SQLite."""
from contextlib import closing
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory
import sqlite3, sys

def lab74():
    with TemporaryDirectory() as folder:
        path=Path(folder)/'decisions.db'
        db=sqlite3.connect(path)
        db.executescript('''
        CREATE TABLE policy(scope TEXT PRIMARY KEY, version INTEGER NOT NULL);
        CREATE TABLE decision(id INTEGER PRIMARY KEY, question TEXT NOT NULL, scope TEXT NOT NULL,
          version INTEGER NOT NULL, tier TEXT NOT NULL CHECK(tier IN ('business','specialist')),
          state TEXT NOT NULL DEFAULT 'pending' CHECK(state IN ('pending','approved')),
          UNIQUE(question,scope,version,tier));
        CREATE TABLE request(id TEXT PRIMARY KEY, decision_id INTEGER NOT NULL REFERENCES decision(id));
        CREATE TABLE capacity(id INTEGER PRIMARY KEY CHECK(id=1), remaining INTEGER CHECK(remaining>=0));
        INSERT INTO policy VALUES ('US',1),('EU',1);
        INSERT INTO capacity VALUES(1,2);
        ''')
        db.execute('PRAGMA foreign_keys=ON')
        def submit(rid,question,scope,version,tier):
            with db:
                db.execute('INSERT INTO decision(question,scope,version,tier) VALUES(?,?,?,?) ON CONFLICT DO NOTHING',(question,scope,version,tier))
                did=db.execute('SELECT id FROM decision WHERE question=? AND scope=? AND version=? AND tier=?',(question,scope,version,tier)).fetchone()[0]
                old=db.execute('SELECT decision_id FROM request WHERE id=?',(rid,)).fetchone()
                if old:
                    if old[0]!=did: raise ValueError('conflicting request identity')
                    return did
                db.execute('INSERT INTO request VALUES(?,?)',(rid,did))
                return did
        a=submit('A','shipping','US',1,'business')
        b=submit('B','shipping','US',1,'business')
        c=submit('C','shipping','EU',1,'business')
        d=submit('D','shipping','US',1,'specialist')
        assert a==b and len({a,c,d})==3
        assert submit('A','shipping','US',1,'business')==a
        try: submit('A','different','US',1,'business')
        except ValueError: pass
        else: raise AssertionError('conflicting request accepted')
        assert db.execute('SELECT count(*) FROM request').fetchone()[0]==4
        assert db.execute('SELECT count(*) FROM decision').fetchone()[0]==3
        def approve(did,actor,verified):
            with db:
                row=db.execute('SELECT d.state,d.tier,d.version,p.version FROM decision d JOIN policy p ON p.scope=d.scope WHERE d.id=?',(did,)).fetchone()
                if not row or row[2]!=row[3]: return 'stale_or_missing'
                if row[0]=='approved': return 'already_approved'
                if not verified or actor!=('expert' if row[1]=='specialist' else 'founder'): return 'blocked_role_or_evidence'
                if db.execute('UPDATE capacity SET remaining=remaining-1 WHERE id=1 AND remaining>0').rowcount!=1: return 'blocked_capacity'
                db.execute("UPDATE decision SET state='approved' WHERE id=?",(did,))
                return 'approved'
        outcomes=[approve(a,'agent',True),approve(d,'founder',True),approve(a,'founder',True),approve(a,'founder',True)]
        assert outcomes==['blocked_role_or_evidence','blocked_role_or_evidence','approved','already_approved']
        db.execute("UPDATE policy SET version=2 WHERE scope='US'");db.commit()
        e=submit('E','shipping','US',2,'business'); assert e not in (a,c,d)
        outcomes += [approve(a,'founder',True),approve(e,'founder',False),approve(e,'founder',True),approve(c,'founder',True)]
        assert outcomes[4:]==['stale_or_missing','blocked_role_or_evidence','approved','blocked_capacity']
        db.close()
        with closing(sqlite3.connect(path)) as reopened, reopened:
            assert reopened.execute('SELECT count(*) FROM request').fetchone()[0]==5
            assert reopened.execute("SELECT count(*) FROM decision WHERE state='approved'").fetchone()[0]==2
            assert reopened.execute('SELECT remaining FROM capacity').fetchone()[0]==0
            valid=reopened.execute("SELECT d.id FROM decision d JOIN policy p ON d.scope=p.scope AND d.version=p.version WHERE d.state='approved'").fetchall()
            assert valid==[(e,)]
    light=F(60+12*60,30); strong=F(180+4*60,27)
    assert (light,strong)==(26,F(140,9))
    backlog=0
    for _ in range(5): backlog=max(0,backlog+10-8)
    assert backlog==10
    recovery=[backlog]
    for _ in range(5): recovery.append(max(0,recovery[-1]+4-6))
    assert recovery==[10,8,6,4,2,0]
    assert (F(20,50),F(20,35))==(F(2,5),F(4,7))
    return {'requests':5,'decision_groups':4,'approval_outcomes':outcomes,'current_approvals':1,'reopened':True,'fully_loaded_usd':[str(light),str(strong)],'backlog_after_five_days':backlog,'recovery_queue':recovery,'acceptance_ratios':['2/5','4/7']}

LABS={'L74-02':lab74}
if __name__=='__main__':
    for k in sys.argv[1:] or LABS: print(k, LABS[k]())
