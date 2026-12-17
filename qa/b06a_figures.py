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
    z=lang=='zh';tr=lambda a,b:a if z else b
    draw('F27-01',lang,tr('三种架构视图','Three architectural views'),[
      (24,60,290,245,[tr('逻辑','Logical'),tr('目录 / 订单','Catalog / Orders'),tr('库存 / 资金','Inventory / Money'),tr('谁负责什么？','Who owns what?')],'group'),
      (335,60,290,245,[tr('运行','Runtime'),tr('请求 → 报价','Request → Quote'),tr('→ 保留 → 支付','→ Reserve → Pay'),tr('时序和失败路径','Sequence and failure')],'normal'),
      (646,60,290,245,[tr('部署','Deployment'),tr('应用副本 A、B','App replicas A, B'),tr('共享数据库','Shared database'),tr('位置及故障域','Location and failure domains')],'group')],[],tr('并列视图，不能从逻辑模块数量推出独立部署数量。','Parallel views; module count does not establish deployable count.'))
    draw('F27-02',lang,tr('质量属性场景','Quality-attribute scenario'),[
      (24,80,230,95,[tr('刺激','Stimulus'),tr('支付渠道不可达','Provider unavailable')],'risk'),(365,80,230,95,[tr('环境','Environment'),tr('目录健康；峰值流量','Catalog healthy; peak')],'normal'),(706,80,230,95,[tr('响应','Response'),tr('详情可读；支付拒绝','Details OK; pay blocked')],'normal'),(365,230,230,65,[tr('独立记录','Separate measures'),tr('延迟 / 错误率 / 资金','Latency / errors / money')],'group')], [('M254 128 H365',310,118,''),('M595 128 H706',650,118,''),('M821 175 V262 H595',700,250,tr('测量','Measure'))],tr('箭头表示场景推演；指标和假设必须随实验记录。','Arrows show scenario reasoning; record assumptions and measurements.'))
    draw('F27-03',lang,tr('ADR 的决策与复审','ADR decision and review'),[
      (24,86,245,98,[tr('现状与约束','Context & constraints'),tr('观察故障和成本','Observe failures & cost')],'normal'),(357,86,245,98,[tr('候选与证据','Options & evidence'),tr('同步 / 投影 / 拆分','Sync / projection / split')],'normal'),(690,86,245,98,[tr('选择与代价','Decision & consequences'),tr('记录复审条件','Record review triggers')],'normal'),(357,230,245,65,[tr('假设变化','Assumption changes'),tr('新增 ADR，保留旧记录','New ADR; preserve old')],'risk')],[('M269 135 H357',313,125,''),('M602 135 H690',646,125,''),('M812 184 V262 H602',700,250,''),('M357 262 H146 V184',235,250,'')],tr('复审不是覆盖旧决定；记录生效范围、回退和新证据。','Review preserves history, effective scope, rollback and new evidence.'))
    draw('F29-01',lang,tr('商品 P1 的模型边界','Model boundaries for product P1'),[(24,90,270,170,[tr('目录','Catalog'),tr('标题、图片、展示价','Title, image, display price'),tr('当前状态','Current status')],'normal'),(345,90,270,170,[tr('库存','Inventory'),tr('SKU、保留、可分配','SKU, reserved, available'),tr('权威数量','Authoritative quantity')],'normal'),(666,90,270,170,[tr('订单','Orders'),tr('购买时规格和价格','Purchase variant and price'),tr('历史快照','Historical snapshot')],'normal')],[],tr('共享身份 P1 ≠ 共享可变对象；三个模型可有不同生命周期。','Shared identity P1 ≠ shared mutable object; lifecycles can differ.'))
    draw('F29-02',lang,tr('退款一致性边界','Refund consistency boundary'),[(24,95,220,150,[tr('两项请求','Two requests'),tr('各 4,000 分','4,000 cents each'),tr('均见旧额度 5,000','Both see old 5,000')],'risk'),(365,60,240,240,[tr('权威聚合','Authoritative aggregate'),tr('已收 10,000','Captured 10,000'),tr('确认 2,000','Confirmed 2,000'),tr('预留 3,000 → 7,000','Reserved 3,000 → 7,000'),tr('剩余 1,000','Remaining 1,000')],'normal'),(710,95,225,150,[tr('实际结果','Actual outcome'),tr('一项成功','One succeeds'),tr('一项拒绝','One rejected')],'group')],[('M244 170 H365',305,158,tr('原子请求','Atomic request')),('M605 170 H710',658,158,'')],tr('额度检查与预留在同一原子操作中；金额为教学设定。','Check and reserve atomically; monetary amounts are teaching assumptions.'))
    draw('F29-03',lang,tr('跨域契约与权威写入','Cross-domain contract and authority'),[(24,85,235,100,[tr('售后上下文','Returns context'),tr('已批准请求','Approved request')],'group'),(367,85,235,100,[tr('资金上下文','Money context'),tr('校验与预留','Validate and reserve')],'normal'),(700,85,235,100,[tr('权威账本','Authoritative ledger'),tr('受控写入','Controlled write')],'normal'),(367,235,235,65,[tr('售后只读投影','Returns read projection'),tr('状态及版本','Status and version')],'group')],[('M259 135 H367',313,123,tr('命令','Command')),('M602 135 H700',651,123,tr('写入','Write')),('M484 185 V235',540,220,tr('事件','Event'))],tr('调用成功不等于资金确认；投影不能直接改写账本。','Command acceptance is not monetary confirmation; projection cannot write ledger.'))
print('six bilingual figures written')
