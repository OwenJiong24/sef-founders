from pathlib import Path
from xml.sax.saxutils import escape
import math,itertools
P=Path(__file__).resolve().parents[1]
INK='#173642'; TEAL='#087e83'; LIGHT='#e5f3ef'; GOLD='#a65a23'; SAND='#f9eee0'; GREY='#566d78'
class Fig:
 def __init__(self,title,w=900,h=410):
  self.w=w;self.h=h;self.s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img"><title>{escape(title)}</title><defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="{TEAL}"/></marker></defs><rect width="{w}" height="{h}" rx="14" fill="#f8faf9"/>'];self.text(30,42,title,25,anchor='start',bold=True)
 def text(self,x,y,t,size=21,anchor='middle',bold=False,color=INK):
  self.s.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Noto Sans CJK SC, sans-serif" font-size="{size}" font-weight="{700 if bold else 400}" fill="{color}">{escape(t)}</text>')
 def box(self,x,y,w,h,lines,accent=False):
  self.s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{SAND if accent else LIGHT}" stroke="{GOLD if accent else TEAL}" stroke-width="1.6"/>')
  for j,t in enumerate(lines):self.text(x+w/2,y+h/2+(j-(len(lines)-1)/2)*27+7,t,18 if j else 21,bold=j==0)
 def line(self,x,y,X,Y,arrow=True,dash=False,both=False):self.s.append(f'<path d="M{x} {y} L{X} {Y}" stroke="{TEAL if arrow else GREY}" stroke-width="2" fill="none" {"stroke-dasharray=\"6 5\"" if dash else ""} {"marker-end=\"url(#arrow)\"" if arrow else ""} {"marker-start=\"url(#arrow)\"" if both else ""}/>')
 def rect(self,x,y,w,h,c):self.s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
 def circle(self,x,y,t):
  self.s.append(f'<circle cx="{x}" cy="{y}" r="22" fill="{LIGHT}" stroke="{TEAL}" stroke-width="2"/>');self.text(x,y+7,t,20,bold=True)
 def save(self,id,lang): (P/f'{id}.{lang}.svg').write_text(''.join(self.s)+'</svg>',encoding='utf8')
