"""Local hand-selected mutations, explicit decision tracing, and pairwise enumeration."""
from itertools import combinations,product
import sys

def L40_02():
    def fee(x, mutation, exits):
        if x < 0 and mutation != 'allow_negative':
            raise ValueError('negative amount')
        free = x > 10000 if mutation == 'strict_threshold' else x >= 10000
        exits.add(free)
        return (1 if mutation == 'nonzero_free' else 0) if free else (900 if mutation == 'wrong_fee' else 800)
    def suite(mutation, level):
        exits=set(); errors=[]
        examples=[(9999,800),(10001,0)] if level == 2 else [(9000,800),(11000,0)]
        if level == 2: examples += [(10000,0),(0,800)]
        for x,expected in examples:
            actual=fee(x,mutation,exits)
            if not isinstance(actual,int) or (level>0 and actual!=expected): errors.append(x)
        if level==2:
            try: fee(-1,mutation,exits)
            except ValueError: pass
            else: errors.append(-1)
        return len(exits),errors
    mutants=['strict_threshold','nonzero_free','wrong_fee','allow_negative']
    results=[]
    for level in range(3):
        assert suite('baseline',level)==(2,[])
        killed=[m for m in mutants if suite(m,level)[1]]
        assert all(suite(m,level)[0]==2 for m in mutants)
        results.append(killed)
    assert list(map(len,results))==[0,2,4]
    rows=[(0,0,0),(0,1,1),(1,0,1),(1,1,0)]
    counts=[len({(r[i],r[j]) for r in rows}) for i,j in combinations(range(3),2)]
    missing=sorted(set(product(range(2),repeat=3))-set(rows))
    assert counts==[4,4,4] and (1,1,1) in missing
    return {'decision_exits_each_suite':'2/2','killed':results,'pair_counts':counts,'missing_triples':missing}
LABS={'L40-02':L40_02}
if __name__=='__main__':
    for k in sys.argv[1:] or LABS: print(k,LABS[k]())
