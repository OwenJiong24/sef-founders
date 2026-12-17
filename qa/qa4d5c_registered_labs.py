"""Execute registered Python labs by documented ID; compile and run Java specimens.
Writes fresh logs outside the frozen project only. No production access or independent oracle. Each command has its own interpreter.
"""
import csv, subprocess, sys, hashlib, json, tempfile, concurrent.futures, argparse
from pathlib import Path
root=Path(__file__).resolve().parents[1]
a=argparse.ArgumentParser();a.add_argument('--start',type=int,default=0);a.add_argument('--stop',type=int,default=104);a.add_argument('--output-dir',type=Path,help='Existing or new external log directory; existing batch files will not be overwritten');a=a.parse_args()
if not 0 <= a.start < a.stop <= 104: raise SystemExit('invalid batch range')
out=(a.output_dir or Path(tempfile.mkdtemp(prefix='sef-lab-run-'))).resolve()
if out==root or root in out.parents: raise SystemExit('log directory must be outside the frozen project')
out.mkdir(parents=True,exist_ok=True)
print('LOG_DIR',out,flush=True)
rows=list(csv.DictReader((root/'registry/labs.tsv').open(encoding='utf-8'),delimiter='\t'))
assert len(rows)==len({r['id'] for r in rows})==104
fingerprint=hashlib.sha256(b''.join(str(p.relative_to(root)).encode()+b'\0'+p.read_bytes() for p in sorted((root/'lab').glob('*')) if p.is_file())).hexdigest()
def run(r):
 cmd=[sys.executable,'-B',r['script'],r['id']]
 try:
  x=subprocess.run(cmd,cwd=root,capture_output=True,text=True,timeout=75)
  return dict(**r,command=cmd,exit=x.returncode,stdout=x.stdout,stderr=x.stderr,nonempty=bool(x.stdout.strip()),fingerprint=fingerprint)
 except subprocess.TimeoutExpired as e:return dict(**r,command=cmd,exit=124,stdout=str(e.stdout or ''),stderr=str(e.stderr or ''),nonempty=False,fingerprint=fingerprint)
with (out/f'QA4D5C_REGISTERED_LABS_{a.start:03}.jsonl').open('x',encoding='utf-8') as log,concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
 results=[]
 for r in pool.map(run,rows[a.start:a.stop]):
  results.append(r);log.write(json.dumps(r,ensure_ascii=False)+'\n');log.flush();print(r['id'],r['script'],r['exit'],r['nonempty'],flush=True)
print('LAB_TREE_SHA256',fingerprint,flush=True)
print('REGISTERED_ID_COMMANDS',sum(r['exit']==0 and r['nonempty'] for r in results),'/',len(results),flush=True)
if a.stop==104:
 with tempfile.TemporaryDirectory() as tmp:
  commands=[['javac','-version'],['javac','-d',tmp,'lab/CarrierSpecimen.java','lab/CancelSpecimen.java'],['java','-cp',tmp,'CarrierSpecimen'],['java','-cp',tmp,'CancelSpecimen']]
  for cmd in commands:
   p=subprocess.run(cmd,cwd=root,text=True,capture_output=True,timeout=40);print(cmd[0],cmd[-1],p.returncode,p.stdout,p.stderr,flush=True);assert p.returncode==0
assert all(r['exit']==0 and r['nonempty'] for r in results)
