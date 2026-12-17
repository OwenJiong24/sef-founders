"""L71-02: synthetic rules, shadow baseline and sequential SQLite cutover.
No production services, identities, credentials or concurrent/external effects.
"""
import sqlite3, tempfile, sys
from pathlib import Path
from fractions import Fraction
from contextlib import closing


def lab71():
    # Fixed expected universe and outputs; independent of the implementation functions.
    spec={'buyer':900,'seller':900,'callback':900,'nightly':900}
    planned={'buyer','seller','callback'}
    old={'buyer':lambda:1000-100,'seller':lambda:1000-100,
         'callback':lambda:1000-100,'nightly':lambda:1000}
    new={k:lambda:1000-100 for k in spec}
    assert set(old)==set(new)==set(spec)
    missing=sorted(set(spec)-planned);assert missing==['nightly']
    with tempfile.TemporaryDirectory() as tmp, closing(sqlite3.connect(Path(tmp)/'fixture.db')) as db:
        db.executescript('''CREATE TABLE orders(id TEXT PRIMARY KEY, owner TEXT, epoch INTEGER, ceiling INTEGER);
        CREATE TABLE refunds(cmd TEXT PRIMARY KEY, order_id TEXT, cents INTEGER CHECK(cents>0));
        INSERT INTO orders VALUES ('O7','legacy',1,900);''')
        def count():return db.execute('SELECT count(*) FROM refunds').fetchone()[0]
        before=count()
        delta={k:(old[k](),new[k](),v) for k,v in spec.items() if old[k]()!=new[k]() or new[k]()!=v}
        assert delta=={'nightly':(1000,900,900)} and count()==before==0
        def submit(cmd, path, epoch, cents):
            with db:
                db.execute('BEGIN IMMEDIATE')
                owner, current, ceiling=db.execute('SELECT owner,epoch,ceiling FROM orders WHERE id=?',('O7',)).fetchone()
                if (path,epoch)!=(owner,current):return 'stale_or_wrong_owner'
                if cents<=0:return 'invalid_amount'
                prior=db.execute('SELECT order_id,cents FROM refunds WHERE cmd=?',(cmd,)).fetchone()
                if prior:return 'replay' if prior==('O7',cents) else 'conflict'
                total=db.execute('SELECT coalesce(sum(cents),0) FROM refunds WHERE order_id=?',('O7',)).fetchone()[0]
                if total+cents>ceiling:return 'ceiling'
                db.execute('INSERT INTO refunds VALUES (?,?,?)',(cmd,'O7',cents));return 'accepted'
        observed=[submit('a','legacy',1,100)]
        with db:
            n=db.execute("UPDATE orders SET owner='new',epoch=2 WHERE id='O7' AND owner='legacy' AND epoch=1").rowcount
            assert n==1
        observed += [submit('b','legacy',1,100),submit('a','new',2,100),submit('a','new',2,101),submit('b','new',2,200),submit('c','new',2,601),submit('d','legacy',2,100),submit('e','new',2,0)]
        expected=['accepted','stale_or_wrong_owner','replay','conflict','accepted','ceiling','stale_or_wrong_owner','invalid_amount']
        assert observed==expected and count()==2
        assert db.execute('SELECT sum(cents) FROM refunds').fetchone()[0]==300
        assert [6000*12,24000+6000*3+3000*9,65000+6000*6+2500*6]==[72000,69000,116000]
        assert 69000+2*2500==74000 and 3+24000//3000==11 and Fraction(3000,1200)==Fraction(5,2)
        return {'missing_paths':missing,'rule_delta':delta,'shadow_writes':before,'outcomes':observed,'refund_rows':count(),'refund_total_cents':300,'year_costs_usd':[72000,69000,116000],'incremental_with_incidents':74000,'payback_month':11}

LABS={'L71-02':lab71}
if __name__=='__main__':
    for k,fn in LABS.items():
        if len(sys.argv)==1 or sys.argv[1]==k:print(k,fn())
