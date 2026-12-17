from pathlib import Path
from xml.sax.saxutils import escape
import cairosvg
from PIL import Image
p=Path(__file__).resolve().parents[1]
# Original diagrams, not reproduced from cited material.
def draw(fid,lang,title,boxes,edges,foot):
    s=['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="410" viewBox="0 0 960 410" role="img">',f'<title>{escape(title)}</title>','<rect width="960" height="410" rx="12" fill="#f7faf8"/>','<defs><marker id="arr" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#486d70"/></marker></defs>','<g font-family="Noto Sans CJK SC, Arial, sans-serif" fill="#173642">',f'<text x="480" y="34" text-anchor="middle" font-size="22" font-weight="bold">{fid} · {escape(title)}</text>']
    for x1,y1,x2,y2 in edges:s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#486d70" stroke-width="2.2" marker-end="url(#arr)"/>')
    for x,y,w,h,lines,kind in boxes:
        fill,stroke={'normal':('#e1efeb','#448480'),'warning':('#fff2e4','#b57b3a'),'neutral':('#eff4f6','#829f9b')}[kind]
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}"/>')
        for i,line in enumerate(lines):s.append(f'<text x="{x+w/2}" y="{y+h/2+(i-(len(lines)-1)/2)*23+6}" font-size="{17 if lang=="zh" else 16}" text-anchor="middle">{escape(line)}</text>')
    for i,line in enumerate(foot):s.append(f'<text x="480" y="{365+i*22}" font-size="15" text-anchor="middle">{escape(line)}</text>')
    s.append('</g></svg>');f=p/'assets'/f'{fid}.{lang}.svg';f.write_text(''.join(s));return cairosvg.svg2png(url=str(f))
def pair(z,e):return z if lang=='zh' else e
imgs=[]
for lang in ['zh','en']:
    boxes=[(350,60,260,48,[pair('应用声明','Application manifest')],'normal'),(115,143,260,55,[pair('图片库 A','Image library A')],'normal'),(585,143,260,55,[pair('缓存库 B','Cache library B')],'normal'),(115,239,260,55,[pair('解析器 C 1.4','Parser C 1.4'),pair('通告命中','Advisory match')],'warning'),(585,239,260,55,[pair('组件 D','Component D')],'neutral')]
    edges=[(410,108,245,143),(550,108,715,143),(245,198,245,239),(715,198,715,239)]
    imgs.append(draw('F47-01',lang,pair('依赖路径与漏洞定位','Dependency paths and exposure'),boxes,edges,[pair('声明只显示 A 和 B；清单必须包含 C 与 D。','Manifest shows A and B; inventory must include C and D.'),pair('再将清单关联到实际部署的产物摘要。','Then link inventory to the deployed artifact digest.')]))
    boxes=[(34,70,260,66,[pair('锁文件 / SBOM','Lockfile / SBOM'),pair('输入与组成','Inputs and components')],'normal'),(350,70,260,66,[pair('来源陈述','Provenance'),pair('构建身份与输入','Builder and inputs')],'normal'),(666,70,260,66,[pair('测试 / 审计','Tests / audit'),pair('行为证据','Behavioral evidence')],'normal'),(350,195,260,60,[pair('制品摘要 H','Artifact digest H')],'warning'),(350,290,260,48,[pair('生产实际制品','Deployed artifact')],'neutral')]
    edges=[(164,136,400,195),(480,136,480,195),(796,136,560,195),(480,255,480,290)]
    imgs.append(draw('F47-02',lang,pair('绑定同一交付对象的证据','Evidence bound to one artifact'),boxes,edges,[pair('来源与签名需要可信身份和策略；部署时重新核对摘要。','Provenance and signatures need trusted identity and policy.'),pair('不同证据不能互相替代。','Recheck the digest at deployment; evidence types differ.')]))
    boxes=[(30,75,260,66,[pair('新通告','New advisory'),pair('或新发布','or new release')],'normal'),(350,75,260,66,[pair('关联生产资产','Correlate deployed assets'),pair('版本、路径与暴露','Version, path, exposure')],'normal'),(670,75,260,66,[pair('风险决策','Risk decision'),pair('修复、缓解或例外','Fix, mitigate or accept')],'warning'),(670,228,260,66,[pair('独立验证','Independent verification'),pair('测试及部署摘要','Test and deployed digest')],'normal'),(350,228,260,66,[pair('更新状态与清单','Update status and inventory')],'neutral'),(30,228,260,66,[pair('持续监测与复核','Monitor and reassess'),pair('例外到期','Exception expiry')],'neutral')]
    edges=[(290,108,350,108),(610,108,670,108),(800,141,800,228),(670,261,610,261),(350,261,290,261),(160,228,160,141)]
    imgs.append(draw('F47-03',lang,pair('持续风险处置闭环','Continuous risk disposition'),boxes,edges,[pair('源代码修复不代表生产已修复；例外不是修复。','A source fix is not a verified deployment; acceptance is not a fix.')]))
import io
out=Image.new('RGB',(960*2,410*3),'white')
for i,im in enumerate(imgs):out.paste(Image.open(io.BytesIO(im)).convert('RGB'),((i//3)*960,(i%3)*410))
out.save(p/'qa/b09b2a_figures_montage.png')
