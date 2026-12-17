from pathlib import Path
from xml.sax.saxutils import escape
p=Path(__file__).resolve().parents[1]/'assets'
for lang in ('zh','en'):
 z=lang=='zh'
 def t(zh,en): return zh if z else en
 def svg(i,title,body):
  (p/f'F54-{i:02d}.{lang}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="440" viewBox="0 0 1000 440" role="img"><title>{escape(title)}</title><rect width="1000" height="440" rx="12" fill="#f5faf8"/><g font-family="Noto Sans CJK SC, sans-serif" fill="#173642">{txt(35,43,title,26)}{body}</g></svg>')
 def txt(x,y,s,fs=18,anchor='start'):
  return f'<text x="{x}" y="{y}" font-size="{fs}" text-anchor="{anchor}">{escape(str(s))}</text>'
 def rect(x,y,w,h,fill='#468984'):
  return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" rx="3"/>'
 def line(x,y,x2,y2,stroke='#7c959b',dash=''):
  return f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="2" {dash}/>'
 # Zero baseline and bars: exact values, scale 1px/40 USD
 body=txt(35,76,t('月贡献扣除固定工程成本（美元）','Monthly contribution after fixed engineering cost (USD)'),17)+line(70,228,950,228)+txt(35,233,'0',16)
 for j,(q,v) in enumerate([(5000,-10000),(10000,0),(12000,4000),(12001,-1998),(13000,0)]):
  x=125+j*183; h=abs(v)/80; y=228-h if v>0 else 228
  if h: body+=rect(x-34,y,68,h,'#468984' if v>0 else '#c9874b')
  body+=txt(x, y-8 if v>=0 else y+h+22,f'{v:,}',18,'middle')+txt(x,405,f'{q:,}',18,'middle')
 body+=txt(35,430,t('订单数；超过12,000笔触发6,000美元额外固定费用。','Orders; exceeding 12,000 triggers an additional $6,000 fixed cost.'),15)
 svg(1,t('固定成本升档会改变贡献余额','Capacity steps change contribution balance'),body)
 # Cumulative six week bars, same scale across groups
 body=txt(35,78,t('六周累计工作项（相同需求与审查能力）','Cumulative work items over six weeks (same demand and review capacity)'),17)
 for idx,(label,gen,acc,back) in enumerate([(t('两个席位','Two seats'),72,72,0),(t('三个席位','Three seats'),108,72,36)]):
  y=118+idx*144;body+=txt(35,y-8,label,20)
  for k,(name,val,col) in enumerate([(t('候选','Candidates'),gen,'#92b7ba'),(t('验收','Accepted'),acc,'#468984'),(t('积压','Backlog'),back,'#c9874b')]):
   yy=y+k*37;body+=txt(195,yy+19,name,16,'end')+rect(210,yy,val*5.5,25,col)+txt(220+val*5.5,yy+19,val,17)
 body+=txt(35,414,t('新增候选36项，验收增量为0；积压36项。','36 additional candidates, zero additional acceptances, 36 backlogged.'),17)
 svg(2,t('增加生成能力未必增加交付','More generation need not increase delivery'),body)
 body=txt(35,76,t('同等服务假设；未折现（美元）','Equivalent service assumption; undiscounted (USD)'),17)
 for j,(m,a,b) in enumerate([(3,12700,10500),(12,20800,24000)]):
  y=112+j*132;body+=txt(35,y+21,t(f'{m}个月',f'{m} months'),20)
  for k,(label,v,col) in enumerate([('A',a,'#468984'),('B',b,'#92b7ba')]):
   yy=y+k*46;body+=txt(195,yy+25,label,19,'end')+rect(210,yy,v/40,33,col)+txt(220+v/40,yy+25,f'{v:,}',19)
 body+=txt(35,414,t('交点约6.67个月；实际合同、风险与退出费用需核验。','Intersection at about 6.67 months; verify contract, risk and exit costs.'),17)
 svg(3,t('比较期限可以改变TCO排序','Comparison horizon can reverse TCO ranking'),body)
