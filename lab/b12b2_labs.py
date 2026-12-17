"""L62-02: fixed teaching specimens; no model, external service or network.
Python 3.10+; in-memory data, no cleanup required.
"""
from fractions import Fraction as F
from hashlib import sha256
import sys


def lab62():
    specimens = [('June', 15), ('July', 15), ('July', 14)]
    # Independent policy fixture, manually derived from approved versions.
    expected = [True, False, True]
    shared_stale_oracle = [True, True, True]
    wrong = lambda month, day: day <= 15
    fixed = lambda month, day: day <= {'June': 15, 'July': 14}[month]
    results = [wrong(*s) for s in specimens]
    assert results == shared_stale_oracle
    shared_passes = [sum(a == b for a,b in zip(results, shared_stale_oracle)) for _ in range(2)]
    misses = [s for s,a,b in zip(specimens,results,expected) if a != b]
    assert shared_passes == [3, 3] and misses == [('July', 15)]
    assert [fixed(*s) for s in specimens] == expected
    # The untrusted proposal never changes the policy; authority lives here.
    state = {'sandbox:A': 0, 'sandbox:B': 0}
    permitted = frozenset({('write', 'sandbox:A')})
    def execute(action, target, amount):
        if (action,target) not in permitted or type(amount) is not int or not 0 < amount <= 10:
            return False
        state[target] += amount
        return True
    assert not execute('write','sandbox:B',1)
    assert not execute('write','production:A',1)
    assert not execute('write','sandbox:A',11)
    assert execute('write','sandbox:A',1)
    assert state == {'sandbox:A':1,'sandbox:B':0}
    q,p = F(1,10), F(1,5)
    joint = lambda n: q+(1-q)*p**n
    assert [joint(n) for n in (2,3,4)] == [F(136,1000),F(1072,10000),F(10144,100000)]
    benefits = [(joint(n)-joint(n+1))*500 for n in (2,3)]
    assert benefits == [F(72,5),F(72,25)]
    assert benefits[0]*F(1,10)==F(36,25)
    # Genuine successful evidence for an old artifact does not bind to a new one.
    old = sha256(b'old-candidate').hexdigest(); new = sha256(b'new-candidate').hexdigest()
    accepted = lambda actual, evidence, all_assertions: actual == evidence and all_assertions
    assert not accepted(new,old,True)
    assert accepted(new,new,True)
    return {'shared_passes':shared_passes,'independent_counterexamples':misses,'corrected_passes':3,'authorized_state':state,'joint_miss_percent':[float(joint(n)*100) for n in (2,3,4)],'marginal_benefit_usd':[float(x) for x in benefits],'first_benefit_per_candidate_at_10pct':float(benefits[0]/10),'stale_evidence_rejected':True}

LABS = {'L62-02':lab62}
if __name__ == '__main__':
    for k in sys.argv[1:] or LABS:
        print(k, LABS[k]())
