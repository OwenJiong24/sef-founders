from pathlib import Path
from html import escape
p=Path(__file__).resolve().parents[1]/'assets'
for lang in ('zh','en'):
 z=lang=='zh'
 def t(a,b):return a if z else b
 def text(x,y,s,size=18):return f'<text x="{x}" y="{y}" font-size="{size}" fill="#173642">{escape(str(s))}</text>'
 def rect(x,y,w,h,color='#d9ece8'):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{color}"/>'
 def line(x,y,x2,y2):return f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="#67858b" stroke-width="2.5" marker-end="url(#arr)"/>'
 def start(title,subtitle):return f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="460" viewBox="0 0 1000 460" role="img"><title>{escape(title)}</title><rect width="1000" height="460" rx="12" fill="#f5faf8"/><defs><marker id="arr" markerWidth="9" markerHeight="9" refX="8" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#67858b"/></marker></defs><g font-family="Noto Sans CJK SC, sans-serif">'+text(30,42,title,26)+text(30,76,subtitle,17)
 def save(n,s):(p/f'F70-{n:02d}.{lang}.svg').write_text(s+'</g></svg>')
 s=start(t('最小交易平台','Minimum marketplace'),t('箭头表示请求、事件或持久化；框表示逻辑责任，并非服务器。','Arrows: requests, events or persistence. Boxes: logical responsibilities, not servers.'))
 for x,a,b in [(40,'买家','Buyer'),(365,'卖家','Seller'),(690,'客服 / 财务','Support / finance')]:s+=rect(x,100,270,48,'#e2edf5')+text(x+15,130,t(a,b),19)+line(x+135,148,x+135,185)
 s+=rect(40,185,920,42,'#d9ece8')+text(60,212,t('服务端身份、对象级授权与业务规则','Server identity, object authorization and business rules'),19)
 for x,a,b in [(40,'目录 / 库存','Catalog / inventory'),(265,'订单 / 支付','Order / payment'),(490,'履约 / 售后','Fulfillment / refunds'),(715,'结算 / 异常','Settlement / exceptions')]:s+=line(x+105,227,x+105,252)+rect(x,252,210,44)+text(x+10,280,t(a,b),17)+line(x+105,296,x+105,322)
 s+=rect(40,322,920,48,'#e2edf5')+text(60,351,t('关系数据库：订单快照、库存、操作记录、资金子账','Relational database: snapshots, stock, operations, subledger'),19)
 s+=rect(40,389,920,45,'#f4e6d3')+text(60,418,t('外部信任边界：支付渠道、银行、物流；独立证据与对账','External trust boundary: provider, bank, carrier; independent evidence and reconciliation'),18)
 save(1,s)
 s=start(t('历史订单与当前商品','Historical order versus current catalog'),t('金额单位：USD美分；原报价及政策版本绑定订单。','Amounts in USD cents; original quote and policy version bind to the order.'))
 s+=rect(45,122,260,125)+text(60,153,t('目录 v1','Catalog v1'),20)+text(60,184,t('单价 2000 × 2','Unit 2000 × 2'),18)+text(60,215,t('确认报价','Accepted quote'),18)+line(305,184,365,184)
 s+=rect(370,122,585,125,'#e2edf5')+text(385,153,t('订单 O1 / 政策 v1','Order O1 / policy v1'),20)+text(385,184,'4000 − 500 + 500 + 280 = 4280',22)+text(385,216,t('单价、折扣、运费、税与币种固定','Unit price, discount, shipping, tax, currency preserved'),17)
 s+=line(175,247,175,298)+rect(45,302,260,85)+text(60,335,t('目录 v2','Catalog v2'),20)+text(60,366,t('新单价 2500','New unit price 2500'),18)
 s+=rect(370,302,585,85,'#f4e6d3')+text(385,336,t('历史订单仍为 4280','Historical order remains 4280'),20)+text(385,366,t('售后读取原分摊，不读取新价格。','Refund reads original allocation, not new price.'),17)
 save(2,s)
 s=start(t('部分退款后的经济权益','Economic entitlements after a partial refund'),t('教学合同，USD美分；权益变化不代表外部转账已撤销。','Teaching contract, USD cents; entitlement change does not establish transfer reversal.'))
 for y,title,vals,total in [(112,t('原交易','Original'),[3650,350,280],4280),(218,t('退款后','After refund'),[2075,175,140],2390)]:
  s+=text(35,y+26,title,20);x=200
  for v,c in zip(vals,['#669d99','#d69d68','#9cb4cf']):s+=rect(x,y,v*.14,38,c);x+=v*.14
  s+=text(825,y+26,str(total),20)+text(200,y+69,f'{vals[0]} + {vals[1]} + {vals[2]} = {total}',18)
 s+=text(35,315,t('顺序：卖方应收 + 平台佣金 + 税','Order: seller entitlement + commission + tax'),17)+rect(35,340,930,85,'#f4e6d3')+text(50,370,t('买家退款 1890；卖家已收 3650，则差额 1575 待追回或处置。','Buyer refund 1890; if seller received 3650, recover or resolve the 1575 gap.'),18)+text(50,399,t('渠道费 150 假定不退；剩余贡献 = 175 − 150 = 25。','Assume retained provider fee 150; remaining contribution = 175 − 150 = 25.'),17)
 save(3,s)
