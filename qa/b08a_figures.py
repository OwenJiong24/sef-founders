from pathlib import Path
from html import escape as e
p=Path(__file__).resolve().parents[1]/'assets'
def begin(title):return f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="390" viewBox="0 0 960 390" role="img"><title>{e(title)}</title><defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#527b79"/></marker></defs><rect width="960" height="390" rx="12" fill="#f7faf8"/><g font-family="Noto Sans CJK SC, Arial, sans-serif">'+txt(24,34,title,20,'start',True)
def txt(x,y,t,size=15,anchor='middle',bold=False):return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="#173642"'+(' font-weight="bold"' if bold else '')+f'>{e(t)}</text>'
def box(x,y,w,h,lines,risk=False):
 s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="'+('#fff1df' if risk else '#e8f3f0')+'" stroke="'+('#bb793b' if risk else '#448480')+'" stroke-width="1.5"/>'
 for i,t in enumerate(lines):s+=txt(x+w/2,y+h/2+5+(i-(len(lines)-1)/2)*24,t,15,bold=i==0)
 return s
def arr(x,y,X,Y):return f'<path d="M{x} {y} L{X} {Y}" fill="none" stroke="#527b79" stroke-width="2" marker-end="url(#a)"/>'
def save(c,n,lang,s): (p/f'F{c}-{n:02d}.{lang}.svg').write_text(s+'</g></svg>')
for lang in ['zh','en']:
 z=lang=='zh'; L=lambda a,b:a if z else b
 s=begin('F38-01 · '+L('两类正确性证据','Two kinds of correctness evidence'))
 for i,(a,b) in enumerate([(L('真实业务目的','Business purpose'),L('承诺 / 使用条件','Commitments / use')),(L('批准的规格','Approved specification'),L('规则与边界','Rules and boundaries')),(L('实际候选','Actual candidate'),L('执行及副作用','Behavior and effects'))]):
  x=24+310*i;s+=box(x,96,288,95,[a,b])
  if i<2:s+=arr(x+288,143,x+308,143)
 s+=box(25,259,430,90,[L('确认：规格是否适用？','Validation: suitable specification?'),L('权威政策与真实使用','Authoritative policy and intended use')])+arr(170,192,170,258)
 s+=box(505,259,430,90,[L('验证：候选是否符合规格？','Verification: candidate conforms?'),L('独立预期与实际观察','Independent oracle and observation')])+arr(790,192,790,258)
 save(38,1,lang,s)
 s=begin('F38-02 · '+L('并发读取破坏退款预留上限','Concurrent checks break refund limit'))
 s+=txt(24,68,L('捕获 $100；每项请求 $60；已确认金额为0。','Captured $100; each request $60; confirmed refunds $0.'),15,'start')
 for y,n in [(95,'A'),(185,'B')]:
  s+=txt(28,y+37,n,18,'start',True)+box(75,y,240,68,[L('读到可用 $100','Read available $100'),L('检查通过','Check passes')])+arr(315,y+34,345,y+34)+box(345,y,240,68,[L('写入预留 $60','Reserve $60')])+arr(585,y+34,645,174)
 s+=box(650,125,280,100,[L('总预留 $120','Total held $120'),L('违反 $100 上限','Violates $100 limit')],True)
 s+=box(75,290,855,63,[L('原子预留：先成功 $60；后请求仅见 $40，必须拒绝。','Atomic reservation: first holds $60; next sees $40 and must reject.')])
 save(38,2,lang,s)
 s=begin('F38-03 · '+L('形式化结论的三层边界','Three boundaries of formal conclusions'))
 s+=box(25,90,285,130,[L('有限模型','Finite model'),L('两请求、固定金额','Two requests, fixed amounts'),L('搜索反例','Search for traces')])+arr(310,155,335,155)
 s+=box(335,90,285,130,[L('实现映射','Implementation mapping'),L('事务、锁、重试','Transactions, locks, retry'),L('另行核验','Verify separately')])+arr(620,155,645,155)
 s+=box(645,90,285,130,[L('实际环境','Actual environment'),L('渠道、配置、故障','Channel, config, faults'),L('另行观察','Observe separately')])
 s+=box(25,277,905,72,[L('模型无反例不能证明实现无缺陷或真实目标全部满足','No counterexample in model: code and business fitness still need evidence')],True)
 save(38,3,lang,s)
 s=begin('F39-01 · '+L('测试层级决定观察边界','Test level defines observation boundary'))
 for i,(a,b) in enumerate([(L('单元','Unit'),L('额度公式','Amount rule')),(L('API / 服务','API / service'),L('权限、参数','Authority, inputs')),(L('数据库','Database'),L('真实事务','Actual transaction')),(L('渠道替身','Channel double'),L('声明模拟','Explicit simulation'))]):
  x=25+i*230;s+=box(x,113,215,76,[a,b]);
  # Scope diagram: juxtaposition does not denote call order.
 for y,x1,x2,lab in [(222,25,240,L('单元范围','Unit scope')),(275,255,700,L('集成范围示例','Example integration scope')),(330,25,930,L('端到端旅程：入口与终态；渠道仍是替身','Journey: entry to outcome; channel still simulated'))]:
  s+=f'<path d="M{x1} {y-12}V{y}H{x2}V{y-12}" stroke="#527b79" stroke-width="2" fill="none"/>'+txt((x1+x2)/2,y+19,lab,15)
 save(39,1,lang,s)
 s=begin('F39-02 · '+L('宽松替身可能掩盖金额单位错误','Permissive doubles can hide unit errors'))
 s+=box(25,93,240,104,[L('错误适配器','Wrong adapter'),L('$60 → 60',' $60 → 60')],True)
 s+=arr(265,145,320,145)+box(320,90,285,105,[L('宽松替身','Permissive double'),L('接受任意金额','Accepts any amount'),L('返回成功','Returns success')],True)
 s+=arr(265,170,320,274)+box(320,230,285,105,[L('严格教学契约','Strict teaching contract'),L('此案例要求6000分','Requires 6000 cents'),L('拒绝60','Rejects 60')])
 s+=box(645,230,290,105,[L('真实渠道','Real provider'),L('版本契约 / 沙箱','Versioned contract / sandbox'),L('仍须另验','Requires separate evidence')])
 save(39,2,lang,s)
 s=begin('F39-03 · '+L('串行测试耗时的教学模型','Teaching model of serial suite time'))
 for i,(label,v) in enumerate([(L('原组合','Original suite'),352),(L('调整后','Revised suite'),207)]):
  y=100+100*i;s+=txt(25,y+23,label,16,'start',True)+f'<rect x="245" y="{y}" width="{v*1.55}" height="38" rx="4" fill="#448480"/>'+txt(815,y+25,f'{v} s',18,'start',True)
 s+=box(25,290,905,62,[L('每次节省145秒；仅当10项替换保留必要证据。','145 s saved per run, only if 10 replacements retain necessary evidence.')])
 save(39,3,lang,s)
