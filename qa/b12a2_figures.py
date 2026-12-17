from pathlib import Path
from xml.sax.saxutils import escape
p=Path(__file__).resolve().parents[1]/'assets'
for lang in ('zh','en'):
 z=lang=='zh'
 def t(a,b):return a if z else b
 def tx(x,y,s,size=20,anchor='start',color='#173642'):return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}">{escape(str(s))}</text>'
 def rect(x,y,w,h,c):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{c}"/>'
 def svg(i,title,body):
  (p/f'F60-{i:02d}.{lang}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="440" viewBox="0 0 1000 440" role="img"><title>{escape(title)}</title><rect width="1000" height="440" rx="12" fill="#f5faf8"/><g font-family="Noto Sans CJK SC, sans-serif">{tx(35,43,title,26)}{body}</g></svg>')
 body=tx(35,81,t('订单政策：旧订单7天，新订单14天','Order policy: 7 days for old orders, 14 for new.'),19)
 for j,(title,lines) in enumerate([(t('业务合同','Business contract'),[t('历史承诺','Historical promise'),t('范围与限制','Scope and constraints')]),(t('仓库调查','Repository inquiry'),[t('Web与后台入口','Web and job paths'),t('政策版本','Policy version')]),(t('候选补丁','Candidate patch'),[t('实际差异','Actual diff'),t('绑定提交号','Bound to commit')]),(t('独立验收','Independent tests'),[t('旧、新 × 两入口','Old/new × two paths'),t('通过才可评审','Pass before review')])]):
  x=35+j*240;body+=rect(x,135,210,160,'#c8e4df' if j==3 else '#e0eeeb')+tx(x+15,170,title,20)+tx(x+15,215,lines[0],16)+tx(x+15,253,lines[1],16)
  if j<3:body+=tx(x+225,220,'→',25,'middle')
 body+=tx(35,386,t('工具执行与发布是不同事件；候选生成不自动授权写入。','Tool execution and release are separate events; generation does not authorize writes.'),18)
 svg(1,t('编码工作中的证据链','Evidence chain in coding work'),body)
 body=tx(35,80,t('已标注的必需集合：4个文件。实际调查中完整集合可能未知。','Labeled required set: 4 files. The full set may be unknown in a real investigation.'),18)
 for j,(label,vals) in enumerate([(t('返回5个，命中2个','5 returned, 2 relevant'),(.4,.5)),(t('返回8个，命中4个','8 returned, 4 relevant'),(.5,1))]):
  y=130+j*105;body+=tx(35,y+18,label,18)
  for k,(name,v) in enumerate(zip([t('查准率','Precision'),t('查全率','Recall')],vals)):
   yy=y+k*35;body+=tx(290,yy+19,name,16)+rect(400,yy,480*v,25,'#087e83' if k==0 else '#a9cfca')+tx(407+480*v,yy+19,f'{v:.0%}',16)
 body+=tx(35,395,t('额外候选增加阅读成本；遗漏高风险路径可能产生更高损失。','More candidates cost review time; missing a high-risk path can cost much more.'),18)
 svg(2,t('检索范围与命中质量','Retrieval scope and relevance'),body)
 body=tx(35,80,t('候选生成$2，审查$3；流程B额外投入$8补齐上下文。','Generation $2, review $3; workflow B spends an extra $8 on context.'),18)
 for j,(name,n,a,c,v) in enumerate([('A',10,4,50,12.5),('B',6,5,38,7.6)]):
  y=145+j*105;body+=tx(35,y+29,name,25)+tx(90,y+18,t(f'{n}个候选 / {a}项验收',f'{n} candidates / {a} accepted'),18)+tx(90,y+49,t(f'总成本 ${c}',f'Total cost ${c}'),17)+rect(430,y,v*32,55,'#087e83')+tx(440+v*32,y+35,f'${v:.2f}',20)
 body+=tx(35,395,t('假设验收标准和任务难度相同；合成数据，不是模型生产率实测。','Assumes equal standards and difficulty; synthetic data, not a model productivity benchmark.'),17)
 svg(3,t('每项验收的成本','Cost per accepted task'),body)
