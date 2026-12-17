from pathlib import Path
from xml.sax.saxutils import escape
p=Path(__file__).resolve().parents[1]
for lang in ['zh','en']:
 z=lang=='zh'
 def t(x,y,s,size=20,anchor='middle',color='#173642'):
  return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}">{escape(s)}</text>'
 def rect(x,y,w,h,color='#087e83'):
  return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{color}"/>'
 def line(x1,y1,x2,y2,col='#78909c',dash=''):
  return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2" {dash}/>'
 def write(n,title,b):
  (p/f'F50-{n:02}.{lang}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="360" viewBox="0 0 960 360" role="img"><title>{escape(title)}</title><rect width="960" height="360" fill="#fff"/><g font-family="Noto Sans CJK SC, sans-serif">{t(480,40,title,26)}{b}</g></svg>')
 b=t(40,84,'节点数' if z else 'Nodes',17,'start')+t(225,84,'理想前端容量（浅色） / 模型上限（深色）' if z else 'App-only capacity (light) / Model ceiling (dark)',17,'start')
 for i,(n,cap) in enumerate([(1,100),(2,200),(3,240),(4,240)]):
  y=106+48*i;b+=t(110,y+20,str(n),20)+rect(225,y,n*100*1.45,27,'#dbe8e7')+rect(225,y,cap*1.45,27)+t(835,y+20,f'{cap} / {n*100}',17,'start')
 b+=line(225+240*1.45,95,225+240*1.45,289,'#c66b32','stroke-dasharray="5 5"')+t(480,320,'共享依赖：240 请求/秒 · 教学假设' if z else 'Shared dependency: 240 requests/s · illustrative model',20)
 write(1,'前端扩容与共享瓶颈' if z else 'Application scaling with a shared constraint',b)
 # piecewise fluid queue with linearly increasing/decreasing backlog
 b=line(110,285,875,285)+line(110,285,110,88)+t(32,80,'积压' if z else 'Jobs',16,'start')+t(905,290,'min',16)
 for x,lab in [(110,'0'),(430,'10'),(857,'23.33')]: b+=line(x,285,x,291)+t(x,313,lab,17)
 for yy,lab in [(285,'0'),(105,'4000')]:b+=t(98,yy+5,lab,17,'end')
 b+='<polyline points="110,285 430,105 857,285 875,285" fill="none" stroke="#087e83" stroke-width="5"/>'+t(310,145,'+400/min',19)+t(655,178,'−300/min',19)+t(480,345,'流体近似：13.33分钟清空；突发后第14分钟清零' if z else 'Fluid model: 13.33 min to drain; discrete: 14 min after burst',16)
 write(2,'突发负载结束后仍需清理积压' if z else 'Backlog persists after the burst',b)
 b=t(42,90,'30天 · $0.12/实例小时' if z else '30 days · $0.12 per instance-hour',18,'start')
 for i,(label,val) in enumerate([(('4台全天' if z else '4 always on'),345.6),(('2台全天 + 2台每日4小时' if z else '2 always on + 2 for 4h/day'),201.6)]):
  y=112+90*i;b+=t(42,y+18,label,19,'start')+rect(42,y+29,val*1.85,30)+t(52+val*1.85,y+51,f'${val:.2f}',19,'start')
 b+=t(480,329,'仅实例费用，未含依赖、故障余量与预热' if z else 'Instance cost only; excludes dependencies, redundancy and warm-up',19)
 write(3,'固定容量与弹性容量的成本示例' if z else 'Fixed and elastic capacity cost example',b)
