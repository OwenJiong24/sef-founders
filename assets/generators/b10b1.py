from pathlib import Path
from xml.sax.saxutils import escape
p=Path(__file__).resolve().parents[1]
for lang in ['zh','en']:
 z=lang=='zh'; t=lambda a,b:a if z else b
 def text(x,y,s,size=23,color='#173642',anchor='middle'):
  return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}">{escape(s)}</text>'
 def rect(x,y,w,h,fill='#e2eeee',stroke='#087e83'):
  return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
 def line(x1,y1,x2,y2,arrow=False):
  return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#173642" stroke-width="2"'+(' marker-end="url(#a)"' if arrow else '')+'/>'
 def save(i,title,body,h=360):
  s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 {h}" width="960" height="{h}" role="img"><title>{escape(title)}</title><rect width="960" height="{h}" fill="white"/><defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#173642"/></marker></defs><g font-family="Noto Sans CJK SC, sans-serif">'+text(480,39,title,28)+body+'</g></svg>'
  (p/f'F52-{i:02}.{lang}.svg').write_text(s)
 body=''
 for y,label,used,amount,caption in [(100,t('时间预算','Time budget'),.2315,t('10 / 43.2 分钟','10 / 43.2 min'),t('消耗 23.15%','23.15% consumed')),(217,t('请求预算','Request budget'),2,t('2,000 / 1,000 次','2,000 / 1,000 attempts'),t('消耗 200%','200% consumed'))]:
  body+=text(40,y-9,label,23,anchor='start')+rect(290,y-29,300,32,'#f0f3f2','#a9c3c1')+f'<rect x="290" y="{y-29}" width="{300*used}" height="32" rx="5" fill="'+('#087e83' if used<=1 else '#b77938')+'"/>'+line(590,y-40,590,y+13)+text(590,y+36,t('预算上限','Budget limit'),17)+text(40,y+28,amount,19,anchor='start')+text(870,y+36,caption,20,anchor='end')
 body+=text(480,330,t('教学假设：30天，100万次有效尝试，10分钟故障中每分钟200次全部失败','Teaching inputs: 30 days, 1M attempts, 10 minutes at 200 failed attempts/min'),17)
 save(1,t('同一次故障，两种错误预算','One incident, two error budgets'),body)
 # proportional timeline -18 to +50, with technical and business milestones
 body=line(90,160,900,160,True)
 for x,a,b in [(90,'11:42',t('可用恢复点','Usable point')),(304,'12:00',t('中断；RPO 15分钟','Outage; RPO 15 min')),(721,'12:35',t('进程启动','Process starts')),(900,'12:50',t('业务恢复','Business ready'))]:
  body+=line(x,145,x,175)+text(x,112,a,18,anchor='start' if x==90 else ('end' if x==900 else 'middle'))+text(x,137,b,16,anchor='start' if x==90 else ('end' if x==900 else 'middle'))
 body+=rect(90,190,214,36,'#f6e7d6','#b77938')+text(197,215,t('18分钟','18 minutes'),20)+rect(304,250,596,36)+text(602,275,t('50分钟：中断到业务放行','50 min: interruption to business release'),21)+text(480,335,t('合成时钟；RPO与RTO是目标，实际结果需要演练','Synthetic clock; objectives require observed recovery evidence'),17)
 save(2,t('恢复点与业务恢复的时间线','Recovery point and business restoration'),body)
 body=''
 for x,a,b in [(35,t('备份恢复','Backup restored'),t('订单 A · $50','Order A · $50')),(355,t('独立渠道记录','Independent channel'),t('A $50 + B $60','A $50 + B $60')),(675,t('差异检查','Reconciliation'),t('订单 B 缺失','Order B missing'))]:
  body+=rect(x,75,250,100)+text(x+125,110,a,22)+text(x+125,151,b,21)
 body+=line(285,125,350,125,True)+line(605,125,670,125,True)+rect(95,235,330,74,'#f6e7d6','#b77938')+text(260,263,t('缺失履约快照 → 拒绝','Missing snapshot → block'),21)+text(260,288,t('不自动再次扣款','No automatic recharge'),17)+rect(535,235,330,74)+text(700,263,t('可信快照 + 稳定ID','Trusted snapshot + stable ID'),21)+text(700,288,t('重建订单并再次对账','Rebuild order, reconcile again'),17)+line(800,175,700,232,True)+line(800,175,260,232,True)
 save(3,t('恢复数据库后，业务证据仍须一致','Restored database still needs business evidence'),body)
