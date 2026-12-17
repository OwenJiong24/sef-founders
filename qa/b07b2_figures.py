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
def save(n,lang,s):(p/f'F37-{n:02d}.{lang}.svg').write_text(s+'</g></svg>')
for lang in ['zh','en']:
 z=lang=='zh'; L=lambda a,b:a if z else b
 s=begin('F37-01 · '+L('发布身份链','Release identity chain'))
 labels=[(L('源代码','Source'),L('提交ID + 依赖','Commit + inputs')),(L('构建产物','Artifact'),L('摘要 H1','Digest H1')),(L('部署实例','Runtime'),L('核对实际 H1','Observe actual H1')),(L('功能暴露','Exposure'),L('群组 + 开关','Cohort + flag'))]
 for i,l in enumerate(labels):
  x=24+i*234;s+=box(x,105,210,105,l)
  if i<3:s+=arr(x+210,157,x+232,157)
 s+=box(250,261,460,80,[L('风险：重新构建 H2','Risk: rebuilt H2'),L('必须重新建立证据关联','Re-establish evidence linkage')],True)+arr(363,210,363,259)
 save(1,lang,s)
 s=begin('F37-02 · '+L('总体失败率掩盖候选风险','Aggregate failure hides candidate risk'))
 vals=[(L('对照：90% 流量','Control: 90% traffic'),0.5),(L('灰度：10% 流量','Canary: 10% traffic'),5),(L('全站合计','Aggregate'),0.95)]
 for i,(label,v) in enumerate(vals):
  y=95+i*78;s+=txt(25,y+23,label,16,'start',True);s+=f'<rect x="310" y="{y}" width="{v*100}" height="32" rx="3" fill="'+('#bb793b' if i==1 else '#448480')+'"/>'+txt(840,y+23,f'{v:g}%',16,'start')
 s+='<path d="M410 78 V300" stroke="#a64c19" stroke-width="2" stroke-dasharray="6 4"/>'+txt(418,72,L('1% 全站阈值','1% aggregate threshold'),13,'start')
 s+=txt(24,353,L('假设故障仅限灰度组；20分钟预期额外失败：全量180，灰度18。','Assume isolated cohort; expected extra failures in 20 min: full 180, canary 18.'),15,'start')
 save(2,lang,s)
 s=begin('F37-03 · '+L('先升级读者，后启用新写入','Upgrade readers before enabling new writes'))
 labels=[(L('V1 旧版本','V1 legacy'),L('只读写 PAID','Reads/writes PAID'),L('旧数据','Old data')),(L('V2a 兼容读者','V2a compatible'),L('接受新旧；旧写入','Reads both; old writes'),L('先部署所有读者','Upgrade all readers')),(L('V2b 新写者','V2b new writer'),L('接受新旧；新写入','Reads both; new writes'),L('CAPTURED 已持久化','CAPTURED persists'))]
 for i,l in enumerate(labels):
  x=24+i*310;s+=box(x,94,288,115,l)
  if i<2:s+=arr(x+288,151,x+308,151)
 s+=box(335,266,288,75,[L('允许回退至 V2a','Rollback to V2a'),L('仍能解析新数据','Reads persisted new state')])+arr(788,210,623,287)
 s+=box(24,266,288,75,[L('禁止盲退 V1','Unsafe rollback to V1'),L('旧读者无法解析','Old reader rejects state')],True)
 save(3,lang,s)
