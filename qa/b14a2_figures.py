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
    z=lang=='zh'; s=lambda a,b:a if z else b
    title=s('接管控制链：每一层都需要证据','Takeover control chain: evidence at every link')
    sub=s('按控制关系阅读；任何关键缺口都不能由另一层的成功抵消。','Control relationships; success at one layer cannot offset a critical gap elsewhere.')
    body=box(30,119,280,120,s(['权利与所有权','合同、许可、公司账号','供应商控制'],['Rights and ownership','Contracts, licenses, accounts','Provider control']))+arrow(310,179,355,179)+box(360,119,280,120,s(['构建与运行','提交、产物、部署身份','现网版本关联'],['Build and runtime','Revision, artifact, identity','Link to running version']),BLUE)+arrow(640,179,685,179)+box(690,119,280,120,s(['数据与运营','恢复、订单、结算','值班及持续经营'],['Data and operations','Recovery, orders, settlement','On-call and continuity']))
    body+=arrow(830,239,830,275)+box(30,280,940,136,s(['经营门禁：实际控制、恢复、关键规则均有证据','若关键权利、资金或数据不可恢复：限制受影响操作，升级专业核验。','证据须注明范围、时间、责任人、实际观察和未知事项。'],['Operational gate: evidence of control, recovery and critical rules','If critical rights, funds or data cannot be recovered: constrain operations and escalate.','Record scope, time, owner, observations and unknowns.']),RISK)
    save('F71-01',lang,title,sub,body)
    title=s('行为一致与规则正确是两条独立轴','Behavioral agreement and rule correctness are separate')
    sub=s('教学订单：付款1000美分，非退手续费100；正式退款规则900。','Teaching order: 1000 cents paid, 100 nonrefundable; authorized refund = 900.')
    body=rect(30,115,940,50,BLUE)+text(48,148,s('路径 / 结果','Path / result'),19,'bold')+text(294,148,s('旧值','Old'),19,'bold')+text(440,148,s('候选值','Candidate'),19,'bold')+text(620,148,s('规则','Rule'),19,'bold')+text(760,148,s('裁决','Disposition'),19,'bold')
    data=[(s('正常入口','Normal path'),900,900,900,s('一致且正确','Agree / valid'),TEAL),(s('错误被复制','Copied defect'),1000,1000,900,s('一致但错误','Agree / invalid'),RISK),(s('有意纠错','Correction'),1000,900,900,s('差异需裁决','Review delta'),BLUE)]
    for i,(name,old,new,rule,result,color) in enumerate(data):
        y=173+i*65;body+=rect(30,y,940,56,color)+text(48,y+36,name)+text(294,y+36,str(old))+text(440,y+36,str(new))+text(620,y+36,str(rule))+text(760,y+36,result,18)
    body+=box(30,380,940,69,s(['未观察路径：另列覆盖缺口，不计入通过数。'],['Unobserved paths: record coverage gaps separately; do not count as passes.']),RISK)
    save('F71-02',lang,title,sub,body,480)
    title=s('从影子比较到单一写入责任','From shadow comparison to one authorized writer')
    sub=s('订单O7的责任代次；此处只示意数据库内写入门禁。','Order O7 writer epoch; diagram illustrates the database-write gate only.')
    body=box(30,115,280,120,s(['旧服务写入','legacy / epoch 1','候选路径只计算'],['Legacy writes','legacy / epoch 1','Candidate computes only']))+arrow(310,175,355,175)+box(360,115,280,120,s(['受控切换','事务推进 epoch','O7 → new / 2'],['Controlled cutover','Advance epoch in transaction','O7 → new / 2']),BLUE)+arrow(640,175,685,175)+box(690,115,280,120,s(['新服务写入','new / epoch 2','验证命令及累计上限'],['New writer','new / epoch 2','Check command and ceiling']))
    body+=arrow(490,235,250,275)+arrow(510,235,750,275)+box(30,280,440,105,s(['陈旧命令：legacy / 1','拒绝提交；重新验证权限与状态。'],['Stale command: legacy / 1','Deny; revalidate authority and state.']),RISK)+box(530,280,440,105,s(['当前命令：new / 2','允许通过责任门禁，再检查不变量。'],['Current command: new / 2','Pass ownership gate, then invariants.']),TEAL)+text(30,427,s('已发渠道指令另行对账；路由切换不撤销外部副作用。','Reconcile dispatched provider commands separately; cutover cannot retract effects.'),18)
    save('F71-03',lang,title,sub,body)
