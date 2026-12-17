from pathlib import Path
from xml.sax.saxutils import escape
import cairosvg
from PIL import Image
from io import BytesIO
p=Path(__file__).resolve().parents[1]
for lang in ('zh','en'):
 z=lang=='zh'
 def svg(title,subtitle,boxes,foot):
  s=f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="400" viewBox="0 0 1000 400" role="img"><title>{escape(title)}</title><rect width="1000" height="400" rx="12" fill="#f5faf8"/><g font-family="Noto Sans CJK SC, sans-serif" fill="#173642">'
  def t(x,y,txt,size=18):return f'<text x="{x}" y="{y}" font-size="{size}">{escape(txt)}</text>'
  s+=t(30,42,title,26)+t(30,82,subtitle,18)
  for i,(head,lines,risk) in enumerate(boxes):
   x=30+240*i; s+=f'<rect x="{x}" y="120" width="220" height="170" rx="8" fill="{"#fae7d5" if risk else "#d9ece8"}"/>'+t(x+12,151,head,19)
   for j,line in enumerate(lines):s+=t(x+12,190+32*j,line,16)
   if i<3:s+=t(x+221,212,'→',19)
  s+=t(30,340,foot,17)+'</g></svg>';return s
 data=[('运行框架的职责','模型建议不是执行证据', [('任务合同',['目标 / 基线','范围 / 预算'],False),('模型',['选择候选动作','输出工具参数'],False),('Harness',['身份 / 权限校验','执行与状态记录'],False),('资源及验收',['真实副作用','独立结果核验'],False)],'执行结果反馈给下一轮；验收、超限或阻塞时停止。'),('权限的三个必要条件','任一检查失败均拒绝动作', [('用户授权',['目标与对象','批准有效期'],False),('框架策略',['工具与范围','当前预算'],False),('资源权限',['身份与租户','版本 / 状态'],False),('执行或拒绝',['三项均成立才执行','否则拒绝并记录'],True)],'临时目录与 Git worktree 不等于权限隔离。'),('外部提交后的恢复','同一稳定操作 ID：op-1', [('持久任务日志',['prepared','保存请求指纹'],False),('外部报告服务',['提交一份报告','返回前模拟中断'],False),('重新读取日志',['仍为 prepared','用相同 ID 确认'],True),('完成',['仅一份报告','本地标记 done'],False)],'若外部服务无可靠去重或查询能力，保留未知并对账。')] if z else [('Runtime responsibilities','A proposal is not execution evidence',[('Task contract',['Goal / baseline','Scope / budget'],False),('Model',['Choose an action','Return arguments'],False),('Harness',['Identity / permission','Execute and log'],False),('Resource & gate',['Actual side effects','Independent check'],False)],'Feed results into the next round; stop at acceptance, exhaustion or blockage.'),('Three necessary permission checks','Deny if any check fails',[('User authority',['Goal and object','Approval expiry'],False),('Harness policy',['Tool and scope','Remaining budget'],False),('Resource access',['Identity and tenant','Version / state'],False),('Execute or deny',['All three must hold','Otherwise deny + log'],True)],'A temporary directory or Git worktree is not permission isolation.'),('Recovery after an external commit','Same stable operation ID: op-1',[('Durable journal',['prepared','Save fingerprint'],False),('Report service',['Commit one report','Simulate interruption'],False),('Reopen journal',['Still prepared','Confirm same ID'],True),('Completion',['Only one report','Mark done locally'],False)],'Without reliable deduplication or lookup, preserve unknown state and reconcile.')]
 for i,args in enumerate(data,1): (p/'assets'/f'F61-{i:02}.{lang}.svg').write_text(svg(*args))
imgs=[]
for l in ('zh','en'):
 for i in range(1,4):
  imgs.append(Image.open(BytesIO(cairosvg.svg2png(url=str(p/'assets'/f'F61-{i:02}.{l}.svg')))).convert('RGB'))
out=Image.new('RGB',(2000,1200),'white')
for i,im in enumerate(imgs):out.paste(im,((i//3)*1000,(i%3)*400))
out.save(p/'qa/b12b1_figures_montage.png')
