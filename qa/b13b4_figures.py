from pathlib import Path
from html import escape
p=Path(__file__).resolve().parents[1]/'assets'
for lang in ('zh','en'):
    z=lang=='zh'
    def t(a,b):return a if z else b
    def text(x,y,s,size=18):return f'<text x="{x}" y="{y}" font-size="{size}" fill="#173642">{escape(str(s))}</text>'
    def rect(x,y,w,h,color='#d9ece8'):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{color}"/>'
    def line(x,y,x2,y2,arrow=False):return f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="#67858b" stroke-width="2.5"'+(' marker-end="url(#arr)"' if arrow else '')+'/>'
    def start(title,subtitle):return f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="430" viewBox="0 0 1000 430" role="img"><title>{escape(title)}</title><rect width="1000" height="430" rx="12" fill="#f5faf8"/><defs><marker id="arr" markerWidth="9" markerHeight="9" refX="8" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#67858b"/></marker></defs><g font-family="Noto Sans CJK SC, sans-serif">'+text(30,42,title,26)+text(30,76,subtitle,17)
    def save(n,s): (p/f'F69-{n:02d}.{lang}.svg').write_text(s+'</g></svg>')
    s=start(t('从活动到经营结果','From activity to business outcomes'),t('各层有不同计量单位；转化需要独立证据。','Each layer has its own unit; conversion needs separate evidence.'))
    boxes=[(t('活动','Activity'),t('模型调用、提交','Calls, commits'),t('次数','Events')),(t('可用工件','Usable artifacts'),t('检查通过的改动','Checked changes'),t('工件数','Artifacts')),(t('交付','Delivery'),t('部署并验收','Deployed, accepted'),t('验收单元','Accepted units')),(t('经营结果','Business outcome'),t('时间、成功率、风险','Time, success, risk'),t('业务量纲','Business units'))]
    for i,(title,sub,unit) in enumerate(boxes):
        x=25+i*250;s+=rect(x,135,200,120,'#e2edf5' if i==3 else '#d9ece8')+text(x+12,169,title,20)+text(x+12,199,sub,16)+text(x+12,233,unit,16)
        if i<3:s+=line(x+200,195,x+246,195,True)
    s+=rect(75,300,850,82,'#f4e6d3')+text(95,333,t('交付数增加并不自动提高经营价值','Higher delivery counts do not guarantee higher business value'),21)+text(95,361,t('核对曝光、质量、需求及成本；保留未完成事项。','Check exposure, quality, demand and cost; retain unfinished work.'),17);save(1,s)
    s=start(t('约束迁移与在制品','Constraint migration and work in progress'),t('同质任务、充足需求、无返工；每天可顺序交接。','Homogeneous tasks, enough demand, no rework; same-day handoff.'))
    for i,(name,c) in enumerate(zip([t('生成','Generate'),t('评审','Review'),t('集成','Integrate'),t('发布','Release')],[40,10,8,5])):
        x=40+i*245;s+=rect(x,105,190,70,'#f4e6d3' if c==5 else '#d9ece8')+text(x+12,133,name,19)+text(x+12,158,t(f'{c} 项/日',f'{c} items/day'),17)
        if i<3:s+=line(x+190,140,x+240,140,True)
    for i,(name,done,wip) in enumerate([(t('基线：接受40/日','Baseline: admit 40/day'),50,350),(t('生成80并接受80/日','Generate and admit 80/day'),50,750),(t('限制接受5/日','Limit admissions to 5/day'),50,0),(t('发布9、集成12','Release 9, integrate 12'),90,310)]):
        y=215+i*43;s+=text(35,y+17,name,17)+rect(360,y,done*.63,22,'#669d99')+rect(360+done*.63,y,wip*.63,22,'#d69d68') if wip else text(35,y+17,name,17)+rect(360,y,done*.63,22,'#669d99');s+=text(885,y+17,f'{done} / {wip}',16)
    s+=text(35,413,t('十日总计：青色 = 完成；橙色 = 未完成。右侧为完成 / 未完成。','Ten-day totals: teal = completed; orange = unfinished. Right: completed / unfinished.'),15);save(2,s)
    s=start(t('决策带宽：负荷与容量','Decision bandwidth: workload and capacity'),t('每日120分钟容量；风险工作不能只因排队而降级。','120 minutes/day available; queues do not justify lowering risk tiers.'))
    for i,(name,high,low) in enumerate([(t('原始负荷','Original workload'),100,80),(t('授权8项后','After delegating 8'),100,16)]):
        y=155+i*98;s+=text(35,y+29,name,19)+rect(265,y,high*3.3,40,'#669d99')+rect(265+high*3.3,y,low*3.3,40,'#d69d68')+text(270+(high+low)*3.3 if i==0 else 535,y+27 if i==0 else y+64,f'{high+low} min',17)
    x=265+120*3.3;s+=line(x,111,x,310)+text(x-42,103,t('容量120','Cap 120'),18)+text(265,341,t('高风险100分钟；低风险80 → 16分钟。','High-risk: 100 min; low-risk: 80 → 16 min.'),18)+text(35,398,t('理论节约64分钟；仅余4分钟，未计抽检、维护和波动。','Theoretical saving: 64 min; only 4 min spare before sampling, maintenance and variation.'),17);save(3,s)
