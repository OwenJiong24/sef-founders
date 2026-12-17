"""Offline teaching models: independent expected values, no production data."""
import sqlite3, sys

def listing(actor,active,override,default,valid,ready,old='DRAFT'):
    if not actor: return ('DENIED',old,None)
    if not active or not ready: return ('REJECT',old,None)
    amount=override if override is not None else default if valid else None
    if type(amount) is not int or not 0 <= amount <= 100000: return ('REJECT',old,None)
    return ('OK','PUBLISHED',amount)

def l33():
    cases=[((True,True,0,500,True,True),('OK','PUBLISHED',0)),((True,True,None,500,True,True),('OK','PUBLISHED',500)),((True,True,None,500,False,True),('REJECT','DRAFT',None)),((True,True,-1,500,True,True),('REJECT','DRAFT',None)),((True,False,0,500,True,True),('REJECT','DRAFT',None)),((True,True,0,500,True,False),('REJECT','DRAFT',None)),((False,True,0,500,True,True),('DENIED','DRAFT',None)),((True,True,0,500,False,True),('OK','PUBLISHED',0)),((True,True,100001,500,True,True),('REJECT','DRAFT',None)),((True,True,True,500,True,True),('REJECT','DRAFT',None))]
    for inputs,expected in cases: assert listing(*inputs)==expected,(inputs,expected)
    buggy=0 or 500; assert buggy != cases[0][1][2]
    return {'cases_passed':len(cases),'zero_expected':0,'truthiness_bug':buggy,'suspended_preserved':listing(*cases[4][0])[1]}

def l34():
    with sqlite3.connect(':memory:') as db:
        db.execute('PRAGMA foreign_keys=ON')
        db.executescript('''CREATE TABLE policy(id INTEGER PRIMARY KEY, days INTEGER NOT NULL CHECK(days BETWEEN 0 AND 90));
        CREATE TRIGGER immutable_policy BEFORE UPDATE ON policy BEGIN SELECT RAISE(ABORT, 'immutable'); END;
        CREATE TABLE shop(id INTEGER PRIMARY KEY, current_policy INTEGER NOT NULL REFERENCES policy(id));
        CREATE TABLE orders(id TEXT PRIMARY KEY, buyer TEXT NOT NULL, shop INTEGER NOT NULL REFERENCES shop(id), policy_id INTEGER NOT NULL REFERENCES policy(id));
        INSERT INTO policy VALUES(1,30),(2,14); INSERT INTO shop VALUES(1,1);
        INSERT INTO orders SELECT 'A','buyer1',id,current_policy FROM shop WHERE id=1;
        UPDATE shop SET current_policy=2 WHERE id=1;
        INSERT INTO orders SELECT 'B','buyer2',id,current_policy FROM shop WHERE id=1;''')
        bad=db.execute('SELECT o.id,p.days FROM orders o JOIN shop s ON s.id=o.shop JOIN policy p ON p.id=s.current_policy ORDER BY o.id').fetchall()
        good=db.execute('SELECT o.id,p.days FROM orders o JOIN policy p ON p.id=o.policy_id ORDER BY o.id').fetchall()
        assert bad==[('A',14),('B',14)] and good==[('A',30),('B',14)]
        rejects=[]
        for sql in ['DELETE FROM policy WHERE id=1','UPDATE policy SET days=7 WHERE id=1']:
            try: db.execute(sql)
            except sqlite3.IntegrityError: rejects.append(True)
            else: raise AssertionError(sql)
        def own(order,buyer): return db.execute('SELECT p.days FROM orders o JOIN policy p ON p.id=o.policy_id WHERE o.id=? AND o.buyer=?',(order,buyer)).fetchone()
        assert own('A','buyer1')==(30,) and own('A','buyer2') is None
        def eligible(now,delivered,days): return delivered <= now < delivered+days*86400
        deadline=1000+30*86400
        boundary=[eligible(t,1000,30) for t in (999,1000,deadline-1,deadline,deadline+1)]
        assert boundary==[False,True,True,False,False] and not eligible(1000,1000,0)
        result={'sqlite':sqlite3.sqlite_version,'wrong':bad,'correct':good,'protected':len(rejects),'foreign_buyer':own('A','buyer2'),'boundary':boundary}
    db.close();return result
LABS={'L33-02':l33,'L34-02':l34}
if __name__=='__main__':
 for k in sys.argv[1:] or LABS: print(k,LABS[k]())
