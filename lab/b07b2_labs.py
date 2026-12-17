"""L37-02: actual local artifact execution, identity and persistent-state boundary."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys, subprocess, hashlib, shutil
from fractions import Fraction

def L37_02():
    def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
    def run(p, db, action):
        return subprocess.run([sys.executable, str(p), str(db), action], capture_output=True, text=True, check=False, timeout=5)
    def specimen(allowed, write):
        return f'''from pathlib import Path
import sys
p=Path(sys.argv[1]); action=sys.argv[2]
if action == "write":
    p.write_text({write!r}); print("written"); sys.exit(0)
state=p.read_text()
if state not in {allowed!r}:
    print("unknown state:", state); sys.exit(2)
print(state)
'''
    with TemporaryDirectory(prefix='sef-release-') as td:
        root=Path(td); build=root/'build'; build.mkdir(); prod=root/'production'; prod.mkdir()
        versions={'V1':(['PAID'],'PAID'),'V2a':(['PAID','AUTHORIZED','CAPTURED'],'PAID'),'V2b':(['PAID','AUTHORIZED','CAPTURED'],'CAPTURED')}
        for name,(allowed,write) in versions.items(): (build/f'{name}.py').write_text(specimen(allowed,write))
        db=prod/'order.txt'; db.write_text('PAID'); app=prod/'app.py'
        assert run(build/'V2b.py',db,'read').stdout.strip()=='PAID'
        approved=digest(build/'V2b.py'); shutil.copyfile(build/'V2b.py',app); assert digest(app)==approved
        assert run(app,db,'write').returncode==0; assert db.read_text()=='CAPTURED'
        shutil.copyfile(build/'V1.py',app); old=run(app,db,'read'); assert old.returncode==2 and 'CAPTURED' in old.stdout
        assert db.read_text()=='CAPTURED'
        shutil.copyfile(build/'V2a.py',app); compat=run(app,db,'read'); assert compat.returncode==0 and compat.stdout.strip()=='CAPTURED'
        assert digest(app)==digest(build/'V2a.py')
        expected=digest(app); app.write_text(app.read_text()+'\n# unintended modification\n'); assert digest(app)!=expected
    full=200*20*(Fraction(5,100)-Fraction(5,1000)); partial=full*Fraction(1,10)
    aggregate=Fraction(1,10)*Fraction(5,100)+Fraction(9,10)*Fraction(5,1000)
    assert (full,partial,aggregate)==(180,18,Fraction(95,10000))
    assert 1-.99**298<.95<1-.99**299
    return {'artifact_promoted':True,'old_reader_exit':old.returncode,'state_preserved':True,'compatible_reader':compat.stdout.strip(),'modified_digest_rejected':True,'expected_additional_failures_full':int(full),'expected_additional_failures_canary':int(partial),'aggregate_failure_percent':float(aggregate*100),'no_trigger_50_probability':round(.99**50,4)}
LABS={'L37-02':L37_02}
if __name__=='__main__':
    keys=sys.argv[1:] or LABS
    for k in keys: print(k,LABS[k]())
