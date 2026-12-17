from pathlib import Path
from xml.sax.saxutils import escape
p=Path(__file__).resolve().parents[1]/'assets'
for lang in ('zh','en'):
 z=lang=='zh'
 def t(a,b):return a if z else b
 def tx(x,y,s,size=20,anchor='start'):return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}">{escape(str(s))}</text>'
 def rect(x,y,w,h,c):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{c}"/>'
 def line(x,y,x2,y2,c='#71888e'):return f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="2"/>'
 def svg(i,title,body):
  (p/f'F55-{i:02d}.{lang}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="440" viewBox="0 0 1000 440" role="img"><title>{escape(title)}</title><rect width="1000" height="440" rx="12" fill="#f5faf8"/><g font-family="Noto Sans CJK SC, sans-serif" fill="#173642">{tx(35,43,title,26)}{body}</g></svg>')
 # Bar lengths scaled by 40 USD/pixel; signed baseline
 body=tx(35,78,t('两年年末等额节省；初始支出 $20,000；折现率 10%','Equal year-end savings for 2 years; $20,000 outlay; 10% rate'),17)+line(560,100,560,352)+tx(560,94,'$0',16,'middle')
 for j,(label,val) in enumerate([(t('年节省 $8,000','$8,000/year'),-6115.70),(t('年节省 $11,523.81','$11,523.81/year'),0),(t('年节省 $12,000','$12,000/year'),826.45)]):
  y=125+76*j;body+=tx(35,y+25,label,20);h=abs(val)/40
  if h:body+=rect(560-h if val<0 else 560,y,h,34,'#c9874b' if val<0 else '#468984')
  body+=tx(560-h-10 if val<0 else 570+h,y+25,f'${val:,.2f}',20,'end' if val<0 else 'start')
 body+=tx(35,403,t('年节省变化约 $476 即可使基准方案跌至盈亏平衡。','A reduction of about $476/year takes the base case to break-even.'),18)
 svg(1,t('净现值对现金节省的敏感性','NPV sensitivity to cash savings'),body)
 body=tx(35,78,t('可用预算 $10,000；审查资源 8天；项目不可拆分','Budget $10,000; 8 review days; indivisible projects'),17)
 cols=[60,240,440,620,850];heads=[t('组合','Portfolio'),t('成本','Cost'),t('天数','Days'),'NPV',t('可行？','Feasible?')]
 for x,h in zip(cols,heads):body+=tx(x,122,h,18)
 for j,(n,c,d,v,ok) in enumerate([('A',6000,6,9000,True),('A+B',11000,10,16000,False),('B+C',10000,8,13500,True)]):
  y=150+65*j;body+=rect(35,y-7,930,50,'#d7eeea' if n=='B+C' else '#e7eceb')
  for x,s in zip(cols,[n,f'${c:,}',d,f'${v:,}',t('是','Yes') if ok else t('否','No')]):body+=tx(x,y+25,s,21)
 body+=tx(35,395,t('B+C 是全部可行子集中的最大NPV组合。','B+C maximizes NPV across all feasible subsets.'),18)
 svg(2,t('最大单项价值不保证组合最优','Largest individual NPV need not give the best portfolio'),body)
 body=tx(35,78,t('各策略现值（美元）；试验费 $2,000；年折现率 10%','Present values (USD); pilot fee $2,000; 10% annual rate'),17)+line(325,112,325,345)
 for j,(n,v) in enumerate([(t('立即承诺','Commit now'),909.09),(t('完美信号','Perfect signal'),1636.36),(t('80%准确率','80% accuracy'),363.64)]):
  y=130+j*70;body+=tx(310,y+26,n,19,'end')+rect(325,y,v/3.5,36,'#468984' if j==1 else '#92b7ba')+tx(340+v/3.5,y+26,f'${v:,.2f}',20)
 body+=tx(35,395,t('高信号继续、低信号停止；假设无额外延迟损失。','Continue on high signal, stop on low; no additional delay cost assumed.'),17)
 svg(3,t('信息质量决定分阶段投资的价值','Information quality determines staged investment value'),body)
