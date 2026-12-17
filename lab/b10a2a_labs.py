"""L50-02: deterministic capacity constraints, queue and illustrative cost.
Python 3, standard library only. No cloud resources, network or actual billing.
Run: python lab/b10a2a_labs.py L50-02. No persistent outputs to clean up.
"""
from fractions import Fraction as F
from math import ceil
import sys

def lab50():
    # Qualified homogeneous requests/s in the synthetic capacity model.
    caps=[min(n*100,240) for n in range(1,5)]
    assert caps==[100,200,240,240]
    minimum=1+ceil(F(300,100)); reserve=1+ceil(F(300,80))
    assert (minimum,reserve)==(4,5)
    assert (minimum-1)*100>=300 and (minimum-2)*100<300
    assert (reserve-1)*80>=300 and (reserve-2)*80<300
    hot=min(F(100)/f for f in [F(3,5),F(1,5),F(1,5)])
    assert hot==F(500,3)
    warm=1000*(1-F(9,10)); cold=1000; excess=cold-300
    assert (warm,cold,excess)==(100,1000,700)
    # Count conservation in each one-minute step; no losses, retries or new peaks.
    backlog=0; accepted=0; done=0; history=[]
    for minute in range(1,25):
        arrivals=1200 if minute<=10 else 500
        completed=min(backlog+arrivals,800)
        backlog+=arrivals-completed;accepted+=arrivals;done+=completed
        assert backlog==accepted-done and backlog>=0
        history.append(backlog)
    assert history[9]==4000 and history[22]==100 and history[23]==0
    assert F(4000,800-500)==F(40,3)
    fixed=4*24*30*F(12,100); elastic=(2*24+2*4)*30*F(12,100)
    assert (fixed,elastic,fixed-elastic)==(F(3456,10),F(2016,10),144)
    cpu=300*F(1,100)+40*F(4,100)
    assert cpu==F(46,10) and ceil(cpu/F(65,100))==8
    return {'shared_caps_rps':caps,'n_plus_one':minimum,'n_plus_one_20pct_headroom':reserve,'hot_shard_limit_rps':round(float(hot),3),'warm_db_reads_s':int(warm),'cold_db_reads_s':cold,'cold_excess_s':excess,'peak_backlog':history[9],'backlog_after_13_min':history[22],'backlog_after_14_min':history[23],'ideal_drain_min':round(float(F(40,3)),3),'fixed_cost_usd':float(fixed),'elastic_cost_usd':float(elastic),'saving_usd':float(fixed-elastic),'ideal_cores':8}
LABS={'L50-02':lab50}
if __name__=='__main__':
    for k,fn in LABS.items():
        if len(sys.argv)==1 or sys.argv[1]==k: print(k,fn())
