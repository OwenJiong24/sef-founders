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
 f=Figure(t('F15-01 · 粒度与基数','F15-01 · Grain and cardinality'),lang)
 f.box(35,145,225,100,t('订单 O1|1 笔','Order O1|1 order'),'blue'); f.box(390,78,255,95,t('订单项 I1|1 行','Order line I1|1 line'));f.box(390,250,255,95,t('订单项 I2|1 行','Order line I2|1 line'));f.line(260,175,383,125);f.line(260,215,383,298);f.text(321,154,'1:N',16)
 f.box(745,78,220,95,t('支付尝试 A1|失败','Attempt A1|failed'),'risk');f.box(745,250,220,95,t('支付尝试 A2|成功','Attempt A2|succeeded'),'blue');f.text(855,210,t('独立粒度：2次尝试','Separate grain: 2 attempts'),16);f.text(500,390,t('1笔订单 ≠ 2条明细 ≠ 2次支付尝试','1 order, 2 lines and 2 attempts are different measures'),18);f.save('F15-01')
 f=Figure(t('F15-02 · 目录变更与交易快照','F15-02 · Catalog change and transaction snapshot'),lang)
 f.box(35,90,275,90,t('成交时目录|5000 分/件','Catalog at sale|5000 cents each'),'blue');f.box(365,90,270,90,t('当前目录|7000 分/件','Current catalog|7000 cents each'),'blue');f.line(310,135,358,135);f.box(35,250,275,90,t('订单项快照|2 × 5000 = 10000','Order line snapshot|2 × 5000 = 10000'));f.line(172,180,172,243);f.box(695,90,270,90,t('错误历史重算|2 × 7000 = 14000','Wrong recalculation|2 × 7000 = 14000'),'risk');f.line(635,135,688,135);f.text(660,295,t('历史修改需要单独授权及审计','Historical changes require controls'),18);f.save('F15-02')
 f=Figure(t('F15-03 · 权威事实与副本','F15-03 · Authoritative facts and copies'),lang)
 f.box(35,85,250,85,t('目录：当前报价','Catalog: current offer'),'blue');f.box(375,85,250,85,t('订单：成交约定','Orders: agreement'),'blue');f.box(715,85,250,85,t('支付：资金事件','Payments: money events'),'blue');f.box(35,260,250,80,t('搜索索引','Search index'));f.box(375,260,250,80,t('订单统计','Order analytics'));f.box(715,260,250,80,t('对账与结算','Reconciliation'));f.line(160,170,160,253);f.line(500,170,500,253);f.line(840,170,840,253);f.text(500,390,t('副本应明确来源、延迟及修复机制。','Copies need provenance, lag limits and repair.'),18);f.save('F15-03')
 f=Figure(t('F16-01 · 主键与复合外键','F16-01 · Primary and composite foreign keys'),lang)
 f.box(35,85,415,245,'orders|PK: id|UNIQUE(merchant_id, id)|10, 1 → valid order','blue',19);f.box(550,85,415,245,'items|PK: id|FK: (merchant_id, order_id)|10, 1 → OK; 20, 1 → rejected','normal',19);f.line(550,200,457,200);f.text(500,380,t('分别存在不等于组合有效。','Separate existence does not establish a valid pair.'),18);f.save('F16-01')
 f=Figure(t('F16-02 · 不同层级的规则','F16-02 · Rules at different layers'),lang)
 for i,(a,b) in enumerate([(t('身份及授权','Identity and authorization'),t('允许谁操作？','Who may act?')),(t('业务规则与事务','Business rules and transaction'),t('操作是否符合政策？','Is the operation permitted?')),(t('数据库约束','Database constraints'),t('数据结构是否完整？','Is stored data valid?'))]):
  y=70+i*100;f.box(35,y,410,75,a,'blue');f.box(540,y,425,75,b);f.line(445,y+37,533,y+37)
 f.text(500,390,t('每层保护不同的风险，不能彼此替代。','Each layer controls different risks.'),18);f.save('F16-02')
 f=Figure(t('F16-03 · 读写成本的权衡','F16-03 · Read/write trade-offs'),lang)
 f.box(35,85,420,95,t('规范化：事实分开保存','Normalized: separate facts'),'blue');f.box(545,85,420,95,t('反规范化：保存派生值','Denormalized: store derived values'),'blue');f.box(35,245,420,90,t('少重复写入|查询可能需要连接','Less duplicate writing|Queries may require joins'),'plain');f.box(545,245,420,90,t('可能降低读取成本|增加同步及维护成本','Potentially cheaper reads|Extra sync and maintenance'),'risk');f.line(245,180,245,238);f.line(755,180,755,238);f.text(500,386,t('用真实工作负载与一致性要求判断。','Use actual workloads and consistency requirements.'),18);f.save('F16-03')
 f=Figure(t('F17-01 · SELECT 的简化逻辑顺序','F17-01 · Simplified logical query order'),lang)
 f.row(['FROM / JOIN','WHERE','GROUP BY|HAVING'],100,w=260,h=85);f.row(['SELECT','ORDER BY','LIMIT'],255,w=260,h=85);f.line(835,185,835,220,False);f.line(835,220,165,220,False);f.line(165,220,165,248);f.text(500,390,t('逻辑阅读顺序不代表物理执行计划。','Logical reading order is not the physical plan.'),18);f.save('F17-01')
 f=Figure(t('F17-02 · 连接乘法导致重复金额','F17-02 · Join fanout duplicates amounts'),lang)
 f.box(35,145,240,100,'O1|10000 cents','blue');f.box(330,75,250,90,t('2条订单项','2 order lines'));f.box(330,255,250,90,t('3条支付事件','3 payment events'));f.line(275,175,323,120);f.line(275,215,323,300);f.box(685,145,280,100,t('6个匹配组合|SUM = 60000','6 matched combinations|SUM = 60000'),'risk');f.line(580,120,678,175);f.line(580,300,678,215);f.text(500,390,t('先按订单粒度聚合，再连接所需事实。','Aggregate to order grain before combining facts.'),18);f.save('F17-02')
 f=Figure(t('F17-03 · LEFT JOIN 的分母','F17-03 · LEFT JOIN denominators'),lang)
 for i,(a,b,c) in enumerate([('A','O1, O2','2 / 2'),('B','NULL','0 / 1'),('C','NULL','0 / 1')]):
  y=100+i*80;f.box(35,y,200,60,a,'blue');f.box(330,y,255,60,b);f.box(685,y,280,60,c,'risk' if i else 'plain');f.line(235,y+30,323,y+30);f.line(585,y+30,678,y+30)
 f.text(135,83,t('卖家','Seller'),16);f.text(457,83,t('已支付订单','Paid orders'),16);f.text(825,83,'COUNT(o.id) / COUNT(*)',16);f.text(500,385,t('保留空匹配行；NULL订单ID不计入COUNT(id)。','Unmatched rows persist; COUNT(id) ignores NULL.'),17);f.save('F17-03')
