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
    boxes=[(350,60,260,60,[pair('订单 / 主体标识','Order / subject ID'),pair('按目的分类字段','Classify fields by purpose')],'neutral'),(25,185,210,90,[pair('履约','Fulfillment'),pair('地址与物流商','Address / carrier')],'normal'),(260,185,210,90,[pair('账务','Accounting'),pair('受限财务凭证','Restricted evidence')],'normal'),(495,185,210,90,[pair('营销','Marketing'),pair('偏好与CRM','Preferences / CRM')],'warning'),(730,185,205,90,[pair('AI 客服','AI support'),pair('索引与缓存','Index / cache')],'warning')]
    edges=[(390,120,130,185),(445,120,365,185),(515,120,600,185),(570,120,832,185)]
    imgs.append(draw('F48-01',lang,pair('同一订单的不同用途与副本','One order, distinct purposes and copies'),boxes,edges,[pair('每条路径单独确认必要字段、授权、保留与处置。','Specify necessary fields, authority, retention and disposition per path.'),pair('履约许可不自动扩展到营销或模型训练。','Fulfillment permission does not extend automatically to marketing or training.')]))
    boxes=[(30,65,260,66,[pair('验证申请','Verify request'),pair('主体、权限、范围','Subject, authority, scope')],'normal'),(350,65,260,66,[pair('分类处置','Classify disposition'),pair('规则与任务ID','Rule and task ID')],'normal'),(670,65,260,66,[pair('本地执行 / 外部请求','Local work / supplier request')],'normal'),(670,225,260,65,[pair('结果未知或失败','Unknown or failed'),pair('保留未决并升级','Keep pending; escalate')],'warning'),(350,225,260,65,[pair('结果及例外已核验','Verify results and exceptions')],'normal'),(30,225,260,65,[pair('内部任务完成','Internal completion'),pair('独立于法定答复期限','Separate from reply deadline')],'neutral')]
    edges=[(290,98,350,98),(610,98,670,98),(800,131,800,225),(670,258,610,258),(670,131,530,225),(350,258,290,258)]
    imgs.append(draw('F48-02',lang,pair('权利请求的处置与确认','Rights request disposition and confirmation'),boxes,edges,[pair('待确认或失败必须先解决，才能核验并结束。','Resolve pending or failed work before verification and completion.')]))
    boxes=[(30,68,260,65,[pair('旧快照','Old snapshot'),pair('含已删除资料','Contains erased data')],'warning'),(350,68,260,65,[pair('隔离恢复','Isolated restore'),pair('禁止对外开放','Keep service closed')],'normal'),(670,68,260,65,[pair('独立处置记录','Independent decisions'),pair('重放快照之后的决定','Replay later decisions')],'normal'),(670,225,260,65,[pair('更新派生副本','Rebuild projections'),pair('检查旧消息与导入','Check stale events/imports')],'normal'),(350,225,260,65,[pair('独立验证','Verify independently'),pair('删除、保留、其他主体','Erasure, retention, others')],'normal'),(30,225,260,65,[pair('确认后放行','Release after checks'),pair('失败则继续隔离','Otherwise stay isolated')],'neutral')]
    edges=[(290,100,350,100),(610,100,670,100),(800,133,800,225),(670,258,610,258),(350,258,290,258)]
    imgs.append(draw('F48-03',lang,pair('恢复过程的隐私放行闸','Privacy release gate during recovery'),boxes,edges,[pair('独立记录也需最小化、访问控制及到期策略。','Minimize and protect the decision log; define its expiry.')]))
import io
out=Image.new('RGB',(960*2,410*3),'white')
for i,im in enumerate(imgs):out.paste(Image.open(io.BytesIO(im)).convert('RGB'),((i//3)*960,(i%3)*410))
out.save(p/'qa/b09b2b_figures_montage.png')
