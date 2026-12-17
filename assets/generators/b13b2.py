from pathlib import Path
from xml.sax.saxutils import escape
p=Path(__file__).resolve().parents[1]
def svg(title,sub,content):
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="430" viewBox="0 0 1000 430" role="img"><title>{escape(title)}</title><rect width="1000" height="430" rx="12" fill="#f5faf8"/><defs><marker id="arrow" markerWidth="9" markerHeight="9" refX="8" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#67858b"/></marker></defs><g font-family="Noto Sans CJK SC, sans-serif">{txt(30,42,title,26)}{txt(30,78,sub,17)}{content}</g></svg>'
def txt(x,y,t,size=20):return f'<text x="{x}" y="{y}" font-size="{size}" fill="#173642">{escape(t)}</text>'
def box(x,y,w,h,lines,fill='#d9ece8'):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}"/>'+''.join(txt(x+15,y+30+i*27,t,20 if i==0 else 17) for i,t in enumerate(lines))
def arrow(x,y,x2,y2):return f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="#67858b" stroke-width="2" marker-end="url(#arrow)"/>'
for z in [True,False]:
 lang='zh' if z else 'en'
 t=lambda a,b:a if z else b
 b=box(35,108,275,95,[t('权威政策','Approved policy'),t('明确累计退款上限','Cumulative refund cap')])+box(360,108,275,95,[t('候选实现','Candidate implementation'),t('固定修订与环境','Pinned revision, environment')])+box(685,108,280,95,[t('独立样本','Independent fixtures'),t('边界、拒绝与回归','Boundary, denial, regression')])
 b+=arrow(172,203,390,245)+arrow(497,203,497,245)+arrow(825,203,610,245)+box(290,245,420,70,[t('复现与证据绑定','Reproduce and bind evidence'),t('政策、修订、样本、范围','Policy, revision, fixture, scope')],'#e2edf5')+arrow(500,315,500,342)+box(290,342,420,70,[t('有权负责人：发布或阻断','Authorized owner: release or block'),t('未覆盖风险明确保留','Uncovered risks remain explicit')],'#f4e6d3')
 (p/f'F67-01.{lang}.svg').write_text(svg(t('可证伪主张与独立验收','Falsifiable claims and independent acceptance'),t('三类输入在验收时汇合；最终决定由有权负责人作出。','Three inputs meet at acceptance; the authorized owner decides.'),b))
 labels=[t('精确边界','Exact boundary'),t('累计金额','Prior amount'),t('授权','Authorization'),t('结算','Settlement')]
 b=txt(38,128,t('指定错误变异','Specified mutant'),20)+txt(345,128,t('普通样本','Ordinary fixture'),20)+txt(660,128,t('六个独立样本','Six independent fixtures'),20)
 for i,l in enumerate(labels):
  y=148+i*53;b+=txt(38,y+30,l,18)+box(345,y,270,43,[t('存活：未发现','Survives: missed')],'#f4e6d3')+box(660,y,300,43,[t('检出：有反例','Killed: counterexample')])
 b+=txt(38,398,t('结果 0/4 → 4/4；等价变异另列，不纳入分母。','Result 0/4 → 4/4; equivalent mutant excluded from denominator.'),19)
 (p/f'F67-02.{lang}.svg').write_text(svg(t('变异测试：测试通过不代表具有区分能力','Mutation testing: passing tests may lack discrimination'),t('固定教学标本，非真实项目的全面变异评分。','Fixed teaching fixtures; not a comprehensive project mutation score.'),b))
 b=txt(310,125,t('真实缺陷 50','Defective: 50'),20)+txt(650,125,t('无目标缺陷 950','Sound: 950'),20)+txt(35,190,t('警报 135','Alarm: 135'),20)+txt(35,285,t('无警报 865','No alarm: 865'),20)
 b+=box(310,145,300,78,[t('40 真阳性','40 true positives'),t('灵敏度 80%','Sensitivity 80%')])+box(650,145,315,78,[t('95 假阳性','95 false positives'),t('警报复核负担','Alert review burden')],'#f4e6d3')+box(310,240,300,78,[t('10 假阴性','10 false negatives'),t('未检出的目标缺陷','Undetected target defects')],'#f4e6d3')+box(650,240,315,78,[t('855 真阴性','855 true negatives'),t('特异度 90%','Specificity 90%')])
 b+=txt(35,367,t('警报精确率 40/135 = 29.63%','Alert precision 40/135 = 29.63%'),20)+txt(35,399,t('无警报后的缺陷比例 10/865 = 1.16%','Residual defect rate given no alarm 10/865 = 1.16%'),20)
 (p/f'F67-03.{lang}.svg').write_text(svg(t('基准率决定警报的解释','Base rates determine how alarms are interpreted'),t('1,000 项固定教学变更；目标缺陷率 5%。','1,000 fixed teaching changes; target-defect prevalence 5%.'),b))
