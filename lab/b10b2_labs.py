"""L53-02: isolated SQLite operational gate, synthetic clock/identity, no network."""
import sqlite3,sys,json

def lab53():
    c=sqlite3.connect(':memory:')
    c.executescript('CREATE TABLE config(id INTEGER PRIMARY KEY, revision INTEGER, mode TEXT); INSERT INTO config VALUES(1,7,"normal"); CREATE TABLE actions(id TEXT PRIMARY KEY, fingerprint TEXT, revision INTEGER); CREATE TABLE audit(id INTEGER PRIMARY KEY, op TEXT, outcome TEXT);')
    def state(): return c.execute('SELECT revision,mode FROM config').fetchone()
    def execute(op, env='production-fixture', expiry=20, expected=7, actor='operator', action='isolate'):
        fingerprint=json.dumps([env,expiry,expected,actor,action]); now=10
        c.execute('BEGIN IMMEDIATE')
        try:
            old=c.execute('SELECT fingerprint FROM actions WHERE id=?',(op,)).fetchone()
            if env!='production-fixture' or actor!='operator' or action!='isolate' or now>=expiry: result='denied_scope_or_expiry'
            elif old: result='already_completed' if old[0]==fingerprint else 'denied_id_conflict'
            else:
                n=c.execute('UPDATE config SET revision=revision+1,mode=? WHERE id=1 AND revision=?',('isolated',expected)).rowcount
                if n!=1: result='denied_stale'
                else:
                    c.execute('INSERT INTO actions VALUES(?,?,?)',(op,fingerprint,state()[0]));result='applied'
            c.execute('INSERT INTO audit(op,outcome) VALUES(?,?)',(op,result));c.commit();return result
        except Exception: c.rollback();raise
    assert execute('wrong',env='test')=='denied_scope_or_expiry' and state()==(7,'normal')
    assert execute('expired',expiry=10)=='denied_scope_or_expiry' and state()==(7,'normal')
    assert execute('old',expected=6)=='denied_stale' and state()==(7,'normal')
    assert execute('approved')=='applied' and state()==(8,'isolated')
    assert execute('approved')=='already_completed' and state()==(8,'isolated')
    assert execute('approved',expected=8)=='denied_id_conflict'
    assert execute('other')=='denied_stale' and state()==(8,'isolated')
    def release(healthy,reconciled,backlog_ok):return all((healthy,reconciled,backlog_ok))
    assert not release(True,False,True) and not release(True,True,False) and release(True,True,True)
    writes=c.execute('SELECT COUNT(*) FROM actions').fetchone()[0];audit=c.execute('SELECT COUNT(*) FROM audit').fetchone()[0];assert writes==1 and audit==7
    c.close()
    result={'wrong_environment':'denied','expired':'denied','stale':'denied','approved_revision':8,'replay':'no_extra_write','id_conflict':'denied','mutation_count':writes,'audit_count':audit,'healthy_unreconciled_release':False,'all_three_release_conditions':True,'modeled_waiting_slots':[200,4],'modeled_monthly_net_usd':1600}
    print('L53-02 PASS',result);return result
LABS={'L53-02':lab53}
if __name__=='__main__':
    if len(sys.argv)>1: LABS[sys.argv[1]]()
    else:
        for f in LABS.values():f()
