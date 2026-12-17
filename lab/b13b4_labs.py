"""L69-02: deterministic flow and exact metric arithmetic, not a production benchmark."""
from fractions import Fraction as F
from statistics import median
import sys

def flow(capacities, admissions, days=10):
    assert len(capacities)==4 and all(c>=0 for c in capacities) and admissions>=0
    q=[0]*4; entered=completed=0
    for _ in range(days):
        q[0]+=admissions; entered+=admissions
        for i,cap in enumerate(capacities):
            n=min(cap,q[i]); q[i]-=n
            if i<3: q[i+1]+=n
            else: completed+=n
        assert all(n>=0 for n in q) and entered==completed+sum(q)
    return completed,sum(q),q

def lab69():
    scenarios=[((40,10,8,5),40),((80,10,8,5),80),((40,10,8,5),5),((40,10,8,9),40),((40,10,12,9),40),((40,10,12,9),3)]
    actual=[flow(c,a) for c,a in scenarios]
    expected=[(50,350,[0,300,20,30]),(50,750,[0,700,20,30]),(50,0,[0,0,0,0]),(80,320,[0,300,20,0]),(90,310,[0,300,0,10]),(30,0,[0,0,0,0])]
    assert actual==expected,(actual,expected)
    # Eight deployments; failures and incident-response deployments are separate labels.
    deployments=[(i,i in (2,5),i in (3,6)) for i in range(1,9)]
    leads=[2,4,6,8,10]; recoveries=[30,90]
    metrics=(median(leads),len(deployments),median(recoveries),F(sum(f for _,f,_ in deployments),len(deployments)),F(sum(r for _,_,r in deployments),len(deployments)))
    assert metrics==(6,8,60,F(1,4),F(1,4))
    review=[30+F(1,4)*20,30+F(1,10)*20]; assert review==[35,32]
    capacity=[F(210,x) for x in review]; assert capacity==[6,F(105,16)]
    decisions=(4*25+10*8,4*25+2*8); assert decisions==(180,116)
    costs=(F(1000,25),F(1400,40),F(400,15),F(1400,25)); assert costs==(40,35,F(80,3),56)
    return {'flow':actual,'metrics':[str(x) for x in metrics],'review_capacity':[str(x) for x in capacity],'decision_minutes':decisions,'unit_costs':[str(x) for x in costs]}
LABS={'L69-02':lab69}
if __name__=='__main__':
    for k,fn in LABS.items():
        if len(sys.argv)==1 or sys.argv[1]==k: print(k,fn())
