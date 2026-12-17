"""C64: deterministic integer portfolio and local transactional release gate.
Synthetic identities, no real IAM, signature, network or external release.
"""
import sqlite3
import tempfile
from pathlib import Path
from itertools import product
import sys


def lab64():
    def portfolio(review=48, decision=2):
        feasible = [(a+4*b+12*c, a+b+c, a,b,c) for a,b,c in product(range(19),range(7),range(4))
                    if a+3*b+8*c <= review and c <= decision]
        return max(feasible)
    assert portfolio() == (62,22,14,6,2)
    assert portfolio(decision=3) == (66,15,6,6,3)
    assert portfolio(review=52) == (66,26,18,6,2)
    assert 18+6+1==25 and 18+4*6+12==54
    with tempfile.TemporaryDirectory() as tmp:
        db=sqlite3.connect(Path(tmp)/'gate.sqlite')
        db.executescript('''CREATE TABLE identity(id TEXT PRIMARY KEY, role TEXT);
        CREATE TABLE task(id TEXT PRIMARY KEY, revision TEXT, policy TEXT, author TEXT);
        CREATE TABLE evidence(task TEXT, revision TEXT, policy TEXT, reviewer TEXT, passed INTEGER);
        CREATE TABLE approval(task TEXT, revision TEXT, policy TEXT, approver TEXT, env TEXT, expires INTEGER);
        CREATE TABLE release(op TEXT PRIMARY KEY, task TEXT, revision TEXT, policy TEXT, env TEXT, actor TEXT,
            UNIQUE(task,revision,env));
        INSERT INTO identity VALUES ('builder','implement'),('auditor','verify'),('owner','approve'),('service','release');
        INSERT INTO task VALUES ('T','r7','D17v3','builder');
        ''')
        def role(actor):
            row=db.execute('SELECT role FROM identity WHERE id=?',(actor,)).fetchone()
            return row[0] if row else None
        def release(op, actor='service', env='prod', now=10):
            with db:
                db.execute('BEGIN IMMEDIATE')
                if role(actor)!='release': return 'wrong_release_role'
                task,rev,policy,author=db.execute('SELECT * FROM task').fetchone()
                req=(task,rev,policy,env,actor)
                prev=db.execute('SELECT task,revision,policy,env,actor FROM release WHERE op=?',(op,)).fetchone()
                if prev: return 'duplicate' if prev==req else 'operation_conflict'
                evidence=db.execute('SELECT reviewer,passed FROM evidence WHERE task=? AND revision=? AND policy=?',(task,rev,policy)).fetchall()
                if not any(r!=author and role(r)=='verify' and passed==1 for r,passed in evidence): return 'no_independent_evidence'
                approvals=db.execute('SELECT approver,env,expires FROM approval WHERE task=? AND revision=? AND policy=?',(task,rev,policy)).fetchall()
                if not any(a!=author and role(a)=='approve' and e==env and now<x for a,e,x in approvals): return 'no_current_approval'
                if db.execute('SELECT 1 FROM release WHERE task=? AND revision=? AND env=?',(task,rev,env)).fetchone(): return 'already_released'
                db.execute('INSERT INTO release VALUES (?,?,?,?,?,?)',(op,*req))
                return 'released'
        def evidence(reviewer,rev):
            with db: db.execute('INSERT INTO evidence VALUES (?,?,?,?,1)',('T',rev,'D17v3',reviewer))
        def approve(approver, rev, env, expiry):
            with db: db.execute('INSERT INTO approval VALUES (?,?,?,?,?,?)',('T',rev,'D17v3',approver,env,expiry))
        def check(expected, **kw):
            before=db.execute('SELECT COUNT(*) FROM release').fetchone()[0]
            actual=release(**kw); assert actual==expected,(actual,expected)
            after=db.execute('SELECT COUNT(*) FROM release').fetchone()[0]
            assert after-before==(1 if expected=='released' else 0)
            return actual
        observed={}
        evidence('builder','r7'); approve('owner','r7','prod',20)
        observed['self_review']=check('no_independent_evidence',op='x')
        evidence('owner','r7'); observed['wrong_verifier']=check('no_independent_evidence',op='x')
        evidence('auditor','r7')
        with db: db.execute("UPDATE task SET revision='r8'")
        observed['stale_revision']=check('no_independent_evidence',op='x')
        evidence('auditor','r8'); approve('builder','r8','prod',99)
        observed['wrong_approver']=check('no_current_approval',op='x')
        approve('owner','r8','prod',10); observed['expired']=check('no_current_approval',op='x')
        approve('owner','r8','stage',20); observed['wrong_environment']=check('no_current_approval',op='x')
        approve('owner','r8','prod',20); observed['wrong_release_role']=check('wrong_release_role',op='x',actor='builder')
        observed['valid']=check('released',op='x')
        observed['retry']=check('duplicate',op='x')
        observed['different_operation']=check('already_released',op='y')
        observed['conflict']=check('operation_conflict',op='x',env='stage')
        assert db.execute('SELECT revision,policy,env FROM release').fetchall()==[('r8','D17v3','prod')]
        db.close()
    return {'portfolio':portfolio(),'extra_decision_hour':portfolio(decision=3),'extra_review_hour':portfolio(review=52),'low_risk_first':(54,25,18,6,1),'gate':observed,'release_count':1}

LABS={'L64-02':lab64}
if __name__=='__main__':
    for key in sys.argv[1:] or LABS:
        print(key,LABS[key]())
