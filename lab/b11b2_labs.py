"""L57-02: exact debt economics and synthetic refund policy regression. No I/O or external services."""
from fractions import Fraction as F
import sys

def lab57():
    r=F(11,10); annuity=sum(1/r**t for t in (1,2,3))
    def npv(n): return -30000+(800*n-3000)*annuity
    freq=(30000/annuity+3000)/800
    delayed=-30000/r+sum(13000/r**t for t in (2,3))
    assert [round(float(npv(n))) for n in (3,15,20,30)]==[-31492,-7618,2329,22224]
    assert npv(freq)==0 and npv(18)<0<npv(19)
    assert round(float(delayed))==-6762
    extra=[(copies-1)*6*2 for copies in (3,4,5,6)]
    residual=[6*2]*4; migration=80
    assert extra==[24,36,48,60] and sum(extra)-sum(residual)-migration==40
    # Joint event distribution: only A, only B, both, neither.
    events=[(F(2,100),1),(F(1,100),1),(F(2,100),2),(F(95,100),0)]
    assert sum(p for p,_ in events)==1
    additive=sum(p*count*10000 for p,count in events)
    single=sum(p*bool(count)*10000 for p,count in events)
    assert (additive,single)==(700,500)
    # Contract: 50% of 6000 cents for v1; 40% for v2. Expected amounts declared independently.
    orders=[('buyer',6000,'v2',2400),('support',6000,'v2',2400),('seller',6000,'v2',2400),('buyer',6000,'v1',3000),('support',6000,'v1',3000),('seller',6000,'v1',3000)]
    def duplicate(path,cents,version):
        if path=='buyer': return cents*(50 if version=='v1' else 40)//100
        if path=='support': return cents*(50 if version=='v1' else 40)//100
        if path=='seller': return cents*50//100  # stale implementation
        raise ValueError(path)
    def shared(path,cents,version):
        if path not in ('buyer','support','seller'): raise ValueError(path)
        return cents*{'v1':50,'v2':40}[version]//100
    def wrong_unversioned(path,cents,version): return cents*40//100
    def mismatches(fn): return [(path,version,expected,fn(path,cents,version)) for path,cents,version,expected in orders if fn(path,cents,version)!=expected]
    before=mismatches(duplicate); after=mismatches(shared); lost_history=mismatches(wrong_unversioned)
    assert before==[('seller','v2',2400,3000)] and after==[] and len(lost_history)==3 and all(x[1]=='v1' for x in lost_history)
    return {'npv_by_frequency':{n:round(float(npv(n)),2) for n in (3,15,20,30)},'break_even':round(float(freq),4),'delayed_npv':round(float(delayed),2),'propagation_hours':extra,'residual_hours':residual,'migration_hours':migration,'net_hours_released':40,'risk_additive':int(additive),'risk_union':int(single),'missed_update':before,'shared_policy_mismatches':after,'unversioned_history_mismatches':lost_history}

LABS={'L57-02':lab57}
if __name__=='__main__':
    for k in sys.argv[1:] or LABS: print(k,LABS[k]())
