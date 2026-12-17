"""L67-02: deterministic, local mutation/reproduction audit, Python 3 stdlib."""
from fractions import Fraction as F
import hashlib,json,sys

# Teaching contract: monetary cents; only authorized, settled refunds; cumulative cap.
# Fixed expected values are prepared separately from candidate implementations.
FIXTURES=[('ordinary',1000,200,300,True,True,300),('exact',1000,700,300,True,True,300),('over_cap',1000,700,301,True,True,0),('unauthorized',1000,0,100,False,True,0),('unsettled',1000,0,100,True,False,0),('negative',1000,0,-1,True,True,0)]
def correct(paid,prior,ask,auth,settled):
    return ask if auth and settled and 0<ask<=paid-prior else 0

def candidate(kind,p,r,a,u,s):
    if kind=='boundary': return a if u and s and 0<a<p-r else 0
    if kind=='prior': return a if u and s and 0<a<=p else 0
    if kind=='authorization': return correct(p,r,a,True,s)
    if kind=='settlement': return correct(p,r,a,u,True)
    if kind=='equivalent': return correct(p,r,a,u,s)+0
    return correct(p,r,a,u,s)
def digest(obj):return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def lab67():
    kinds=['boundary','prior','authorization','settlement']
    def failures(k,rows):return [row[0] for row in rows if candidate(k,*row[1:-1])!=row[-1]]
    narrow={k:failures(k,FIXTURES[:1]) for k in kinds}
    broad={k:failures(k,FIXTURES) for k in kinds}
    assert not any(narrow.values()) and all(broad.values())
    assert not failures('correct',FIXTURES) and not failures('equivalent',FIXTURES)
    assert broad=={'boundary':['exact'],'prior':['over_cap'],'authorization':['unauthorized'],'settlement':['unsettled']}
    # Trusted synthetic manifest; not a cryptographic signature or authenticated identity.
    manifest={'revision':'v1','policy':'refund-p1','fixture_digest':digest(FIXTURES),'environment':'local-teaching','scope':'refund'}
    evidence={'manifest':digest(manifest),'passed':True,'reviewer':'independent-fixture-owner'}
    def admit(m,e):return e['passed'] and e['reviewer']=='independent-fixture-owner' and e['manifest']==digest(m)
    assert admit(manifest,evidence)
    assert not admit(dict(manifest,revision='v2'),evidence)
    assert not admit(dict(manifest,policy='refund-p2'),evidence)
    assert not admit(dict(manifest,fixture_digest=digest(FIXTURES[:1])),evidence)
    assert not admit(manifest,dict(evidence,reviewer='implementer'))
    # Bayes teaching calculation: 1000 changes, prevalence 5%, sensitivity 80%, specificity 90%.
    tp,fn,fp,tn=40,10,95,855
    assert tp+fn+fp+tn==1000 and F(tp,tp+fn)==F(4,5) and F(tn,tn+fp)==F(9,10)
    precision=F(tp,tp+fp);residual=F(fn,fn+tn)
    # $2000 preventable loss per real positive; $12 review cost per alert; $2000 audit cost.
    net=tp*2000-(tp+fp)*12-2000
    assert precision==F(8,27) and residual==F(2,173) and net==76380
    return {'narrow_killed':'0/4','expanded_killed':'4/4','equivalent_survives':True,'counterexamples':broad,'correct_pass':'6/6','stale_revision_policy_fixture_and_self_review':'rejected','precision':str(precision),'residual_given_negative':str(residual),'net_teaching_dollars':net}
LABS={'L67-02':lab67}
if __name__=='__main__':
    for k,fn in LABS.items():
        if len(sys.argv)==1 or sys.argv[1]==k:print(k,fn())
