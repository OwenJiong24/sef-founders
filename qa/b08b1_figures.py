from pathlib import Path
from html import escape as e
p=Path(__file__).resolve().parents[1]/'assets'
def begin(title):return f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="390" viewBox="0 0 960 390" role="img"><title>{e(title)}</title><defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#527b79"/></marker></defs><rect width="960" height="390" rx="12" fill="#f7faf8"/><g font-family="Noto Sans CJK SC, Arial, sans-serif">'+txt(24,34,title,20,'start',True)
def txt(x,y,t,size=15,anchor='middle',bold=False):return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="#173642"'+(' font-weight="bold"' if bold else '')+f'>{e(t)}</text>'
def box(x,y,w,h,lines,risk=False):
 s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="'+('#fff1df' if risk else '#e8f3f0')+'" stroke="'+('#bb793b' if risk else '#448480')+'" stroke-width="1.5"/>'
 for i,t in enumerate(lines):s+=txt(x+w/2,y+h/2+5+(i-(len(lines)-1)/2)*24,t,15,bold=i==0)
 return s
def arr(x,y,X,Y):return f'<path d="M{x} {y} L{X} {Y}" fill="none" stroke="#527b79" stroke-width="2" marker-end="url(#a)"/>'
def save(c,n,lang,s): (p/f'F{c}-{n:02d}.{lang}.svg').write_text(s+'</g></svg>')
for lang in ['zh','en']:
 z=lang=='zh'; L=lambda a,b:a if z else b
 s=begin('F40-01 · '+L('执行覆盖与规格验证','Execution coverage and specification checks'))
 for i,(name,desc) in enumerate([(L('输入9000','Input 9000'),L('收费800','Fee 800')),(L('输入11000','Input 11000'),L('收费0','Fee 0'))]):
  x=25+465*i;s+=box(x,86,440,90,[name,desc])
 s+=box(25,210,440,105,[L('正确：≥ 10000','Correct: ≥ 10000'),L('两出口均执行','Both exits exercised'),L('10000 → 0','10000 → 0')])+box(490,210,440,105,[L('错误：> 10000','Defective: > 10000'),L('两出口均执行','Both exits exercised'),L('10000 → 800','10000 → 800')],True)
 s+=txt(480,354,L('相同的2/2出口覆盖，无法区分门槛错误。','Identical 2/2 exit coverage cannot distinguish the threshold defect.'),17,bold=True)
 save(40,1,lang,s)
 s=begin('F40-02 · '+L('成对覆盖不保证三阶覆盖','Pairwise coverage does not guarantee three-way coverage'))
 for i,r in enumerate(['000','011','101','110']):s+=box(25+i*230,95,210,68,[r])
 for i,k in enumerate(['AB','AC','BC']):s+=box(25+i*310,195,285,65,[k,'00 · 01 · 10 · 11'])
 s+=box(25,293,905,66,[L('未测试的三因素组合：001、010、100、111','Untested triples: 001, 010, 100, 111')],True)
 save(40,2,lang,s)
 s=begin('F40-03 · '+L('相同出口覆盖，不同变异判别力','Same exit coverage, different mutation discrimination'))
 for i,(a,b,n) in enumerate([(L('仅类型断言','Type only'),'2/2',0),(L('远离边界的精确断言','Exact, away from boundary'),'2/2',2),(L('增加边界及非法输入','Add boundary and invalid input'),'2/2',4)]):
  y=90+i*93;s+=txt(25,y+20,a,16,'start',True)+txt(385,y+20,b,16)+f'<rect x="445" y="{y}" width="400" height="32" rx="4" fill="#dfe9e6"/>'
  if n:s+=f'<rect x="445" y="{y}" width="{100*n}" height="32" rx="4" fill="#448480"/>'
  s+=txt(910,y+22,f'{n}/4',17,bold=True)
 s+=txt(385,70,L('出口','Exits'),14)+txt(645,70,L('被识别的变异体','Mutants killed'),14)
 s+=txt(480,366,L('四个手工变异；仅限此实验。','Four manually selected mutants; this lab only.'),15)
 save(40,3,lang,s)
