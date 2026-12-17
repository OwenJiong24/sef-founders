from pathlib import Path
from html import escape as e
p=Path(__file__).resolve().parents[1]/'assets'
def txt(x,y,t,size=15,anchor='middle',bold=False):return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="#173642"'+(' font-weight="bold"' if bold else '')+f'>{e(t)}</text>'
def begin(title):return f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="390" viewBox="0 0 960 390" role="img"><title>{e(title)}</title><defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#527b79"/></marker></defs><rect width="960" height="390" rx="12" fill="#f7faf8"/><g font-family="Noto Sans CJK SC, Arial, sans-serif">'+txt(24,34,title,20,'start',True)
def box(x,y,w,h,lines,risk=False):
 s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="'+('#fff1df' if risk else '#e8f3f0')+'" stroke="'+('#bb793b' if risk else '#448480')+'" stroke-width="1.5"/>'
 for i,t in enumerate(lines):s+=txt(x+w/2,y+h/2+5+(i-(len(lines)-1)/2)*24,t,15,bold=i==0)
 return s
def arr(x,y,X,Y):return f'<path d="M{x} {y} L{X} {Y}" fill="none" stroke="#527b79" stroke-width="2" marker-end="url(#a)"/>'
def save(c,n,lang,s): (p/f'F{c}-{n:02d}.{lang}.svg').write_text(s+'</g></svg>')
for lang in ['zh','en']:
 z=lang=='zh'; L=lambda a,b:a if z else b
 s=begin('F41-01 · '+L('审计的证据链','Audit evidence chain'))
 for i,lines in enumerate([[L('权威规则','Authoritative rule'),L('可否证主张','Falsifiable claim')],[L('冻结候选','Freeze candidate'),L('提交、配置、摘要','Commit, config, digest')],[L('独立观察','Independent evidence'),L('范围、反例、状态','Scope, cases, state')],[L('限定结论','Qualified conclusion'),L('适用范围、剩余风险','Scope, residual risk')]]):
  x=22+i*237;s+=box(x,108,210,105,lines)
  if i<3:s+=arr(x+210,160,x+237,160)
 s+=box(261,267,438,66,[L('候选改变 → 重新评价受影响义务','Changed candidate → reassess affected claims')],True)
 s+=arr(480,267,480,215);save(41,1,lang,s)
 s=begin('F41-02 · '+L('双向发现敏感效果的入口','Discover sensitive-effect paths in both directions'))
 for y,label in [(82,L('新版 API','New API')),(166,L('卖家门户','Seller portal')),(250,L('旧任务','Legacy task'))]:
  s+=box(25,y,200,60,[label],y==250)
 s+=box(365,106,224,85,[L('归属检查','Ownership check'),L('两条直接路径','Two direct paths')]);s+=box(365,250,224,60,[L('辅助函数','Helper')],True)
 s+=box(730,145,200,100,[L('敏感写入','Sensitive write'),L('退款账本','Refund ledger')]);
 for a in [(225,112,365,132),(225,196,365,165),(225,280,365,280),(589,148,730,180),(589,280,730,220)]:s+=arr(*a)
 s+=txt(480,345,L('正向：入口到效果；反向：效果到调用者。','Forward: entry to effect. Backward: effect to callers.'),16,bold=True)
 save(41,2,lang,s)
 s=begin('F41-03 · '+L('严重度和证据置信度的二维处置','Severity and evidence confidence'))
 s+=txt(275,76,L('证据不足','Insufficient evidence'),16,bold=True)+txt(705,76,L('已证实','Confirmed'),16,bold=True)
 for i,(a,b) in enumerate([(L('高严重度：隔离、核实','High severity: isolate, verify'),L('高严重度：阻断、整改','High severity: block, remediate')),(L('低严重度：列入调查','Low severity: investigate'),L('低严重度：按风险排期','Low severity: prioritize'))]):
  for j,t in enumerate([a,b]):s+=box(55+j*450,95+i*115,405,90,[t],i==0)
 s+=txt(480,356,L('是否接受风险仍取决于授权及硬门禁。','Risk acceptance still depends on authority and hard gates.'),16)
 save(41,3,lang,s)
 s=begin('F42-01 · '+L('缺陷、错误状态与外部故障','Defect, error state and failure'))
 for i,lines in enumerate([[L('潜在缺陷','Latent defect'),L('超时被视为未执行','Timeout treated as no effect')],[L('触发','Trigger'),L('渠道响应丢失','Provider response lost')],[L('错误状态','Error state'),L('平台未知渠道已执行','Provider effect unknown')],[L('外部故障','External failure'),L('新ID造成重复退款','New ID causes duplicate')]]):
  x=22+i*237;s+=box(x,115,210,105,lines,i==3)
  if i<3:s+=arr(x+210,167,x+237,167)
 s+=box(268,270,424,65,[L('控制：稳定操作ID、对账、暂停','Controls: stable ID, reconciliation, pause')]);s+=txt(480,364,L('图为虚构传播模型；不是历史事故时间线。','Fictional propagation model, not a historical timeline.'),14)
 save(42,1,lang,s)
 s=begin('F42-02 · '+L('竞争假设与独立判别证据','Competing hypotheses and independent evidence'))
 s+=box(305,66,350,65,[L('客户报告：退款显示两次','Customer reports duplicate refund')],True)
 for i,lines in enumerate([[L('H1 渠道重复','H1 Provider duplicate'),L('两笔最终渠道效果','Two final provider effects')],[L('H2 内部重复','H2 Local duplicate'),L('一笔渠道、两笔内部','One provider, two local')],[L('H3 临时显示','H3 Temporary display'),L('检查最终状态','Check final status')]]):
  x=25+i*315;s+=box(x,200,280,100,lines);s+=arr(480,131,x+140,200)
 s+=txt(480,353,L('独立状态与逐笔记录可以排除部分解释。','Independent states and per-entry records rule out some explanations.'),15,bold=True)
 save(42,2,lang,s)
 s=begin('F42-03 · '+L('事故与整改的三类完成条件','Three distinct completion conditions'))
 for i,lines in enumerate([[L('控制影响','Containment'),L('无新增异常效果','No new anomalous effects')],[L('业务恢复','Business recovery'),L('客户与账本状态核验','Customer and ledger checks')],[L('整改验证','Remediation verified'),L('原反例、回归、演练','Replay, regressions, drills')]]):
  x=25+i*315;s+=box(x,111,280,128,lines)
  if i<2:s+=arr(x+280,175,x+315,175)
 s+=box(100,284,760,58,[L('实际工作可并行；分别记录状态、证据和负责人。','Work may overlap; record status, evidence and owner separately.')],True)
 save(42,3,lang,s)
