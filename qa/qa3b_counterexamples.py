"""Reproduce baseline gaps and re-run repaired targeted labs. No external systems.
Usage: python qa/qa3b_counterexamples.py /path/to/SEF_Project_v0.59_QA3A.zip
"""
import sys, subprocess, tempfile, zipfile
from pathlib import Path
root=Path(__file__).resolve().parents[1]
probes=[
 ('lab/b05a_labs.py'," assert apply(b,'e5','ship')=='illegal'", " observed=apply(b,'new-event-same-capture','pay',4000)\n print('BASELINE repeated late notification:',observed,b['cases'],flush=True)\n assert len(b['cases'])==1\n",'L21-02'),
 ('lab/b05b_labs.py',"            def publish():", "            approve('R18','E92')\n            observed=l.execute('SELECT sum(amount) FROM operation').fetchone()[0]\n            print('BASELINE reserved:',observed,flush=True)\n            assert observed<=4000\n",'L26-02'),
 ('lab/b05b_labs.py',"            def provider(key,amount,lose=False):", "            print('BASELINE inbox columns:',l.execute('PRAGMA table_info(inbox)').fetchall(),flush=True)\n            assert 'op' in [x[1] for x in l.execute('PRAGMA table_info(inbox)')]\n",'L26-02')]
with zipfile.ZipFile(sys.argv[1]) as z, tempfile.TemporaryDirectory() as tmp:
 for rel,anchor,probe,lab in probes:
  src=z.read('SE_Founders/'+rel).decode();assert src.count(anchor)==1
  path=Path(tmp)/Path(rel).name;path.write_text(src.replace(anchor,probe+anchor))
  r=subprocess.run([sys.executable,'-B',str(path),lab],capture_output=True,text=True,timeout=20)
  print(rel,r.returncode,r.stdout.strip());assert r.returncode==1 and 'AssertionError' in r.stderr,r.stderr
 for rel,lab in [('lab/b05a_labs.py','L21-02'),('lab/b05b_labs.py','L26-02'),('lab/b09a2_labs.py','L44-02')]:
  r=subprocess.run([sys.executable,'-B',str(root/rel),lab],capture_output=True,text=True,timeout=20)
  print(rel,r.returncode,r.stdout.strip());assert r.returncode==0,r.stderr
print('PASS: three baseline counterexamples reproduced; three corrected/extended lab scripts pass.')
