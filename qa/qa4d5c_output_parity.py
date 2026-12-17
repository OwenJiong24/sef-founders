"""Compare the 104 registered commands to recorded lab-appendix examples.
Normalize only Python/JSON representation and bare printed strings.
"""
import re,json,ast,glob,csv,argparse
from pathlib import Path
root=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--logs-dir',type=Path,default=root/'qa')
parser.add_argument('--output',type=Path,help='Optional new TSV path outside the frozen project')
args=parser.parse_args()
if args.output:
 output_path=args.output.resolve()
 if output_path==root or root in output_path.parents: parser.error('Output must be outside the frozen project')
logs={r['id']:r for f in args.logs_dir.glob('QA4D5C_REGISTERED_LABS_*.jsonl') for l in f.read_text(encoding='utf-8').splitlines() if (r:=json.loads(l))}
reg=list(csv.DictReader((root/'registry/labs.tsv').open(encoding='utf-8'),delimiter='\t'))
assert {(r['id'],r['script']) for r in logs.values()}=={(r['id'],r['script']) for r in reg}
assert len({r['fingerprint'] for r in logs.values()})==1 and all(r['exit']==0 and r['nonempty'] for r in logs.values())
def parse(s):
 try:v=ast.literal_eval(s)
 except (SyntaxError,ValueError):
  try:v=json.loads(s)
  except json.JSONDecodeError:v=s
 return json.loads(json.dumps(v,ensure_ascii=False))
count=0;skipped=[];flags=[];records=[]
for lang in ['en','zh']:
 s=(root/'appendices'/f'labs_{lang}.md').read_text(encoding='utf-8');entries=dict(re.findall(r'^## (L\d+-\d+)\s*\n(.*?)(?=^## |\Z)',s,re.M|re.S));assert set(entries)==set(logs)
 for k,r in sorted(logs.items()):
  e=entries[k];m=re.search(r'(?:Observed (?:output|result)|实测(?:输出|结果)|观察(?:输出|结果)|实际(?:输出|结果))\s*[:：]\s*`([^`]+)`',e,re.I)
  if not m: skipped.append((lang,k));records.append([lang,k,'NO_LITERAL_OUTPUT',e.strip().replace('\n',' ')[:180]]);continue
  expected=m[1]; output=r['stdout']; matched=expected in output
  if not matched:
   for line in output.splitlines():
    if line.startswith(k+' '):
     actual=line[len(k)+1:];actual=actual.removeprefix('PASS ')
     if parse(expected)==parse(actual):matched=True;break
  if matched:count+=1;records.append([lang,k,'MATCH','literal or normalized JSON/Python/string'])
  else:flags.append((lang,k,expected,output));records.append([lang,k,'FLAG','output differs'])
if args.output:
 with output_path.open('x',newline='',encoding='utf-8') as f:
  w=csv.writer(f,delimiter='\t');w.writerow(['language','lab','status','note']);w.writerows(records)
print('MATCH',count,'NO_LITERAL',len(skipped),'FLAGS',len(flags)); print('NO_LITERAL',skipped)
for x in flags:print('FLAG',*x)
assert not flags
