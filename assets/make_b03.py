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
import math
for lang in ('zh','en'):
 z=lang=='zh'; t=lambda a,b:a if z else b
 f=Figure(t('F11-01 · 类型与业务含义','F11-01 · Types and business meaning'),lang)
 for y,a,b,c in [(85,'"0012"',t('字符串','String'),t('身份标识；保留前导零','Identifier; preserve leading zeroes')),(175,'9999',t('整数','Integer'),t('金额分；另需币种','Minor units; currency required')),(265,'None',t('缺失值','Missing value'),t('未知；不能当作零','Unknown; not zero'))]:
  f.box(35,y,190,65,a,'plain');f.box(285,y,220,65,b,'blue');f.box(565,y,400,65,c,'normal',17);f.line(225,y+32,278,y+32);f.line(505,y+32,558,y+32)
 f.text(500,385,t('类型约束表示；商业合同约束含义。','Types constrain representation; contracts constrain meaning.'),19);f.save('F11-01')
 f=Figure(t('F11-02 · 分支顺序决定运费','F11-02 · Branch order determines shipping'),lang)
 f.box(350,75,300,60,t('有效输入？','Valid input?'));f.box(35,75,220,60,t('异常','Exception'),'risk');f.line(350,105,262,105);f.text(300,91,t('否','No'),16);f.line(500,135,500,162);f.box(350,170,300,60,t('偏远地区？','Remote?'));f.box(745,170,220,60,t('返回 1500 分','Return 1500 cents'),'blue');f.line(650,200,738,200);f.text(695,185,t('是','Yes'),16);f.line(500,230,500,260);f.text(530,250,t('否','No'),16);f.box(350,267,300,60,'subtotal ≥ 10000?');f.box(35,267,220,60,t('返回 500 分','Return 500 cents'),'plain');f.box(745,267,220,60,t('返回 0 分','Return 0 cents'),'blue');f.line(350,297,262,297);f.line(650,297,738,297);f.text(300,281,t('否','No'),16);f.text(695,281,t('是','Yes'),16);f.text(500,384,t('假定订单非空并已验证地区来源。','Assumes a nonempty order and verified region origin.'),18);f.save('F11-02')
 f=Figure(t('F11-03 · 累计值的位置','F11-03 · Placement of the accumulator'),lang)
 for y,labels,kind in [(100,['0','+ 4800 → 4800','+ 3900 → 8700'],'normal'),(240,['0','+ 4800 → 4800','0 + 3900 → 3900'],'risk')]:f.row(labels,y,w=255,h=76,kind=kind)
 f.text(35,87,t('初始化一次','Initialize once'),17,'start',True);f.text(35,227,t('循环内重置','Reset in loop'),17,'start',True);f.text(500,375,t('一行测试可能掩盖多行错误。','Single-line tests may hide multi-line defects.'),19);f.save('F11-03')
 f=Figure(t('F12-01 · 源码与部署边界','F12-01 · Source and deployment boundaries'),lang)
 f.box(35,90,280,235,t('源码仓库|订单包|配送包|库存包','Repository|Order package|Shipping package|Stock package'),'blue');f.box(390,145,220,120,t('构建产物|JAR','Build artifact|JAR'));f.box(685,90,280,235,t('应用进程|多个模块运行|共享运行环境','Application process|Multiple modules|Shared runtime'),'normal');f.line(315,205,383,205);f.line(610,205,678,205);f.text(500,375,t('示例为单进程；源码包不等于部署服务。','Single-process example; packages are not deployed services.'),18);f.save('F12-01')
 f=Figure(t('F12-02 · 多态与接口合同','F12-02 · Polymorphism and interface contracts'),lang)
 f.box(35,145,230,100,'ShippingService');f.box(365,145,230,100,'Carrier|quote(grams)','blue');f.box(710,80,255,75,'FlatCarrier|500');f.box(710,260,255,75,'WeightCarrier|300 + 2g');f.line(265,195,358,195);f.line(595,180,703,120);f.line(595,210,703,297);f.text(500,382,t('合同还需规定币种、有效期和失败语义。','Contract also needs currency, expiry and failure semantics.'),18);f.save('F12-02')
 f=Figure(t('F12-03 · 失败不能当成正常零值','F12-03 · Failure is not a normal zero'),lang)
 f.box(35,145,230,105,t('报价服务失败','Quotation failure'),'risk');f.box(375,75,255,80,t('错误处理：返回0','Bad handling: return 0'),'risk');f.box(375,250,255,80,t('明确失败状态','Explicit failure'),'blue');f.line(265,180,368,115);f.line(265,215,368,290);f.box(710,75,255,80,t('可能误免运费','Possible free shipping'),'risk');f.box(710,250,255,80,t('按合同回退/拒绝','Approved fallback / stop'));f.line(630,115,703,115);f.line(630,290,703,290);f.text(500,385,t('零值与未知值需要不同的语义。','Zero and unknown require distinct semantics.'),19);f.save('F12-03')
 f=Figure(t('F13-01 · 逐项扫描与哈希映射','F13-01 · Sequential scan and hash mapping'),lang)
 for i,label in enumerate(['A','B','C','D','E']):f.box(90+i*165,100,135,65,label,'plain' if i!=4 else 'blue');
 f.text(35,82,t('扫描：找到 E 前需比较5次','Scan: five comparisons to find E'),17,'start');f.text(35,220,t('键映射：先定位候选槽，再检查键','Mapping: locate candidate slot, then verify key'),17,'start');f.box(35,245,250,80,'key: E');f.box(370,245,260,80,'h(E) → slot','blue');f.box(715,245,250,80,t('核对键 E','Check key E'));f.line(285,285,363,285);f.line(630,285,708,285);f.text(500,380,t('哈希碰撞可能需要额外检查。','Hash collisions may require extra checks.'),18);f.save('F13-01')
 f=Figure(t('F13-02 · 树与有向依赖图','F13-02 · Tree and directed dependencies'),lang)
 f.text(250,83,t('树：单一父节点','Tree: single parent'),18);f.box(170,110,160,58,t('根类别','Root'));f.box(35,225,170,58,t('类别 A','Category A'));f.box(295,225,170,58,t('类别 B','Category B'));f.line(210,168,120,218);f.line(290,168,380,218);f.text(750,83,t('图：依赖可汇聚','Graph: dependencies may converge'),18);f.box(550,110,160,58,'A');f.box(805,110,160,58,'B');f.box(675,255,160,58,'C','blue');f.line(630,168,725,248);f.line(885,168,785,248);f.text(500,379,t('右图箭头指调用方向；变更影响可能逆向传播。','Right arrows show calls; change impact may propagate backward.'),17);f.save('F13-02')
 f=Figure(t('F13-03 · 增长率：对数坐标','F13-03 · Growth rates on logarithmic axes'),lang)
 x0,y0=105,340; sx,sy=120,22
 for k in range(0,13,2):
  y=y0-k*sy;f.line(x0,y,845,y,False,True);f.text(92,y+6,f'10^{k}',15,'end')
 for k in range(1,7):
  x=x0+k*sx;f.text(x,365,f'10^{k}',15);f.line(x,y0,x,y0+5,False)
 for label,fn,col in [('n²',lambda n:n*n,'#b66c36'),('n log2 n',lambda n:n*math.log2(n),'#63869f'),('n',lambda n:n,'#087e83'),('log2 n',lambda n:math.log2(n),'#59656e')]:
  pts=[(x0+i/20*sx,y0-math.log10(fn(10**(i/20)))*sy) for i in range(20,121)]
  f.a.append('<polyline fill="none" stroke="'+col+'" stroke-width="3" points="'+' '.join(f'{x:.2f},{y:.2f}' for x,y in pts)+'"/>');f.text(862,pts[-1][1]+5,label,17,'start',True,col)
 f.line(x0,340,845,340,False);f.line(x0,340,x0,63,False);f.text(490,398,t('输入规模 n；曲线为公式值，非实测秒数。','Input size n; formula values, not measured seconds.'),17);f.save('F13-03')
 f=Figure(t('F14-01 · 阅读代码的三个视角','F14-01 · Three views of code'),lang)
 for i,(title,desc) in enumerate([(t('调用图','Call graph'),t('谁调用谁？','Who calls whom?')),(t('控制流','Control flow'),t('哪条路径执行？','Which path executes?')),(t('数据流','Data flow'),t('数据从哪里来？','Where do values originate?'))]):
  x=35+i*315;f.box(x,85,280,80,title,'blue');f.box(x,200,280,100,desc,'plain',17);f.line(x+140,165,x+140,193)
 f.text(500,380,t('三者联合；再核对实际运行证据。','Combine all three with runtime evidence.'),19);f.save('F14-01')
 f=Figure(t('F14-02 · 身份、订单、时钟的来源','F14-02 · Origins of identity, order and time'),lang)
 for y,a,b in [(75,t('认证上下文','Auth context'),'actorId'),(170,t('数据库记录','Database record'),'Order'),(265,t('可信时钟','Trusted clock'),'nowSeconds')]:
  f.box(35,y,240,65,a,'blue');f.box(335,y,220,65,b,'plain');f.line(275,y+32,328,y+32);f.line(555,y+32,678,195)
 f.box(685,145,280,100,'canCancel()|true / false');f.text(500,380,t('资格结果不代表实际退款或状态变更。','Eligibility does not establish refund or state change.'),18);f.save('F14-02')
 f=Figure(t('F14-03 · 修复报告的证据链','F14-03 · Evidence chain for a repair'),lang)
 f.row([t('规格与反例','Specification|and counterexample'),t('变更与调用者','Diff and callers'),t('新旧版本测试','Old/new tests'),t('运行产物与监控','Artifact and|monitoring')],110,w=205,h=110,size=16)
 f.box(240,280,520,68,t('资金、安全、并发风险需专项复核','Money, security and concurrency require specialist checks'),'risk',17);f.line(500,220,500,273);f.save('F14-03')
