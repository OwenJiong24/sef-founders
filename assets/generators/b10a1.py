from pathlib import Path
from xml.sax.saxutils import escape
p=Path(__file__).resolve().parents[1]
for lang in ['zh','en']:
 z=lang=='zh'
 def txt(x,y,s,size=20,anchor='middle',color='#173642'):
  return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}">{escape(s)}</text>'
 def box(x,y,w,h,t,sub):
  return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#e7f2ef" stroke="#087e83"/>'+txt(x+w/2,y+34,t,20)+txt(x+w/2,y+65,sub,16)
 def write(n,title,body):
  (p/f'F49-{n:02}.{lang}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="360" viewBox="0 0 960 360" role="img"><title>{escape(title)}</title><rect width="960" height="360" fill="#fff"/><g font-family="Noto Sans CJK SC, sans-serif">{txt(480,40,title,26)}{body}</g></svg>')
 labels=[('网络','80 ms'),('应用等待与计算','100 ms'),('资源传输','320 ms'),('浏览器渲染','500 ms')] if z else [('Network','80 ms'),('App wait + work','100 ms'),('Asset delivery','320 ms'),('Browser render','500 ms')]
 b=''
 for i,(t,s) in enumerate(labels):
  x=30+i*235;b+=box(x,115,195,100,t,s)
  if i<3:b+=txt(x+215,170,'→',24)
 b+=txt(480,270,'串行示例合计 1,000 ms；实际可重叠' if z else 'Serial example: 1,000 ms; real stages may overlap',21)+txt(480,310,'教学假设 / Teaching assumptions',16)
 write(1,'端到端时间边界' if z else 'End-to-end latency boundary',b)
 b=txt(34,90,'样本 / Sample',18,'start')+txt(34,145,'A: 95 × 100 ms + 5 × 4,000 ms',20,'start')+txt(34,220,'B: 100 × 295 ms',20,'start')
 for y,w,col in [(160,760,'#087e83'),(235,800,'#087e83')]:b+=f'<rect x="34" y="{y}" width="{w}" height="24" fill="{col}"/>'
 b+='<rect x="794" y="160" width="40" height="24" fill="#c66b32"/>'+txt(34,305,'均值均为 295 ms；p99：A 4,000 ms，B 295 ms' if z else 'Both means: 295 ms; p99: A 4,000 ms, B 295 ms',21,'start')
 write(2,'均值相同，长尾不同' if z else 'Equal means, different tails',b)
 b=txt(480,78,'μ = 100/s; W = 1/(μ − λ)',20)
 for i,(rho,ms) in enumerate([(50,20),(80,50),(90,100),(95,200),(99,1000)]):
  y=108+i*43;w=ms*.65;b+=txt(110,y+17,f'{rho}%',18)+f'<rect x="180" y="{y}" width="{w}" height="25" fill="#087e83"/>'+txt(190+w,y+19,f'{ms} ms',18,'start')
 write(3,'M/M/1：接近饱和时延迟快速上升' if z else 'M/M/1: latency grows near saturation',b)
