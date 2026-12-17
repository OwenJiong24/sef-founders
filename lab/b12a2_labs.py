"""L60-02: fixed candidate patches, real subprocesses, synthetic retrieval/cost."""
from pathlib import Path
from tempfile import TemporaryDirectory
from fractions import Fraction
import subprocess,sys,json

def lab60():
    with TemporaryDirectory() as tmp:
        p=Path(tmp)
        (p/'policy.py').write_text('DAYS = {"old": 7, "new": 14}\ndef eligible(version, days):\n    return days <= DAYS[version]\n')
        runner='import json, web, job\nprint(json.dumps([f(v, 10) for f in (web.eligible, job.eligible) for v in ("old", "new")]))\n'
        (p/'check.py').write_text(runner)
        def write_entry(name, body):
            (p/f'{name}.py').write_text(body)
        write_entry('web','def eligible(version, days):\n    return days <= 14\n')
        write_entry('job','def eligible(version, days):\n    return days <= 7\n')
        def run():
            return json.loads(subprocess.check_output([sys.executable,'-B','check.py'],cwd=p,text=True,timeout=10))
        expected=[False,True,False,True]
        first=run(); assert first==[True,True,False,False] and first[1] is True
        for name in ('web','job'):write_entry(name,'from policy import eligible\n')
        second=run(); assert second==expected
    required={'web','job','snapshot','policy'}
    narrow={'web','policy','README','ui','css'}
    broad=narrow|{'job','snapshot','test'}
    def scores(found):
        hits=len(required&found);return [float(Fraction(hits,len(found))),float(Fraction(hits,len(required)))]
    metrics=[scores(narrow),scores(broad)]; assert metrics==[[.4,.5],[.5,1.0]]
    costs=[Fraction(10*5,4),Fraction(8+6*5,5)]; assert costs==[Fraction(25,2),Fraction(38,5)]
    return {'candidate_1':first,'candidate_2':second,'expected':expected,'candidate_1_pass':sum(a==b for a,b in zip(first,expected)),'candidate_2_pass':4,'precision_recall':metrics,'cost_per_acceptance':[float(x) for x in costs],'independent_three_attempts':1-(1-.5)**3}
LABS={'L60-02':lab60}
if __name__=='__main__':
    for key in sys.argv[1:] or LABS: print(key, LABS[key]())
