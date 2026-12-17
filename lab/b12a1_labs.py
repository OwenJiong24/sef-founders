"""L59-02: deterministic teaching arithmetic, not a neural model benchmark."""
import math
from fractions import Fraction

def softmax(scores, temperature=1):
    assert temperature > 0
    scaled = [s / temperature for s in scores]
    values = [math.exp(s - max(scaled)) for s in scaled]
    return [x / sum(values) for x in values]

def lab59():
    p = softmax([2, 1, 0]); cold = softmax([2, 1, 0], .5)
    assert abs(sum(p)-1)<1e-12 and abs(p[0]-.6652409558)<1e-9
    assert cold[0]>p[0] and cold[2]<p[2]
    assert round(sum(a*b for a,b in zip(p,[10,20,30])),2)==14.25
    cache = lambda tokens, sequences=1: Fraction(2*32*tokens*8*128*2*sequences,2**30)
    assert [cache(n) for n in (8192,32768,131072)]==[1,4,16]
    assert cache(131072,4)==64
    assert Fraction(24000,2000)+Fraction(600,100)==18
    assert Fraction(24000,2000)+Fraction(600,200)==15
    models={'A':[True,True,True,True,False], 'B':[True,True,False,False,True]}
    assert sum(models['A'])==4 and sum(models['B'])==3
    assert not models['A'][-1] and models['B'][-1]
    assert Fraction(60,80)==Fraction(3,4) and Fraction(40,90)==Fraction(4,9)
    return {'wrong_candidate_T1':round(p[0],6),'wrong_candidate_T0.5':round(cold[0],6),'attention_weighted':14.25,'KV_GiB':[int(cache(n)) for n in (8192,32768,131072)],'four_128Ki_tokens_GiB':64,'latency_s':[18,15],'A_pass':4,'A_critical':False,'B_pass':3,'B_critical':True}

LABS={'L59-02':lab59}
if __name__=='__main__':
    import sys
    for k in sys.argv[1:] or LABS:
        print(k,LABS[k]())
