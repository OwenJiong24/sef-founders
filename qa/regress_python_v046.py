from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
import subprocess,sys
files=sorted(Path('lab').glob('*.py'))
def run(f):
 try:
  r=subprocess.run([sys.executable,str(f)],capture_output=True,text=True,timeout=12)
  return str(f),r.returncode,r.stdout[-800:],r.stderr[-800:]
 except subprocess.TimeoutExpired:return str(f),124,'','timeout'
results=[]
with ThreadPoolExecutor(max_workers=8) as pool:
 for future in as_completed([pool.submit(run,f) for f in files]):
  v=future.result();results.append(v);print(*v,flush=True)
print('PASS count',sum(x[1]==0 for x in results),'/',len(results));sys.exit(int(any(x[1]!=0 for x in results)))
