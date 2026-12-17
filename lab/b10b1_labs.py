"""L52-02: real local SQLite backup/restore; simulated channel and logical clock."""
import sqlite3, tempfile, pathlib, json, sys

def lab52():
    with tempfile.TemporaryDirectory() as d:
        p=pathlib.Path(d)
        original=sqlite3.connect(p/'original.db')
        original.execute('CREATE TABLE orders (id TEXT PRIMARY KEY, cents INTEGER NOT NULL CHECK(cents>0), sku TEXT NOT NULL)')
        original.execute('INSERT INTO orders VALUES (?,?,?)',('A',5000,'KIT-A')); original.commit()
        with sqlite3.connect(p/'backup.db') as backup:
            original.backup(backup)
        backup.close()
        original.execute('INSERT INTO orders VALUES (?,?,?)',('B',6000,'KIT-B')); original.commit(); original.close()
        channel={'A':5000,'B':6000}
        approved_skus={'A':'KIT-A','B':'KIT-B'}  # separate same-author fixture, not channel evidence  # independent simulated evidence, not actual charge API
        (p/'original.db').unlink()
        with sqlite3.connect(p/'backup.db') as backup, sqlite3.connect(p/'restore.db') as recovered:
            backup.backup(recovered)
            integrity=recovered.execute('PRAGMA integrity_check').fetchone()[0]
            def missing():
                actual=dict(recovered.execute('SELECT id,cents FROM orders'))
                return sorted(k for k,v in channel.items() if actual.get(k)!=v), sorted(set(actual)-set(channel))
            before=missing(); assert integrity=='ok' and before==(['B'],[])
            def reconcile(snapshots):
                absent,extra=missing()
                if extra: return False
                # Existing rows must also match independently approved fulfillment facts.
                if any(approved_skus.get(k)!=sku for k,sku in recovered.execute('SELECT id,sku FROM orders')):return False
                # Validate all facts before performing any write.
                for k in absent:
                    if k not in snapshots or snapshots[k]!=(channel[k],approved_skus[k]):return False
                    if recovered.execute('SELECT 1 FROM orders WHERE id=?',(k,)).fetchone():return False
                with recovered:
                    for k in absent:recovered.execute('INSERT INTO orders VALUES (?,?,?)',(k,*snapshots[k]))
                return missing()==([],[])
            no_snapshot=reconcile({}); assert no_snapshot is False and missing()==before
            wrong_snapshot=reconcile({'B':(5000,'KIT-B')});assert not wrong_snapshot and missing()==before
            wrong_sku=reconcile({'B':(6000,'KIT-A')});assert not wrong_sku and missing()==before
            good=reconcile({'B':(6000,'KIT-B')});assert good
            with recovered:recovered.execute("UPDATE orders SET sku='KIT-A' WHERE id='B'")
            existing_wrong_sku=reconcile({});assert not existing_wrong_sku
            with recovered:recovered.execute("UPDATE orders SET sku='KIT-B' WHERE id='B'")
            repeat=reconcile({'B':(6000,'KIT-B')});assert repeat
            final_count,final_total=recovered.execute('SELECT count(*),sum(cents) FROM orders').fetchone()
            assert (final_count,final_total)==(2,11000) and dict(recovered.execute('SELECT id,cents FROM orders'))==channel
        backup.close();recovered.close()
    time_budget=30*24*60*.001;request_budget=1000000*.001
    assert round(time_budget,1)==43.2 and request_budget==1000
    assert 10/time_budget<1 and 2000/request_budget==2
    rpo_lag=12*60-(11*60+42); rto_actual=50; assert rpo_lag>15 and rto_actual>45
    return {'integrity':integrity,'missing_after_restore':before[0],'release_without_snapshot':no_snapshot,'release_wrong_amount':wrong_snapshot,'release_wrong_sku':wrong_sku,'release_existing_wrong_sku':existing_wrong_sku,'release_after_reconcile':good,'repeat_ok':repeat,'final_orders':final_count,'final_cents':final_total,'time_budget_minutes':round(time_budget,2),'time_budget_consumed_pct':round(100*10/time_budget,2),'request_budget_consumed_pct':200,'actual_recovery_point_lag_min':rpo_lag,'rpo_15_met':False,'actual_business_recovery_min':rto_actual,'rto_45_met':False}
LABS={'L52-02':lab52}
if __name__=='__main__':
    for k in sys.argv[1:] or LABS:
        print(k,json.dumps(LABS[k](),ensure_ascii=False))
