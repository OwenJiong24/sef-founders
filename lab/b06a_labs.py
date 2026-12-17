"""Offline architecture models. Python 3.10+, standard library only."""
import sqlite3, tempfile, threading, sys
from pathlib import Path
from contextlib import closing
from concurrent.futures import ThreadPoolExecutor

def paths():
    def run(projection, healthy):
        calls=0
        def provider():
            nonlocal calls
            calls+=1
            return healthy
        details=sum(1 for _ in range(100) if projection or provider())
        checkouts=sum(1 for _ in range(3) if provider())
        return details,checkouts,calls
    a=run(False,False); b=run(True,False)
    assert a==(0,0,103) and b==(100,0,3)
    assert run(False,True)==(100,3,103) and run(True,True)==(100,3,3)
    return {'provider_down_sync':a,'provider_down_projection':b,'healthy_both_confirm_checkout':True}

def boundaries():
    with tempfile.TemporaryDirectory() as tmp:
        db=Path(tmp)/'domain.sqlite'
        with closing(sqlite3.connect(db)) as c, c:
            c.executescript('''CREATE TABLE catalog(id TEXT PRIMARY KEY, price INT NOT NULL);
            CREATE TABLE orders(id TEXT PRIMARY KEY, product_id TEXT, purchase_price INT NOT NULL);
            CREATE TABLE money(id TEXT PRIMARY KEY, captured INT, confirmed INT, reserved INT,
              CHECK(confirmed>=0 AND reserved>=0 AND confirmed+reserved<=captured));
            CREATE TABLE operation(id TEXT PRIMARY KEY, amount INT CHECK(amount>0));
            INSERT INTO catalog VALUES('P1',4000);
            INSERT INTO orders SELECT 'O1',id,price FROM catalog;
            UPDATE catalog SET price=5000 WHERE id='P1';
            INSERT INTO money VALUES('O1',10000,2000,3000);''')
            assert c.execute('SELECT purchase_price FROM orders').fetchone()[0]==4000
            assert c.execute('SELECT price FROM catalog').fetchone()[0]==5000
            old=c.execute('SELECT captured-confirmed-reserved FROM money').fetchone()[0]
        assert old==5000 and 4000<=old and 8000>old
        barrier=threading.Barrier(2)
        def reserve(key):
            with closing(sqlite3.connect(db,timeout=10)) as c:
                barrier.wait(timeout=5)
                with c:
                    changed=c.execute('UPDATE money SET reserved=reserved+? WHERE id=? AND captured-confirmed-reserved>=?',(4000,'O1',4000)).rowcount
                    if changed:c.execute('INSERT INTO operation VALUES(?,?)',(key,4000))
                return changed
        with ThreadPoolExecutor(max_workers=2) as ex:
            results=list(ex.map(reserve,['R1','R2']))
        with closing(sqlite3.connect(db)) as c, c:
            available=c.execute('SELECT captured-confirmed-reserved FROM money').fetchone()[0]
            count=c.execute('SELECT COUNT(*) FROM operation').fetchone()[0]
        assert sorted(results)==[0,1] and available==1000 and count==1
        return {'catalog_price':5000,'order_snapshot':4000,'naive_checks_both_pass':True,'atomic_success_count':sum(results),'new_reservations':count,'available':available}
LABS={'L27-02':paths,'L29-02':boundaries}
if __name__=='__main__':
    for k in ([sys.argv[1]] if len(sys.argv)>1 else LABS): print(k,'PASS',LABS[k]())
