from pathlib import Path
from html import escape
P=Path(__file__).resolve().parents[1]/'assets'
INK='#173642'; TEAL='#d9ece8'; BLUE='#e2edf5'; RISK='#f4e6d3'; BACK='#f5faf8'
def text(x,y,s,sz=19,weight='normal'):
    return f'<text x="{x}" y="{y}" font-size="{sz}" font-weight="{weight}" fill="{INK}">{escape(s)}</text>'
def rect(x,y,w,h,c):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{c}" stroke="#9cb3b6"/>'
def box(x,y,w,h,lines,c=TEAL):
    return rect(x,y,w,h,c)+''.join(text(x+15,y+30+i*29,s,20 if i==0 else 17,'bold' if i==0 else 'normal') for i,s in enumerate(lines))
def arrow(x1,y1,x2,y2):return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#67858b" stroke-width="2.5" marker-end="url(#arr)"/>'
def save(id,lang,title,sub,body,h=470):
    (P/f'{id}.{lang}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{h}" viewBox="0 0 1000 {h}" role="img"><title>{escape(title)}</title><rect width="1000" height="{h}" rx="12" fill="{BACK}"/><defs><marker id="arr" markerWidth="9" markerHeight="9" refX="8" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#67858b"/></marker></defs><g font-family="Noto Sans CJK SC, sans-serif">{text(30,42,title,26,"bold")}{text(30,76,sub,17)}{body}</g></svg>')
for lang in ['zh','en']:
    z=lang=='zh';s=lambda a,b:a if z else b
    body=box(30,108,940,88,s(['原始主张与版本','明确任务全集、质量目标、人工干预与运行范围。'],['Original claim and version','Define task population, quality, human interventions and operating scope.']),BLUE)
    body+=arrow(270,196,270,232)+arrow(730,196,730,232)
    body+=box(30,235,455,112,s(['支持证据','独立样本、运行记录、账单','记录版本与核验者'],['Supporting evidence','Independent tasks, logs, bills','Record version and evaluator']))+box(515,235,455,112,s(['反证与缺失','超时、人工修正、权利缺口','未知不得计为通过'],['Counterevidence and gaps','Timeouts, edits, missing rights','Unknown cannot count as pass']),RISK)
    body+=arrow(270,347,270,383)+arrow(730,347,730,383)+box(30,386,940,91,s(['条件决策：通过 / 不通过 / 未知','重大红线逐项核验；限定范围、交割条件与复查节点。'],['Conditional decision: pass / fail / unknown','Check mandatory gates individually; set scope, closing and review conditions.']),BLUE)
    save('F73-01',lang,s('从叙事到可反驳的投资主张','From a story to falsifiable investment claims'),s('箭头表示证据汇入决策，不表示生产数据流。','Arrows show evidence feeding decisions, not runtime data flow.'),body,510)
    body=box(30,108,940,88,s(['每次接受任务：净收入 $0.25','模型 $0.03 + 失败重试 $0.02 + 复核 $0.10 = $0.15'],['Per accepted task: $0.25 net revenue','Model $0.03 + failed retries $0.02 + review $0.10 = $0.15']),BLUE)
    body+=arrow(500,196,500,228)+box(30,231,940,88,s(['单次贡献 $0.10；固定支出 $12000/月','静态收支平衡：120000次/月（容量与需求尚须验证）'],['Contribution $0.10; fixed cash outflow $12,000/month','Static break-even: 120,000 tasks/month (capacity and demand unverified)']))
    for x in [180,500,820]:body+=arrow(x,319,x,352)
    body+=box(30,355,290,108,s(['当前 1万次/月','贡献 $1000','净额 −$11000'],['Current 10k/month','Contribution $1,000','Net −$11,000']),RISK)+box(355,355,290,108,s(['十倍 10万次/月','贡献 $10000','净额 −$2000'],['Tenfold 100k/month','Contribution $10,000','Net −$2,000']),RISK)+box(680,355,290,108,s(['改善情景 10万次/月','成本 $0.09；固定 $14000','净额 $2000'],['Improved 100k/month','Cost $0.09; fixed $14,000','Net $2,000']))
    save('F73-02',lang,s('从单位经济到静态现金收支','From unit economics to static cash balance'),s('合成假设，不含资本支出、营运资金与时点差异。','Synthetic assumptions; excludes capex, working capital and timing differences.'),body,495)
    body=box(30,108,940,86,s(['资产清单：代码、模型、数据、账号','固定版本与实际用途；逐项登记来源。'],['Asset inventory: code, models, data, accounts','Freeze versions and actual purposes; record each origin.']),BLUE)
    for x in [180,500,820]:body+=arrow(x,194,x,229)
    body+=box(30,232,290,112,s(['权利链','合同、许可、用途','专业法律复核'],['Chain of rights','Contracts, licenses, purpose','Specialist legal review']))+box(355,232,290,112,s(['技术控制','独立构建、账号交接','替代模型与迁移'],['Technical control','Clean build, account handover','Substitute model, migration']))+box(680,232,290,112,s(['经营依赖','成本、服务连续性','客户结果及留存'],['Operating dependence','Cost, service continuity','Customer outcomes, retention']))
    for x in [180,500,820]:body+=arrow(x,344,x,380)
    body+=box(30,383,940,87,s(['共同结论：权利、能力与经济价值分别核验','未知权利或关键控制缺口须隔离或列为交易前条件。'],['Joint conclusion: verify rights, capability and economics separately','Isolate unresolved rights or critical control gaps; set closing conditions.']),RISK)
    save('F73-03',lang,s('资产证据的三条核验路径','Three paths to verify asset evidence'),s('可读取文件不等于拥有使用、转让或经营控制权。','Access to files does not establish use, transfer or operating control.'),body,500)
