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
 s=begin('F43-01 · '+L('退款流程的信任边界','Trust boundaries in a refund flow'))
 s+=box(20,130,165,90,[L('浏览器 / AI','Browser / AI'),L('待验证提议','Untrusted proposal')],True)
 s+=box(250,130,190,90,[L('业务服务','Business service'),L('资源授权','Resource authorization')])
 s+=box(250,60,190,55,[L('身份服务','Identity service')])
 s+=box(525,130,180,90,[L('账本','Ledger'),L('金额约束','Amount constraints')])
 s+=box(770,130,170,90,[L('支付渠道','Payment provider'),L('外部资金效果','External effect')])
 for a in [(185,175,250,175),(345,115,345,130),(440,175,525,175),(705,175,770,175)]:s+=arr(*a)
 for x in (216,737):s+=f'<path d="M{x} 55V260" stroke="#bb793b" stroke-width="2" stroke-dasharray="6 5"/>'
 s+=txt(216,282,L('来源验证','Origin check'),14)+txt(737,48,L('外部边界','External boundary'),14)
 s+=box(280,304,400,57,[L('独立对账：账本与渠道效果','Independent reconciliation: ledger vs provider')]);s+=arr(615,220,615,304);s+=arr(850,220,680,332)
 save(43,1,lang,s)
 s=begin('F43-02 · '+L('威胁建模的可验证闭环','A verifiable threat-modeling loop'))
 for i,lines in enumerate([[L('资产与范围','Assets & scope'),L('数据流、版本','Flows, version')],[L('威胁情景','Threat scenario'),L('路径、后果','Path, consequence')],[L('控制与主张','Control & claim'),L('主体、资源、动作','Principal, resource, action')],[L('独立证据','Independent evidence'),L('允许、拒绝、效果','Allow, deny, effect')]]):
  x=22+i*237;s+=box(x,105,210,110,lines,i==1)
  if i<3:s+=arr(x+210,160,x+237,160)
 s+=box(220,270,520,75,[L('记录剩余风险；变化时更新范围及证据','Record residual risk; update scope and evidence on change')],True)
 s+=arr(840,215,740,300);s+=arr(220,300,126,215)
 save(43,2,lang,s)
 s=begin('F43-03 · '+L('共同原因改变联合失效概率','Common causes change joint failure probability'))
 for i,(name,v) in enumerate([(L('单层 A','Single A'),10),(L('独立 A + B','Independent A + B'),0.5),(L('2% 共同原因','2% common cause'),2.49),(L('共享错误策略','Shared faulty policy'),10)]):
  y=90+i*57;s+=txt(245,y+18,name,15,'end');s+=f'<rect x="260" y="{y}" width="{v*55}" height="28" rx="4" fill="'+('#bb793b' if i>=2 else '#448480')+'"/>';s+=txt(270+v*55,y+19,f'{v:g}%',16,'start',True)
 s+=txt(480,350,L('假设：任一有效控制可阻止损害；概率为教学参数。','Assumption: either effective control stops harm; probabilities are synthetic.'),15)
 save(43,3,lang,s)
