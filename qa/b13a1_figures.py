from pathlib import Path
from xml.sax.saxutils import escape
from io import BytesIO
import cairosvg
from PIL import Image
p=Path(__file__).resolve().parents[1]
for l in ('zh','en'):
 z=l=='zh'
 def t(x,y,s,n=18,c='#173642'):return f'<text x="{x}" y="{y}" font-size="{n}" fill="{c}">{escape(s)}</text>'
 def box(x,y,w,h,c):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{c}"/>'
 def base(a,b):return f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="430" viewBox="0 0 1000 430" role="img"><title>{escape(a)}</title><rect width="1000" height="430" rx="12" fill="#f5faf8"/><g font-family="Noto Sans CJK SC, sans-serif">'+t(30,42,a,26)+t(30,79,b,17)
 def save(i,s):(p/'assets'/f'F64-{i:02}.{l}.svg').write_text(s+'</g></svg>')
 s=base('职责链：权威规则与执行权分离' if z else 'Responsibility chain: policy and execution','角色合同约束真实身份、资源、环境与交付证据。' if z else 'Role contracts constrain identities, resources, environments and evidence.')
 labels=[('业务裁定','政策版本'),('技术协调','方案与依赖'),('实施','候选修订'),('独立验证','绑定证据'),('发布服务','重验授权')] if z else [('Owner','Policy version'),('Coordinator','Plan / dependencies'),('Implementer','Candidate revision'),('Verifier','Bound evidence'),('Release service','Recheck authority')]
 for i,(a,b) in enumerate(labels):
  x=25+i*195;s+=box(x,137,175,98,'#d9ece8' if i!=2 else '#fae7d5')+t(x+10,173,a,19)+t(x+10,207,b,15)
  if i<4:s+=t(x+176,189,'→',20)
 s+=box(25,263,460,96,'#e2edf5')+t(42,294,'人类授权：高风险候选 / 范围 / 有效期' if z else 'Human approval: candidate, scope, expiry',18)+t(42,330,'未裁定、越权或证据不足：升级' if z else 'Unknown, out of scope or unproven: escalate',16)
 s+=box(510,263,465,96,'#d9ece8')+t(527,294,'执行门禁：拒绝旧版本与自审' if z else 'Execution gate: reject stale and self-review',18)+t(527,330,'批准不赋予实施席发布凭证' if z else 'Approval grants no release credential to builder',16)
 s+=t(25,403,'不同身份不等于统计独立；仍须检查共同错误。' if z else 'Separate identities do not imply statistical independence.',17);save(1,s)
 s=base('按风险配置审查与授权' if z else 'Allocate review and authority by risk','教学分层：按实际副作用和环境裁定，而非按任务名称。' if z else 'Teaching tiers depend on actual effects and environment, not task labels.')
 rows=[('T1','隔离、可逆','预授权 + 自动检查','抽样核验'),('T2','常规用户变更','独立验收 + 回滚','受控发布'),('T3','资金 / 权限 / 严重风险','独立证据 + 专业复核','明确人类授权')] if z else [('T1','Isolated / reversible','Preauthorization + tests','Sample checks'),('T2','Routine user change','Independent acceptance + rollback','Controlled release'),('T3','Funds / access / severe risk','Independent proof + specialist','Explicit human approval')]
 for i,(a,b,c,d) in enumerate(rows):
  y=125+85*i;s+=box(30,y,940,68,['#e2edf5','#d9ece8','#fae7d5'][i])+t(48,y+42,a,22)+t(115,y+40,b,17)+t(413,y+40,c,17)+t(761,y+40,d,16)
 s+=t(30,404,'越界一律重新裁定；禁止以模型置信度豁免强制门禁。' if z else 'Escalate scope changes; model confidence cannot waive mandatory gates.',17);save(2,s)
 s=base('双资源约束：任务数与价值' if z else 'Two constraints: item count versus value','12小时独立验收 + 2小时人类裁定；合成教学参数。' if z else '12 verification hours + 2 human decision hours; synthetic parameters.')
 s+=t(230,128,'任务数（0–30）' if z else 'Items (0–30)',19)+t(650,128,'价值（0–70）' if z else 'Value (0–70)',19)
 for i,(label,count,val) in enumerate([('低风险优先' if z else 'Low risk first',25,54),('价值最大组合' if z else 'Max value',22,62)]):
  y=162+i*94;s+=t(30,y+29,label,18)+box(230,y,300,36,'#e0e9e9')+box(230,y,count*10,36,'#7398ae')+t(240+count*10,y+25,str(count),18)+box(650,y,280,36,'#e0e9e9')+box(650,y,val*4,36,'#397d79')+t(660+val*4,y+25,str(val),18)
 s+=t(30,353,'最大价值组合：T1=14，T2=6，T3=2；25项方案价值较低。' if z else 'Max value mix: T1=14, T2=6, T3=2; the 25-item plan delivers less value.',17)
 s+=t(30,409,'增加1小时任一资源，最优价值均为66；组合不同。' if z else 'One extra hour of either resource raises optimal value to 66, with different mixes.',16);save(3,s)
imgs=[]
for l in ('zh','en'):
 for i in range(1,4):imgs.append(Image.open(BytesIO(cairosvg.svg2png(url=str(p/'assets'/f'F64-{i:02}.{l}.svg')))).convert('RGB'))
out=Image.new('RGB',(2000,1290),'white')
for i,im in enumerate(imgs):out.paste(im,((i//3)*1000,(i%3)*430))
out.save(p/'qa/b13a1_figures_montage.png')
