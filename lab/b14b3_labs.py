"""C75 local capstone specimen, synthetic identities and independent fixture ledgers."""
from contextlib import closing
import sqlite3, sys
from fractions import Fraction as F
from tempfile import TemporaryDirectory
from pathlib import Path

def lab75():
    with TemporaryDirectory() as tmp:
        db=Path(tmp)/'capstone.db'
        with closing(sqlite3.connect(db)) as c, c:
            c.executescript('''CREATE TABLE orders(id TEXT PRIMARY KEY,tenant TEXT NOT NULL,captured INTEGER NOT NULL CHECK(captured>0));
            CREATE TABLE provider(ref TEXT PRIMARY KEY,oid TEXT,cents INTEGER);
            CREATE TABLE local(ref TEXT PRIMARY KEY,oid TEXT,cents INTEGER);
            CREATE TABLE evidence(kind TEXT,version INTEGER,verified INTEGER,PRIMARY KEY(kind,version));''')
            c.executemany('INSERT INTO orders VALUES(?,?,?)',[('O1','A',10000),('O2','A',8000),('O3','B',5000)])
            c.executemany('INSERT INTO provider VALUES(?,?,?)',[('P1','O1',3000),('P2','O2',2000),('P3','O3',1000)])
            c.executemany('INSERT INTO local VALUES(?,?,?)',[('P1','O1',3000),('P3','O3',1500)])
            def read(tenant,oid,allowed=True,mutant=False):
                if not tenant or not allowed: return None
                if mutant:return c.execute('SELECT id FROM orders WHERE id=?',(oid,)).fetchone()
                return c.execute('SELECT id FROM orders WHERE id=? AND tenant=?',(oid,tenant)).fetchone()
            assert read('A','O1')==('O1',) and read('A','O3') is None and read(None,'O1') is None and read('A','O1',False) is None
            # Explicit mutant: remove trusted tenant predicate; negative specimen detects it.
            assert read('A','O3',mutant=True)==('O3',)
            def classify():
                # A refund fact is identified by its reference, not by its order.
                # Keep both order identities in a conflicting observation.
                return {ref:(provider_oid,local_oid,status) for ref,provider_oid,local_oid,status in c.execute('''SELECT p.ref,p.oid,l.oid,CASE WHEN l.ref IS NULL THEN 'missing' WHEN p.oid IS NOT l.oid OR p.cents IS NOT l.cents THEN 'conflict' ELSE 'match' END FROM provider p LEFT JOIN local l ON p.ref=l.ref UNION ALL SELECT l.ref,NULL,l.oid,'local_only' FROM local l LEFT JOIN provider p ON p.ref=l.ref WHERE p.ref IS NULL ORDER BY 1''')}
            assert classify()=={'P1':('O1','O1','match'),'P2':('O2',None,'missing'),'P3':('O3','O3','conflict')}
            # Several refunds can refer to a single order; do not collapse their dispositions.
            c.execute("INSERT INTO provider VALUES('P4','O1',100)")
            c.execute("INSERT INTO local VALUES('P5','O1',100)")
            assert classify()=={'P1':('O1','O1','match'),'P2':('O2',None,'missing'),'P3':('O3','O3','conflict'),'P4':('O1',None,'missing'),'P5':(None,'O1','local_only')}
            # Same reference but wrong order, even when amount agrees, is a conflict.
            c.execute("INSERT INTO local VALUES('P4','O2',100)")
            assert classify()['P4']==('O1','O2','conflict')
            c.execute("DELETE FROM local WHERE ref IN ('P4','P5')")
            c.execute("DELETE FROM provider WHERE ref='P4'")
            def gate(v):
                have={k for k, in c.execute('SELECT kind FROM evidence WHERE version=? AND verified=1',(v,))}
                return {'money','security','recovery'}<=have
            c.execute('INSERT INTO evidence VALUES(?,?,?)',('money',1,0))
            gates=[gate(1)]
            c.execute('UPDATE evidence SET verified=1 WHERE kind=? AND version=1',('money',))
            c.executemany('INSERT INTO evidence VALUES(?,?,?)',[('security',1,1),('recovery',1,1)])
            gates.extend([gate(1),gate(2)])
            assert gates==[False,True,False]
        with closing(sqlite3.connect(db)) as reopened, reopened:
            assert reopened.execute('SELECT COUNT(*) FROM evidence').fetchone()==(3,)
    # Pure policy exercise: unknown outcome permits inquiry or a verified same-key retry only.
    def action(state,same_key,verified_idempotency):
        if state=='UNKNOWN':return 'same_key_retry' if same_key and verified_idempotency else 'inquire'
        return 'separate_review'
    actions=[action('UNKNOWN',False,True),action('UNKNOWN',True,False),action('UNKNOWN',True,True)]
    assert actions==['inquire','inquire','same_key_retry']
    budget=60000-15000; routes={'R':38000,'M':55000,'S':28000}
    feasible=[k for k,v in routes.items() if v<=budget]; assert feasible==['R','S']
    refund=[96*F(15,60)*40*n-250 for n in [1,2]]
    ai=[400*F(10,60)*30*n-500 for n in [F(1,4),F(1,2),1]]
    assert refund==[710,1670] and ai==[0,500,1500] and budget-routes['S']==17000
    assert sum([6000,14000,4000,4000])==routes['S']
    return {'classifications':{'O1':'match','O2':'missing','O3':'conflict'},'tenant_mutant_detected':True,'release_gates':gates,'unknown_policy':actions,'budget_usd':budget,'budget_feasible_routes':feasible,'S_headroom_usd':17000,'refund_net_equivalent_usd':[int(x) for x in refund],'equivalent_payback_months':[str(F(38000,x)) for x in refund],'AI_net_equivalent_usd':[int(x) for x in ai]}

LABS={'L75-02':lab75}
if __name__=='__main__':
    for k in sys.argv[1:] or LABS:print(k,LABS[k]())
