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
 z=lang=='zh'; tr=lambda a,b:a if z else b
 f=Figure(tr('F06-01 · 从名称到应用请求','F06-01 · From name to application request'),lang)
 f.box(35,80,180,70,tr('浏览器','Browser'));f.box(355,80,250,70,tr('DNS 解析器','DNS resolver'),'blue');f.box(750,80,215,70,tr('权威 DNS','Authoritative DNS'),'blue');f.line(215,105,348,105);f.line(605,105,743,105);f.line(750,135,612,135);f.line(355,135,222,135);f.text(480,175,tr('地址发现：可以命中缓存','Address discovery: may be cached'),17)
 f.row([tr('浏览器','Browser'),tr('路由 / IP','Routing / IP'),tr('TCP+TLS 或 QUIC','TCP+TLS or QUIC'),tr('HTTP 服务','HTTP service')],232,w=205,h=82,size=16)
 f.text(500,358,tr('HTTP 请求与响应走连接；DNS 不是数据通道。','HTTP travels on the connection; DNS is not the data path.'),19);f.save('F06-01')
 f=Figure(tr('F06-02 · 相同超时，不同业务事实','F06-02 · Same timeout, different business facts'),lang)
 for y,labels in [(95,[tr('发出请求','Send request'),tr('请求未到达','Never arrives'),tr('客户端超时','Client timeout')]),(220,[tr('发出请求','Send request'),tr('服务已提交','Server commits'),tr('确认未返回','Confirmation lost')])]:f.row(labels,y,w=255,h=74,size=18)
 f.text(500,350,tr('查询权威状态，再按幂等合同处理重试。','Query authoritative state, then follow the retry contract.'),20,bold=True);f.save('F06-02')
 f=Figure(tr('F06-03 · 请求依赖决定理想耗时','F06-03 · Dependencies determine ideal elapsed time'),lang)
 for x,t in [(180,'0'),(560,'200 ms'),(940,'400 ms')]:f.text(x,82,t,18);f.line(x,92,x,345,False,True)
 f.text(35,145,tr('串行','Serial'),20,'start',True);f.box(180,113,380,64,'A · 200 ms');f.box(560,113,380,64,'B · 200 ms','blue');f.text(35,244,tr('并行','Concurrent'),18,'start',True);f.box(180,196,380,56,'A · 200 ms');f.box(180,260,380,56,'B · 200 ms','blue');f.text(500,388,tr('假定独立请求且无共享资源争用','Assumes independent requests and no resource contention'),18);f.save('F06-03')
 f=Figure(tr('F07-01 · 浏览器渲染的简化链路','F07-01 · Simplified browser rendering path'),lang)
 f.box(35,90,180,72,'HTML → DOM');f.box(35,200,180,72,'CSS → CSSOM');f.box(310,140,175,82,tr('计算样式','Compute styles'));f.line(215,126,303,162);f.line(215,236,303,200);f.box(530,140,120,82,tr('布局','Layout'));f.line(485,181,523,181);f.box(695,140,120,82,tr('绘制','Paint'));f.line(650,181,688,181);f.box(855,140,110,82,tr('合成','Composite'));f.line(815,181,848,181);f.box(35,312,180,64,'JavaScript','risk');f.line(125,312,125,280);f.text(590,350,tr('脚本可改变结构、样式与主线程工作量。','Scripts may alter structure, style and main-thread work.'),18);f.save('F07-01')
 f=Figure(tr('F07-02 · HTML 在何时生成？','F07-02 · When is HTML generated?'),lang)
 for y,title,labels in [(82,'CSR',[tr('请求','Request'),tr('HTML 外壳','HTML shell'),tr('浏览器生成','Browser renders')]),(181,'SSR',[tr('请求','Request'),tr('服务器生成','Server renders'),tr('浏览器显示','Browser displays')]),(280,'SSG',[tr('提前生成','Pre-generate'),tr('收到请求','Request arrives'),tr('返回 HTML','Serve HTML')])]:
  f.text(35,y+43,title,22,'start',True);f.row(labels,y,w=235,h=70,x0=130,gap=56,size=17)
 f.text(500,398,tr('三种方式可以混合；交互仍可能依赖脚本。','Strategies can mix; interaction may still require scripts.'),18);f.save('F07-02')
 f=Figure(tr('F07-03 · 不同体验指标观察不同事件','F07-03 · Different metrics observe different events'),lang)
 f.line(75,205,925,205);f.text(75,178,tr('导航','Navigation'),17);f.text(340,178,tr('主要内容','Main content'),17);f.text(610,178,tr('用户输入','User input'),17);f.text(820,178,tr('下一帧','Next paint'),17)
 for x in [75,340,610,820]:f.line(x,193,x,217,False)
 f.box(80,72,255,62,tr('LCP：内容加载','LCP: content loading'),'normal');f.box(600,72,230,62,tr('INP：交互延迟','INP: interaction latency'),'blue');f.box(140,270,260,90,tr('内容原位置','Original position'),'plain');f.box(500,310,260,90,tr('非预期下移','Unexpected shift'),'risk');f.line(400,315,493,355);f.text(785,294,'CLS',20,bold=True);f.save('F07-03')
 f=Figure(tr('F08-01 · 请求处理与业务职责','F08-01 · Request handling and business responsibilities'),lang)
 f.row([tr('HTTP 请求','HTTP request'),tr('代理 / 路由','Proxy / route'),tr('过滤器','Filters'),tr('控制器','Controller')],85,w=190,h=74,size=16)
 f.box(680,235,285,78,tr('应用服务 / 领域规则','Service / domain rules'),'normal');f.line(870,159,870,228);f.box(365,235,250,78,tr('仓储 / 数据访问','Repository / data'),'blue');f.line(680,274,622,274);f.box(35,235,245,78,tr('权威数据库','Authoritative database'),'plain');f.line(365,274,287,274);f.text(500,370,tr('角色、资源、状态与失败语义在可信边界内验证。','Validate identity, ownership, state and failures in trusted boundaries.'),17);f.save('F08-01')
 f=Figure(tr('F08-02 · 三端入口与共同业务政策','F08-02 · Three entrances, shared business policy'),lang)
 for y,label in [(80,tr('买家','Buyer')),(181,tr('卖家','Seller')),(282,tr('客服','Support'))]:f.box(35,y,185,70,label);f.box(290,y,235,70,tr('角色与资源检查','Role / resource check'),'blue',16);f.line(220,y+35,283,y+35);f.line(525,y+35,645,215)
 f.box(650,150,315,130,tr('共同取消政策|合法状态与后续处理','Shared cancellation policy|Valid state and follow-up'),size=17);f.text(800,345,tr('显式、可审计的例外','Explicit, auditable exceptions'),17);f.save('F08-02')
 f=Figure(tr('F08-03 · GitLab Workhorse：2016回顾','F08-03 · GitLab Workhorse: 2016 retrospective'),lang)
 f.row([tr('HTTP 入口','HTTP entrance'),'Workhorse',tr('主应用','Main application')],85,w=245,h=76,size=18)
 f.box(330,235,340,78,tr('部分文件与 Git HTTP 工作','Some file and Git HTTP work'),'blue',17);f.line(500,161,500,228);f.text(500,355,tr('先有超时问题，再发展为可复用代理；内部预算未知。','Timeout problem grew into a reusable proxy; budget unknown.'),18);f.save('F08-03')
 f=Figure(tr('F09-01 · 接口是语义边界','F09-01 · The interface is a semantic boundary'),lang)
 f.box(35,140,220,106,tr('客户端','Client'));f.box(745,140,220,106,tr('服务端','Server'));f.box(345,85,310,220,tr('契约 / Contract|格式与单位|权限与前置条件|状态与失败|期限与版本','Contract|Format and units|Permissions and preconditions|State and failure|Deadlines and versions'),'blue',18);f.line(255,170,338,170);f.line(655,170,738,170);f.line(745,230,662,230);f.line(345,230,262,230);f.text(500,370,tr('成功传输 ≠ 正确业务效果','Successful transport ≠ correct business effect'),20,bold=True);f.save('F09-01')
 f=Figure(tr('F09-02 · 受理、事件、核对','F09-02 · Acceptance, event, reconciliation'),lang)
 f.row([tr('平台发请求','Submit request'),tr('提供者受理','Provider accepts'),tr('返回 pending','Return pending')],80,w=250,h=72,size=18)
 f.row([tr('事件到达','Event arrives'),tr('验签与去重','Verify / dedupe'),tr('核对权威状态','Reconcile state')],235,w=250,h=72,size=18,kind='blue');f.line(500,152,500,200,False,True);f.text(500,200,tr('后续，可能重送或乱序','Later, possibly repeated or reordered'),17);f.text(500,375,tr('只有合同定义的最终事实才允许通知到账。','Notify completion only after contractual final facts.'),18);f.save('F09-02')
 f=Figure(tr('F09-03 · 版本并存与退役','F09-03 · Version coexistence and retirement'),lang)
 f.box(35,85,210,75,tr('旧客户端','Old clients'));f.box(35,250,210,75,tr('新客户端','New clients'));f.box(340,85,220,75,'API v1','blue');f.box(340,250,220,75,'API v2','blue');f.line(245,122,333,122);f.line(245,287,333,287);f.box(720,150,245,105,tr('共同业务语义|合同测试','Common semantics|Contract tests'));f.line(560,122,713,177);f.line(560,287,713,228);f.text(500,380,tr('旧流量与迁移证据决定退役时机。','Retirement depends on old traffic and migration evidence.'),19);f.save('F09-03')
 f=Figure(tr('F10-01 · 虚拟机与容器隔离层次','F10-01 · VM and container isolation layers'),lang)
 f.box(35,315,930,65,tr('物理硬件','Physical hardware'),'plain');f.box(35,250,440,55,'Hypervisor','blue');f.box(525,250,440,55,tr('共享宿主内核','Shared host kernel'),'blue');f.box(35,160,210,74,tr('Guest OS A','Guest OS A'));f.box(265,160,210,74,'Guest OS B');f.box(525,160,210,74,tr('容器 A','Container A'));f.box(755,160,210,74,tr('容器 B','Container B'));f.text(255,115,tr('虚拟机示意','VM illustration'),21,bold=True);f.text(745,115,tr('容器示意','Container illustration'),21,bold=True);f.save('F10-01')
 f=Figure(tr('F10-02 · 公开入口与私有依赖','F10-02 · Public entrance and private dependencies'),lang,1000,500)
 f.box(35,80,160,66,tr('浏览器','Browser'));f.box(295,80,190,66,'CDN / Edge','blue');f.box(580,80,385,66,tr('入口代理 / TLS','Ingress proxy / TLS'));f.line(195,113,288,113);f.line(485,113,573,113);f.box(580,220,385,75,tr('应用实例 A / B','App instances A / B'));f.line(770,146,770,213);f.a.append('<rect x="25" y="195" width="950" height="280" fill="none" stroke="#8aa5a6" stroke-dasharray="8 5" stroke-width="2"/>');f.text(40,219,tr('受控网络','Controlled network'),16,'start',True)
 for x,t in [(35,tr('对象存储','Object storage')),(275,tr('缓存','Cache')),(515,tr('数据库','Database')),(755,tr('搜索索引','Search index'))]:f.box(x,380,210,70,t,'plain');f.line(770,295,x+105,373)
 f.save('F10-02')
 f=Figure(tr('F10-03 · 缓存复用的正确性边界','F10-03 · Correctness boundaries of cache reuse'),lang)
 for y,t,kind in [(80,tr('公开图片','Public image'),'normal'),(238,tr('私有订单','Private orders'),'risk')]:
  f.box(35,y,210,78,t,kind);f.box(355,y,250,78,tr('按路径缓存','Cache by path'),kind);f.line(245,y+39,348,y+39);f.box(715,y,250,78,tr('允许共享','Shareable') if y==80 else tr('跨用户泄露风险','Cross-user leak risk'),kind);f.line(605,y+39,708,y+39)
 f.text(500,365,tr('私人数据不进入不适当的共享缓存。','Keep private data out of inappropriate shared caches.'),20,bold=True);f.save('F10-03')
