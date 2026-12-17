"""Offline teaching experiments. No network, real money, broker or consensus protocol."""
import sqlite3,tempfile,sys
from pathlib import Path
from contextlib import closing

def partition():
    a=(1,1); b=a
    a=(2,0)  # Partition: no delivery from A to B.
    stale=b[1]; rejected=None  # Explicit rejection, not success.
    assert stale==1 and a[1]==0 and rejected is None
    for incoming in (a,(1,1),a):
        if incoming[0]>b[0]: b=incoming
    assert b==(2,0)
    backlog=(120-100)*600; drain=backlog//(100-80)
    assert backlog==12000 and drain==600
    return {'stale':stale,'rejected':rejected,'recovered':b,'backlog':backlog,'drain_seconds':drain}

def refund():
    with tempfile.TemporaryDirectory() as d:
        with closing(sqlite3.connect(Path(d)/'local.db')) as l, closing(sqlite3.connect(Path(d)/'provider.db')) as p:
            l.executescript('CREATE TABLE operation(id TEXT PRIMARY KEY, amount INTEGER NOT NULL CHECK(amount>0), state TEXT); CREATE TABLE outbox(id TEXT PRIMARY KEY, op TEXT, sent INT DEFAULT 0); CREATE TABLE inbox(id TEXT PRIMARY KEY, op TEXT NOT NULL); CREATE TABLE effects(id TEXT PRIMARY KEY);')
            p.execute('CREATE TABLE ledger(key TEXT PRIMARY KEY, amount INT)');p.commit()
            def approve(op,event,fail=False,amount=3000):
                with l:
                    l.execute('BEGIN IMMEDIATE')  # serialize local writers in this SQLite specimen
                    prior=l.execute('SELECT amount FROM operation WHERE id=?',(op,)).fetchone()
                    if prior:return 'replay' if prior[0]==amount else 'conflict'
                    used=l.execute("SELECT coalesce(sum(amount),0) FROM operation WHERE state IN ('PENDING','SUCCESS')").fetchone()[0]
                    if amount<=0 or used+amount>4000:return 'capacity'
                    l.execute('INSERT INTO operation VALUES (?,?,\'PENDING\')',(op,amount))
                    l.execute('INSERT INTO outbox(id,op) VALUES (?,?)',(event,op))
                    if fail:raise RuntimeError('before commit')
                    return 'accepted' 
            try:approve('bad','bad-event',True)
            except RuntimeError:pass
            assert l.execute('SELECT COUNT(*) FROM operation').fetchone()[0]==0
            assert l.execute('SELECT COUNT(*) FROM outbox').fetchone()[0]==0
            assert approve('R17','E91')=='accepted'
            assert approve('R17','different-event')=='replay'
            assert approve('R17','different-event',amount=2000)=='conflict'
            assert approve('R18','E92')=='capacity'
            assert approve('R19','E93',amount=0)=='capacity'
            assert l.execute('SELECT count(*) FROM outbox').fetchone()[0]==1
            def publish():
                return l.execute('SELECT id FROM outbox WHERE sent=0').fetchone()[0]
            # Relay crashes after publication, before sent flag; duplicate delivery.
            deliveries=[publish(),publish()]
            with l:l.execute('UPDATE outbox SET sent=1 WHERE id=?',('E91',))
            def receive(e,fail=False,op='R17'):
                with l:
                    l.execute('BEGIN IMMEDIATE')
                    prior=l.execute('SELECT op FROM inbox WHERE id=?',(e,)).fetchone()
                    if prior:return 'duplicate' if prior[0]==op else 'conflict'
                    l.execute('INSERT INTO inbox VALUES (?,?)',(e,op))
                    l.execute('INSERT INTO effects VALUES (?)',(e,))
                    if fail:raise RuntimeError('before consumer commit')
                    return 'accepted' 
            try:receive(deliveries[0],True)
            except RuntimeError:pass
            assert l.execute('SELECT COUNT(*) FROM inbox').fetchone()[0]==0
            assert l.execute('SELECT COUNT(*) FROM effects').fetchone()[0]==0
            assert receive(deliveries[0])=='accepted' and receive(deliveries[1])=='duplicate'
            assert receive(deliveries[1],op='different-operation')=='conflict'
            assert l.execute('SELECT op FROM inbox WHERE id=?',('E91',)).fetchone()==('R17',)
            def provider(key,amount,lose=False):
                with p:
                    prior=p.execute('SELECT amount FROM ledger WHERE key=?',(key,)).fetchone()
                    if prior and prior[0]!=amount:raise ValueError('parameter conflict')
                    if not prior:p.execute('INSERT INTO ledger VALUES (?,?)',(key,amount))
                if lose:raise TimeoutError('committed response lost')
                return amount
            try:provider('R17',3000,True)
            except TimeoutError:pass
            assert l.execute('SELECT state FROM operation').fetchone()[0]=='PENDING'
            def amounts():
                r,f=l.execute("SELECT COALESCE(SUM(CASE WHEN state='PENDING' THEN amount ELSE 0 END),0),COALESCE(SUM(CASE WHEN state='SUCCESS' THEN amount ELSE 0 END),0) FROM operation").fetchone()
                return f,r,4000-r-f
            assert amounts()==(0,3000,1000)
            assert provider('R17',3000)==3000
            try:provider('R17',2000)
            except ValueError:conflict=True
            else:conflict=False
            assert conflict
            assert p.execute('SELECT SUM(amount) FROM ledger').fetchone()[0]==3000
            proof=p.execute('SELECT amount FROM ledger WHERE key=?',('R17',)).fetchone()[0]
            with l:
                assert l.execute("UPDATE operation SET state='SUCCESS' WHERE id=? AND state='PENDING' AND amount=?",('R17',proof)).rowcount==1
                assert l.execute("UPDATE operation SET state='SUCCESS' WHERE id=? AND state='PENDING' AND amount=?",('R17',proof)).rowcount==0
            assert amounts()==(3000,0,1000)
            assert approve('R18','E92')=='capacity'  # confirmed refunds still consume capacity
            # Negative case: simplified provider has no cap; demonstrate wrong new key.
            provider('wrong-new-key',3000)
            bad_total=p.execute('SELECT SUM(amount) FROM ledger').fetchone()[0]
            assert bad_total==6000
            return {'delivery_count':len(deliveries),'local_effects':l.execute('SELECT COUNT(*) FROM effects').fetchone()[0],'parameter_conflict':conflict,'local_over_capacity':'rejected','inbox_payload_conflict':'detected','confirmed_reserved_available':amounts(),'wrong_key_negative_total':bad_total}
LABS={'L25-02':partition,'L26-02':refund}
if __name__=='__main__':
    for k in ([sys.argv[1]] if len(sys.argv)>1 else LABS):print(k,'PASS',LABS[k]())
