"""Original chapter illustrations; no third-party images."""
from pathlib import Path
from html import escape
p=Path(__file__).resolve().parents[1]/'assets'
def draw(id,lang,title,boxes,edges,foot):
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="360" viewBox="0 0 960 360" role="img"><title>{escape(title)}</title><defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#527b79"/></marker></defs><rect width="960" height="360" rx="12" fill="#f7faf8"/><g font-family="Noto Sans CJK SC, Arial, sans-serif"><text x="24" y="33" font-size="20" font-weight="bold" fill="#087e83">{id} · {escape(title)}</text>']
    for x,y,w,h,lines,kind in boxes:
        colors={'normal':('#e8f3f0','#448480'),'risk':('#fff1df','#bb793b'),'group':('#ffffff','#92a9a5')}
        fill,stroke=colors[kind];s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="1.7"/>')
        for i,line in enumerate(lines):
            yy=y+h/2+(i-(len(lines)-1)/2)*24+6;s.append(f'<text x="{x+w/2}" y="{yy}" text-anchor="middle" fill="#173642" font-size="17"'+(' font-weight="bold"' if i==0 else '')+f'>{escape(line)}</text>')
    for path,x,y,label in edges:
        s.append(f'<path d="{path}" fill="none" stroke="#527b79" stroke-width="2" marker-end="url(#a)"/>')
        if label:s.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="14" fill="#526c72">{escape(label)}</text>')
    s.append(f'<text x="24" y="333" font-size="15" fill="#526c72">{escape(foot)}</text></g></svg>');(p/f'{id}.{lang}.svg').write_text(''.join(s))
