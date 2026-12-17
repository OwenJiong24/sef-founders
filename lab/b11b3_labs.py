"""L58-02: deterministic valuation and isolated handover specimen; no real rights or production systems."""
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib,json,subprocess,sys,shutil

def lab58():
    def npv(cost,flows): return sum(F(x)/F(11,10)**i for i,x in enumerate(flows,1))-cost
    a=npv(40000,[80000]*3); b=npv(100000,[40000,80000,80000]); d=npv(100000,[0,80000,80000])
    assert a-b==60000+F(40000)/F(11,10)
    assert b-d==F(40000)/F(11,10)
    assert a>100000>b
    assert F(1,4)*30000==7500
    source='import json\nfrom pathlib import Path\nrows=json.loads(Path("orders.json").read_text())\nprint(json.dumps({r["id"]:r["cents"] for r in rows},sort_keys=True))\n'
    data='[{"id":"A","cents":6000},{"id":"B","cents":5000}]'
    # Trusted teaching manifest constructed independently of the delivered file contents.
    trusted={name:hashlib.sha256(content.encode()).hexdigest() for name,content in [('service.py',source),('orders.json',data)]}
    expected={'A':6000,'B':5000}
    with TemporaryDirectory() as tmp:
        p=Path(tmp)/'delivery';p.mkdir();(p/'service.py').write_bytes((source).encode('utf-8'));(p/'orders.json').write_bytes((data).encode('utf-8'))
        def presence(): return all((p/k).is_file() for k in trusted)
        def gate(rights,manifest=trusted):
            if rights is not True:return 'rights_unconfirmed'
            if not all((p/k).is_file() and hashlib.sha256((p/k).read_bytes()).hexdigest()==v for k,v in manifest.items()):return 'digest_mismatch'
            with TemporaryDirectory() as clean:
                for k in trusted: shutil.copy2(p/k,Path(clean)/k)
                run=subprocess.run([sys.executable,'-I','service.py'],cwd=clean,capture_output=True,text=True,timeout=5)
                if run.returncode:return 'execution_failed'
                try: actual=json.loads(run.stdout)
                except ValueError:return 'output_invalid'
                return 'accepted' if actual==expected else 'business_mismatch'
        assert presence() and gate(False)=='rights_unconfirmed'
        bad=source.replace('r["cents"]','r["cents"]+100')
        (p/'service.py').write_bytes((bad).encode('utf-8'))
        # Integrity alone cannot establish business behavior: assume the faulty artifact was independently approved for execution.
        bad_manifest={**trusted,'service.py':hashlib.sha256(bad.encode()).hexdigest()}
        assert presence() and gate(True,bad_manifest)=='business_mismatch'
        assert gate(True)=='digest_mismatch'
        (p/'service.py').write_bytes((source).encode('utf-8'));assert gate(True)=='accepted'
        (p/'orders.json').write_bytes((data+' ').encode('utf-8'));assert gate(True)=='digest_mismatch'
    return {'npv_before_price':[round(float(v),2) for v in (a,b,d)],'A_B_gap':round(float(a-b),2),'npv_after_price':[round(float(v-100000),2) for v in (a,b)],'expected_loss_reduction':7500,'presence_only_accepts_bad_packages':True,'rights_missing':'rejected','approved_digest_wrong_output':'rejected','correct_clean_run':'accepted','tampered_data':'rejected'}
LABS={'L58-02':lab58}
if __name__=='__main__':
    for k,fn in LABS.items():
        if len(sys.argv)==1 or sys.argv[1]==k:print(k,fn())
