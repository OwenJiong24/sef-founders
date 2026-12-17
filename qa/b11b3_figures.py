from pathlib import Path
from xml.sax.saxutils import escape
p=Path(__file__).resolve().parents[1]/'assets'
for lang in ('zh','en'):
 z=lang=='zh'
 def t(a,b):return a if z else b
 def tx(x,y,s,size=20,anchor='start',color='#173642'):return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}">{escape(str(s))}</text>'
 def rect(x,y,w,h,c):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{c}"/>'
 def line(x,y,x2,y2,c='#71888e',w=2):return f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"/>'
 def svg(i,title,body):
  (p/f'F58-{i:02d}.{lang}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="440" viewBox="0 0 1000 440" role="img"><title>{escape(title)}</title><rect width="1000" height="440" rx="12" fill="#f5faf8"/><g font-family="Noto Sans CJK SC, sans-serif">{tx(35,43,title,26)}{body}</g></svg>')
 body=tx(35,78,t('每个维度需要独立证据，最后才评估条件现金流。','Each dimension requires evidence before estimating conditional cash flow.'),18)
 items=[(t('权利与控制','Rights & control'),t('合同 · 账户','Contracts · accounts')),(t('重复运行','Repeatable run'),t('版本 · 配置','Version · config')),(t('可维护性','Maintainability'),t('变更 · 回归','Change · tests')),(t('连续性','Continuity'),t('恢复 · 义务','Recovery · duties'))]
 for j,(a,b) in enumerate(items):
  x=35+(j%2)*300;y=120+(j//2)*115;body+=rect(x,y,280,95,'#e0eeeb')+tx(x+15,y+35,a,21)+tx(x+15,y+67,b,18)
 body+=line(615,220,675,220,'#087e83',3)+tx(648,213,'→',24,'middle')+rect(685,152,280,145,'#c8e4df')+tx(700,188,t('商业增量','Commercial increment'),22)+tx(700,225,t('收入 · 成本 · 选择','Revenue · cost · options'),17)+tx(700,262,t('条件预测','Conditional forecast'),18)+tx(35,398,t('权利或安全约束未满足时，价格下降不自动使交易可行。','A lower price cannot by itself cure unmet rights or safety constraints.'),18)
 svg(1,t('技术资源转化为经营价值','From technology resources to business value'),body)
 body=tx(35,78,t('价格前净现值（千美元）；三年，折现率10%','NPV before price ($000); three years, 10% discount rate'),18)
 x0=275
 for j,(label,value) in enumerate([(t('A 可接管','A transferable'),158.948),(t('B 需整改','B remediation'),62.585),(t('B 额外延期','B further delay'),26.221)]):
  y=125+j*77;body+=tx(35,y+28,label,20)+rect(x0,y,value*3.5,46,'#087e83' if j==0 else '#b66a32')+tx(x0+value*3.5+12,y+29,f'{value:.1f}',20)
 body+=line(x0+350,110,x0+350,350,'#173642',2)+tx(x0+350,373,t('共同价格 100','Common price 100'),17,'middle')+tx(35,410,t('差额 A−B ≈ 96.4 千美元；教学参数，不是市场估值。','A−B ≈ $96.4k; teaching assumptions, not a market valuation.'),18)
 svg(2,t('接管成本和延期改变条件价值','Takeover cost and delay change conditional value'),body)
 body=tx(35,80,t('从清单到业务验收；任何必要门禁失败均停止。','From inventory to acceptance; stop at any failed required gate.'),18)
 for j,(a,b) in enumerate([(t('文件存在','Files present'),t('清单与范围','Inventory & scope')),(t('权利确认','Rights confirmed'),t('合同与许可','Agreements')),(t('摘要匹配','Digests match'),t('可信清单','Trusted manifest')),(t('独立执行','Independent run'),t('独立业务预期','Business expectation'))]):
  x=35+j*235;body+=rect(x,125,215,112,'#e0eeeb')+tx(x+12,162,a,19)+tx(x+12,200,b,16)+line(x+108,238,x+108,287,'#b66a32',2)+tx(x+108,307,t('失败 → 拒绝','Fail → reject'),17,'middle')
  if j<3:body+=tx(x+225,185,'→',22,'middle')
 body+=rect(35,340,930,65,'#c8e4df')+tx(55,378,t('全部通过：仅对所验证范围成立；生产及法律审查另需证据。','All pass: only within tested scope; production and legal review require further evidence.'),18)
 svg(3,t('技术交接验收门禁','Technical handover acceptance gates'),body)
