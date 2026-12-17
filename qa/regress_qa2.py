"""Resumable per-script regression, no parallel resource contention. Run from any directory."""
import argparse, hashlib, json, os, subprocess, sys, time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--limit',type=int,default=51);p.add_argument('--retry',action='store_true');p.add_argument('--timeout',type=int,default=60);a=p.parse_args()
log=ROOT/'qa/qa2_regression.jsonl'
files=sorted((ROOT/'lab').glob('*.py'))
# Bind prior results to the entire lab tree, interpreter, and runner. No stale success across source changes.
h=hashlib.sha256()
for f in sorted((ROOT/'lab').rglob('*')):
 if f.is_file() and '__pycache__' not in f.parts: h.update(str(f.relative_to(ROOT)).encode()+b'\0'+f.read_bytes())
h.update(sys.version.encode()+Path(__file__).read_bytes()); fingerprint=h.hexdigest()
latest={}
if log.exists():
 for line in log.read_text().splitlines():
  try:r=json.loads(line)
  except json.JSONDecodeError:continue
  if r.get('fingerprint')==fingerprint:latest[r['script']]=r
pending=[f for f in files if str(f.relative_to(ROOT)) not in latest or (a.retry and latest[str(f.relative_to(ROOT))]['exit']!=0)]
for f in pending[:a.limit]:
 name=str(f.relative_to(ROOT));start=time.monotonic()
 try:
  r=subprocess.run([sys.executable,'-B',str(f)],cwd=ROOT,capture_output=True,text=True,timeout=a.timeout);code,out,err=r.returncode,r.stdout,r.stderr
 except subprocess.TimeoutExpired as e:
  code,out,err=124,str(e.stdout or ''),str(e.stderr or '')
 row=dict(script=name,exit=code,stdout=out,stderr=err,seconds=round(time.monotonic()-start,2),fingerprint=fingerprint)
 with log.open('a') as stream:stream.write(json.dumps(row,ensure_ascii=False)+'\n');stream.flush();os.fsync(stream.fileno())
 latest[name]=row;print(name,code,row['seconds'],flush=True)
print('Current fingerprint:',fingerprint,'passed',sum(r['exit']==0 for r in latest.values()),'/',len(files),'attempted',len(latest),flush=True)
