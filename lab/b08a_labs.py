"""Local educational examples: finite state exploration and SQLite observations."""
from collections import deque
from fractions import Fraction
import sqlite3
import sys


def L38_02():
    fixtures = [(-1,False),(0,True),(1209599,True),(1209600,True),(1209601,False),(1296000,False)]
    wrong = lambda elapsed: 0 <= elapsed <= 15 * 86400
    corrected = lambda elapsed: 0 <= elapsed <= 14 * 86400
    circular = [(t,wrong(t)) for t,_ in fixtures]
    assert all(wrong(t)==expected for t,expected in circular)
    violations = [t for t,expected in fixtures if wrong(t)!=expected]
    assert violations == [1209601,1296000]
    assert all(corrected(t)==expected for t,expected in fixtures)
    # status: NEW, CHECKED, RESERVED, REJECTED. Both request amounts are 6000 cents.
    # Split checks retain a stale positive decision; atomic checks consult current state.
    def search(atomic):
        initial=('NEW','NEW',0)
        frontier=deque([(initial,())]); seen={initial}; bad=None
        rejected_unchanged=0
        while frontier:
            (a,b,held),trace=frontier.popleft()
            if held>10000 and bad is None: bad=(trace,held)
            for i,s in enumerate((a,b)):
                if s=='NEW':
                    if held+6000>10000: next_status,next_held='REJECTED',held
                    elif atomic: next_status,next_held='RESERVED',held+6000
                    else: next_status,next_held='CHECKED',held
                elif s=='CHECKED': next_status,next_held='RESERVED',held+6000
                else: continue
                if next_status=='REJECTED':
                    assert next_held==held
                    rejected_unchanged+=1
                nxt=(next_status,b,next_held) if i==0 else (a,next_status,next_held)
                if nxt not in seen:
                    seen.add(nxt);frontier.append((nxt,trace+(f'{i+1}:{s}->{next_status}',)))
        return len(seen),bad,rejected_unchanged
    unsafe=search(False);safe=search(True)
    assert unsafe[1] and unsafe[1][1]==12000
    assert safe[1] is None and safe[2]>0
    return {'circular_passed':len(circular),'independent_failures_seconds':violations,'corrected_passed':len(fixtures),'split_reachable_states':unsafe[0],'split_counterexample':unsafe[1],'atomic_reachable_states':safe[0],'atomic_counterexample':safe[1],'atomic_rejections_without_mutation':safe[2]}


def L39_02():
    calls=[]
    def permissive(amount):
        calls.append(amount);return 'success'
    def strict(amount):
        if amount!=6000: raise ValueError('teaching contract requires 6000 cents for this fixture')
        return 'success'
    def wrong(dollars,channel): return channel(dollars)
    def fixed(dollars,channel): return channel(dollars*100)
    assert wrong(60,permissive)=='success' and calls==[60]
    try: wrong(60,strict)
    except ValueError: rejected=True
    else: rejected=False
    assert rejected and fixed(60,strict)=='success'
    db=sqlite3.connect(':memory:')
    try:
        db.execute('CREATE TABLE refund (op TEXT PRIMARY KEY NOT NULL, cents INTEGER NOT NULL)')
        db.commit()
        def early():
            db.execute('INSERT INTO refund VALUES (?,?)',('early',6000));db.commit()
            raise RuntimeError('simulated fault after commit')
        def transactional():
            with db:
                db.execute('INSERT INTO refund VALUES (?,?)',('transactional',6000))
                raise RuntimeError('simulated fault before commit')
        raised=0
        for handler in (early,transactional):
            try: handler()
            except RuntimeError: raised+=1
        assert raised==2
        observed=db.execute('SELECT op,cents FROM refund ORDER BY op').fetchall()
        assert observed==[('early',6000)]
        try:
            with db: db.execute('INSERT INTO refund VALUES (?,?)',('early',6000))
        except sqlite3.IntegrityError: duplicate_rejected=True
        else: duplicate_rejected=False
        assert duplicate_rejected
        assert db.execute('SELECT COUNT(*) FROM refund').fetchone()==(1,)
    finally: db.close()
    base=600*Fraction(2,100)+80*Fraction(1,2)+20*15
    revised=600*Fraction(2,100)+90*Fraction(1,2)+10*15
    assert base==352 and base-revised==145
    return {'permissive_observed_cents':calls[0],'strict_rejected_wrong':rejected,'strict_accepted_correct':True,'exceptions_observed':raised,'persisted_after_faults':observed,'duplicate_rejected':duplicate_rejected,'sqlite_version':sqlite3.sqlite_version,'serial_seconds_before':int(base),'serial_seconds_after':int(revised),'serial_seconds_saved':int(base-revised)}

LABS={'L38-02':L38_02,'L39-02':L39_02}
if __name__=='__main__':
    for key in sys.argv[1:] or LABS: print(key,LABS[key]())
