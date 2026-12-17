"""L72-02: sequential isolated SQLite restoration and reconciliation, synthetic facts.
No provider calls, credentials, production data or concurrency. Same-author fixture/oracle.
"""
import sqlite3, tempfile, sys
from pathlib import Path
from fractions import Fraction
from contextlib import closing

def lab72():
    provider={f'P{i:03}':(f'O{i:03}',1000,'USD','captured') for i in range(1,101)}
    archive={f'P{i:03}':(f'O{i:03}',1000,'USD','captured') for i in range(51,91)}
    with tempfile.TemporaryDirectory() as tmp, closing(sqlite3.connect(Path(tmp)/'snapshot.db')) as source, closing(sqlite3.connect(Path(tmp)/'restore.db')) as restored:
        source.execute('CREATE TABLE payments(op TEXT PRIMARY KEY, order_id TEXT NOT NULL UNIQUE, cents INTEGER NOT NULL CHECK(cents>0), currency TEXT NOT NULL, state TEXT NOT NULL)')
        with source:
            source.executemany('INSERT INTO payments VALUES (?,?,?,?,?)',[(k,*((v[0],900,v[2],v[3]) if i in (49,50) else v)) for i,(k,v) in enumerate(provider.items(),1) if i<=50])
        source.backup(restored)
        assert restored.execute('PRAGMA integrity_check').fetchone()==('ok',)
        def classify():
            local={x[0]:x[1:] for x in restored.execute('SELECT * FROM payments')}
            return {'match':sorted(k for k in provider.keys()&local.keys() if provider[k]==local[k]),'conflict':sorted(k for k in provider.keys()&local.keys() if provider[k]!=local[k]),'missing':sorted(provider.keys()-local.keys()),'local_only':sorted(local.keys()-provider.keys())}
        def counts(c):return {k:len(v) for k,v in c.items()}
        initial=classify();assert counts(initial)=={'match':48,'conflict':2,'missing':50,'local_only':0}
        def repair():
            n=0; blocked=[]
            with restored:
                for k in classify()['missing']:
                    if archive.get(k)==provider[k]:
                        # Do not overwrite a different operation already associated with the order.
                        if restored.execute('SELECT 1 FROM payments WHERE order_id=?',(provider[k][0],)).fetchone():
                            blocked.append(k);continue
                        n+=restored.execute('INSERT INTO payments VALUES (?,?,?,?,?)',(k,*provider[k])).rowcount
            return n,blocked
        added=[repair(),repair()];assert added==[(40,[]),(0,[])]
        final=classify();assert counts(final)=={'match':88,'conflict':2,'missing':10,'local_only':0}
        assert final['conflict']==['P049','P050'] and final['missing']==[f'P{i:03}' for i in range(91,101)]
        with restored:restored.execute('INSERT INTO payments VALUES (?,?,?,?,?)',('LOCAL','O999',200,'USD','captured'))
        assert classify()['local_only']==['LOCAL'] and repair()==(0,[])
        # Fault injection: make one repairable provider operation missing again,
        # while a different local operation occupies the same unique order.
        with restored:
            restored.execute("DELETE FROM payments WHERE op='P051'")
            restored.execute('INSERT INTO payments VALUES (?,?,?,?,?)',('COLLISION','O051',1000,'USD','captured'))
        assert repair()==(0,['P051'])
        assert 'P051' in classify()['missing'] and 'COLLISION' in classify()['local_only']
        with restored:restored.execute("DELETE FROM payments WHERE op='COLLISION'")
        assert repair()==(1,[]) and repair()==(0,[])
        assert source.execute('SELECT count(*) FROM payments').fetchone()==(50,)
        assert sum(v[1] for v in provider.values())==100000
        def clearance(b,a,c):return Fraction(b,c-a) if c>a else None
        assert clearance(1200,200,500)==4 and clearance(1200,200,180) is None
        assert (6*600,6*450)==(3600,2700)
        return {'initial':counts(initial),'repairs':[n for n,_ in added],'order_collision_blocked':True,'final':counts(final),'local_only_detected':True,'snapshot_unchanged':True,'provider_cents':100000,'backlog_hours':4,'overloaded_clearance':None,'modeled_cost_usd':[3600,2700]}
LABS={'L72-02':lab72}
if __name__=='__main__':
    for k,fn in LABS.items():
        if len(sys.argv)==1 or sys.argv[1]==k:print(k,fn())
