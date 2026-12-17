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
    body=box(30,108,290,100,s(['经营问题与规则','目标、范围、禁止项','责任与有效版本'],['Business need and policy','Goal, scope, exclusions','Owner and effective version']),BLUE)+box(355,108,290,100,s(['就绪工单','依赖、预算、验收','隔离工作区'],['Ready work item','Dependencies, budget, criteria','Isolated workspace']))+box(680,108,290,100,s(['执行工件','代码、实验、记录','未验收可阻塞'],['Execution artifact','Code, experiments, records','May remain blocked']))
    body+=arrow(320,158,355,158)+arrow(645,158,680,158)+arrow(825,208,825,252)
    body+=box(680,255,290,105,s(['独立核验与放行','范围、证据、权限','缺失则保持阻塞'],['Verification and release','Scope, evidence, authority','Block if missing']),RISK)+box(355,255,290,105,s(['运行观察','真实客户与交易','事故、成本、效果'],['Operating observation','Customers and transactions','Incidents, cost, outcomes']))+box(30,255,290,105,s(['组织学习','变更提案及批准','更新规则和标本'],['Organizational learning','Propose and approve changes','Update rules and specimens']),BLUE)
    body+=arrow(680,307,645,307)+arrow(355,307,320,307)+arrow(175,255,175,208)
    body+=text(30,402,s('每条箭头表示工件或证据的移交；缺失的放行证据不能用任务状态代替。','Arrows represent artifact or evidence handoffs; task status cannot replace release evidence.'),17)
    save('F74-01',lang,s('生产制度：从经营需求到可验证反馈','Production system: from demand to verifiable feedback'),s('任务状态与运行状态分别记录。','Track work-item state separately from runtime state.'),body,438)
    body=box(30,108,455,115,s(['轻量路径：30验收件','$60直接 + 12h × $60','$780 ÷ 30 = $26/件'],['Light route: 30 accepted','$60 direct + 12h × $60','$780 ÷ 30 = $26/item']),BLUE)+box(515,108,455,115,s(['强模型路径：27验收件','$180直接 + 4h × $60','$420 ÷ 27 ≈ $15.56/件'],['Strong route: 27 accepted','$180 direct + 4h × $60','$420 ÷ 27 ≈ $15.56/item']))
    body+=box(30,252,940,105,s(['裁定队列：每日10到达，8处理','5日积压10单位；预留2单位应急后，计划能力6/日','要在5日内清理10单位：新增至多4/日。'],['Decision queue: 10 arrivals/day, 8 processed/day','Backlog 10 after five days; reserve 2 units, planned capacity 6/day','Clear backlog in five days: admit at most 4 new units/day.']),RISK)
    body+=text(30,398,s('完整成本含假设的时间机会成本；高风险工作另受硬门禁约束。','Fully loaded cost includes assumed opportunity cost; mandatory risk gates still apply.'),17)
    save('F74-02',lang,s('比较完整成本，再处理人类容量约束','Compare full cost, then address human capacity'),s('教学假设：同类低风险任务，确定性队列。','Teaching assumptions: comparable low-risk tasks and deterministic queue.'),body,438)
    body=box(30,108,940,88,s(['新事项：绑定问题、作用域、版本、风险','相同范围与类别才可合并；未知或冲突不得自动放行。'],['New matter: bind question, scope, version and risk','Consolidate only equivalent scope and category; block unknowns and conflicts.']),BLUE)
    for x in [145,380,615,850]:body+=arrow(x,196,x,233)
    for x,zh,en,c in [(30,['规则明确','在授权内执行','记录适用性'],['Clear policy','Execute in scope','Record applicability'],TEAL),(267,['事实不明','隔离实验','保留结果'],['Unknown fact','Isolated experiment','Keep observations'],TEAL),(504,['商业裁定','指定决策人','等待或安全降级'],['Business decision','Named decision maker','Wait or degrade safely'],RISK),(741,['专业风险','专家及门禁','无证据继续阻塞'],['Specialist risk','Expert and gates','Block without evidence'],RISK)]:body+=box(x,236,229,112,s(zh,en),c)
    for x in [145,380,615,850]:body+=arrow(x,348,x,385)
    body+=box(30,388,940,87,s(['证据归档与学习','候选规则经批准、版本化与回归后才生效；恢复时重新核验。'],['Evidence and learning','Approve, version and test policy changes; recheck applicability before resuming.']),BLUE)
    save('F74-03',lang,s('升级路由与学习的控制回路','Escalation routing and the learning control loop'),s('箭头为事项分流与证据汇集；超时不生成批准。','Arrows show routing and evidence collection; timeout grants no approval.'),body,508)
