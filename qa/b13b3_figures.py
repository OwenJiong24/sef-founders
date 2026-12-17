from pathlib import Path
from html import escape
P=Path(__file__).resolve().parents[1]/'assets'
# Text and paths are original; editable semantic elements are retained.
for lang in ('zh','en'):
    zh=lang=='zh'
    def t(z,e):return z if zh else e
    def start(title,subtitle):
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="430" viewBox="0 0 1000 430" role="img"><title>{escape(title)}</title><rect width="1000" height="430" rx="12" fill="#f5faf8"/><defs><marker id="arrow" markerWidth="9" markerHeight="9" refX="8" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#67858b"/></marker></defs><g font-family="Noto Sans CJK SC, sans-serif"><text x="30" y="42" font-size="26" fill="#173642">{escape(title)}</text><text x="30" y="78" font-size="17" fill="#173642">{escape(subtitle)}</text>'
    def box(x,y,w,h,title,sub,fill='#d9ece8'):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}"/><text x="{x+15}" y="{y+31}" font-size="20" fill="#173642">{escape(title)}</text><text x="{x+15}" y="{y+59}" font-size="16" fill="#173642">{escape(sub)}</text>'
    def arrow(x,y,a,b):return f'<line x1="{x}" y1="{y}" x2="{a}" y2="{b}" stroke="#67858b" stroke-width="2.5" marker-end="url(#arrow)"/>'
    def label(x,y,s):return f'<text x="{x}" y="{y}" font-size="16" fill="#173642">{escape(s)}</text>'
    def save(n,s): (P/f'F68-{n:02d}.{lang}.svg').write_text(s+'</g></svg>')
    s=start(t('授权必须抵达真实副作用','Authority must reach the actual side effect'),t('业务许可、技术权限、单次审批分别核验。','Check the mandate, technical privilege and operation approval separately.'))
    for x,title,sub in [(35,t('任务许可','Business mandate'),t('仅目录维护','Catalog maintenance only')),(360,t('技术权限','Technical privilege'),t('可信身份与对象范围','Trusted identity and scope')),(685,t('单次或策略审批','Policy or action approval'),t('绑定版本及参数','Bound revision and arguments'))]:
        s+=box(x,108,280,80,title,sub)+arrow(x+140,188,500,235)
    s+=box(310,235,380,80,t('资源端执行门禁','Resource-side gate'),t('当前策略、预算、证据、时间','Live policy, budget, evidence, time'),'#e2edf5')
    s+=arrow(440,315,265,338)+arrow(560,315,735,338)+box(70,338,390,75,t('允许：发布目录','Allow: publish catalog'),t('记录副作用','Record the effect'))+box(540,338,390,75,t('拒绝：修改退款','Deny: edit refunds'),t('记录拒绝理由','Record denial reason'),'#f4e6d3')
    save(1,s)
    s=start(t('预算预留与外部结果','Budget reservation and external outcomes'),t('30美元总额，已消耗24美元；两项请求各6美元。','$30 cap, $24 consumed; two requests of $6 each.'))
    s+=box(35,108,280,80,t('请求 A：$6','Request A: $6'),t('唯一操作键 A','Operation key A'))+box(685,108,280,80,t('请求 B：$6','Request B: $6'),t('唯一操作键 B','Operation key B'))+arrow(175,188,370,220)+arrow(825,188,630,220)
    s+=box(310,220,380,80,t('原子预留','Atomic reservation'),t('剩余$6 → $0；仅一项成功','$6 left → $0; one succeeds'),'#e2edf5')+arrow(435,300,245,338)+arrow(565,300,755,338)
    s+=box(35,338,430,75,t('本地事务：提交或回滚','Local transaction: commit or rollback'),t('与账本及审计同事务','Ledger and audit in same transaction'))+box(535,338,430,75,t('外部调用：记录意图并对账','External call: intent and reconciliation'),t('超时 ≠ 未执行','Timeout ≠ no effect'),'#f4e6d3')
    save(2,s)
    s=start(t('撤销必须在资源端生效','Revocation must reach the resource'),t('执行与撤销在同一临界区排序；已提交的历史不会消失。','Order execution and revocation at the resource; committed history remains.'))
    s+=box(35,112,285,80,t('旧任务','Queued job'),t('携带代次 7','Carries generation 7'))+box(680,112,285,80,t('负责人撤销','Owner revokes'),t('权威代次 8 / 禁用','Authority at 8 / disabled'),'#f4e6d3')
    s+=arrow(175,192,395,240)+arrow(825,192,605,240)+box(310,240,380,80,t('资源端检查最新代次','Resource checks live generation'),t('7 ≠ 8，拒绝写入','7 ≠ 8; deny the write'),'#e2edf5')+arrow(500,320,500,342)+box(290,342,420,72,t('已执行的效果仍需对账','Prior effects need reconciliation'),t('撤销并非回滚','Revocation is not rollback'),'#f4e6d3')
    save(3,s)
