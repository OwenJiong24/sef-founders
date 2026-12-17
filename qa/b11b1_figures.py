from pathlib import Path
from xml.sax.saxutils import escape
p=Path(__file__).resolve().parents[1]/'assets'
for lang in ('zh','en'):
 z=lang=='zh'
 def t(a,b):return a if z else b
 def tx(x,y,s,size=20,anchor='start',color='#173642'):return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}">{escape(str(s))}</text>'
 def rect(x,y,w,h,c):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{c}"/>'
 def line(x,y,x2,y2,c='#71888e',w=2):return f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"/>'
 def svg(i,title,body):
  (p/f'F56-{i:02d}.{lang}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="440" viewBox="0 0 1000 440" role="img"><title>{escape(title)}</title><rect width="1000" height="440" rx="12" fill="#f5faf8"/><g font-family="Noto Sans CJK SC, sans-serif">{tx(35,43,title,26)}{body}</g></svg>')
 body=''; cols=[(35,t('实现来源','Implementation'),[t('原创业务代码','Original business code'),t('外部组件','External components'),t('远程服务','Remote services')]),(350,t('运行责任','Operations'),[t('客户自托管','Customer-operated'),t('供应商托管','Provider-operated'),t('分层共享','Shared by layer')]),(665,t('权利范围','Rights'),[t('使用与修改','Use and modify'),t('再分发与转移','Redistribute and transfer'),t('合同期限与退出','Term and exit')])]
 for x,h,ls in cols:
  body+=rect(x,100,300,245,'#e0eeeb')+tx(x+18,135,h,23)
  for j,s in enumerate(ls):body+=rect(x+15,155+58*j,270,46,'#ffffff')+tx(x+25,184+58*j,s,18)
 body+=tx(35,393,t('三维独立：开源组件可以购买托管服务，商业许可也可以自托管。','Independent dimensions: open source can be managed; commercial code can be self-hosted.'),17)
 svg(1,t('三个维度定义实际采购对象','Three dimensions define the procurement object'),body)
 # axes in thousands of orders and dollars
 x0,y0=100,345; w,h=650,240
 def X(q):return x0+q/60*w
 def Y(c):return y0-c/140*h
 body=tx(35,78,t('24个月成本（千美元）；假设同等服务水平','24-month cost ($000); equal service level assumed'),18)
 for c in [0,35,70,105,140]:body+=line(x0,Y(c),x0+w,Y(c),'#c8d7d5',1)+tx(x0-12,Y(c)+5,c,15,'end')
 for q in [0,10,20,30,40,50,60]:body+=tx(X(q),367,q,15,'middle')
 for name,b,m,col in [('B',52.8,.24,'#173642'),('S',13.6,1.92,'#b66a32'),('O',29.2,.72,'#087e83')]:body+=line(X(0),Y(b),X(60),Y(b+60*m),col,3)
 for q in [13,49.1666667]:body+=f'<line x1="{X(q)}" y1="105" x2="{X(q)}" y2="345" stroke="#839a99" stroke-dasharray="5 5"/>'
 body+=tx(X(6.5),110,'S',18,'middle')+tx(X(31),110,'O',18,'middle')+tx(X(55),110,'B',18,'middle')+tx(100,402,t('月订单量（千）','Monthly orders (000)'))+tx(500,402,t('最低成本切换：13k / 49.17k','Least-cost switches: 13k / 49.17k'),17)
 body+=line(790,134,815,134,'#173642',3)+tx(825,140,t('B 自研','B Build'),17)+line(790,174,815,174,'#b66a32',3)+tx(825,180,t('S 购买','S Buy'),17)+line(790,214,815,214,'#087e83',3)+tx(825,220,t('O 自托管','O Self-host'),17)
 svg(2,t('成本曲线的下包络','The lower envelope of cost curves'),body)
 body=tx(35,78,t('相同总额可能隐藏逐笔错误（单位：美分）','Equal totals can hide record-level defects (cents)'),18)
 for x,head,rows in [(35,t('源系统','Source'),['A · U1 · 6000','B · U2 · 5000']),(355,t('错误导入','Faulty import'),['A · U1 · 5000','B · U2 · 6000']),(675,t('逐笔核验后','After reconciliation'),['A · U1 · 6000','B · U2 · 5000'])]:
  body+=rect(x,110,290,210,'#f2dfcd' if x==355 else '#e0eeeb')+tx(x+18,145,head,23)
  for j,s in enumerate(rows):body+=tx(x+18,195+44*j,s,20)
  body+=tx(x+18,290,t('总额 11000','Total 11000'),20)
 body+=tx(35,386,t('行数与总额均相同；中间方案两笔均错，必须拒绝放行。','Counts and totals agree; both middle records are wrong. Reject release.'),19)
 svg(3,t('退出门禁需要独立逐笔证据','Exit gates require independent record-level evidence'),body)
