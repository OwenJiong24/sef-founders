from pathlib import Path
from html import escape
p=Path(__file__).resolve().parents[1]
D='#173642';T='#087e83';O='#b77938';L='#dbe8e8'
def text(x,y,s,size=21,anchor='middle',color=D):return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}">{escape(s)}</text>'
def rect(x,y,w,h,fill=L,stroke=T):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
def line(x,y,x2,y2,color=D,arrow=False):return f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2"'+(' marker-end="url(#arr)"' if arrow else '')+'/>'
def write(n,lang,title,body):
 s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 360" width="960" height="360" role="img"><title>{escape(title)}</title><rect width="960" height="360" fill="white"/><defs><marker id="arr" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="{D}"/></marker></defs><g font-family="Noto Sans CJK SC, sans-serif">{text(480,37,title,26)}{body}</g></svg>'
 (p/'assets'/f'F51-{n:02d}.{lang}.svg').write_text(s)
for lang in ['zh','en']:
 z=lang=='zh'; tr=lambda a,b:a if z else b
 title=tr('同一批请求，三种不同的业务证据','One request population, three observations')
 b=''
 for x,h,v,desc in [(35,tr('HTTP 受理','HTTP acceptance'),'1000 / 1000',tr('接受成功','Accepted')),(345,tr('实际业务终态','Business outcome'),'995 / 1000',tr('完成正确','Correct outcome')),(655,tr('新版本业务终态','New release outcome'),'5 / 10',tr('完成正确','Correct outcome'))]:
  b+=rect(x,78,270,165)+text(x+135,115,h,20)+text(x+135,173,v,31,color=O if x==655 else T)+text(x+135,215,desc,18)
 b+=text(480,282,tr('总体业务错误率 0.5%；新版本 50%；HTTP 错误率 0%','Overall business error 0.5%; new release 50%; HTTP error 0%'),21)+text(480,326,tr('合成示例：明确分子、分母、版本和业务语义','Synthetic example: define numerator, denominator, release and semantics'),17)
 write(1,lang,title,b)
 title=tr('跨度的时间并集与根跨度','Span union and root duration');b=''
 X=lambda ms:200+ms/1800*690
 for ms in [0,300,600,900,1200,1500,1800]:b+=line(X(ms),78,X(ms),267,'#d3dddd')+text(X(ms),289,str(ms),15)
 for y,a,c,label in [(85,0,1800,tr('根跨度','Root')),(147,100,1600,tr('支付等待','Payment wait')),(209,200,350,tr('数据库','Database'))]:
  b+=text(177,y+26,label,18,'end')+rect(X(a),y,X(c)-X(a),36,'#e5efef' if y==85 else '#c5e1e1',T)
 b+=text(480,325,tr('求和1650ms；并集1500ms；根跨度未覆盖300ms','Sum 1650 ms; union 1500 ms; uncovered root 300 ms'),21)
 write(2,lang,title,b)
 title=tr('告警判定：独立心跳与双窗口','Alert decision: heartbeat and dual windows');b=''
 nodes=[(30,82,260,72,tr('心跳与观测数据存在？','Heartbeat and data?'),tr('检查观测是否可信','Check data availability')),(350,82,260,72,tr('长短窗口有请求？','Traffic in both windows?'),tr('分母不能为零','Nonzero denominators')),(670,82,260,72,tr('两个窗口超阈值？','Both above threshold?'),tr('持续的预算消耗','Ongoing budget burn')),(30,224,260,72,tr('未知：排查采集','UNKNOWN: investigate'),tr('不是零错误','Not zero errors')),(350,224,260,72,tr('无流量：独立探测','NO TRAFFIC: probe'),tr('不判定健康','Health undetermined')),(670,224,260,72,tr('呼叫或不呼叫','PAGE or NO PAGE'),tr('记录行动与恢复','Record action and recovery'))]
 for x,y,w,h,a,c in nodes:b+=rect(x,y,w,h,'#fff6e9' if y==224 and x<670 else L,O if y==224 and x<670 else T)+text(x+w/2,y+29,a,19)+text(x+w/2,y+53,c,16)
 for x in [290,610]:b+=line(x,118,x+60,118,arrow=True)+text(x+30,103,tr('是','Yes'),15)
 for x in [160,480,800]:b+=line(x,154,x,224,arrow=True)
 b+=text(170,196,tr('否','No'),16,'start')+text(490,196,tr('否','No'),16,'start')+text(810,196,tr('判定','Decide'),16,'start')+text(480,338,tr('无告警不等于业务正确；独立验证资金效果','No page does not prove business correctness; verify financial effects'),17)
 write(3,lang,title,b)
