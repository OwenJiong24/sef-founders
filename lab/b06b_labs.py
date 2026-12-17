"""Python 3.10+, SQLite >=3.35; local synthetic data; no external effects."""
import sqlite3, sys
from contextlib import closing
from decimal import Decimal

def architecture():
    whole=(800+200)*3; split=800*3+200; net=whole-split-650
    assert (whole,split,net)==(3000,2600,-250)
    p=Decimal('0.999')**3; assert p==Decimal('0.997002999')
    state=(0,0)
    for version,price in [(9,4500),(8,3500),(9,4500)]:
        if version>state[0]: state=(version,price)
    assert state==(9,4500)
    backlog=(100-80)*60; catchup=backlog//(120-100)
    assert (backlog,catchup)==(1200,60)
    return dict(whole=whole,split=split,net=net,success=str(p),snapshot=state,backlog=backlog,catchup_seconds=catchup)

def patterns():
    def fee(cents,percent):
        if cents<0: raise ValueError('negative amount')
        return cents*percent//100
    calls=[]
    def adapter(raw):
        def capture(key):
            calls.append(key)
            return {'settled':'CAPTURED','accepted':'PENDING','timeout':'UNKNOWN','rejected':'DECLINED'}[raw]
        return capture
    def execute(capture,amount,key,percent=10):
        commission=fee(amount,percent)
        return commission,capture(key)
    assert execute(adapter('settled'),10000,'O1')==(1000,'CAPTURED')
    assert execute(adapter('accepted'),10000,'O2')==(1000,'PENDING')
    # Independent oracle for the observed external response; bad mapping must fail.
    def contract(capture): assert execute(capture,10000,'test')==(1000,'PENDING')
    contract(adapter('accepted'))
    detected=False
    def broken_accepted(key):
        calls.append(key)
        return 'CAPTURED' # incorrect mapping of the same accepted response
    try: contract(broken_accepted)
    except AssertionError: detected=True
    assert detected
    before=len(calls); assert execute(adapter('timeout'),10000,'O3')==(1000,'UNKNOWN')
    assert calls[before:]==['O3']
    assert fee(10000,8)==800 and fee(19,10)==1 and fee(0,10)==0
    try: fee(-1,10)
    except ValueError: pass
    else: raise AssertionError('negative amount accepted')
    return dict(sync='CAPTURED',async_result='PENDING',bad_mapping_detected=detected,unknown_calls=calls[before:],old_fee=1000,new_fee=800)

def migration():
    with closing(sqlite3.connect(':memory:')) as c:
        c.executescript("""CREATE TABLE orders(id TEXT PRIMARY KEY, amount INT, status TEXT, version INT);
        INSERT INTO orders VALUES('A',1000,'PAID',1),('B',2000,'NEW',1);
        ALTER TABLE orders ADD COLUMN payment_state TEXT;""")
        old=c.execute('SELECT id,status,version FROM orders ORDER BY id').fetchall()
        c.execute("UPDATE orders SET payment_state='REFUNDED',status='REFUNDED',version=2 WHERE id='A'")
        updated=[]
        for key,status,version in old:
            updated.append(c.execute('UPDATE orders SET payment_state=? WHERE id=? AND version=? AND payment_state IS NULL',(status,key,version)).rowcount)
        assert updated==[0,1]
        states=c.execute('SELECT id,payment_state FROM orders ORDER BY id').fetchall()
        assert states==[('A','REFUNDED'),('B','NEW')]
        old_amounts=dict(c.execute('SELECT id,amount FROM orders'))
        wrong={'A':2000,'B':1000}
        assert sum(old_amounts.values())==sum(wrong.values()) and old_amounts!=wrong
        c.execute('ALTER TABLE orders DROP COLUMN status')
        try: c.execute('SELECT status FROM orders').fetchall()
        except sqlite3.OperationalError: old_reader_blocked=True
        else: old_reader_blocked=False
        assert old_reader_blocked
    return dict(sqlite=sqlite3.sqlite_version,backfill_rows=updated,states=states,equal_total_wrong_keys=True,old_reader_blocked=True)

LABS={'L30-02':architecture,'L31-02':patterns,'L32-02':migration}
if __name__=='__main__':
    for key in (sys.argv[1:] or LABS): print(key,LABS[key]())
