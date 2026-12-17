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
 def line(x,y,x2,y2,c='#67858b',w=2,arrow=False):return f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"'+(' marker-end="url(#arrow)"' if arrow else '')+'/>'
 def base(a,b):return f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="430" viewBox="0 0 1000 430" role="img"><title>{escape(a)}</title><defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto"><path d="M0 0 L7 3 L0 6 Z" fill="#67858b"/></marker></defs><rect width="1000" height="430" rx="12" fill="#f5faf8"/><g font-family="Noto Sans CJK SC, sans-serif">'+t(30,42,a,26)+t(30,79,b,17)
 def save(i,s):(p/'assets'/f'F66-{i:02}.{l}.svg').write_text(s+'</g></svg>')
 s=base('任务依赖与临界路径' if z else 'Dependencies and critical path','固定工期、资源充足且无返工的教学模型。' if z else 'Teaching model: fixed duration, sufficient capacity, no rework.')
 for x,y,a,b,col in [(40,187,'A · 规格' if z else 'A · Specify','2 h · EF 2','#d9ece8'),(380,110,'B · 实现' if z else 'B · Build','3 h · EF 5','#d9ece8'),(380,265,'C · 测试设计' if z else 'C · Test design','2 h · EF 4','#e2edf5'),(740,187,'D · 集成' if z else 'D · Integrate','1 h · EF 6','#d9ece8')]:
  s+=box(x,y,220,75,col)+t(x+15,y+28,a,20)+t(x+15,y+57,b,18)
 for x,y,xx,yy in [(260,224,380,148),(260,224,380,302),(600,148,740,224),(600,302,740,224)]:s+=line(x,y,xx,yy,arrow=True)
 s+=t(30,385,'临界 A→B→D：6 h；串行：8 h；C浮动1 h。' if z else 'Critical A→B→D: 6 h; serial: 8 h; C has 1 h float.',18)+t(30,410,'EF = 最早完成时间；稀缺资源会延长工期。' if z else 'EF = earliest finish; scarce resources can extend duration.',16);save(1,s)
 s=base('工作区隔离不等于资源隔离' if z else 'Workspace isolation is not resource isolation','每个席位使用独立目录；共享资产需要独立的访问与变更协议。' if z else 'Separate directories; govern shared assets through access and change protocols.')
 for x,a,b in [(40,'席位 A / 工作区 A' if z else 'Seat A / worktree A','discount.txt'),(530,'席位 B / 工作区 B' if z else 'Seat B / worktree B','shipping.txt')]:s+=box(x,110,430,75,'#d9ece8')+t(x+16,140,a,20)+t(x+16,169,b,17)
 s+=line(255,185,255,220,arrow=True)+line(745,185,745,220,arrow=True)+box(40,220,920,74,'#e2edf5')+t(55,249,'共享：Git对象、引用、权威接口与政策版本' if z else 'Shared: Git objects, refs, authoritative interface and policy versions',20)+t(55,276,'版本身份 + 所有者 + 变更协议' if z else 'Version identity + owner + change protocol',17)
 s+=box(40,311,920,67,'#fae7d5')+t(55,340,'外部：数据库、缓存、端口、密钥 → 另行隔离与授权' if z else 'External: databases, caches, ports, credentials → separate access controls',18)+t(55,365,'Git worktree 不是安全沙箱。' if z else 'Git worktree is not a security sandbox.',16)+t(40,410,'组合候选由集成者构建，按共同约束验收。' if z else 'Integrator builds the combination; verify shared invariants.',17);save(2,s)
 s=base('单独通过，组合超额' if z else 'Separate passes, combined budget failure','教学标本：每单补贴上限800分；独立分支及组合实际执行。' if z else 'Teaching fixture: 800-cent cap; actual branch and combination checks.')
 x0=210;scale=.70
 for idx,(a,v,discount,shipping) in enumerate([('基线' if z else 'Baseline',500,300,200),('A',700,500,200),('B',700,300,400),('A+B',900,500,400),('修订 A+B' if z else 'Revised A+B',800,500,300)]):
  y=115+idx*54;s+=t(32,y+23,a,18)+box(x0,y,discount*scale,32,'#397d79')+box(x0+discount*scale,y,shipping*scale,32,'#7398ae')+t(x0+v*scale+10,y+23,str(v),18,'#a64b27' if v>800 else '#173642')
 s+=line(x0+800*scale,105,x0+800*scale,368,'#b77938',3)+t(x0+800*scale-12,100,'800',16,'#a64b27')+box(40,389,18,15,'#397d79')+t(65,403,'折扣' if z else 'Discount',16)+box(220,389,18,15,'#7398ae')+t(245,403,'运费' if z else 'Shipping',16)+t(450,403,'900 → 拒绝；800 → 通过' if z else '900 → reject; 800 → pass',18);save(3,s)
m=Image.new('RGB',(1000,645),'white')
for i in range(1,4):
 for j,l in enumerate(('zh','en')):
  im=Image.open(BytesIO(cairosvg.svg2png(url=str(p/'assets'/f'F66-{i:02}.{l}.svg'),output_width=500,output_height=215))).convert('RGB');m.paste(im,(j*500,(i-1)*215))
m.save(p/'qa/b13b1_figures_montage.png')
