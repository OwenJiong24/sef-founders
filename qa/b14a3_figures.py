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
    body=box(30,105,940,90,s(['事故指挥：确定范围、授权、同步节点','严重风险未知时先限制相关操作；记录决定及其证据。'],['Incident lead: scope, authority, next sync','Restrict risky actions under uncertainty; record decisions and evidence.']),BLUE)
    for x in [180,500,820]:body+=arrow(x,195,x,230)
    body+=box(30,235,290,110,s(['技术响应','保护证据、隔离恢复','核实在途任务'],['Technical response','Preserve, isolate, restore','Check in-flight work']))+box(355,235,290,110,s(['资金与数据核验','独立渠道事实','对账与异常分类'],['Financial / data checks','Independent external facts','Reconcile and classify']))+box(680,235,290,110,s(['客户沟通','已确认影响、未知项','行动指引与更新'],['Communication','Confirmed impact, unknowns','Guidance and updates']))
    for x in [180,500,820]:body+=arrow(x,345,x,380)
    body+=box(30,385,940,85,s(['共同门禁：仅扩大已验证的运行范围','未决资金、数据完整性或权限风险必须隔离并升级。'],['Shared gate: expand only verified operating scope','Isolate and escalate unresolved funds, integrity or authority risks.']),RISK)
    save('F72-01',lang,s('事故指挥与三条并行工作流','Incident command and three parallel workstreams'),s('箭头表示协调与证据汇入，而非生产数据流。','Arrows show coordination and evidence flow, not production data flow.'),body,500)
    body=rect(30,112,940,65,BLUE)+text(48,151,s('12:00 E1 备份     17:58 E2 任务开始     18:00 E3 外部失败     18:02 E4 回调     18:05 E5 限制','12:00 E1 backup     17:58 E2 job     18:00 E3 failure     18:02 E4 callback     18:05 E5 restrict'),17)
    body+=arrow(258,177,258,212)+arrow(740,177,740,212)+box(30,215,455,115,s(['观察与时钟','发生、接收、处理时间分开','记录来源、精度与缺口'],['Observations and clocks','Occurrence, receipt, processing','Record source, precision, gaps']))+box(515,215,455,115,s(['竞争假设','错误目标？依赖超时？','用独立证据寻找反例'],['Competing hypotheses','Wrong target? Dependency timeout?','Seek independent disconfirmation']))
    body+=arrow(258,330,258,365)+arrow(740,330,740,365)+box(30,370,940,90,s(['决策记录：证据支持的范围、未知事项、复查条件','先后顺序仅提供线索；新增证据允许修订结论。'],['Decision log: supported scope, unknowns, review triggers','Sequence is a clue; new evidence may revise conclusions.']),RISK)
    save('F72-02',lang,s('时间线如何支持可反驳的调查','How a timeline supports falsifiable investigation'),s('虚构UTC标本；任务开始不等于写入成功。','Fictional UTC specimen; job start does not establish a successful write.'),body,490)
    body=box(30,108,940,83,s(['独立渠道全集：100笔扣款；恢复库50条候选','每笔按操作ID、订单ID、金额、币种及状态比较。'],['External universe: 100 charges; 50 restored candidates','Compare operation ID, order ID, amount, currency and state.']),BLUE)
    for x in [180,500,820]:body+=arrow(x,191,x,225)
    body+=box(30,230,290,115,s(['48 完全匹配','保留并验证下游状态'],['48 exact matches','Retain; verify downstream']))+box(355,230,290,115,s(['2 冲突','同键金额不符','隔离核验'],['2 conflicts','Same key, different amount','Isolate and verify']),RISK)+box(680,230,290,115,s(['50 缺失','40 有独立订单证据','10 证据不足'],['50 missing','40 with order evidence','10 insufficient evidence']),RISK)
    body+=arrow(825,345,825,375)+box(30,380,940,106,s(['补录40条，禁止重复扣款；最终88匹配、2冲突、10缺失','另查本地独有记录及渠道全集完整性。未决履约不得自动重放。'],['Repair 40 without charging again; final: 88 match, 2 conflict, 10 missing','Check local-only records and provider completeness. Hold uncertain fulfillment.']),BLUE)
    save('F72-03',lang,s('从100笔外部扣款到分阶段恢复','From 100 external charges to staged recovery'),s('合成标本，金额及订单证据均为教学假设。','Synthetic specimen; amounts and order evidence are teaching assumptions.'),body,515)
