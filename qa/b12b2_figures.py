from pathlib import Path
from xml.sax.saxutils import escape
import cairosvg
from PIL import Image
from io import BytesIO
p=Path(__file__).resolve().parents[1]
for l in ('zh','en'):
 z=l=='zh'
 def base(title,subtitle):
  return f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="430" viewBox="0 0 1000 430" role="img"><title>{escape(title)}</title><rect width="1000" height="430" rx="12" fill="#f5faf8"/><g font-family="Noto Sans CJK SC, sans-serif" fill="#173642">'+t(30,42,title,26)+t(30,79,subtitle,18)
 def t(x,y,txt,size=18):return f'<text x="{x}" y="{y}" font-size="{size}">{escape(txt)}</text>'
 def rect(x,y,w,h,fill):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}"/>'
 def save(i,s): (p/'assets'/f'F62-{i:02}.{l}.svg').write_text(s+'</g></svg>')
 s=base('四层失效：不同原因需要不同检查' if z else 'Four failure layers: different checks','同一份通过报告可能隐藏不同错误' if z else 'A passing report may conceal different errors')
 rows=[('事实','路径、版本、接口','查询原始来源'),('规格','权威规则、生效时间','独立推导预期'),('行动','分支、权限、副作用','资源端核验'),('证据','覆盖范围、产物身份','绑定版本后复验')] if z else [('Facts','Paths, versions, APIs','Query primary evidence'),('Specification','Authority, effective time','Derive independent oracle'),('Action','Branch, permission, effects','Check at resource'),('Evidence','Coverage, artifact identity','Bind version and retest')]
 for i,(a,b,c) in enumerate(rows):
  y=110+i*75;s+=rect(30,y,190,60,'#fae7d5')+rect(235,y,320,60,'#d9ece8')+rect(580,y,390,60,'#e2edf5')+t(45,y+36,a,20)+t(250,y+36,b,17)+t(563,y+36,'→',18)+t(597,y+36,c,17)
 save(1,s)
 s=base('多审查者的共同漏检概率' if z else 'Joint miss probability across reviewers','教学假设：无共同原因时每人漏检20%；共同原因10%' if z else 'Teaching assumptions: 20% conditional miss; 10% common cause')
 x0=145;scale=23
 for val in (0,5,10,15,20):
  x=x0+val*scale;s+=f'<line x1="{x}" y1="116" x2="{x}" y2="338" stroke="#b7cdca" stroke-width="1"/>'+t(x-8,355,f'{val}%',14)
 for i,(n,a,b) in enumerate([(2,4,13.6),(3,.8,10.72),(4,.16,10.144)]):
  y=125+i*73;s+=t(30,y+30,f'{n}'+('人' if z else ' reviewers'),16)
  s+=rect(x0,y,a*scale,22,'#397d79')+t(x0+a*scale+8,y+16,f'{a:g}%',14)+rect(x0,y+29,b*scale,22,'#c58345')+t(x0+b*scale+8,y+45,f'{b:g}%',14)
 s+=rect(650,130,22,20,'#397d79')+t(682,147,'独立' if z else 'Independent',17)+rect(650,170,22,20,'#c58345')+t(682,187,'共同原因' if z else 'Common cause',17)+t(650,247,'10%风险下限' if z else '10% risk floor',20)+t(30,398,'概率为假设值；不是实际LLM漏检率。' if z else 'Hypothetical probabilities, not measured LLM error rates.',17)
 save(2,s)
 s=base('验收证据必须绑定实际产物' if z else 'Acceptance evidence must bind to the artifact','真实的旧日志仍不能证明新版本' if z else 'An authentic old log cannot validate a new version')
 rows=[('待发布候选','版本 / 摘要 B'),('已有测试日志','版本 / 摘要 A'),('独立复验','版本 / 摘要 B')] if z else [('Release candidate','Version / digest B'),('Existing test log','Version / digest A'),('Independent retest','Version / digest B')]
 for i,(a,b) in enumerate(rows):
  x=30+i*322;s+=rect(x,135,295,120,'#fae7d5' if i==1 else '#d9ece8')+t(x+15,174,a,21)+t(x+15,215,b,18)
 s+=t(30,300,'B ≠ A：拒绝旧证据' if z else 'B ≠ A: reject stale evidence',21)+t(545,300,'B = B：再核对断言与范围' if z else 'B = B: check assertions and scope',19)+t(30,377,'摘要确认身份；独立业务预期确认行为。' if z else 'Digests identify content; independent expectations verify behavior.',18)
 save(3,s)
imgs=[]
for l in ('zh','en'):
 for i in range(1,4): imgs.append(Image.open(BytesIO(cairosvg.svg2png(url=str(p/'assets'/f'F62-{i:02}.{l}.svg')))).convert('RGB'))
out=Image.new('RGB',(2000,1290),'white')
for i,im in enumerate(imgs):out.paste(im,((i//3)*1000,(i%3)*430))
out.save(p/'qa/b12b2_figures_montage.png')