for lang in ['zh','en']:
 z=lang=='zh'; t=lambda a,b:a if z else b
 def box(x,y,w,h,*lines,kind='normal'):return (x,y,w,h,[t(*a) for a in lines],kind)
 def draw2(n,heading,b,e,foot):draw(n,lang,t(*heading),b,e,t(*foot))
 draw2('F30-01',('四个独立架构维度','Four independent dimensions'),[
 box(24,80,215,210,('代码','Code'),('目录 / 订单模块','Catalog / Orders'),('依赖边界','Dependencies')),box(256,80,215,210,('部署','Deployment'),('同一发布单元','One release unit'),('或独立服务','Or services'),kind='group'),box(488,80,215,210,('数据','Data'),('共享库 / 分库','Shared / separate DB'),('写入权威','Write authority')),box(720,80,215,210,('通信','Communication'),('同步 / 异步','Sync / async'),('请求 / 事件','Request / event'),kind='group')],[],('四个维度可以组合；分库不能证明应用已改为微服务。','Dimensions combine; separate databases do not establish microservices.'))
 draw2('F30-02',('容量拆分的账单模型','Capacity decomposition economics'),[
 box(24,75,280,190,('整体复制 ×3','Whole unit ×3'),('$800 + $200','$800 + $200'),('$3,000 / 月','$3,000 / month')),box(340,75,280,190,('目录独立 ×3','Catalog alone ×3'),('$2,400 + $200','$2,400 + $200'),('$2,600 / 月','$2,600 / month')),box(656,75,280,190,('增加运维 $650','Extra ops $650'),('毛节省 $400','Gross saving $400'),('净额 −$250','Net −$250'),kind='risk')],[('M304 170 H340',322,160,''),('M620 170 H656',638,160,'')],('教学假设：成本与容量线性；未计数据库共享、折扣与发布收益。','Assume linear costs; shared DB, discounts and release benefits excluded.'))
 draw2('F30-03',('订单事实与异步投影','Order fact and async projection'),[
 box(24,75,240,170,('同一本地事务','One local transaction'),('订单已付款','Order paid'),('Outbox 待发','Outbox pending')),box(350,75,240,170,('发布 / 消息代理','Publisher / broker'),('可能重复、乱序','Duplicates / reorder'),('提交与确认分离','Commit vs ack'),kind='risk'),box(700,75,235,170,('查询投影','Read projection'),('去重 + 版本','Dedup + version'),('本地提交','Local commit'))],[('M264 160 H350',307,148,''),('M590 160 H700',645,148,'')],('代理的投递边界不涵盖外部发信、扣款等不可共同提交的副作用。','Broker delivery does not cover non-atomic external email or payment effects.'))
 draw2('F31-01',('业务政策与渠道协议','Policy and provider protocol'),[
 box(24,80,285,210,('业务策略','Business strategy'),('10% / 8%','10% / 8%'),('政策版本','Policy version')),box(336,80,285,210,('订单用例','Order use case'),('统一业务约束','Shared constraints'),('状态与操作 ID','State and operation ID'),kind='group'),box(650,80,285,210,('渠道适配器','Provider adapters'),('同步 / 异步','Sync / async'),('协议映射','Protocol mapping'))],[('M309 185 H336',322,175,''),('M621 185 H650',635,175,'')],('费率由业务控制；渠道能力差异显式进入契约。','Business owns fees; provider capability differences enter the contract explicitly.'))
 draw2('F31-02',('保留支付真实语义','Preserve payment semantics'),[
 box(24,80,215,210,('settled','settled'),('CAPTURED','CAPTURED'),('已确认扣款','Capture confirmed')),box(256,80,215,210,('accepted','accepted'),('PENDING','PENDING'),('等待终态','Await final state'),kind='group'),box(488,80,215,210,('timeout','timeout'),('UNKNOWN','UNKNOWN'),('查证原操作','Investigate original'),kind='risk'),box(720,80,215,210,('rejected','rejected'),('DECLINED','DECLINED'),('明确拒绝','Definite decline'),kind='group')],[],('教学协议示例；真实渠道必须逐项核对状态、错误和能力。','Teaching protocol; verify actual provider outcomes, errors and capabilities.'))
 draw2('F31-03',('端口与适配器','Ports and adapters'),[
 box(24,85,210,160,('入站适配器','Inbound adapters'),('HTTP / 批处理','HTTP / batch'),('测试驱动','Test driver'),kind='group'),box(290,85,170,160,('入站端口','Inbound port'),('SubmitOrder','SubmitOrder')),box(510,85,170,160,('核心用例','Core use case'),('业务约束','Business rules')),box(730,85,205,160,('出站端口','Outbound port'),('PaymentPort','PaymentPort'),('SDK / 测试替身','SDK / test double'),kind='group')],[('M234 165 H290',262,150,''),('M460 165 H510',485,150,''),('M680 165 H730',705,150,'')],('箭头表示运行时调用；核心代码依赖应用定义的出站契约。','Arrows show runtime calls; core code depends on application-defined outbound contracts.'))
 draw2('F32-01',('偿债收益与回收期','Debt repayment and payback'),[
 box(24,90,280,180,('现状额外成本','Current overhead'),('8 × 1.5 + 4','8 × 1.5 + 4'),('16 小时 / 月','16 hours / month')),box(340,90,280,180,('一次投入 50 小时','One-time 50 hours'),('新维护 4 小时/月','New overhead 4 h/mo'),('月净节省 12 小时','12 h/month saved')),box(656,90,280,180,('回收期 4.17 月','Payback 4.17 months'),('6 月净节省 22 小时','22 h net in 6 months'),('频率改变需重算','Recalculate if demand shifts'),kind='group')],[('M304 180 H340',322,168,''),('M620 180 H656',638,168,'')],('假设无重复计数、需求稳定；资金、安全、恢复红线独立判断。','Assume no double count and stable demand; safety constraints are separate.'))
 draw2('F32-02',('渐进替换的读写边界','Read and write boundaries in migration'),[
 box(24,80,250,190,('旧路径权威','Legacy authoritative'),('影子读取对照','Shadow read control'),('唯一写入','Single writer')),box(355,80,250,190,('逐步读取切换','Gradual read cutover'),('5% → 25% → 100%','5% → 25% → 100%'),('按键验证','Verify by key'),kind='group'),box(686,80,250,190,('切换写权威','Transfer write authority'),('旧写者退役','Retire old writers'),('明确回退边界','Explicit rollback boundary'),kind='risk')],[('M274 175 H355',315,163,''),('M605 175 H686',645,163,'')],('影子计算不得产生真实外部副作用；比例仅为教学设定。','Shadow computation must not produce real external effects; ramp is illustrative.'))
 draw2('F32-03',('Expand → Migrate → Contract','Expand → Migrate → Contract'),[
 box(24,80,280,190,('扩展 / Expand','Expand'),('旧列 + 新列','Old + new fields'),('旧版本可运行','Old code runs')),box(340,80,280,190,('迁移 / Migrate','Migrate'),('版本化回填','Versioned backfill'),('混合版本矩阵','Mixed-version matrix')),box(656,80,280,190,('收缩 / Contract','Contract'),('旧读写者退役','Old readers/writers retired'),('移除旧结构','Remove legacy schema'),kind='risk')],[('M304 175 H340',322,160,''),('M620 175 H656',638,160,'')],('收缩后旧代码可能无法运行；预先设计数据恢复及前向修复。','After contraction old code may fail; plan recovery and forward repair first.'))
print('nine bilingual figures written')
