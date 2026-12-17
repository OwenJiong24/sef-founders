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
  (p/f'F57-{i:02d}.{lang}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="440" viewBox="0 0 1000 440" role="img"><title>{escape(title)}</title><rect width="1000" height="440" rx="12" fill="#f5faf8"/><g font-family="Noto Sans CJK SC, sans-serif">{tx(35,43,title,26)}{body}</g></svg>')
 body=''; cols=[(35,t('过去选择','Past choice'),[t('加速首次交付','Earlier delivery'),t('局部重复或耦合','Copies or coupling'),t('边界与退出条件','Scope and exit')]),(350,t('未来负担','Future burden'),[t('增量工时','Extra work hours'),t('等待与运行成本','Waiting and running cost'),t('共享风险','Shared risk')]),(665,t('当前决策','Current decision'),[t('偿还或分段迁移','Repay or stage'),t('隔离与延迟','Isolate or delay'),t('安全退役','Safe retirement')])]
 for x,h,ls in cols:
  body+=rect(x,100,300,245,'#e0eeeb')+tx(x+18,135,h,23)
  for j,s in enumerate(ls):body+=rect(x+15,155+58*j,270,46,'#ffffff')+tx(x+25,184+58*j,s,18)
 body+=tx(35,393,t('与同等服务水平的可行替代方案比较；安全约束先于收益排序。','Compare feasible equal-service alternatives; safety constraints precede return ranking.'),17)
 svg(1,t('从过去选择到当前偿债决策','From past choice to current debt decision'),body)
 x0,y0=105,345;w,h=650,245
 def X(n):return x0+n/35*w
 def Y(v):return y0-(v+40)/80*h
 body=tx(35,78,t('三年净现值（千美元）；年折现率10%','Three-year NPV ($000); annual discount rate 10%'),18)
 for v in [-40,-20,0,20,40]:body+=line(x0,Y(v),x0+w,Y(v),'#a6bbb7' if v==0 else '#d0dedb',2 if v==0 else 1)+tx(x0-12,Y(v)+5,v,15,'end')
 for n in range(0,36,5):body+=tx(X(n),367,n,15,'middle')
 def val(n):return (-30000+(800*n-3000)*sum(1/1.1**k for k in range(1,4)))/1000
 body+=line(X(0),Y(val(0)),X(35),Y(val(35)),'#087e83',4)
 n=18.829305;body+=f'<circle cx="{X(n)}" cy="{Y(0)}" r="6" fill="#b66a32"/>'+tx(X(n)+12,Y(0)-14,'18.83',18)+tx(105,402,t('每年规则变更次数','Annual rule changes'),19)
 body+=rect(780,125,185,165,'#e0eeeb')+tx(795,155,t('盈亏平衡','Break-even'),20)+tx(795,194,'18.83 / yr',20)+tx(795,235,t('20次：+$2.33k','20 changes:'),17)+(tx(795,261,'+$2.33k',18) if not z else '')
 svg(2,t('债务偿还回报随变更频率变化','Repayment value varies with change frequency'),body)
 body=tx(35,78,t('每季度额外工时；另有80小时一次性迁移成本','Extra hours per quarter; plus 80 one-time migration hours'),18)
 for j,(q,a) in enumerate(zip(['Q1','Q2','Q3','Q4'],[24,36,48,60])):
  x=115+j*160;body+=rect(x,340-a*3.5,54,a*3.5,'#b66a32')+tx(x+27,330-a*3.5,a,18,'middle')+rect(x+62,298,54,42,'#087e83')+tx(x+89,288,12,18,'middle')+tx(x+58,365,q,18,'middle')
 body+=line(85,340,785,340)+rect(800,125,165,160,'#e0eeeb')+tx(815,153,t('第一年净释放','Year-one net'),18)+tx(815,196,'168 − 48 − 80',17)+tx(815,244,t('40 小时','40 hours'),24)+rect(115,390,20,18,'#b66a32')+tx(145,405,t('继续复制','More copies'),17)+rect(390,390,20,18,'#087e83')+tx(420,405,t('统一后验证','After consolidation'),17)
 svg(3,t('传播扩大后续变更的增量负担','Propagation increases incremental change effort'),body)