for lang in ('zh','en'):
 zh=lang=='zh'; T=lambda z,e:z if zh else e
 f=Fig(T('一次软件执行的逻辑模型','A logical model of one execution'))
 f.box(35,80,220,80,[T('显式输入 x','Explicit input x'),T('数量、身份、地区','Quantity, identity, region')]);f.box(35,185,220,80,[T('当前状态 s','Current state s'),T('库存、账户','Inventory, account')]);f.box(35,290,220,80,[T('环境 e','Environment e'),T('时钟、配置','Clock, configuration')]);f.box(345,155,210,105,[T('程序规则 F_v','Program rules F_v'),T('按版本执行','Versioned execution')]);f.box(650,80,215,80,[T('输出 y','Output y'),T('报价、错误','Quote, error')]);f.box(650,185,215,80,[T('新状态 s′','New state s′'),T('显式保存','Explicit persistence')]);f.box(650,290,215,80,[T('外部动作 a','External action a'),T('通知、支付','Notification, payment')],True)
 for y in [120,225,330]:f.line(255,y,345,207);f.line(555,207,650,y)
 f.save('F02-01',lang)
 f=Fig(T('同一规则，两次串行执行','Same rule, two serial executions'),900,330)
 for y,stock,result,new in [(90,'1',T('接受','Accept'),'0'),(205,'0',T('拒绝','Reject'),'0')]:
  f.box(30,y,195,85,[T('请求 1 件','Request 1 item'),T('库存 = ','Stock = ')+stock]);f.box(310,y,240,85,[T('规则','Rule'),'stock >= 1']);f.box(635,y,235,85,[result,T('新库存 = ','New stock = ')+new],stock=='0');f.line(225,y+42,310,y+42);f.line(550,y+42,635,y+42)
 f.save('F02-02',lang)
 f=Fig(T('GitLab CI：2015 年工作流变化','GitLab CI: workflow change in 2015'),900,350)
 for y,lab,items in [(88,T('集成前','Before'),[T('代码管理','Source control'),T('独立 CI 应用','Separate CI app'),'Runner']),(215,T('8.0 集成后','After 8.0'),[T('GitLab 项目','GitLab project'),T('集成 CI / 结果','Integrated CI / results'),'Runner'])]:
  f.text(35,y+10,lab,18,'start',True);f.box(170,y-15,190,76,[items[0]]);f.box(420,y-15,230,76,[items[1]]);f.box(710,y-15,155,76,[items[2]]);f.line(360,y+23,420,y+23);f.line(650,y+23,710,y+23,both=True)
 f.text(450,325,T('依据 2015-12-14 产品文章的教学重绘','Teaching reconstruction from the 2015-12-14 article'),17,color=GREY);f.save('F02-03',lang)
 f=Fig(T('计算资源地图（独立 GPU 示例）','Resource map (discrete GPU example)'),900,420)
 f.box(65,95,220,105,['CPU',T('核心 · 缓存','Cores · cache')]);f.box(365,95,170,105,['RAM',T('主内存','Main memory')]);f.box(615,95,220,105,['GPU',T('并行运算','Parallel compute')]);f.box(615,275,220,95,['VRAM',T('设备内存','Device memory')]);f.box(65,275,220,95,['SSD',T('持久文件','Persistent files')]);f.line(285,148,365,148,both=True);f.line(535,148,615,148,both=True);f.line(175,200,175,275,both=True);f.line(725,200,725,275,both=True);f.text(450,246,T('设备之间通过互连交换数据','Interconnects move data between devices'),18);f.save('F03-01',lang)
 f=Fig(T('存储层级：不同的容量与延迟','Memory hierarchy: capacity and latency'),900,390)
 for i,(w,t,sub) in enumerate([(150,T('寄存器','Registers'),T('当前值','Active values')),(270,T('缓存','Cache'),T('近期数据','Recent data')),(400,'RAM',T('工作集','Working set')),(535,'SSD',T('持久数据','Persistent data'))]):
  f.box(450-w/2,75+i*72,w,60,[t,sub])
 f.text(110,105,T('较快 / 较小','Faster / smaller'),18);f.text(805,320,T('通常较大','Larger'),18);f.line(780,135,780,270);f.save('F03-02',lang)
 f=Fig(T('Amdahl 定律：80% 加速十倍','Amdahl’s Law: accelerate 80% tenfold'),900,330)
 for y,name,s,p in [(112,T('原始时间','Original'),20,80),(230,T('加速后','Accelerated'),20,8)]:
  f.text(35,y-15,name,21,'start',True);f.rect(180,y-30,s*6,55,GOLD);f.rect(180+s*6,y-30,p*6,55,TEAL);f.text(180+s*6/2,y+5,str(s),20,color='white',bold=True);f.text(180+s*6+p*6/2,y+5,str(p),20,color='white',bold=True);f.text(180+(s+p)*6+15,y+5,str(s+p),20,'start')
 f.text(450,300,T('总加速比 = 100 / 28 ≈ 3.57 倍','Total speedup = 100 / 28 ≈ 3.57×'),22,bold=True);f.save('F03-03',lang)
 f=Fig(T('软件发布的五种身份','Five identities in a software release'),900,330)
 labels=[(T('源码','Source'),'Commit'),(T('产物','Artifact'),T('内容摘要','Digest')),(T('部署','Deploy'),T('环境与配置','Env + config')),(T('实例','Instance'),T('运行版本','Running version')),(T('行为','Behavior'),T('真实请求','Real request'))]
 for i,(a,b) in enumerate(labels):
  x=25+i*175;f.box(x,105,150,90,[a,b]);
  if i<4:f.line(x+150,150,x+175,150)
 f.text(450,254,T('核对每一跳的证据：合并 ≠ 构建 ≠ 部署 ≠ 验收','Verify every link: merge ≠ build ≠ deploy ≠ acceptance'),19,bold=True);f.save('F04-01',lang)
 f=Fig(T('典型语言执行路径','Typical language execution paths'),900,390)
 for y,ls in [(85,['Java source',T('编译为字节码','Compile to bytecode'),'JVM / JIT']),(183,['Python source',T('CPython 字节码','CPython bytecode'),T('解释器执行','Interpreter')]),(281,['JavaScript',T('可选构建转换','Optional build'),T('浏览器引擎','Browser engine')])]:
  for i,t in enumerate(ls):
   x=30+i*305;f.box(x,y,240,70,[t]);
   if i<2:f.line(x+240,y+35,x+305,y+35)
 f.save('F04-02',lang)
 f=Fig(T('进程边界与线程共享','Process boundaries and thread sharing'),900,360)
 for x,name in [(30,'A'),(470,'B')]:
  f.s.append(f'<rect x="{x}" y="80" width="400" height="245" rx="10" fill="white" stroke="{GREY}" stroke-dasharray="6 5"/>');f.text(x+200,114,T('进程 ','Process ')+name,22,bold=True);f.box(x+25,135,165,60,[T('线程 1','Thread 1')]);f.box(x+210,135,165,60,[T('线程 2','Thread 2')]);f.box(x+85,240,230,60,[T('共享进程内存','Shared memory')]);f.line(x+107,195,x+160,240);f.line(x+292,195,x+240,240)
 f.save('F04-03',lang)
 f=Fig(T('同一业务，不同抽象视角','One business, different abstraction views'),900,350)
 for i,lines in enumerate([[T('商品页','Storefront'),T('预估 / 提示','Estimate / notice')],[T('结账','Checkout'),T('精确报价 + 有效期','Exact quote + expiry')],[T('财务','Accounting'),T('实际金额 + 币种','Actual amount + currency')]]):f.box(30+i*290,90,260,95,lines);f.line(160+i*290,185,450,235)
 f.box(235,235,430,85,[T('可追溯的权威记录','Traceable authoritative records'),T('报价、订单、结算','Quote, order, settlement')]);f.save('F05-01',lang)
 f=Fig(T('适配器隔离供应商字段差异','Adapters isolate provider field differences'),900,360)
 f.box(30,95,215,82,['Carrier A','fee = 850']);f.box(30,220,215,82,['Carrier B','cost = 850']);f.box(310,95,190,82,[T('适配器 A','Adapter A')]);f.box(310,220,190,82,[T('适配器 B','Adapter B')]);f.box(565,140,300,110,[T('统一契约','Common contract'),'amount_minor = 850','currency = USD']);
 for y in [136,261]:f.line(245,y,310,y);f.line(500,y,565,195)
 f.text(450,330,T('失败需独立表示，不能默认金额为 0','Represent failure explicitly; never default it to zero'),18,color=GOLD);f.save('F05-02',lang)
 f=Fig(T('潜在依赖与实际依赖','Potential versus actual dependencies'),900,410)
 for cx,edges,caption in [(245,list(itertools.combinations(range(6),2)),T('完全互连：15 条','Fully connected: 15')),(655,[(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(2,3)],T('分组示例：7 条','Grouped example: 7'))]:
  pts=[(cx+115*math.cos(-math.pi/2+i*math.pi/3),210+115*math.sin(-math.pi/2+i*math.pi/3)) for i in range(6)]
  for a,b in edges:f.line(*pts[a],*pts[b],arrow=False)
  for i,(x,y) in enumerate(pts):f.circle(x,y,str(i+1))
  f.text(cx,377,caption,22,bold=True)
 f.save('F05-03',lang)
