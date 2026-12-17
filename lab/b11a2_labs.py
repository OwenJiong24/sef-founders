"""L55-02: deterministic cash flow, constrained portfolio and signal-policy model. No external data."""
from fractions import Fraction as F
from itertools import combinations
import sys

def lab55():
    rate=F(11,10)
    def npv(initial,flows):
        return -F(initial)+sum(F(v)/rate**t for t,v in flows.items())
    base=npv(20000,{1:12000,2:12000})
    low=npv(20000,{1:8000,2:8000})
    delay=npv(20000,{2:12000,3:12000})
    threshold=F(20000)/(1/rate+1/rate**2)
    assert [round(float(x),2) for x in (base,low,delay,threshold)]==[826.45,-6115.70,-1066.87,11523.81]
    assert npv(20000,{1:threshold,2:threshold})==0
    projects={'A':(6000,6,9000),'B':(5000,4,7000),'C':(5000,4,6500)}
    feasible=[]
    for n in range(4):
        for chosen in combinations(projects,n):
            c,d,v=(sum(projects[k][i] for k in chosen) for i in range(3))
            if c<=10000 and d<=8:feasible.append((v,chosen,c,d))
    best=max(feasible)
    assert best==(13500,('B','C'),10000,8) and len(feasible)==5
    values={'H':8000,'L':-6000}
    direct=F(sum(values.values()),2)/rate
    def policy(accuracy,fee):
        decisions={};joint_payoff=F(0)
        for signal in values:
            joint={state:F(1,2)*(accuracy if state==signal else 1-accuracy) for state in values}
            probability=sum(joint.values())
            gain=sum(joint[s]*values[s] for s in values)
            decisions[signal]=(gain/probability if probability else None, gain>0)
            joint_payoff+=max(F(0),gain)
        return joint_payoff/rate-fee,decisions,joint_payoff/rate-direct
    perfect,pd,pmax=policy(F(1),2000)
    noisy,nd,nmax=policy(F(4,5),2000)
    assert direct==F(10000,11) and perfect==F(18000,11) and noisy==F(4000,11)
    assert pd['H']==(8000,True) and pd['L']==(-6000,False)
    assert nd['H']==(5200,True) and nd['L']==(-3200,False)
    assert pmax==F(30000,11) and nmax==F(16000,11)
    assert perfect>direct>noisy>0
    return {'base_npv':round(float(base),2),'low_npv':round(float(low),2),'delay_npv':round(float(delay),2),'break_even_annual':round(float(threshold),2),'best_portfolio':best,'direct':round(float(direct),2),'perfect_pilot':round(float(perfect),2),'noisy_pilot':round(float(noisy),2),'perfect_max_fee':round(float(pmax),2),'noisy_max_fee':round(float(nmax),2),'noisy_signal_values':[int(nd[s][0]) for s in ('H','L')]}
LABS={'L55-02':lab55}
if __name__=='__main__':
    for k in sys.argv[1:] or LABS:print(k,LABS[k]())
