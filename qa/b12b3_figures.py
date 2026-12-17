from pathlib import Path
from xml.sax.saxutils import escape
from io import BytesIO
import cairosvg
from PIL import Image
p=Path(__file__).resolve().parents[1]
for l in ('zh','en'):
 z=l=='zh'
 def t(x,y,txt,size=18,fill='#173642'): return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}">{escape(txt)}</text>'
 def rect(x,y,w,h,fill): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}"/>'
 def base(title,sub): return f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="430" viewBox="0 0 1000 430" role="img"><title>{escape(title)}</title><rect width="1000" height="430" rx="12" fill="#f5faf8"/><g font-family="Noto Sans CJK SC, sans-serif">'+t(30,42,title,26)+t(30,79,sub,18)
 def save(i,s): (p/'assets'/f'F63-{i:02}.{l}.svg').write_text(s+'</g></svg>')
 s=base('AI产品的可信边界' if z else 'Trusted boundaries in an AI product','授权和事实核验由可信执行层负责；发布绑定人工确认。' if z else 'Trusted execution checks scope and facts; publication binds approval.')
 rows=[('授权检索','租户 / 商品 / 版本'),('候选生成','只有合法资料'),('事实核验','声明 + 证据 + 版本'),('人工确认','绑定最终内容摘要')] if z else [('Scoped retrieval','Tenant / product / version'),('Generate draft','Eligible evidence only'),('Validate claims','Claim + evidence + version'),('Human approval','Bind final content digest')]
 for i,(a,b) in enumerate(rows):
  x=30+i*245;s+=rect(x,125,215,104,'#fae7d5' if i==1 else '#d9ece8')+t(x+12,158,a,20)+t(x+12,193,b,15)
  if i<3:s+=t(x+220,183,'→',20)
 s+=rect(30,258,460,105,'#e2edf5')+t(48,291,'失败或缺证：回到手动编辑' if z else 'Failure or missing proof: manual editor',19)+t(48,332,'保留草稿，无未经授权的副作用' if z else 'Preserve draft; no unauthorized effects',16)
 s+=rect(510,258,460,105,'#d9ece8')+t(528,291,'发布事务：重验权限与事实版本' if z else 'Publish: recheck scope and fact version',19)+t(528,332,'同操作ID重试：无重复发布' if z else 'Same operation ID: no duplicate publish',16)
 s+=t(30,400,'教学控制设计；不保证自由文本所有语义正确。' if z else 'Teaching design; does not establish correctness of every free-text claim.',17);save(1,s)
 s=base('相同950项验收：路由成本对比' if z else 'Same 950 accepted tasks: routing cost','1000次合成请求；比较全部模型及处理费用（美元）' if z else '1,000 synthetic requests; total model and processing costs (USD)')
 for y,parts,label,total,unit in [(146,[10,16,19],'有限升级' if z else 'Routed',45,'0.04737'),(245,[0,80,19],'全部强模型' if z else 'All strong',99,'0.10421')]:
  s+=t(30,y+27,label,18);x=192
  for v,color in zip(parts,['#397d79','#c58345','#7398ae']):
   if v:s+=rect(x,y,v*6,42,color)+t(x+v*3-8,y+27,str(v),16,'#ffffff');x+=v*6
  s+=t(810,y+26,(f'合计 ${total}' if z else f'${total} total'),18)+t(810,y+53,(f'${unit}/项' if z else f'${unit}/task'),15)
 for i,(color,txt) in enumerate(zip(['#397d79','#c58345','#7398ae'],['经济模型','强模型','处理费'] if z else ['Economical model','Strong model','Processing'])):
  x=30+320*i;s+=rect(x,343,24,20,color)+t(x+34,360,txt,17)
 s+=t(30,405,'合成样本通过数相同；不保证实际质量、延迟或接受集合相同。' if z else 'Synthetic acceptance counts match; real quality, latency and accepted subsets may differ.',17);save(2,s)
 s=base('总体提升不能覆盖关键组退化' if z else 'Aggregate gains cannot override critical regressions','合成1000项任务：900普通，100受保护；关键组门禁 ≥ 98%' if z else 'Synthetic cohort: 900 ordinary, 100 protected; protected gate ≥ 98%')
 for i,(name,a,b) in enumerate([('总体' if z else 'Overall',90.9,94.5),('普通' if z else 'Ordinary',90,95),('受保护' if z else 'Protected',99,90)]):
  y=120+i*84;s+=t(30,y+35,name,19)
  for j,(v,col) in enumerate([(a,'#7398ae'),(b,'#c58345' if i==2 else '#397d79')]):
   yy=y+j*30;s+=rect(180,yy,v*5.5,24,col)+t(190+v*5.5,yy+18,f'{v:g}%',16)
 s+=rect(805,126,20,20,'#7398ae')+t(835,143,'基线' if z else 'Baseline',17)+rect(805,166,20,20,'#397d79')+t(835,183,'候选' if z else 'Candidate',17)+rect(805,206,20,20,'#c58345')+t(835,223,'未达门禁' if z else 'Below gate',17)+t(805,315,'拒绝上线' if z else 'Reject rollout',21,'#a45b25')+t(30,405,'受保护组从99/100降至90/100，未达到事前门禁。' if z else 'Protected slice drops from 99/100 to 90/100, failing the predefined gate.',17);save(3,s)
imgs=[]
for l in ('zh','en'):
 for i in range(1,4):imgs.append(Image.open(BytesIO(cairosvg.svg2png(url=str(p/'assets'/f'F63-{i:02}.{l}.svg')))).convert('RGB'))
out=Image.new('RGB',(2000,1290),'white')
for i,im in enumerate(imgs):out.paste(im,((i//3)*1000,(i%3)*430))
out.save(p/'qa/b12b3_figures_montage.png')
