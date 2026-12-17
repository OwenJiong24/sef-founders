from pathlib import Path
from xml.sax.saxutils import escape
from io import BytesIO
import cairosvg
from PIL import Image
p=Path(__file__).resolve().parents[1]
for l in ('zh','en'):
 z=l=='zh'
 def t(x,y,s,n=18,c='#173642'):return f'<text x="{x}" y="{y}" font-size="{n}" fill="{c}">{escape(s)}</text>'
 def box(x,y,w,h,c):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{c}"/>'
 def line(x,y,x2,y2,c='#67858b',w=2):return f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"/>'
 def base(a,b):return f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="430" viewBox="0 0 1000 430" role="img"><title>{escape(a)}</title><rect width="1000" height="430" rx="12" fill="#f5faf8"/><g font-family="Noto Sans CJK SC, sans-serif">'+t(30,42,a,26)+t(30,79,b,17)
 def save(i,s):(p/'assets'/f'F65-{i:02}.{l}.svg').write_text(s+'</g></svg>')
 s=base('组织记忆的四层接口' if z else 'Four interfaces of organizational memory','原始材料保留来源；权威规则经批准；执行上下文按任务构建。' if z else 'Preserve provenance; approve rules; assemble task-specific context.')
 rows=[('原始层','邮件、日志、访谈','保留与访问政策'),('解释层','摘要、标签、主张','保留出处与不确定性'),('权威层','裁定、规则、记录引用','负责人批准与版本'),('运行层','任务快照、证据、下一步','最小授权与上下文预算')] if z else [('Original','Messages, logs, interviews','Retention and access'),('Interpretation','Summaries, tags, claims','Provenance and uncertainty'),('Authority','Decisions, rules, record links','Owner approval and versions'),('Runtime','Task snapshot, evidence, next step','Least privilege and budget')]
 for i,(a,b,c) in enumerate(rows):
  y=105+i*73;s+=box(28,y,944,62,['#e2edf5','#e2edf5','#fae7d5','#d9ece8'][i])+t(45,y+38,a,20)+t(246,y+38,b,18)+t(658,y+38,c,16)
 s+=t(30,410,'摘要写入权 ≠ 政策批准权。索引与缓存需响应撤权。' if z else 'Summary write access grants no approval authority. Revoke derived access too.',17);save(1,s)
 s=base('政策选择：先筛选，再检查替代关系' if z else 'Policy resolution: filter, then supersession','示例：D18 为未批准建议；D19 于3月1日生效。' if z else 'Fixture: D18 is a proposal; D19 takes effect March 1.')
 s+=line(200,130,950,130);s+=t(200,115,'1月' if z else 'Jan',17)+t(450,115,'2月' if z else 'Feb',17)+t(700,115,'3月' if z else 'Mar',17)
 for y,label,x,end,c in [(156,'D17',200,950,'#7398ae'),(222,'D18',450,950,'#bda48b'),(288,'D19',700,950,'#397d79')]:
  s+=t(30,y+30,label,20)+box(x,y,end-x,42,c)
 s+=t(212,185,'已批准 / 500' if z else 'Approved / 500',18,'#ffffff')+t(462,251,'提议 / 排除' if z else 'Proposal / excluded',18,'#173642')+t(711,317,'批准 / 300' if z else 'Approved / 300',18,'#ffffff')
 s+=t(30,373,'2月订单 → D17；4月订单 → D19（明确替代D17）。' if z else 'February order → D17; April order → D19 (explicitly supersedes D17).',17)+t(30,405,'同级冲突无明确替代：阻断并升级。' if z else 'Unresolved peer conflict: block and escalate.',17);save(2,s)
 s=base('结构化记忆投资：第7次交接开始净节约' if z else 'Memory investment: net savings from handoff 7','教学假设：固定8小时，每次净节约1.25小时。' if z else 'Teaching assumptions: eight fixed hours, 1.25 net hours per use.')
 x0,y0=110,230; sx,sy=68,12
 s+=line(x0,105,x0,342)+line(x0,y0,930,y0)
 for v in [-8,-4,0,4,8]:
  y=y0-v*sy;s+=line(x0,y,930,y,'#d4e1e1',1)+t(45,y+5,str(v),16)
 for n in range(13):
  x=x0+n*sx;s+=t(x-4,363,str(n),15)
  if n: s+=line(x-sx,y0-(1.25*(n-1)-8)*sy,x,y0-(1.25*n-8)*sy,'#087e83',3)
  s+=f'<circle cx="{x}" cy="{y0-(1.25*n-8)*sy}" r="4" fill="#087e83"/>'
 s+=t(30,103,'净工时' if z else 'Net hours',16)+t(797,393,'交接次数' if z else 'Handoffs',16)
 s+=t(370,294,'6: −0.5 h',17)+t(602,198,'7: +0.75 h',17)+t(30,411,'风险收益另计；模型并非企业实测。' if z else 'Risk benefits are separate; not measured enterprise returns.',16);save(3,s)
montage=Image.new('RGB',(1000,1290),'white')
for i in range(1,4):
 for j,l in enumerate(('zh','en')):
  im=Image.open(BytesIO(cairosvg.svg2png(url=str(p/'assets'/f'F65-{i:02}.{l}.svg'),output_width=500,output_height=215))).convert('RGB')
  montage.paste(im,(j*500,(i-1)*430));
# crop montage to avoid empty bands: stack pairs tightly
m=Image.new('RGB',(1000,645),'white')
for i in range(1,4):
 for j,l in enumerate(('zh','en')):
  im=Image.open(BytesIO(cairosvg.svg2png(url=str(p/'assets'/f'F65-{i:02}.{l}.svg'),output_width=500,output_height=215))).convert('RGB');m.paste(im,(j*500,(i-1)*215))
m.save(p/'qa/b13a2_figures_montage.png')
