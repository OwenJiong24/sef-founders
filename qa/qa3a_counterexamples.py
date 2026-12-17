"""Reproduce the QA3A defects on the v0.58 ZIP and verify repaired lab scripts.
Usage: python qa/qa3a_counterexamples.py /path/to/SEF_Project_v0.58_QA2G.zip
Uses temporary files, no production data. Run from any directory.
"""
import sys, subprocess, tempfile, zipfile
from pathlib import Path
root = Path(__file__).resolve().parents[1]
probes = [
    ('lab/b13b3_labs.py', "            db.execute('UPDATE grant_state SET active=0",
     "            observed=execute('high-new',high,22)\n            print('BASELINE fresh-key replay:',observed,flush=True)\n            assert observed=='approval_key',observed\n"),
    ('lab/b14a1_labs.py', "        # Simulates a completed refund;",
     "        observed=db.execute('SELECT id FROM event ORDER BY id').fetchall()\n        print('BASELINE recorded event ids:',observed,flush=True)\n        assert len(observed)==5,observed\n"),
]
with zipfile.ZipFile(sys.argv[1]) as z, tempfile.TemporaryDirectory() as tmp:
    for rel, anchor, probe in probes:
        src=z.read('SE_Founders/'+rel).decode()
        assert src.count(anchor)==1
        path=Path(tmp)/Path(rel).name
        path.write_text(src.replace(anchor,probe+anchor))
        old=subprocess.run([sys.executable,'-B',str(path)],capture_output=True,text=True,timeout=20)
        print(rel,'baseline:',old.returncode,old.stdout.strip())
        assert old.returncode==1 and 'AssertionError' in old.stderr
        new=subprocess.run([sys.executable,'-B',str(root/rel)],capture_output=True,text=True,timeout=20)
        print(rel,'repaired:',new.returncode,new.stdout.strip())
        assert new.returncode==0,new.stderr
print('PASS: two baseline counterexamples reproduced, both repaired teaching scripts exit 0.')
