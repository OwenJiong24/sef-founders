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
 def d(n,heading,b,e,foot):draw(n,lang,t(*heading),b,e,t(*foot))
 d('F33-01',('从观察到可核验需求','From observation to verifiable requirement'),[
 box(24,85,215,180,('观察','Observation'),('重复输入','Repeated entry'),('样本及原始记录','Sample and evidence')),box(256,85,215,180,('目标','Objective'),('合格发布更容易','Easier valid listing'),('成功率与耗时','Success and time'),kind='group'),box(488,85,215,180,('规则','Rule'),('继承默认运费','Inherit shipping'),('缺失 ≠ 0','Absent ≠ 0')),box(720,85,215,180,('验收','Acceptance'),('0 分仍为 0','Zero remains zero'),('拒绝无权限','Reject unauthorized'),kind='group')],[('M239 175H256',247,160,''),('M471 175H488',479,160,''),('M703 175H720',711,160,'')],('方案是可替换选择；用观察验证问题，用独立期望值验证行为。','Solutions are replaceable; validate problems with observations and behavior with independent expectations.'))
 d('F33-02',('发布决策的规则优先级','Publication decision precedence'),[
 box(22,70,220,100,('权限 / 活跃 / 图片','Permission / active / image'),('任一不满足则拒绝','Reject if any fail')),box(315,70,230,100,('显式覆盖是否缺失？','Explicit override absent?'),('0 是有效值','Zero is valid'),kind='group'),box(660,55,270,90,('有覆盖：验证范围','Present: validate range'),('有效则使用覆盖','Use if valid')),box(660,180,270,90,('缺失：验证默认','Absent: validate default'),('有效则继承','Inherit if valid')),box(22,205,220,85,('拒绝 / 保留草稿','Reject / preserve draft'),kind='risk')],[('M242 120H315',278,108,''),('M545 95H660',602,83,t('否','No')),('M545 145H602V225H660',610,212,t('是','Yes')),('M132 170V205',176,194,t('不满足','Fail'))],('拒绝无权限请求不得改变数据；有效覆盖优先于过期默认。','Unauthorized requests cannot alter data; valid overrides take precedence over expired defaults.'))
 d('F33-03',('三个不同的测量层次','Three distinct measurement layers'),[
 box(24,80,280,210,('发布前验收','Pre-release acceptance'),('≥27 / 30 成功','≥27 / 30 succeed'),('成功者中位 ≤120s','Success median ≤120s'),('运费一致','Shipping correct')),box(340,80,280,210,('运行目标','Operational objective'),('50 并发教学负载','50 concurrent users'),('服务端 P95 ≤800ms','Server P95 ≤800ms'),('错误率 <1%','Error rate <1%'),kind='group'),box(656,80,280,210,('商业成效','Commercial outcome'),('新增合格商品','Incremental valid listings'),('留存 / 贡献利润','Retention / margin'),('上线后单独验证','Validate after release'),kind='risk')],[],('这些阈值是课堂设定；不能用其中一层的通过替代另一层。','Illustrative thresholds; success in one layer cannot substitute for another.'))
 d('F34-01',('规则与证据的双向追踪','Bidirectional rule-to-evidence trace'),[
 box(24,75,215,210,('R34-B','R34-B'),('历史承诺不变','Preserve old promises'),('规则版本','Rule version')),box(256,75,215,210,('设计','Design'),('订单政策引用','Order policy reference'),('不可变版本','Immutable version'),kind='group'),box(488,75,215,210,('实现 / 测试','Code / tests'),('A=30 / B=14','A=30 / B=14'),('反例与执行日志','Counterexample and log')),box(720,75,215,210,('发布证据','Release evidence'),('构建身份','Build identity'),('逐笔抽样核对','Per-order sample check'),kind='group')],[('M239 150H256',247,140,''),('M471 150H488',479,140,''),('M703 150H720',711,140,''),('M827 285V305H131V285',480,297,t('反向影响追踪','Reverse impact trace'))],('每条链接都需要实际证据；登记矩阵本身不代表实现完成。','Every link requires evidence; a registered matrix alone proves no implementation.'))
 d('F34-02',('历史订单绑定成交政策','Orders bind the policy at purchase'),[
 box(24,70,250,85,('店铺当前默认 → V2','Current default → V2'),('14 天','14 days'),kind='group'),box(355,65,220,95,('V1 不可变','V1 immutable'),('30 天','30 days')),box(355,190,220,95,('V2 不可变','V2 immutable'),('14 天','14 days')),box(700,65,230,95,('订单 A / 旧','Order A / old'),('policy_id=1','policy_id=1')),box(700,190,230,95,('订单 B / 新','Order B / new'),('policy_id=2','policy_id=2'))],[('M274 112H315V237H355',312,182,''),('M700 112H575',637,100,t('读取','Read')),('M700 237H575',637,225,t('读取','Read'))],('订单读自己的版本；禁止用当前默认替代历史政策。','Read the order-bound version; never substitute the current default for history.'))
 d('F34-03',('反向追踪删除历史版本的影响','Reverse trace of historical-version deletion'),[
 box(24,105,255,140,('变更：删除政策版本','Change: delete version'),('数据生命周期','Data lifecycle'),kind='risk'),box(355,55,240,100,('R34-B','R34-B'),('保留历史承诺','Preserve history')),box(355,195,240,100,('R34-D','R34-D'),('策略有效性','Policy validity')),box(680,55,255,100,('测试：订单 A 仍为30','Test: A stays at 30'),('禁止删除引用目标','Reject referenced delete'),kind='group'),box(680,195,255,100,('测试：缺失与过期','Test: absent and expired'),('拒绝无效政策','Reject invalid policy'),kind='group')],[('M279 150H315V105H355',316,90,''),('M279 200H315V245H355',316,235,''),('M595 105H680',637,94,''),('M595 245H680',637,234,'')],('这是候选追踪矩阵的影响图，真实路径需要仓库及执行证据。','Proposed impact map; actual paths require repository and execution evidence.'))
print('six bilingual diagrams written')
