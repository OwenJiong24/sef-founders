"""L63-02: deterministic teaching fixtures, SQLite, no model or external service."""
import sqlite3, hashlib, json, sys
from fractions import Fraction as F

def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def lab63():
    db=sqlite3.connect(':memory:', isolation_level=None)
    db.executescript('''CREATE TABLE facts(id TEXT PRIMARY KEY, tenant TEXT, product TEXT, version INTEGER, field TEXT, value TEXT, score INTEGER, allowed INTEGER, active INTEGER);
    CREATE TABLE publications(op TEXT PRIMARY KEY, digest TEXT NOT NULL, body TEXT NOT NULL);
    CREATE TABLE approvals(id TEXT PRIMARY KEY, tenant TEXT NOT NULL, product TEXT NOT NULL, digest TEXT NOT NULL);
    INSERT INTO facts VALUES ('B1','B','P',1,'material','beeswax',100,1,1),('A0','A','P',0,'material','paraffin',99,1,0),('A2','A','P',1,'certification','organic',98,0,1),('A1','A','P',1,'material','soy wax',90,1,1);''')
    def eligible(tenant,product):
        return db.execute('SELECT id,version,field,value FROM facts WHERE tenant=? AND product=? AND allowed=1 AND active=1 ORDER BY score DESC,id',(tenant,product)).fetchall()
    def candidate(version, value, evidence='A1'):
        return {'tenant':'A','product':'P','version':version,'claims':[['material',value,evidence]],'configuration':'fixture-v1'}
    def valid(d,tenant,product):
        if (d['tenant'],d['product'])!=(tenant,product) or not d['claims']:return False
        rows={(i,v,k,x) for i,v,k,x in eligible(tenant,product)}
        return all((i,d['version'],k,x) in rows for k,x,i in d['claims'])
    # This fixture invokes approve only from the simulated trusted reviewer,
    # never from untrusted generation output. A real service authenticates
    # the reviewer and enforces issuance and revocation separately.
    def approve(approval_id,d,tenant='A',product='P'):
        assert valid(d,tenant,product)
        db.execute('INSERT INTO approvals VALUES (?,?,?,?)',(approval_id,tenant,product,digest(d)))
    def publish(op,d,approval,tenant='A',product='P'):
        h=digest(d)
        db.execute('BEGIN IMMEDIATE')
        try:
            record=db.execute('SELECT tenant,product,digest FROM approvals WHERE id=?',(approval,)).fetchone()
            if record!=(tenant,product,h) or not valid(d,tenant,product):result='denied'
            else:
                prior=db.execute('SELECT digest FROM publications WHERE op=?',(op,)).fetchone()
                if prior:result='duplicate' if prior[0]==h else 'conflict'
                else:
                    db.execute('INSERT INTO publications VALUES (?,?,?)',(op,h,json.dumps(d,sort_keys=True)))
                    result='published'
            db.execute('COMMIT')
            return result
        except BaseException:
            if db.in_transaction:db.execute('ROLLBACK')
            raise
    got=eligible('A','P');assert [x[0] for x in got]==['A1']
    bad=candidate(1,'organic');assert not valid(bad,'A','P')
    cross=candidate(1,'beeswax','B1');assert not valid(cross,'A','P')
    old=candidate(1,'soy wax');assert valid(old,'A','P')
    approve('approval-old',old)
    db.execute("UPDATE facts SET version=2,value='soy blend' WHERE id='A1'")
    assert publish('op1',old,'approval-old')=='denied'
    new=candidate(2,'soy blend');assert publish('op1',new,'approval-old')=='denied'
    # The generator can compute the digest but cannot manufacture a trusted approval.
    assert publish('op1',new,digest(new))=='denied'
    assert db.execute('SELECT count(*) FROM publications').fetchone()[0]==0
    approve('approval-new',new)
    assert publish('op1',new,'approval-new',tenant='B')=='denied'
    assert publish('op1',new,'approval-new')=='published'
    assert publish('op1',new,'approval-new')=='duplicate'
    other={**new,'configuration':'fixture-v2'};approve('approval-other',other)
    assert publish('op1',other,'approval-other')=='conflict'
    assert db.execute('SELECT count(*) FROM publications').fetchone()[0]==1
    db.execute("INSERT INTO facts VALUES ('A3','A','P',2,'material','soy blend',200,1,1)")
    assert eligible('A','P')[0][0]=='A3'
    db.execute("UPDATE facts SET allowed=0 WHERE id='A3'")
    assert [x[0] for x in eligible('A','P')]==['A1'];db.close()
    direct=100000*(F(2000,1000000)+5*F(500,1000000));assert direct==450
    route=1000*F(1,100)+200*F(8,100)+950*F(2,100);strong=1000*F(8,100)+950*F(2,100)
    assert (route,strong)==(45,99)
    baseline=F(810+99,1000);new_rate=F(855+90,1000)
    assert new_rate>baseline and F(99,100)>=F(98,100)>F(90,100)
    return {'retrieved':['A1'],'unsupported_claim':'denied','cross_tenant':'denied','stale_approval':'denied','digest_mismatch':'denied','publication_count':1,'replay':'duplicate','changed_payload':'conflict','revoked_high_score':'excluded','direct_100k_usd':int(direct),'routed_usd':int(route),'strong_usd':int(strong),'accepted':950,'routed_unit_usd':round(float(route/950),5),'strong_unit_usd':round(float(strong/950),5),'baseline_pct':float(100*baseline),'candidate_pct':float(100*new_rate),'protected_pct':float(100*F(90,100)),'rollout':'denied' if F(90,100)<F(98,100) else 'allowed'}
LABS={'L63-02':lab63}
if __name__=='__main__':
    for key in sys.argv[1:] or LABS: print(key,LABS[key]())
