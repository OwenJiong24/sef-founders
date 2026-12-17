"""L51-02: synthetic observation, not a production instrumentation test."""
import sys
from fractions import Fraction as F
from collections import Counter
from math import prod

def union_length(intervals):
    result=0; end=None
    for a,b in sorted(intervals):
        assert a<=b
        if end is None or a>end:
            result+=b-a; end=b
        elif b>end:
            result+=b-end; end=b
    return result

def classify(long,short,heartbeat,threshold=F(144,10000)):
    if not heartbeat or long is None or short is None: return 'UNKNOWN'
    if long[1]==0 or short[1]==0: return 'NO_TRAFFIC'
    return 'PAGE' if F(*long)>=threshold and F(*short)>=threshold else 'NO_PAGE'

def lab51():
    # Every request has its own independent business-outcome observation.
    rows=[{'release':'v41','http_ok':True,'business_ok':True} for _ in range(990)]
    rows += [{'release':'v42','http_ok':True,'business_ok':i>=5} for i in range(10)]
    counts=Counter(x['release'] for x in rows); errors=Counter(x['release'] for x in rows if not x['business_ok'])
    assert counts=={'v41':990,'v42':10} and errors=={'v42':5}
    overall=F(sum(errors.values()),len(rows)); canary=F(errors['v42'],counts['v42'])
    http_error=F(sum(not x['http_ok'] for x in rows),len(rows))
    assert (overall,canary,http_error)==(F(1,200),F(1,2),0)
    intervals=[(100,1600),(200,350)]
    child_sum=sum(b-a for a,b in intervals); covered=union_length(intervals)
    assert (child_sum,covered,1800-covered)==(1650,1500,300)
    assert union_length([(0,10),(10,20),(25,30)])==25
    alerts=[classify((144,10000),(15,1000),True),classify((144,10000),(0,1000),True),classify(None,None,False),classify((0,0),(0,0),True)]
    assert alerts==['PAGE','NO_PAGE','UNKNOWN','NO_TRAFFIC']
    miss=F(99,100)**10; burn=F(144,10000)/F(1,1000)
    assert round(float(miss)*100,2)==90.44 and burn==F(72,5) and burn/720==F(1,50)
    combinations=prod((3,20,4,5,3)); assert combinations==3600
    assert 1_000_000*5*600==3_000_000_000
    return {'http_error_pct':float(http_error)*100,'overall_business_error_pct':float(overall)*100,'v42_business_error_pct':float(canary)*100,'span_sum_ms':child_sum,'span_union_ms':covered,'uncovered_root_ms':1800-covered,'alert_states':alerts,'sampling_all_missed_pct':round(float(miss)*100,2),'burn_rate':float(burn),'budget_consumed_uniform_one_hour_pct':float(burn/720)*100,'base_label_combinations':combinations,'with_user_label_upper_bound':combinations*100000}
LABS={'L51-02':lab51}
if __name__=='__main__':
    for k,fn in LABS.items():
        if len(sys.argv)==1 or sys.argv[1]==k: print(k,fn())
