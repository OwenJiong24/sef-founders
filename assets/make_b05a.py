from pathlib import Path
from html import escape
P=Path(__file__).parent
# Original teaching art; all positions in SVG viewBox units. Each panel supplies bilingual labels.
FONT='Noto Sans CJK SC, Microsoft YaHei, sans-serif'
class Figure:
 def __init__(self,title,lang,w=1000,h=420):
  self.w=w;self.h=h;self.a=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img"><title>{escape(title)}</title><defs><marker id="arr" markerWidth="9" markerHeight="9" refX="8" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#426a70"/></marker></defs><rect width="100%" height="100%" rx="12" fill="#f5f8f6"/>'];self.lang=lang;self.text(35,38,title,24,anchor='start',bold=True)
 def text(self,x,y,t,size=19,anchor='middle',bold=False,color='#173642'):
  lines=t.split('|');self.a.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size}" font-weight="{"700" if bold else "400"}" fill="{color}">'+''.join(f'<tspan x="{x}" dy="{0 if j==0 else size*1.30}">{escape(l)}</tspan>' for j,l in enumerate(lines))+'</text>')
 def box(self,x,y,w,h,t,kind='normal',size=18):
  fill,stroke={'normal':('#e5f0ed','#548c8b'),'plain':('#ffffff','#b7ccc7'),'risk':('#fff1e6','#b66c36'),'blue':('#e6eef7','#63869f')}[kind];self.a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'); n=len(t.split('|'));self.text(x+w/2,y+h/2+size*.32-(n-1)*size*.65,t,size,bold=True)
 def line(self,x,y,x2,y2,arrow=True,dash=False):
  d='stroke-dasharray="7 5"' if dash else '';a='marker-end="url(#arr)"' if arrow else ''
  self.a.append(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="#426a70" stroke-width="2.5" {d} {a}/>')
 def save(self,id):
  (P/f'{id}.{self.lang}.svg').write_text(''.join(self.a)+'</svg>')
 def row(self,labels,y,w=200,h=76,kind='normal',x0=35,gap=None,size=18):
  gap=gap if gap is not None else (self.w-2*x0-w*len(labels))/(len(labels)-1);pos=[]
  for i,t in enumerate(labels):
   x=x0+i*(w+gap);self.box(x,y,w,h,t,kind,size);pos.append((x,y,w,h));
   if i:self.line(pos[-2][0]+w,y+h/2,x-7,y+h/2)
  return pos
for lang in ('zh','en'):
 z=lang=='zh';t=lambda a,b:a if z else b
 f=Figure(t('F21-01 · 履约状态与异常路径','F21-01 · Fulfillment states and exceptions'),lang)
 f.row([t('待支付 W','Waiting W'),t('已支付 P','Paid P'),t('已发货 S','Shipped S'),t('已完成 D','Delivered D')],90,w=205,h=76,size=18)
 f.text(500,194,t('支付确认 → 发货 → 交付（各自有守卫）','Confirmation → shipment → delivery (each guarded)'),17)
 f.box(35,250,205,76,t('已取消 C','Canceled C'),'risk');f.line(137,166,137,243)
 f.box(385,250,270,76,t('迟到付款：核对案件','Late payment: reconcile'),'blue');f.line(240,288,378,288,True,True)
 f.text(500,389,t('终止履约不等于丢弃资金事件。','Ending fulfillment does not discard financial events.'),17);f.save('F21-01')
 f=Figure(t('F21-02 · 三个维度，一个约束集合','F21-02 · Three dimensions, one constraint set'),lang)
 for i,(a,b) in enumerate([(t('物流','Fulfillment'),t('已发货','Shipped')),(t('支付','Payment'),t('已确认','Confirmed')),(t('退款对象','Refund object'),t('渠道处理中','Processing'))]):
  y=82+i*95;f.box(35,y,220,68,a,'blue');f.box(310,y,250,68,b);f.line(255,y+34,303,y+34);f.line(560,y+34,674,220)
 f.box(680,163,285,114,t('跨域规则|额度、身份、时限','Cross-domain rules|Capacity, actor, deadline'),'risk',17)
 f.text(500,390,t('5 × 4 × 6 = 120 种理论组合；合法集合更小。','5 × 4 × 6 = 120 potential combinations; fewer are legal.'),17);f.save('F21-02')
 f=Figure(t('F21-03 · 多入口与受控状态写入','F21-03 · Multiple inputs, controlled state writes'),lang)
 for i,a in enumerate([t('买家 / 卖家 API','Buyer / seller API'),t('渠道回调','Provider callback'),t('定时 / 管理任务','Scheduled / admin')]):
  y=82+i*90;f.box(35,y,250,62,a,'blue',17);f.line(285,y+31,362,207)
 f.box(368,146,265,122,t('可信身份 + 守卫|转换规则 + 版本','Trusted actor + guard|Rule + version'),'normal',17);f.line(633,207,695,207)
 f.box(702,146,263,122,t('业务记录|证据与待办任务','Business record|Evidence and pending job'),'plain',17)
 f.text(500,390,t('示意：统一规则不要求统一为一个巨型服务。','Shared rules need not mean one giant service.'),17);f.save('F21-03')
 f=Figure(t('F22-01 · 退款额度守恒（美分）','F22-01 · Refund capacity (cents)'),lang)
 for i,(label,vals) in enumerate([(t('已收款','Captured'),[0,0,4000]),(t('预留 3000','Reserve 3000'),[0,3000,1000]),(t('确认成功','Confirmed'),[3000,0,1000])]):
  y=90+i*87;f.text(35,y+28,label,17,anchor='start',bold=True);x=250
  for v,col in zip(vals,['#63869f','#e6a655','#94c9b6']):
   if v:
    w=v/4000*700; f.a.append(f'<rect x="{x}" y="{y}" width="{w}" height="50" fill="{col}"/>'); f.text(x+w/2,y+31,str(v),17,bold=True);x+=w
 f.text(500,375,t('蓝：已确认退款 F　橙：预留 R　绿：可申请 A','Blue: confirmed F    Orange: reserved R    Green: available A'),17);f.text(500,404,'F + R + A = C = 4000',17,bold=True);f.save('F22-01')
 f=Figure(t('F22-02 · 优惠分摊与余数','F22-02 · Discount allocation and remainder'),lang)
 f.text(500,82,t('三件商品 × 100 美分；优惠 100 美分','Three items × 100 cents; discount 100 cents'),19,bold=True)
 for i,(d,n) in enumerate([(34,66),(33,67),(33,67)]):
  x=35+i*335;f.box(x,125,260,70,t(f'明细 {i+1}：优惠 {d}',f'Item {i+1}: discount {d}'),'blue');f.line(x+130,195,x+130,235);f.box(x,242,260,70,t(f'折后 {n}',f'Net {n}'))
 f.text(500,370,'34 + 33 + 33 = 100; 66 + 67 + 67 = 200',19,bold=True);f.text(500,400,t('余数按固定规则分配；实际税务规则另行确定。','Deterministic remainder; actual tax rules may differ.'),16);f.save('F22-02')
 f=Figure(t('F22-03 · 三层控制','F22-03 · Three layers of control'),lang)
 f.row([t('预防|约束、权限、事务','Prevent|Constraints, access, TX'),t('侦测|对账、差异监测','Detect|Reconcile, monitor'),t('纠正|授权、恢复、追责','Correct|Authorize, recover')],145,w=275,h=100,size=17)
 f.text(500,310,t('发现差异时，外部资金可能已移动。','Money may already have moved when a discrepancy is detected.'),18);f.text(500,375,t('三层职责不同；每层均需证据。','Different responsibilities; evidence required at every layer.'),17);f.save('F22-03')
 f=Figure(t('F24-01 · 两个请求的交错','F24-01 · Interleaving of two requests'),lang)
 f.text(190,85,t('请求 A','Request A'),20,bold=True);f.text(810,85,t('请求 B','Request B'),20,bold=True)
 for x,y,s in [(190,110,t('读到库存 1','Read stock 1')),(810,165,t('读到库存 1','Read stock 1')),(190,220,t('写 0；订单 A','Write 0; order A')),(810,275,t('写 0；订单 B','Write 0; order B'))]:f.box(x-145,y,290,50,s,'risk' if y>=220 else 'blue',17)
 f.line(500,98,500,322);f.text(520,208,t('时间 ↓','Time ↓'),17,anchor='start');f.text(500,385,t('库存=0，订单=2；字段非负不代表未超卖。','Stock=0, orders=2; nonnegative stock does not prove safety.'),17);f.save('F24-01')
 f=Figure(t('F24-02 · 条件更新与版本','F24-02 · Conditional update and version'),lang)
 f.row([t('读取 v7|库存 1','Read v7|Stock 1'),t('A 成功|v8，库存 0','A succeeds|v8, stock 0'),t('B 使用 v7|影响 0 行','B uses v7|0 rows affected')],110,w=275,h=105,size=18)
 f.box(365,270,270,73,t('重新判断或拒绝','Re-evaluate or reject'),'risk');f.line(828,215,635,270);f.text(500,392,t('必须检查影响行数；订单与预留仍需同一事务。','Check affected rows; order and reservation still need a transaction.'),16);f.save('F24-02')
 f=Figure(t('F24-03 · 死锁等待图','F24-03 · Deadlock wait graph'),lang)
 f.box(65,120,280,100,t('事务 A|持有 X','Transaction A|Holds X'),'blue');f.box(655,120,280,100,t('事务 B|持有 Y','Transaction B|Holds Y'),'blue')
 f.line(345,145,648,145);f.text(500,130,t('等待 Y','Waits for Y'),18);f.line(655,200,352,200);f.text(500,230,t('等待 X','Waits for X'),18)
 f.box(185,285,630,68,t('统一顺序：所有参与者先获取 X，再获取 Y','Common order: all participants acquire X before Y'),'normal',18)
 f.text(500,390,t('仅在相关资源及参与者满足假设时排除该循环。','Removes this cycle only under the stated assumptions.'),17);f.save('F24-03')
