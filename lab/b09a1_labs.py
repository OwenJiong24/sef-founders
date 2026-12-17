"""L43-02, deterministic offline probability model, Python 3.10+.
Predict: independent 0.5%, common cause 2.49%, shared policy 10%.
No network, no files, no external effects. Enumerate exact synthetic outcomes.
"""
from fractions import Fraction
import sys

def defense():
    grid=[(a,b) for a in range(100) for b in range(100)]
    one=sum(a<10 for a,b in grid)
    independent=sum(a<10 and b<5 for a,b in grid)
    # Conditional model: 2% common failure, otherwise independent controls.
    # Enumerate all 100 equally weighted environment conditions as well.
    common=sum(c<2 or (a<10 and b<5) for c in range(100) for a,b in grid)
    shared=sum(a<10 and a<10 for a,b in grid)
    probabilities=dict(single=Fraction(one,10000),independent=Fraction(independent,10000),
                       common_cause=Fraction(common,1000000),shared_policy=Fraction(shared,10000))
    assert probabilities==dict(single=Fraction(1,10),independent=Fraction(1,200),common_cause=Fraction(249,10000),shared_policy=Fraction(1,10))
    assert probabilities['common_cause']/probabilities['independent']==Fraction(249,50)
    asset_cents=1000000
    return {'risk_basis_points':{k:int(v*10000) for k,v in probabilities.items()},
            'expected_loss_cents_per_attempt':{k:int(v*asset_cents) for k,v in probabilities.items()}}
LABS={'L43-02':defense}
if __name__=='__main__':
    for k in ([sys.argv[1]] if len(sys.argv)>1 else LABS): print(k,LABS[k]())
