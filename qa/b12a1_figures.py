from pathlib import Path
from xml.sax.saxutils import escape
p=Path(__file__).resolve().parents[1]/'assets'
for lang in ('zh','en'):
 z=lang=='zh'
 def t(a,b):return a if z else b
 def tx(x,y,s,size=20,anchor='start',color='#173642'):return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}">{escape(str(s))}</text>'
 def rect(x,y,w,h,c):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{c}"/>'
 def svg(i,title,body):
  (p/f'F59-{i:02d}.{lang}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="440" viewBox="0 0 1000 440" role="img"><title>{escape(title)}</title><rect width="1000" height="440" rx="12" fill="#f5faf8"/><g font-family="Noto Sans CJK SC, sans-serif">{tx(35,43,title,26)}{body}</g></svg>')
 body=tx(35,78,t('模型分数与独立的业务资格属于不同的证据。','Model scores and business eligibility are different evidence.'),18)
 body+=rect(35,125,240,190,'#e0eeeb')+tx(55,160,t('输入材料','Input material'),22)+tx(55,205,t('政策与订单','Policy and order'),18)+tx(55,242,t('分词 → 模型','Tokenizer → model'),18)+tx(55,280,t('输出分数 2, 1, 0','Logits 2, 1, 0'),18)+tx(295,220,'→',28,'middle')
 for j,(label,v) in enumerate([(t('允许','Approve'),.665241),(t('拒绝','Reject'),.244728),(t('待查','Investigate'),.090031)]):
  y=126+j*65;body+=tx(320,y+25,label,17)+rect(435,y,v*290,38,'#b66a32' if j==0 else '#087e83')+tx(440+v*290,y+25,f'{v:.3f}',17)
 body+=tx(680,220,'→',28,'middle')+rect(700,125,265,190,'#c8e4df')+tx(718,160,t('独立业务核验','Independent check'),21)+tx(718,205,t('订单与政策版本','Order & policy version'),17)+tx(718,243,t('权限与真实状态','Authority & actual state'),17)+tx(718,280,t('缺证据 → 待查','Missing evidence → hold'),17)
 body+=tx(35,395,t('示意：最高生成概率并不表示最高事实正确率。','Illustration: the highest generation probability does not establish factual accuracy.'),18)
 svg(1,t('从条件生成到业务判定','From conditional generation to business decision'),body)
 body=tx(35,78,t('32层 · 8 KV头 · 每头128维 · 每元素2字节；不含额外开销','32 layers · 8 KV heads · 128 dimensions · 2 bytes; excludes overhead'),18)
 for j,(n,a,b) in enumerate([('8,192',1,4),('32,768',4,16),('131,072',16,64)]):
  y=128+j*78;body+=tx(35,y+25,n,19)+rect(175,y,a*10,22,'#087e83')+tx(180+a*10,y+18,str(a),15)+rect(175,y+28,b*10,22,'#a9cfca')+tx(180+b*10,y+46,str(b),15)
 body+=rect(35,382,25,17,'#087e83')+tx(70,396,t('单序列（GiB）','One sequence (GiB)'),17)+rect(340,382,25,17,'#a9cfca')+tx(375,396,t('四条独立序列（GiB）','Four independent sequences (GiB)'),17)
 svg(2,t('KV缓存有效载荷随长度增长','KV cache payload grows with sequence length'),body)
 body=tx(35,78,t('五项合成验收：四项普通任务、一项强制金额门禁。','Five synthetic tasks: four ordinary tasks and one mandatory amount gate.'),18)
 for j,(name,results) in enumerate([('A',[1,1,1,1,0]),('B',[1,1,0,0,1])]):
  y=145+j*95;body+=tx(35,y+39,name,26)
  for k,v in enumerate(results):
   x=130+k*120;body+=rect(x,y,95,62,'#c8e4df' if v else '#f2d8c5')+tx(x+47,y+38,t('通过','Pass') if v else t('失败','Fail'),18,'middle')
  body+=tx(770,y+38,f'{sum(results)}/5',22)+tx(840,y+38,t('拒绝','Reject') if not results[-1] else t('门禁通过','Gate pass'),17)
 body+=tx(130,127,t('普通1','Normal 1'),15)+tx(250,127,t('普通2','Normal 2'),15)+tx(370,127,t('普通3','Normal 3'),15)+tx(490,127,t('普通4','Normal 4'),15)+tx(610,127,t('金额门禁','Amount gate'),15)
 body+=tx(35,397,t('B仍需满足普通功能最低标准。合成结果不代表真实模型排名。','B still needs a minimum ordinary-task standard. Synthetic results do not rank real models.'),18)
 svg(3,t('平均分无法替代强制门禁','Average scores cannot replace mandatory gates'),body)
