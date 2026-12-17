from pathlib import Path
from html import escape
import math
p=Path(__file__).parent
ink='#192d39'; muted='#516875'; teal='#087e83'; light='#e7f3f2'; amber='#a64c19'; pale='#fff1e5'; grid='#d8e1e4'; bg='#f8faf9'
class Fig:
 def __init__(self,id,lang,title,w=780,h=350):
  self.id=id; self.lang=lang; self.w=w; self.h=h; self.s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}"><title>{escape(title)}</title><defs><marker id="arr-{id}-{lang}" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#516875"/></marker></defs><rect width="{w}" height="{h}" rx="13" fill="{bg}"/><g font-family="Noto Sans CJK SC, Microsoft YaHei, PingFang SC, Arial, sans-serif" fill="{ink}">']
  self.text(24,34,title,20,anchor='start',weight=700)
 def text(self,x,y,t,size=14,anchor='middle',weight=400,color=ink):
  self.s.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(str(t))}</text>')
 def box(self,x,y,w,h,lines,fill=light,stroke=teal,fs=14):
  self.s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>')
  lines=lines if isinstance(lines,list) else [lines]
  for i,t in enumerate(lines): self.text(x+w/2,y+h/2+5+(i-(len(lines)-1)/2)*19,t,fs,weight=600 if i==0 else 400)
 def line(self,x1,y1,x2,y2,arrow=False,dash=False,color=muted,width=1.7):
  self.s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"'+(f' marker-end="url(#arr-{self.id}-{self.lang})"' if arrow else '')+(' stroke-dasharray="5 5"' if dash else '')+'/>')
 def path(self,d,color=teal,width=2.7):self.s.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"/>')
 def dot(self,x,y):self.s.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{teal}"/>')
 def finish(self):
  (p/f'{self.id}.{self.lang}.svg').write_text(''.join(self.s)+'</g></svg>',encoding='utf8')
for lang in ('zh','en'):
 z=lang=='zh'; T=lambda a,b:a if z else b
 f=Fig('F01-01',lang,T('从商业意图到可核验的结果','From business intent to verifiable outcomes'),h=265)
 labels=[T(['商业意图','退款政策'],['Business intent','Refund policy']),T(['形式化规则','条件与状态'],['Formal rules','Conditions']),T(['软件实现','代码与数据'],['Implementation','Code + data']),T(['实际运行','用户与系统'],['Live behavior','Users + systems']),T(['证据核验','测试、对账'],['Verification','Tests + records'])]
 for i,l in enumerate(labels):
  x=20+i*152; f.box(x,92,132,75,l,fs=13)
  if i<4:f.line(x+132,129,x+150,129,True)
 f.line(694,169,694,207); f.line(694,207,86,207); f.line(86,207,86,169,True)
 f.text(390,230,T('反馈：修正规则、实现或证据缺口','Feedback: revise rules, implementation, or evidence gaps'),13,color=muted); f.finish()
 f=Fig('F01-02',lang,T('潜在连接的理论上限','Theoretical upper bound on connections'),h=360)
 x=lambda n:80+(n-1)*53; y=lambda v:290-v*3.1
 for v in (0,15,30,45,60,75):f.line(80,y(v),685,y(v),color=grid);f.text(65,y(v)+4,v,12,anchor='end',color=muted)
 f.line(80,290,700,290); f.line(80,290,80,52)
 f.path('M '+' L '.join(f'{x(n)},{y(n*(n-1)/2)}' for n in range(1,13)))
 for n in (1,3,6,9,12):f.text(x(n),311,n,12,color=muted)
 for n in (6,12):v=n*(n-1)//2;f.dot(x(n),y(v));f.text(x(n)-10,y(v)-10,f'{n} → {v}',13,anchor='end',weight=600)
 f.text(385,338,T('模块数量 n','Module count n'),14);f.text(90,54,T('可能连接数','Possible connections'),12,anchor='start',color=muted);f.finish()
 f=Fig('F23-01',lang,T('一个本地事务的两种结局','Two outcomes of one local transaction'),h=310)
 f.box(30,110,160,75,T(['初始状态','A = 100 · B = 0'],['Initial state','A = 100 · B = 0']))
 f.box(246,85,250,125,T(['未提交事务','A − 40；B + 40'],['Uncommitted transaction','A − 40; B + 40']),fill='#fff',stroke=muted)
 f.box(578,60,175,70,T(['提交','A = 60 · B = 40'],['Commit','A = 60 · B = 40']))
 f.box(578,175,175,70,T(['回滚','A = 100 · B = 0'],['Rollback','A = 100 · B = 0']),fill=pale,stroke=amber)
 f.line(190,148,245,148,True); f.line(496,115,576,95,True);f.line(496,180,576,210,True)
 f.text(390,270,T('示例：金额为美元；无其他并发修改','Illustrative balances in dollars; no concurrent changes'),13,color=muted);f.finish()
 f=Fig('F23-02',lang,T('事务回滚无法撤销独立渠道的退款','Rollback cannot undo an independent provider refund'),h=370)
 xs=[135,390,645]; headings=[T('平台应用','Platform app'),T('本地数据库','Local database'),T('外部支付渠道','Payment provider')]
 for a,b in zip(xs,headings):f.box(a-95,58,190,42,b,fs=13);f.line(a,100,a,326,dash=True,color=grid)
 for a,b,yv,txt in [(135,390,130,T('BEGIN / 写入记录','BEGIN / insert record')),(135,645,178,T('退款请求','Refund request')),(645,135,226,T('响应丢失：平台超时','Response lost: timeout')),(135,390,275,T('ROLLBACK','ROLLBACK'))]:
  f.line(a,yv,b,yv,True,dash=yv==226); f.text((a+b)/2,yv-9,txt,12)
 f.box(569,186,152,32,T('渠道已受理','Provider accepts'),fill=pale,stroke=amber,fs=12)
 f.text(390,314,T('本地记录 = 0','Local records = 0'),13,weight=600);f.text(645,314,T('退款 = $40','Refund = $40'),13,weight=600,color=amber);f.finish()
 f=Fig('F28-01',lang,T('共享写入与明确的所有权','Shared writes versus explicit ownership'),h=355)
 f.text(196,65,T('多个模块直接写入','Multiple direct writers'),15,weight=700);f.text(584,65,T('经由明确的业务所有者','Through explicit business owners'),15,weight=700)
 f.line(390,76,390,307,dash=True,color=grid)
 for i,(a,b) in enumerate([(T('订单','Orders'),T('订单所有者','Order owner')),(T('退款','Refunds'),T('退款协调','Refund workflow')),(T('结算','Settlement'),T('结算所有者','Settlement owner'))]):
  x=20+i*119;f.box(x,90,110,47,a,fs=13);f.line(x+55,138,195,206,True)
  x=412+i*119;f.box(x,90,110,47,b,fs=12)
 f.box(83,210,224,60,T(['共享表 / 隐式规则','状态与金额混合写入'],['Shared table / implicit rules','Mixed state + amount writes']),fill=pale,stroke=amber,fs=13)
 f.line(586,138,586,181);f.line(586,181,467,181);f.line(467,181,467,210,True);f.line(586,181,705,181);f.line(705,181,705,210,True)
 f.box(415,211,105,59,T(['订单接口','订单数据'],['Order API','Order data']),fs=12);f.box(653,211,105,59,T(['结算接口','结算数据'],['Settlement API','Settlement data']),fs=12)
 f.line(467,138,467,210,True);f.line(705,138,705,210,True)
 f.text(390,327,T('右图仍有依赖；无需拆为多个部署单元','Dependencies remain; separate deployments are not required'),12,color=muted);f.finish()
 f=Fig('F28-02',lang,T('变更频率与简单投资回收期','Change frequency and simple payback'),h=365)
 x=lambda n:80+(n-5)*17.6;y=lambda v:292-v*7.5
 for v in (0,5,10,15,20,25,30):f.line(80,y(v),696,y(v),color=grid);f.text(66,y(v)+4,v,12,anchor='end',color=muted)
 f.line(80,292,700,292);f.line(80,292,80,65);f.path('M '+' L '.join(f'{x(n/10):.2f},{y(40000/(900*(n/10)-3000)):.2f}' for n in range(50,401)))
 for n in (5,10,20,30,40):f.text(x(n),311,n,12,color=muted)
 for n in (5,10,20):v=40000/(900*n-3000);f.dot(x(n),y(v));f.text(x(n)+10,y(v)-12,f'{v:.2f}',13,anchor='start',weight=600)
 f.text(90,55,T('回收期（年）','Payback (years)'),12,anchor='start',color=muted);f.text(390,339,T('每年规则变更次数','Rule changes per year'),14);f.finish()
 f=Fig('F28-03',lang,T('GitLab 数据库分解：商业、技术、组织','GitLab decomposition: business, engineering, organization'),w=930,h=400)
 dates=['2021 Mar–Jun','2022-06-02','2022-07-02','2022-08-04'];cols=[235,428,621,814];
 for cx,d in zip(cols,dates):f.text(cx,65,d,14,weight=700)
 f.line(524,71,524,340,dash=True,color=amber);f.text(524,366,T('历史判断截点','Decision cutoff'),13,color=amber)
 tracks=[(T('商业','Business'),[T(['未来容量','自托管复杂性'],['Future capacity','Self-managed needs']),T(['预期容量约2倍','计划停机'],['~2× capacity goal','Planned downtime']),T(['迁移完成记录','非量化收益'],['Completion recorded','No quantified gain']),T(['扩展余量','仍待量化'],['Headroom','Still to quantify'])]),(T('技术','Engineering'),[T(['比较分片','功能分解 PoC'],['Sharding vs.','decomposition PoC']),T(['Main / CI','分阶段准备'],['Main / CI','Phased preparation']),T(['Main / CI','分解完成'],['Main / CI','Decomposition done']),T(['跨库检测','生产监测'],['Cross-DB checks','Production metrics'])]),(T('组织','Organization'),[T(['工作组','明确退出条件'],['Working group','Exit criteria']),T(['Pods / SRE','DBRE / Quality'],['Pods / SRE','DBRE / Quality']),T(['工作组','退出条件完成'],['Working group','Exit criteria met']),T(['技术复盘','公开经验'],['Retrospective','Shared lessons'])])]
 for j,(name,vals) in enumerate(tracks):
  yy=82+j*85;f.text(22,yy+34,name,15,anchor='start',weight=700)
  for cx,v in zip(cols,vals):f.box(cx-89,yy,178,66,v,fs=12)
 f.finish()
