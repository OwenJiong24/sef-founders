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
 s=begin('F44-01 · '+L('权限决策的四个输入','Four inputs to authorization'))
 for x,a,b,c,d in [(25,'主体','Principal','可信身份','Trusted identity'),(260,'动作','Action','读取 / 导出','Read / export'),(495,'资源','Resource','订单及租户','Order and tenant'),(730,'上下文','Context','状态 / 时间','State / time')]:
  s+=box(x,75,205,78,[L(a,b),L(c,d)]);s+=arr(x+102,153,480,215)
 s+=box(315,215,330,66,[L('当前业务授权','Current business authorization')]);s+=arr(480,281,480,310)
 s+=box(315,310,330,58,[L('允许指定效果 / 默认拒绝','Permit scoped effect / deny by default')]);save(44,1,lang,s)
 s=begin('F44-02 · '+L('凭证与授权的两道检查','Two distinct checks'))
 s+=box(25,140,190,90,[L('请求凭证','Request credential'),L('身份 / 令牌','Identity / token')])
 s+=box(280,140,180,90,[L('验证凭证','Validate credential'),L('发行者 / 时效','Issuer / validity')])
 s+=box(525,140,190,90,[L('资源授权','Resource policy'),L('成员 / 归属 / 动作','Membership / scope')])
 s+=box(780,140,155,90,[L('允许效果','Permitted effect')]);
 for a in [(215,185,280,185),(460,185,525,185),(715,185,780,185)]:s+=arr(*a)
 s+=box(290,290,415,65,[L('任一检查失败：不执行敏感效果','Either check fails: no sensitive effect')],True)
 s+=arr(370,230,370,290);s+=arr(620,230,620,290);save(44,2,lang,s)
 s=begin('F44-03 · '+L('异步任务的权限时间边界','Authorization across an asynchronous job'))
 for x,a,b,c,d in [(45,'提交','Submit','检查任务范围','Check job scope'),(365,'执行','Execute','重查当前成员','Recheck membership'),(685,'交付','Deliver','重查下载权','Recheck download right')]:s+=box(x,105,230,96,[L(a,b),L(c,d)])
 s+=arr(275,153,365,153);s+=arr(595,153,685,153)
 s+=box(330,270,300,80,[L('撤销：旧许可不延续','Revocation: recheck old grants'),L('已完成效果需另行处置','Completed effects need remediation')],True)
 s+=arr(480,270,480,201);save(44,3,lang,s)
