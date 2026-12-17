from pathlib import Path
from html import escape
p=Path(__file__).parent
for lang in ('zh','en'):
    z=lang=='zh'
    def l(a,b):return a if z else b
    def start(id,title,h=390):
        global s, ident
        ident=id;s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{h}" viewBox="0 0 960 {h}" role="img"><title>{escape(title)}</title><defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#527b79"/></marker></defs><rect width="960" height="{h}" rx="12" fill="#f7faf8"/><g font-family="Noto Sans CJK SC, Arial, sans-serif">'];text(24,34,id+' · '+title,20,True,'start','#087e83')
    def text(x,y,t,size=16,b=False,anchor='middle',color='#173642'):
        s.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}"'+(' font-weight="bold"' if b else '')+'>'+escape(str(t))+'</text>')
    def box(x,y,w,h,lines,risk=False):
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{"#fff1df" if risk else "#e8f3f0"}" stroke="{"#bb793b" if risk else "#448480"}" stroke-width="1.5"/>')
        for i,t in enumerate(lines):text(x+w/2,y+h/2-(len(lines)-1)*11+6+i*22,t,15,i==0)
    def line(x,y,x2,y2,arrow=True,dash=False):
        s.append(f'<path d="M{x} {y} L{x2} {y2}" fill="none" stroke="#527b79" stroke-width="2"'+(' stroke-dasharray="6 4"' if dash else '')+(' marker-end="url(#a)"' if arrow else '')+'/>')
    def path(d,dash=False):s.append(f'<path d="{d}" fill="none" stroke="#527b79" stroke-width="2" marker-end="url(#a)"'+(' stroke-dasharray="6 4"' if dash else '')+'/>')
    def end():
        s.append('</g></svg>');(p/f'{ident}.{lang}.svg').write_text(''.join(s))
    start('F35-01',l('生命周期：交付之后仍有反馈','Lifecycle: feedback continues after delivery'))
    boxes=[l(['发现','假设与证据'],['Discovery','Hypothesis/evidence']),l(['设计','规则与约束'],['Design','Rules & constraints']),l(['实现与验证','候选及验收'],['Build & verify','Candidate checks']),l(['发布','版本与受众'],['Release','Version & audience']),l(['运行','价值与故障'],['Operate','Value & incidents'])]
    for i,b in enumerate(boxes):
        x=24+i*187;box(x,86,164,105,b)
        if i<4:line(x+164,138,x+184,138)
    path('M854 191 V241 H106 V194',True);text(480,268,l('真实使用证据 → 新发现、修订规则、调整范围','Usage evidence → new discovery, revised rules, changed scope'),16,True)
    box(660,292,275,61,l(['安全退役','消费者 / 数据保留'],['Safe retirement','Consumers / retention']),True);path('M854 191 V282 H798 V291');text(24,374,l('虚线表示反馈；退役需单独核验依赖和数据。','Dashed path: feedback. Retirement requires dependency and data checks.'),14,False,'start');end()
    start('F35-02',l('治理强度取决于不确定性和不可逆代价','Governance follows uncertainty and irreversibility'))
    text(480,67,l('业务与技术不确定性 →','Business and technical uncertainty →'),16,True)
    text(46,101,l('高代价','High cost'),14,True,'start');text(46,252,l('低代价','Low cost'),14,True,'start')
    box(146,91,365,111,l(['稳定规则 / 高损失','预先协调、严格验收','迁移与恢复证明'],['Stable rules / high loss','Advance coordination and gates','Migration and recovery evidence']),True)
    box(535,91,400,111,l(['不确定 / 高损失','隔离原型、先澄清约束','真实操作前严格门禁'],['Uncertain / high loss','Isolated prototype; clarify constraints','Strict gates before real effects']),True)
    box(146,224,365,111,l(['稳定 / 可逆','简化工单、直接交付'],['Stable / reversible','Lightweight ticket and delivery']))
    box(535,224,400,111,l(['不确定 / 可逆','小实验、逐步反馈'],['Uncertain / reversible','Small experiments and feedback']))
    text(24,373,l('教学判断框架；治理方式可混合，风险边界必须明确。','Teaching framework; combine approaches while preserving risk boundaries.'),14,False,'start');end()
    start('F35-03',l('五天后：相同审查能力，不同积压位置','Day five: same review capacity, different backlog location'))
    for i,(title,segments) in enumerate([(l('无限启动','Unlimited starts'),[(25,'#448480',l('完成25','25 done')),(75,'#bb793b',l('待审75','75 waiting'))]),(l('WIP上限10','WIP limit 10'),[(25,'#448480',l('完成25','25 done')),(5,'#bb793b','5'),(70,'#a9b9bf',l('未启动70','70 unstarted'))])]):
        y=118+i*110;text(24,y-15,title,17,True,'start');x=24
        for n,c,t in segments:
            w=n*9.12;s.append(f'<rect x="{x}" y="{y}" width="{w}" height="55" fill="{c}" stroke="white"/>');text(x+w/2,y+33,t,15,True,'middle','#ffffff' if c!='#a9b9bf' else '#173642');x+=w
    text(24,349,l('100项需求 = 完成 + 已启动待审 + 未启动。限制WIP未提高审查能力。','100 demands = done + started waiting + unstarted. WIP control does not raise capacity.'),15,False,'start');end()
    start('F36-01',l('编辑与共享：证据分层','Editing and sharing: distinct evidence layers'))
    for i,b in enumerate([l(['工作区','可编辑文件'],['Working tree','Editable files']),l(['暂存区','下一快照内容'],['Index','Next snapshot']),l(['本地提交','对象与父关系'],['Local commit','Object & parents']),l(['远程引用','服务器状态'],['Remote ref','Server state'])]):
        x=24+i*232;box(x,110,208,115,b,i==3)
        if i<3:line(x+208,168,x+230,168)
    for i,t in enumerate(['add','commit','push']):text(244+i*232,91,t,14,True)
    text(480,269,l('测试要记录实际执行的快照；远程跟踪引用可能过时。','Tests must identify the executed snapshot; remote-tracking refs may be stale.'),16,True)
    text(480,310,l('主干集成、构建产物和运行版本仍需独立核验。','Integration, build artifacts and runtime versions need separate verification.'),16);end()
    start('F36-02',l('相同变更，可能有不同历史','Equivalent changes can have different histories'))
    def node(x,y,label):s.append(f'<circle cx="{x}" cy="{y}" r="24" fill="#e8f3f0" stroke="#448480" stroke-width="2"/>');text(x,y+6,label,17,True)
    text(24,87,l('合并：保留双亲','Merge: two parents'),16,True,'start')
    for a in [(116,144,288,111),(116,144,288,179),(336,111,482,144),(336,179,482,144)]:line(*a)
    for a in [(92,144,'A'),(312,111,'B'),(312,179,'C'),(506,144,'M')]:node(*a)
    text(645,145,l('M 有 B、C 两个父节点','M has parents B and C'),16,False)
    text(24,247,l('变基：在B上重放C','Rebase: replay C onto B'),16,True,'start')
    line(116,300,288,300);line(336,300,482,300)
    for a in [(92,300,'A'),(312,300,'B'),(506,300,"C'")]:node(*a)
    text(715,301,l("C' 是新提交", "C' is a new commit"),16)
    text(24,369,l('箭头按时间从父到子；Git对象实际存储父引用。内容等价不代表身份等价。','Arrows run parent to child; Git objects store parent refs. Equal content ≠ equal identity.'),14,False,'start');end()
    start('F36-03',l('文本合并成功，业务验收失败','Text merge succeeds; business acceptance fails'))
    box(24,89,270,94,l(['基础：$55','优惠$0 / 运费$0'],['Base: $55','Discount $0 / shipping $0']))
    box(346,79,270,103,l(['优惠分支：$50','折后$45 + 运费$5'],['Discount branch: $50','Net $45 + shipping $5']))
    box(346,220,270,103,l(['运费分支：$55','折前$55 / 运费$0'],['Shipping branch: $55','Gross $55 / shipping $0']))
    line(294,136,344,130);path('M294 136 H320 V272 H344')
    box(674,151,262,125,l(['合并：$45','折后$45 + 运费$0','预期$50 → 验收失败'],['Merge: $45','Net $45 + shipping $0','Expected $50 → FAIL']),True)
    path('M616 130 H647 V202 H672');path('M616 272 H647 V225 H672')
    text(24,366,l('既定规则：折后商品总价≥$50免运费；其他订单运费$5。','Agreed rule: free shipping at net merchandise ≥ $50; otherwise $5.'),15,False,'start');end()
