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
 f=Figure(t('F18-01 · 有序键的树状导航','F18-01 · Navigation through ordered keys'),lang)
 f.box(390,70,220,60,'50 | 100','blue',18)
 for x,a in [(35,'< 50'),(375,'50–99'),(715,'≥ 100')]:
  f.box(x,180,250,65,a,'normal');f.line(500,130,x+125,173)
 f.box(35,295,250,65,'12, 22, 41','plain');f.box(375,295,250,65,'52, 67, 88','blue');f.box(715,295,250,65,'101, 115, 123','plain')
 for x in (160,500,840):f.line(x,245,x,288)
 f.text(500,395,t('查找67：沿范围进入中间分支；实际页布局因引擎而异。','Lookup 67 follows the middle branch; physical layouts vary.'),17);f.save('F18-01')
 f=Figure(t('F18-02 · 同一查询的两条路径','F18-02 · Two paths for the same query'),lang)
 f.text(500,80,t('筛选卖家7及时间范围，按时间排序','Filter merchant 7 and time range, order by time'),19,bold=True)
 for y,labels,kind in [(115,[t('扫描全部记录','Scan all records'),t('过滤候选行','Filter candidates'),t('额外排序','Extra sort')],'risk'),(255,[t('定位复合索引','Seek composite index'),t('读取键区间','Read key range'),t('按键顺序返回','Return in key order')],'normal')]:f.row(labels,y,w=260,h=80,kind=kind,size=18)
 f.text(500,390,t('两条路径必须返回同样的业务结果；实际成本由执行证据判断。','Same business result required; measure actual costs.'),17);f.save('F18-02')
 f=Figure(t('F18-03 · 三种机制，不同职责','F18-03 · Three mechanisms, distinct jobs'),lang)
 for i,(a,b,c) in enumerate([('Lock',t('协调不兼容操作','Coordinate conflicts'),t('等待、失败或授权','Wait, fail or grant')),('MVCC',t('保留记录版本','Retain record versions'),t('按规则选择可见值','Choose visible value')),('WAL',t('先持久记录变化','Log changes durably'),t('故障后恢复','Recover after failure'))]):
  y=75+i*95;f.box(35,y,180,70,a,'blue');f.box(285,y,315,70,b);f.box(670,y,295,70,c,'plain');f.line(215,y+35,278,y+35);f.line(600,y+35,663,y+35)
 f.text(500,390,t('资金及库存的不变量仍需要业务设计。','Financial and stock invariants still require business design.'),17);f.save('F18-03')
 f=Figure(t('F19-01 · 从权威事实追溯到指标','F19-01 · Trace metrics to authoritative facts'),lang)
 f.row([t('订单事件','Order events'),t('清洗与转换|规则版本','Transform|rule version'),t('经营报表|截止时间','Business report|cutoff')],115,w=260,h=95,size=18)
 f.box(35,265,930,82,t('责任、数据字典、权限、归档与删除政策贯穿每一步','Accountability, definitions, access, archival and deletion at every step'),'blue',18)
 f.text(500,390,t('沿来源及转换重算，不能只凭报表截图验收。','Recalculate from source and transformations, not screenshots.'),17);f.save('F19-01')
 f=Figure(t('F19-02 · 扩展—迁移—收缩','F19-02 · Expand–migrate–contract'),lang)
 f.row([t('扩展|兼容字段','Expand|compatible field'),t('回填|异常隔离','Backfill|quarantine'),t('切换|权威路径','Switch|authoritative path'),t('收缩|停止旧路径','Contract|retire old path')],115,w=195,h=100,size=17)
 f.box(35,260,655,75,t('旧消费者仍可能运行：保持已约定的语义','Old consumers may run: preserve agreed semantics'),'blue',18);f.box(740,260,225,75,t('独立审批后移除','Remove after approval'),'risk',16)
 f.text(500,390,t('每阶段都需验证兼容矩阵、对账与恢复条件。','Verify compatibility, reconciliation and recovery at each gate.'),17);f.save('F19-02')
 f=Figure(t('F19-03 · 恢复窗口的两个维度','F19-03 · Two dimensions of recovery'),lang)
 f.line(70,185,950,185)
 for x,lab,sub in [(120,'14:40',t('最近可恢复点','Recoverable point')),(380,'15:00',t('服务中断','Service interrupted')),(880,'17:30',t('恢复完成','Recovery complete'))]:
  f.line(x,166,x,204,False);f.text(x,145,lab,22,bold=True);f.text(x,237,sub,17)
 f.box(80,280,340,65,t('损失窗口：20分钟','Loss window: 20 min'),'risk');f.box(500,280,440,65,t('实际恢复耗时：2.5小时','Recovery elapsed: 2.5 hours'),'blue');f.text(500,390,t('示意时间轴（非比例）；实际结果与RPO/RTO目标分开。','Illustrative timeline, not to scale; outcomes differ from objectives.'),16);f.save('F19-03')
 f=Figure(t('F20-01 · 数据权威与派生工作负载','F20-01 · Authority and derived workloads'),lang)
 f.box(340,75,320,75,t('权威业务记录','Authoritative records'),'blue')
 for x,lab in [(35,t('缓存|快速读取','Cache|fast reads')),(375,t('搜索 / 向量|候选检索','Search / vectors|retrieval')),(715,t('数据仓库|分析聚合','Warehouse|analytics'))]:
  f.box(x,240,250,95,lab);f.line(500,150,x+125,233)
 f.text(500,390,t('派生系统明确同步进度、删除和重建路径。','Derivatives need progress, deletion and rebuild paths.'),17);f.save('F20-01')
 f=Figure(t('F20-02 · 旁路缓存的陈旧窗口','F20-02 · Cache-aside stale window'),lang)
 f.box(35,75,270,90,t('读请求','Read request'),'blue');f.box(365,75,270,90,t('缓存：$100','Cache: $100'));f.box(695,75,270,90,t('权威价格：$120','Authority: $120'),'blue');f.line(305,120,358,120);f.line(635,120,688,120,True,True)
 f.text(665,105,t('未命中','Miss'),14);f.box(35,250,270,85,t('显示旧价的风险','Risk: stale display'),'risk');f.line(500,165,170,243);f.box(695,250,270,85,t('写入后失效 / 更新','Invalidate / update after write'),'plain',16);f.line(830,165,830,243);f.line(695,292,642,165,True,True)
 f.text(500,390,t('失效失败或乱序回填需要处理；结账校验权威规则。','Handle failed invalidation and stale fills; validate checkout.'),17);f.save('F20-02')
 f=Figure(t('F20-03 · 版本、乱序与重建','F20-03 · Versions, reordering and rebuild'),lang)
 f.box(35,90,270,80,t('源 A · v2 · $120','Source A · v2 · $120'),'blue');f.box(365,90,270,80,t('派生 A · v2 · $120','Derived A · v2 · $120'));f.line(305,130,358,130);f.box(695,90,270,80,t('迟到 v1 · $100','Late v1 · $100'),'risk');f.line(695,130,642,130,True,True)
 f.text(500,205,t('拒绝旧版本覆盖新版本','Reject overwriting a newer version'),18,bold=True)
 f.box(35,260,270,75,t('源 B · v1 · $80','Source B · v1 · $80'),'blue');f.box(365,260,270,75,t('派生 B 缺失','Derived B missing'),'risk');f.box(695,260,270,75,t('独立核对并重建','Reconcile and rebuild'));f.line(305,297,358,297,True,True);f.line(635,297,688,297)
 f.text(500,390,t('拒绝乱序不证明所有事件已收到。','Rejecting reordering does not prove complete delivery.'),17);f.save('F20-03')
