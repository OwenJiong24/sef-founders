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
 f=Figure(t('F25-01 · 同样超时，远端历史不同','F25-01 · Same timeout, different histories'),lang)
 for y,l,m,r in [(105,t('发出请求','Send request'),t('请求未到达','Request lost'),t('超时：未知','Timeout: unknown')),(245,t('发出请求','Send request'),t('远端已提交|回复丢失','Remote committed|Reply lost'),t('超时：未知','Timeout: unknown'))]:
  f.box(35,y,235,85,l,'blue');f.line(270,y+42,352,y+42,True,True);f.box(360,y,280,85,m,'risk');f.line(640,y+42,722,y+42,True,True);f.box(730,y,235,85,r)
 f.text(500,385,t('本地观察相同；必须取得独立证据。','Same local observation; independent evidence is required.'),18);f.save('F25-01')
 f=Figure(t('F25-02 · 复制与分片','F25-02 · Replication and sharding'),lang)
 f.text(250,90,t('复制：相同逻辑数据','Replication: same logical data'),20,bold=True);f.text(750,90,t('分片：不同逻辑数据','Sharding: different logical data'),20,bold=True)
 f.box(45,130,185,85,t('主库|A, B','Primary|A, B'),'blue');f.box(270,130,185,85,t('副本|A, B','Replica|A, B'));f.line(230,172,263,172);f.text(250,260,t('传播可能滞后','Propagation may lag'),18)
 f.box(545,130,185,85,t('分片 1|A','Shard 1|A'),'blue');f.box(770,130,185,85,t('分片 2|B','Shard 2|B'),'blue');f.text(750,260,t('跨分片需要协调','Cross-shard coordination'),18)
 f.box(180,310,640,65,t('每个分片都可以复制；备份另行设计','Each shard can be replicated; design backups separately'),'plain',18);f.save('F25-02')
 f=Figure(t('F25-03 · 分区后 B 无法区分远端历史','F25-03 · B cannot distinguish remote histories'),lang)
 f.box(60,90,320,82,t('A：写 x=0 已完成','A: write x=0 completed'),'blue');f.box(620,90,320,82,t('B：本地仍为 x=1','B: local x=1'),'blue');f.line(380,131,620,131,False,True);f.text(500,110,t('分区 ×','Partition ×'),18,bold=True,color='#b66c36')
 f.line(780,172,780,216);f.box(600,223,360,60,t('B 收到读请求','B receives a read'))
 f.line(650,283,300,318);f.line(835,283,835,318)
 f.box(35,325,480,63,t('返回旧值：可能违反线性一致性','Return stale: may violate linearizability'),'risk',17);f.box(555,325,410,63,t('拒绝或等待：失去操作可用性','Reject or wait: lose operation availability'),'risk',16);f.save('F25-03')
 f=Figure(t('F26-01 · 稳定业务身份跨越多次尝试','F26-01 · Stable operation identity across attempts'),lang)
 f.box(35,145,220,110,t('退款 R17|3000 美分','Refund R17|3000 cents'),'blue');f.box(350,82,250,74,t('尝试 T1|回复丢失','Attempt T1|Response lost'),'risk');f.box(350,245,250,74,t('尝试 T2|复用 R17','Attempt T2|Reuse R17'))
 f.line(255,170,343,119);f.line(255,230,343,282);f.box(700,145,265,110,t('渠道键 R17|同一效果*','Provider key R17|Same effect*'),'plain');f.line(600,119,693,170);f.line(600,282,693,230)
 f.text(500,382,t('* 仅在渠道合同、保留期与参数约束内。','* Within provider contract, retention and parameter constraints.'),17);f.save('F26-01')
 f=Figure(t('F26-02 · 本地事务边界与重复交付','F26-02 · Local transaction boundaries and redelivery'),lang)
 f.box(30,88,300,130,t('事务 A|业务意图 + Outbox','Transaction A|Intent + outbox'),'blue');f.line(330,153,383,153);f.box(390,115,220,76,t('发布 / 重发','Publish / redeliver'),'risk');f.line(610,153,663,153);f.box(670,88,300,130,t('事务 B|Inbox + 本地效果','Transaction B|Inbox + local effect'),'blue');f.line(500,191,500,250,True,True);f.box(350,257,300,75,t('外部渠道：独立效果|另需身份与对账','External provider: separate|Identity + reconciliation'),'plain',16);f.text(500,385,t('事务 A 与 B 均不能原子回滚渠道付款。','Neither transaction can atomically reverse a provider payment.'),17);f.save('F26-02')
 f=Figure(t('F26-03 · 未决额度保持；证据改变状态','F26-03 · Preserve capacity until evidence resolves state'),lang)
 f.box(35,115,285,100,t('已批准 R17|F=0 R=3000 A=1000','Approved R17|F=0 R=3000 A=1000'),'blue',17);f.line(320,165,352,165);f.box(360,115,280,100,t('超时：未知|F=0 R=3000 A=1000','Timeout: unknown|F=0 R=3000 A=1000'),'risk',17);f.line(640,140,672,104);f.line(640,190,672,270)
 f.box(680,60,285,95,t('确认成功|F=3000 R=0 A=1000','Confirmed success|F=3000 R=0 A=1000'),'normal',16);f.box(680,225,285,95,t('明确失败且无晚到效果|F=0 R=0 A=4000','Definitive failure, no late effect|F=0 R=0 A=4000'),'plain',15);f.text(500,375,t('单位：美分；C=F+R+A=4000。未知不释放。','Cents; C=F+R+A=4000. Unknown retains reservation.'),17);f.save('F26-03')
