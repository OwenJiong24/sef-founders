"""Isolated authorization specimen. No real credentials, networking or customer data."""
import sqlite3, sys

def l44():
    with sqlite3.connect(':memory:') as db:
        db.executescript('''CREATE TABLE members(user TEXT, store TEXT, role TEXT, active INTEGER, PRIMARY KEY(user,store));
        CREATE TABLE orders(id TEXT PRIMARY KEY, store TEXT, summary TEXT);
        CREATE TABLE jobs(id TEXT PRIMARY KEY, actor TEXT, order_id TEXT);
        CREATE TABLE exports(job_id TEXT PRIMARY KEY, summary TEXT);
        INSERT INTO members VALUES ('alice','A','support',1),('bob','B','support',1);
        INSERT INTO orders VALUES ('A1','A','synthetic A'),('B1','B','synthetic B');''')
        # The identity arguments are trusted fixtures, not HTTP parameters or tokens.
        def role_only(actor, oid):
            role=db.execute('SELECT 1 FROM members WHERE user=? AND role=? AND active=1',(actor,'support')).fetchone()
            return db.execute('SELECT summary FROM orders WHERE id=?',(oid,)).fetchone() if role else None
        def scoped(actor, oid):
            return db.execute('''SELECT o.summary FROM orders o JOIN members m ON m.store=o.store
                WHERE o.id=? AND m.user=? AND m.role='support' AND m.active=1''',(oid,actor)).fetchone()
        old_cross=role_only('alice','B1')
        assert old_cross==('synthetic B',)
        assert scoped('alice','A1')==('synthetic A',)
        assert scoped('alice','B1') is None
        def submit(j, actor, oid):
            if scoped(actor,oid) is None:return False
            db.execute('INSERT INTO jobs VALUES (?,?,?)',(j,actor,oid));return True
        def execute(j):
            # Single sequential specimen, NOT a solution to concurrent revocation.
            actor,oid=db.execute('SELECT actor,order_id FROM jobs WHERE id=?',(j,)).fetchone()
            row=scoped(actor,oid)
            if row is None:return False
            db.execute('INSERT INTO exports VALUES (?,?)',(j,row[0]));return True
        def deliver(actor,j):
            # Query result and current resource authorization together; private per-requester result policy.
            row=db.execute('''SELECT e.summary FROM exports e JOIN jobs j ON j.id=e.job_id
                JOIN orders o ON o.id=j.order_id JOIN members m ON m.store=o.store
                WHERE j.id=? AND j.actor=? AND m.user=? AND m.role='support' AND m.active=1''',(j,actor,actor)).fetchone()
            return row
        assert not submit('cross','alice','B1')
        assert submit('revoked','alice','A1') and submit('allowed','bob','B1')
        assert submit('already-made','alice','A1') and execute('already-made')
        assert deliver('alice','already-made')==('synthetic A',)
        assert deliver('bob','already-made') is None
        db.execute('UPDATE members SET active=0 WHERE user=?',('alice',))
        assert not execute('revoked') and execute('allowed')
        assert deliver('alice','already-made') is None
        assert deliver('alice','allowed') is None and deliver('bob','allowed')==('synthetic B',)
        assert scoped('alice','A1') is None and scoped('bob','B1')==('synthetic B',)
        db.commit()
        exports=db.execute('SELECT job_id,summary FROM exports ORDER BY job_id').fetchall()
        assert exports==[('allowed','synthetic B'),('already-made','synthetic A')]
        return {'role_only_cross_store':True,'scoped_cross_store':False,'revoked_export':False,'revoked_delivery':False,'cross_requester_delivery':False,'persisted_exports':exports}
LABS={'L44-02':l44}
if __name__=='__main__':
    for k,f in LABS.items():
        if len(sys.argv)==1 or sys.argv[1]==k: print(k,f())
