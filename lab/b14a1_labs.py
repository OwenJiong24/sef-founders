"""L70-02: local sequential SQLite specimen with synthetic provider records, no money moves."""
from contextlib import closing
import sqlite3, tempfile, sys
from pathlib import Path
from fractions import Fraction

def lab70():
    with tempfile.TemporaryDirectory() as tmp, closing(sqlite3.connect(Path(tmp)/'market.db')) as db, db:
        db.executescript('''PRAGMA foreign_keys=ON;
        CREATE TABLE product(id TEXT PRIMARY KEY,seller TEXT NOT NULL,price INTEGER NOT NULL,stock INTEGER NOT NULL CHECK(stock>=0));
        CREATE TABLE orders(id TEXT PRIMARY KEY, seller TEXT NOT NULL, buyer TEXT NOT NULL, unit INTEGER NOT NULL,qty INTEGER NOT NULL,discount INTEGER NOT NULL,shipping INTEGER NOT NULL,tax INTEGER NOT NULL,total INTEGER NOT NULL,currency TEXT NOT NULL,policy TEXT NOT NULL);
        CREATE TABLE payment(provider TEXT, object TEXT, order_id TEXT UNIQUE REFERENCES orders(id), amount INTEGER NOT NULL,currency TEXT NOT NULL, PRIMARY KEY(provider,object));
        CREATE TABLE event(provider TEXT,id TEXT,object TEXT, order_id TEXT, amount INTEGER,currency TEXT,PRIMARY KEY(provider,id));
        CREATE TABLE event_observation(seq INTEGER PRIMARY KEY, provider TEXT,id TEXT,object TEXT,order_id TEXT,amount INTEGER,currency TEXT,decision TEXT NOT NULL);
        CREATE TABLE refund(id TEXT PRIMARY KEY,order_id TEXT REFERENCES orders(id),amount INTEGER CHECK(amount>0));
        INSERT INTO product VALUES('mug','A',2000,2);''')
        def order(oid, qty):
            if type(qty) is not int or qty<=0: return False
            with db:
                row=db.execute('SELECT seller,price FROM product WHERE id=?',('mug',)).fetchone()
                if db.execute('UPDATE product SET stock=stock-? WHERE id=? AND stock>=?',(qty,'mug',qty)).rowcount!=1:return False
                price=row[1];discount,shipping,tax=500,500,280
                db.execute('INSERT INTO orders VALUES(?,?,?,?,?,?,?,?,?,?,?)',(oid,row[0],'buyer',price,qty,discount,shipping,tax,qty*price-discount+shipping+tax,'USD','v1'))
                return True
        assert order('o1',2) and not order('o2',1) and not order('negative',-1) and not order('zero',0)
        with db:db.execute('UPDATE product SET price=2500')
        def view(seller):return db.execute('SELECT total FROM orders WHERE id=? AND seller=?',('o1',seller)).fetchone()
        assert view('A')==(4280,) and view('B') is None
        def capture(event_id, object_id, amount, currency='USD'):
            data=('P',event_id,object_id,'o1',amount,currency)
            with db:
                existing=db.execute('SELECT * FROM event WHERE provider=? AND id=?',data[:2]).fetchone()
                if existing: decision='duplicate_event' if existing==data else 'event_conflict'
                else:
                    # Persist the first observed payload even when it cannot authorize a payment write.
                    db.execute('INSERT INTO event VALUES(?,?,?,?,?,?)',data)
                    if (amount,currency)!=db.execute('SELECT total,currency FROM orders WHERE id=?',('o1',)).fetchone(): decision='mismatch'
                    else:
                        prior=db.execute('SELECT provider,object,order_id,amount,currency FROM payment WHERE order_id=?',('o1',)).fetchone()
                        expected=('P',object_id,'o1',amount,currency)
                        if prior and prior!=expected: decision='payment_conflict'
                        elif prior: decision='same_fact'
                        else:
                            db.execute('INSERT INTO payment VALUES(?,?,?,?,?)',expected);decision='captured'
                # Append each synthetic observation including conflicting payloads, with its disposition.
                db.execute('INSERT INTO event_observation(provider,id,object,order_id,amount,currency,decision) VALUES(?,?,?,?,?,?,?)',(*data,decision))
                return decision
        outcomes=[capture('e1','p1',4280),capture('e1','p1',4280),capture('e2','p1',4280),capture('e3','p1',4279),capture('e4','p1',4280,'EUR'),capture('e5','p2',4280),capture('e3','p1',4280)]
        assert outcomes==['captured','duplicate_event','same_fact','mismatch','mismatch','payment_conflict','event_conflict']
        assert db.execute('SELECT COUNT(*) FROM payment').fetchone()==(1,)
        assert db.execute('SELECT COUNT(*) FROM event').fetchone()==(5,)
        assert db.execute('SELECT amount FROM event WHERE id=?',('e3',)).fetchone()==(4279,)
        assert db.execute('SELECT amount,decision FROM event_observation WHERE id=? ORDER BY seq',('e3',)).fetchall()==[(4279,'mismatch'),(4280,'event_conflict')]
        assert db.execute('SELECT COUNT(*) FROM event_observation').fetchone()==(7,)
        # Simulates a completed refund; no external or pending refund operation in this specimen.
        def refund(key,amount):
            with db:
                prior=db.execute('SELECT order_id,amount FROM refund WHERE id=?',(key,)).fetchone()
                if prior:return 'duplicate' if prior==('o1',amount) else 'conflict'
                paid=db.execute('SELECT amount FROM payment WHERE order_id=?',('o1',)).fetchone()[0]
                used=db.execute('SELECT COALESCE(SUM(amount),0) FROM refund WHERE order_id=?',('o1',)).fetchone()[0]
                if amount<=0 or used+amount>paid:return 'denied'
                db.execute('INSERT INTO refund VALUES(?,?,?)',(key,'o1',amount));return 'recorded'
        refunds=[refund('r1',1890),refund('r1',1890),refund('r2',3000),refund('r1',1800)]
        assert refunds==['recorded','duplicate','denied','conflict']
        assert db.execute('SELECT SUM(amount) FROM refund').fetchone()==(1890,)
        # Separate fixed synthetic provider fixture; total equality hides two item-level errors.
        internal={('x','USD'):100,('y','USD'):200}; external={('x','USD'):110,('y','USD'):190}
        delta={k:external[k]-internal[k] for k in internal};assert sum(delta.values())==0 and delta=={('x','USD'):10,('y','USD'):-10}
        gross, seller, commission,tax,fee=4280,3650,350,280,150
        assert gross==seller+commission+tax
        assert gross-1890==(seller-1575)+(commission-175)+(tax-140)==2390
        assert commission-175-fee==25
        allocation=[100//3+int(i<100%3) for i in range(3)];assert allocation==[34,33,33]
        contribution=Fraction(40,10)-Fraction(5,2);assert contribution==Fraction(3,2)
        assert 1800/contribution/30==40 and 1800/Fraction(3,4)/30==80
        return {'snapshot_cents':view('A')[0],'stock':db.execute('SELECT stock FROM product').fetchone()[0],'capture':outcomes,'unique_event_ids':5,'observations':7,'refund':refunds,'net_buyer_cents':2390,'seller_recovery_cents':1575,'contribution_after_refund_cents':25,'offsetting_errors':[10,-10],'discount_allocation':allocation,'break_even_orders_per_day':[40,80]}
LABS={'L70-02':lab70}
if __name__=='__main__':
    for k,fn in LABS.items():
        if len(sys.argv)==1 or sys.argv[1]==k:print(k,fn())
