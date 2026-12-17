"""L73-02: synthetic version-bound evidence and exact cash scenarios. No external access."""
from contextlib import closing
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory
import sqlite3, sys

def lab73():
    required=('A','B','C','D')
    with TemporaryDirectory() as d, closing(sqlite3.connect(Path(d)/'diligence.db')) as db, db:
        db.execute('CREATE TABLE evidence (gate TEXT, version TEXT, seq INTEGER, expires INTEGER, verified INTEGER CHECK(verified IN (0,1)), result TEXT CHECK(result IN (\'PASS\',\'FAIL\')), PRIMARY KEY(gate,version,seq))')
        def put(g,v,seq,exp,verified,result):
            db.execute('INSERT INTO evidence VALUES (?,?,?,?,?,?)',(g,v,seq,exp,verified,result))
        def assess(v,now):
            states={}
            for g in required:
                row=db.execute('SELECT expires,verified,result FROM evidence WHERE gate=? AND version=? ORDER BY seq DESC LIMIT 1',(g,v)).fetchone()
                states[g]=row[2] if row and row[0]>=now and row[1]==1 else 'UNKNOWN'
            return states,all(x=='PASS' for x in states.values())
        for g in ('A','C','D'): put(g,'v1',1,20,1,'PASS')
        s,ok=assess('v1',10); assert s=={'A':'PASS','B':'UNKNOWN','C':'PASS','D':'PASS'} and not ok
        put('B','v1',1,9,1,'PASS'); assert assess('v1',10)[0]['B']=='UNKNOWN'
        put('B','v1',2,20,0,'PASS'); assert assess('v1',10)[0]['B']=='UNKNOWN'
        put('B','v1',3,20,1,'PASS'); put('D','v1',2,20,1,'FAIL')
        s,ok=assess('v1',10); assert s['D']=='FAIL' and not ok
        for g in ('B','C','D'): put(g,'v2',1,20,1,'PASS')
        s,ok=assess('v2',10); assert s['A']=='UNKNOWN' and not ok
        put('A','v2',1,20,1,'PASS'); assert assess('v2',10)[1]
        assert not assess('v2',21)[1]
        put('A','v2',2,30,0,'PASS'); assert not assess('v2',10)[1] # no fall back to older pass
    def cash(n,rev,cost,fixed): return n*(F(rev)-F(cost))-fixed
    outcomes=[cash(*x) for x in [(10000,'.25','.15',12000),(100000,'.25','.15',12000),(100000,'.22','.19',16000),(100000,'.25','.09',14000)]]
    assert outcomes==[-11000,-2000,-13000,2000]
    assert cash(200000,'.22','.19',16000)==-10000
    assert F(12000)/F('.10')==120000
    review=F(100000*30,2*3600); gap=review-240
    assert review==F(1250,3) and gap==F(530,3)
    delayed=6+F(150000-6*13000,5000); assert delayed==F(102,5)
    return {'initial':'BLOCK missing B','stale_and_unverified':'BLOCK','latest_failure':'BLOCK D','new_version':'BLOCK missing A','all_verified':'PASS v2','expiry_and_new_unverified':'BLOCK','cash_usd':[int(x) for x in outcomes],'break_even_tasks':120000,'review_hours':str(review),'gap_hours':str(gap),'delayed_runway_months':str(delayed)}
LABS={'L73-02':lab73}
if __name__=='__main__':
    for k in sys.argv[1:] or LABS:
        print(k,LABS[k]())
