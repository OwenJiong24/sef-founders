"""L68-02: local SQLite transaction gate. No real credentials or network."""
from contextlib import closing
import hashlib, json, sqlite3, sys, tempfile
from pathlib import Path

def digest(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def lab68():
    with tempfile.TemporaryDirectory() as tmp:
        with closing(sqlite3.connect(Path(tmp)/'gate.db',isolation_level=None)) as db, db:
            db.executescript('''CREATE TABLE grant_state(id INTEGER PRIMARY KEY, generation INTEGER, active INTEGER, expires INTEGER, spent INTEGER, cap INTEGER, count INTEGER);
            INSERT INTO grant_state VALUES(1,7,1,60,2400,3000,0);
            CREATE TABLE effects(key TEXT PRIMARY KEY, manifest TEXT, cost INTEGER);
            CREATE TABLE audit(seq INTEGER PRIMARY KEY, key TEXT, manifest TEXT, decision TEXT);
            CREATE TABLE approvals(manifest TEXT PRIMARY KEY, approver TEXT, operation_key TEXT NOT NULL UNIQUE);''')
            # Subject and approver are trusted synthetic fixtures; time is supplied by the fixture clock.
            base=dict(subject='catalog-agent',action='publish',resource='catalog/site',environment='production',revision='a',parameters={'prefix':'catalog/site'},generation=7,cost=600)
            high=dict(base,subject='finance-agent',action='policy-change',resource='refund/policy',parameters={'policy':'v2'},cost=0)
            db.execute('INSERT INTO approvals VALUES(?,?,?)',(digest(high),'finance-owner','high'))
            self_review=dict(high,revision='self')
            db.execute('INSERT INTO approvals VALUES(?,?,?)',(digest(self_review),'finance-agent','self'))
            def execute(key,m,now):
                h=digest(m);db.execute('BEGIN IMMEDIATE')
                try:
                    gen,active,expires,spent,cap,count=db.execute('SELECT generation,active,expires,spent,cap,count FROM grant_state WHERE id=1').fetchone()
                    existing=db.execute('SELECT manifest FROM effects WHERE key=?',(key,)).fetchone()
                    if not active or m['generation']!=gen: reason='revoked_or_stale'
                    elif now>=expires: reason='expired'
                    elif m['environment']!='production': reason='environment'
                    elif m['action']=='publish' and (m['subject'],m['resource'],m['parameters'])!=('catalog-agent','catalog/site',{'prefix':'catalog/site'}): reason='scope'
                    elif m['action']=='policy-change':
                        approved=db.execute('SELECT approver,operation_key FROM approvals WHERE manifest=?',(h,)).fetchone()
                        if (m['subject'],m['resource'])!=('finance-agent','refund/policy') or not approved or approved[0]!='finance-owner': reason='approval'
                        elif approved[1]!=key: reason='approval_key'
                        else: reason='allow'
                    elif m['action']=='publish': reason='allow'
                    else: reason='scope'
                    if reason=='allow':
                        if existing: reason='duplicate' if existing[0]==h else 'key_conflict'
                        elif type(m['cost']) is not int or not 0<=m['cost']<=1000: reason='per_action_cap'
                        else:
                            n=db.execute('UPDATE grant_state SET spent=spent+?,count=count+? WHERE id=1 AND spent+?<=cap AND count+?<=3 AND active=1 AND generation=?',(m['cost'],int(m['action']=='publish'),m['cost'],int(m['action']=='publish'),gen)).rowcount
                            if n!=1: reason='budget_or_count'
                            else: db.execute('INSERT INTO effects VALUES(?,?,?)',(key,h,m['cost']))
                    db.execute('INSERT INTO audit(key,manifest,decision) VALUES(?,?,?)',(key,h,reason))
                    db.execute('COMMIT');return reason
                except Exception:
                    db.execute('ROLLBACK');raise
            checks=[('publish1',base,10,'allow'),('publish2',base,11,'budget_or_count'),('publish1',base,12,'duplicate'),('publish1',dict(base,revision='b'),13,'key_conflict'),('other',dict(base,resource='refund/db'),14,'scope'),('env',dict(base,environment='staging'),15,'environment'),('negative',dict(base,cost=-1),16,'per_action_cap'),('expired',base,60,'expired'),('stale',dict(base,generation=6),17,'revoked_or_stale'),('high-no',dict(high,revision='b'),18,'approval'),('high-params',dict(high,parameters={'policy':'v3'}),19,'approval'),('self',self_review,20,'approval'),('high',high,21,'allow'),('high',high,22,'duplicate'),('high-new',high,23,'approval_key')]
            for k,m,t,want in checks: assert execute(k,m,t)==want,k
            db.execute('UPDATE grant_state SET active=0,generation=generation+1 WHERE id=1')
            assert execute('after-revoke',high,24)=='revoked_or_stale'
            assert execute('publish1',base,25)=='revoked_or_stale'
            assert db.execute('SELECT spent,count,generation,active FROM grant_state').fetchone()==(3000,1,8,0)
            assert db.execute('SELECT key,cost FROM effects ORDER BY key').fetchall()==[('high',0),('publish1',600)]
            assert db.execute('SELECT count(*) FROM audit').fetchone()[0]==17
            summary=dict(db.execute('SELECT decision,count(*) FROM audit GROUP BY decision ORDER BY decision'))
            before=100*6+5*30;after=10*6+5*30
            assert (before,after,before-after)==(750,210,540)
            return {'decisions':summary,'effects':2,'spent_cents':3000,'generation':8,'active':False,'manual_minutes_before_after_saved':[before,after,before-after]}
LABS={'L68-02':lab68}
if __name__=='__main__':
    for k,fn in LABS.items():
        if len(sys.argv)==1 or sys.argv[1]==k: print(k,fn())
