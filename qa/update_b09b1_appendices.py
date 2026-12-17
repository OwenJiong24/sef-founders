"""Idempotently update B09B1 appendices from existing observed results, without rerunning earlier expensive labs."""
from pathlib import Path
import csv,re,sys
from bs4 import BeautifulSoup
p=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(p/'lab')); from b09b1_labs import lab46
result=lab46()
for lang in ('zh','en'):
 z=lang=='zh'; a=p/'appendices'
 f=a/f'labs_{lang}.md'; t=f.read_text(); t=re.sub(r'## L46-02\n\n.*?(?=\n(?:## |Java 17)|\Z)','',t,flags=re.S)
 desc='认证加密绑定对象、修改拒绝、密钥退役与历史备份；HMAC重复消息。需 cryptography（见 requirements.txt）。' if z else 'Authenticated encryption with object binding, mutation rejection, key retirement and historical backups; repeated HMAC messages. Requires cryptography (requirements.txt).'
 lim='局限：实际AESGCM/HMAC库调用与内存教学模型；无KMS、真实身份、渠道协议、支付或联网。' if z else 'Limitations: actual AESGCM/HMAC library calls and in-memory teaching model; no KMS, real identity, provider protocol, payment or network.'
 block=f'## L46-02\n\n{desc}\n\n`python lab/b09b1_labs.py L46-02`\n\n'+('实测输出：' if z else 'Observed output: ')+f'`{result!r}`\n\n{lim}\n\n'
 pos=t.index('Java 17'); f.write_text(t[:pos]+block+t[pos:])
 f=a/f'answers_{lang}.md'; t=f.read_text(); soup=BeautifulSoup((p/'chapters'/lang/'C46.md').read_text(),'html.parser'); block='## C46\n\n'
 for d in soup.find_all('details'):
  q=d.find('summary'); title=q.get_text(' ',strip=True); q.extract(); block+=f'**{title}**\n\n{d.get_text(" ",strip=True)}\n\n'
 t=re.sub(r'## C46\n\n.*?(?=## C47\n)',lambda m:block,t,flags=re.S);f.write_text(t)
 f=a/f'index_{lang}.md'; t=f.read_text().replace('237','242').replace('C02–C45','C02–C46');f.write_text(t)
 f=a/f'sources_{lang}.md'; t=f.read_text(); rows=list(csv.DictReader((p/'registry/sources.tsv').open(),delimiter='\t')); new=''.join(f'**{r["id"]}** · [{r["title"]}]({r["url"]}) · {r["status"]}\n\n' for r in rows if int(r['id'].split('-')[1])>=175 and '**'+r['id']+'**' not in t); pos=t.index('## ');f.write_text(t[:pos]+new+t[pos:])
 f=a/f'cases_{lang}.md';t=f.read_text();
 if '## CASE-G037' not in t:
  t+='\n## CASE-G037 · GitLab · 2024-06-24\n\n'+('截点为公告发表日 [SRC-179]。商业：减少凭证处置负担的价值主张；技术：高置信度秘密推送阻止、性能取舍、流水线补充；组织：跨团队内部使用、例外及审计事件。未披露漏检、客户损失及节省工时。教学方案：仅推送后扫描、推送前控制加后续扫描、受控例外与独立凭证管理，非历史会议记录。现行备份恢复指导 [SRC-178] 另列，非历史事故。原图仅链接。见 [C46](#C46)。' if z else 'Cutoff is publication [SRC-179]. Business: remediation-burden value proposition; engineering: high-confidence push blocking, performance tradeoffs and complementary pipeline checks; organization: cross-team internal use, exceptions and audit events. Miss rates, customer losses and time savings unknown. Teaching alternatives: post-push scanning alone, pre-push controls plus later scanning, controlled exceptions and separate credential management; not historical meeting records. Current backup guidance [SRC-178] is separate, not a historical incident. Images linked only. See [C46](#C46).')+'\n';f.write_text(t)
print('PASS incremental appendices')
