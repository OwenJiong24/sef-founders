from pathlib import Path
import csv,re,sys,html
from bs4 import BeautifulSoup
p=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(p/'lab'));from labs import LABS
for lang in ['zh','en']:
 zh=lang=='zh';t='# 工程微实验 / Engineering micro-labs\n\n'
 t+=('请在解压项目包后使用 Python 3.10+。不需要联网或接触真实业务数据；L36-02 另需 Git。先预测，再执行，再解释。以下断言仅验证教学模型，不证明生产系统安全。\n\n' if zh else 'Use Python 3.10+ after extracting the source bundle. No network or production data; L36-02 additionally requires Git. Predict, run, observe, explain. These assertions verify teaching models only.\n\n')
 t+='`python lab/labs.py`\n\n'
 for k,(f,z,e) in LABS.items():
  t+=f'## {k}\n\n{z if zh else e}\n\n`python lab/labs.py {k}`\n\n'
  t+=('观察结果：' if zh else 'Observed result: ')+f'`{f()!r}`\n\n'
  t+=('复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？\n\n' if zh else 'Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?\n\n')
 for k,c,z,e in [('L23-01','23','本地事务回滚无法撤销模拟外部退款。','Local rollback does not reverse a simulated independent refund.'),('L28-01','28','接口字段变动的影响隔离。','Isolate a provider field-name change.')]:t+=f'## {k}\n\n{z if zh else e}\n\n`python lab/lab{c}.py`\n\n'
 from b01_labs import LABS as B01_LABS
 for k,fn in B01_LABS.items():
  descriptions={'L02-02':('阈值、逐笔与合计舍入、缺失值。','Thresholds, item versus aggregate rounding, missing values.'),'L03-01':('缓存命中、数据传输与 Amdahl 模型。','Cache hits, transfer and Amdahl model.'),'L04-02':('临时源文件与实际发布副本执行。','Execute temporary source and a release copy.'),'L05-02':('统一契约与字段变化、无效输入。','Common contract, changed fields and invalid input.')}
  t+=f'## {k}\n\n{descriptions[k][0 if zh else 1]}\n\n`python lab/b01_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：隔离教学实验；不构成生产验收。' if zh else 'Limitation: isolated teaching lab; not production acceptance.')+'\n\n'
 from b02_labs import LABS as B02_LABS
 b02_desc={'L06-01':('相同超时、不同账本及幂等重试。','Identical timeout, different ledgers and deduplicated retry.'),'L07-01':('初始HTML、静态价格与结账价格。','Initial HTML, static and checkout prices.'),'L08-01':('可信角色及业务政策；伪造输入。','Trusted roles and business policy; forged input.'),'L09-02':('幂等键与参数冲突；兼容解析。','Idempotency keys and conflicts; compatible parsing.'),'L10-01':('临时数据、持久数据及缓存隔离。','Temporary and persistent data, cache isolation.')}
 for k,fn in B02_LABS.items():
  t+=f'## {k}\n\n{b02_desc[k][0 if zh else 1]}\n\n`python lab/b02_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：本地教学模型，不连接生产、网络、真实支付或云服务。' if zh else 'Limitation: local teaching model, no production, network, payment or cloud connection.')+'\n\n'
 from b03_labs import LABS as B03_LABS
 b03_desc={'L11-02':('运费分支顺序、累加器和共享列表。','Shipping rule order, accumulator and shared list.'),'L12-01':('对象状态、接口报价及异常语义。','Object state, interface quotations and failure semantics.'),'L13-02':('线性与二分查找、复合键及成本。','Linear/binary lookup, composite keys and costs.'),'L14-01':('隔离SQLite、可信身份、时间边界及配置。','Isolated SQLite, trusted identity, time boundaries and configuration.')}
 for k,fn in B03_LABS.items():
  t+=f'## {k}\n\n{b03_desc[k][0 if zh else 1]}\n\n`python lab/b03_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：本地教学标本，无生产数据、真实认证或支付。' if zh else 'Limitation: local teaching specimens; no production data, real authentication or payment.')+'\n\n'
 from b04a_labs import LABS as B04A_LABS
 descriptions={'L15-01':('历史快照与目录改价。','Historical snapshots and catalog repricing.'),'L16-01':('复合外键、非空及唯一约束。','Composite foreign keys, nullability and uniqueness.'),'L17-01':('连接放大、预聚合、NULL与参数绑定。','Join fanout, preaggregation, NULL and binding.')}
 for k,fn in B04A_LABS.items():
  t+=f'## {k}\n\n{descriptions[k][0 if zh else 1]}\n\n`python lab/b04a_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：内存SQLite合成数据；不是生产验收。' if zh else 'Limitation: synthetic in-memory SQLite; not production acceptance.')+'\n\n'
 from b04b_labs import LABS as B04B_LABS
 descriptions={'L18-01':('索引执行计划、读取快照与写者竞争。','Index plans, read snapshots and writer contention.'),'L19-01':('兼容回填、异常隔离及独立恢复。','Compatible backfill, exception isolation and independent restore.'),'L20-01':('陈旧缓存、版本乱序、重建及召回。','Stale cache, reordered versions, rebuild and recall.')}
 for k,fn in B04B_LABS.items():
  t+=f'## {k}\n\n{descriptions[k][0 if zh else 1]}\n\n`python lab/b04b_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：SQLite及内存教学模型；不是实际Redis、Elasticsearch或生产验收。' if zh else 'Limitation: SQLite and in-memory teaching models; not actual Redis, Elasticsearch or production acceptance.')+'\n\n'
 from b05a_labs import LABS as B05A_LABS
 descriptions={'L21-02':('迟到、重复、冲突与非法转换。','Late, duplicate, conflicting and illegal transitions.'),'L22-02':('退款预留、确认与舍入守恒。','Refund reservation, confirmation and rounding conservation.'),'L24-02':('强制旧读取、真实SQLite双连接条件更新、写偏差模型。','Forced stale reads, actual SQLite two-connection conditional writes, and write-skew model.')}
 for k,fn in B05A_LABS.items():
  t+=f'## {k}\n\n{descriptions[k][0 if zh else 1]}\n\n`python lab/b05a_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：本地教学模型及SQLite，不代表生产引擎隔离或支付验证。' if zh else 'Limitation: local models and SQLite; not production-engine isolation or payment validation.')+'\n\n'
 from b05b_labs import LABS as B05B_LABS
 descriptions={'L25-02':('分区、版本乱序和积压算术。','Partition, reordered versions and backlog arithmetic.'),'L26-02':('独立SQLite渠道账、丢响应、双写回滚、重发、去重及核对。','Independent SQLite provider ledger, lost response, dual-write rollback, redelivery, deduplication and reconciliation.')}
 for k,fn in B05B_LABS.items():
  t+=f'## {k}\n\n{descriptions[k][0 if zh else 1]}\n\n`python lab/b05b_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：内存模型及临时SQLite文件；无真实网络、消息服务或支付。' if zh else 'Limitations: in-memory models and temporary SQLite files; no actual network, broker or payment.')+'\n\n'
 from b06a_labs import LABS as B06A_LABS
 descriptions={'L27-02':('模拟依赖路径故障与调用计数。','Model dependency failure and call counts.'),'L29-02':('SQLite订单快照、并发条件更新及退款预留。','SQLite order snapshot, concurrent conditional updates and refund reservations.')}
 for k,fn in B06A_LABS.items():
  t+=f'## {k}\n\n{descriptions[k][0 if zh else 1]}\n\n`python lab/b06a_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：教学模型及临时SQLite；无真实网络或支付。' if zh else 'Limitations: teaching model and temporary SQLite; no actual network or payment.')+'\n\n'
 from b06b_labs import LABS as B06B_LABS
 descriptions={'L30-02':('架构成本、版本乱序和积压计算。','Architecture cost, reordered snapshots and backlog arithmetic.'),'L31-02':('支付适配器状态契约与版本化费率。','Payment adapter outcome contracts and versioned fees.'),'L32-02':('SQLite条件回填、逐键核对及旧读者失败。','SQLite conditional backfill, per-key reconciliation and old-reader failure.')}
 for k,fn in B06B_LABS.items():
  t+=f'## {k}\n\n{descriptions[k][0 if zh else 1]}\n\n`python lab/b06b_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：本地教学模型及内存SQLite；无真实网络或支付，非生产迁移验收。' if zh else 'Limitations: local teaching models and in-memory SQLite; no real network or payment, not production migration acceptance.')+'\n\n'
 from b07a_labs import LABS as B07A_LABS
 descriptions={'L33-02':('发布决策表、零值和权限拒绝。','Publication decision table, zero and permission rejection.'),'L34-02':('SQLite历史政策引用、删除保护、归属与时间边界。','SQLite historical policy references, deletion protection, ownership and time boundary.')}
 for k,fn in B07A_LABS.items():
  t+=f'## {k}\n\n{descriptions[k][0 if zh else 1]}\n\n`python lab/b07a_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：本地教学模型及内存SQLite；无实际身份服务、支付或生产迁移。' if zh else 'Limitations: local teaching model and in-memory SQLite; no real identity service, payment or production migration.')+'\n\n'
 from b07b_labs import LABS as B07B_LABS
 descriptions={'L35-02':('在制品限制、审查队列守恒和返工。','WIP limit, review queue conservation and rework.'),'L36-02':('真实临时Git仓库：合并通过但独立运费验收失败，修复后通过。','Real temporary Git repository: clean merge fails independent shipping acceptance; correction passes.')}
 for k,fn in B07B_LABS.items():
  t+=f'## {k}\n\n{descriptions[k][0 if zh else 1]}\n\n`python lab/b07b_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：L35固定队列教学模型；L36需Git，临时仓库无网络、无托管平台、无实际支付或部署。' if zh else 'Limitations: L35 fixed-queue model; L36 requires Git, uses a temporary repository without network, hosting platform, real payment or deployment.')+'\n\n'
 from b07b2_labs import LABS as B07B2_LABS
 for k,fn in B07B2_LABS.items():
  t+=f'## {k}\n\n'+('实际执行临时产物、回退兼容及摘要核验。' if zh else 'Execute temporary artifacts, check rollback compatibility and digests.')+f'\n\n`python lab/b07b2_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：本地临时目录，无真实部署、网络或支付。' if zh else 'Limitations: local temporary directory, no actual deployment, network or payment.')+'\n\n'
 from b08a_labs import LABS as B08A_LABS
 descriptions={'L38-02':('独立预期及有限状态反例搜索。','Independent oracle and finite-state counterexample search.'),'L39-02':('宽松替身、严格教学契约、真实SQLite提交和回滚。','Permissive double, strict teaching contract, real SQLite commit and rollback.')}
 for k,fn in B08A_LABS.items():
  t+=f'## {k}\n\n{descriptions[k][0 if zh else 1]}\n\n`python lab/b08a_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：有限状态教学模型、虚构渠道契约及本地SQLite；非实际生产或形式化证明。' if zh else 'Limitations: finite-state teaching model, fictional provider contract and local SQLite; no production validation or formal proof.')+'\n\n'
 from b08b1_labs import LABS as B08B1_LABS
 for k,fn in B08B1_LABS.items():
  t+=f'## {k}\n\n'+('显式决策出口记录、四个手工变异及成对覆盖枚举。' if zh else 'Explicit decision exits, four manual mutants and pairwise enumeration.')+f'\n\n`python lab/b08b1_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：本地教学模型，非实际覆盖工具或自动变异引擎。' if zh else 'Limitations: local teaching model, no actual coverage tool or automated mutation engine.')+'\n\n'
 from b08b2_labs import LABS as B08B2_LABS
 descriptions={'L41-02':('三入口AST直接调用扫描、实际行为及候选摘要核验。','Three-entry direct AST scan, executed behavior and candidate digest.'),'L42-02':('独立模拟账本：更换操作ID、稳定ID及内部重复记账。','Independent simulated ledgers: rekeying, stable ID and duplicate local recording.')}
 for k,fn in B08B2_LABS.items():
  t+=f'## {k}\n\n{descriptions[k][0 if zh else 1]}\n\n`python lab/b08b2_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：临时Python文件及内存教学模型；无真实支付或通用安全分析。' if zh else 'Limitations: temporary Python files and in-memory models; no real payment or general security analysis.')+'\n\n'
 from b09a1_labs import LABS as B09A1_LABS
 for k,fn in B09A1_LABS.items():
  t+=f'## {k}\n\n'+('预测并枚举独立控制与共同原因的损害概率。' if zh else 'Predict and enumerate harm probabilities for independent controls and common causes.')+f'\n\n`python lab/b09a1_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：确定性合成概率；不是实际攻击概率或生产安全验收。' if zh else 'Limitations: deterministic synthetic probabilities, not measured attack probabilities or production acceptance.')+'\n\n'
 from b09a2_labs import LABS as B09A2_LABS
 for k,fn in B09A2_LABS.items():
  t+=f'## {k}\n\n'+('预测跨店读取和撤权后导出结果；运行隔离SQLite，核对持久记录。' if zh else 'Predict cross-store reads and revoked exports; run isolated SQLite and inspect persisted records.')+f'\n\n`python lab/b09a2_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：可信身份标本、顺序SQLite，无真实认证、并发、文件交付或生产数据。' if zh else 'Limitations: trusted identity fixtures, sequential SQLite; no real authentication, concurrency, file delivery or production data.')+'\n\n'
 from b09a2b_labs import LABS as B09A2B_LABS
 for k,fn in B09A2B_LABS.items():
  t+=f'## {k}\n\n'+('合法标点、查询参数与资源范围、文本解析及虚构请求意图。' if zh else 'Legitimate punctuation, query binding and scope, markup parsing and fictional request intent.')+f'\n\n`python lab/b09a2b_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：本地SQLite、HTMLParser和布尔模型；无真实浏览器安全测试、认证或网络。' if zh else 'Limitations: local SQLite, HTMLParser and Boolean model; no actual browser security test, authentication or network.')+'\n\n'
 from b09b1_labs import LABS as B09B1_LABS
 for k,fn in B09B1_LABS.items():
  t+=f'## {k}\n\n'+('认证加密对象绑定、密钥退役与旧备份、HMAC重复消息；需cryptography。' if zh else 'Authenticated encryption object binding, key retirement and old backups, repeated HMAC messages; requires cryptography.')+f'\n\n`python lab/b09b1_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：本地库及内存模型，不连接真实KMS、支付或网络。' if zh else 'Limitations: local libraries and in-memory model; no actual KMS, payment or network.')+'\n\n'
 from b09b2a_labs import LABS as B09B2A_LABS
 for k,fn in B09B2A_LABS.items():
  t+=f'## {k}\n\n'+('实际Ed25519签名、产物摘要、输入策略和合成依赖图。' if zh else 'Actual Ed25519 signatures, subject digest, input policy and synthetic dependency graph.')+f'\n\n`python lab/b09b2a_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：合成文件和清单；无真实仓库、生产密钥、扫描器或SLSA认证。' if zh else 'Limitations: synthetic files and inventory; no real repository, production key, scanner or SLSA certification.')+'\n\n'
 from b09b2b_labs import LABS as B09B2B_LABS
 for k,fn in B09B2B_LABS.items():
  t+=f'## {k}\n\n'+('SQLite备份恢复、处置重放、受限保留及合成回执。' if zh else 'SQLite backup/restore, disposition replay, restricted retention and synthetic acknowledgment.')+f'\n\n`python lab/b09b2b_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：本地合成数据；无真实认证、供应商或法律验证。' if zh else 'Limitations: synthetic local data; no real authentication, supplier or legal validation.')+'\n\n'
 from b10a1_labs import LABS as B10A1_LABS
 for k,fn in B10A1_LABS.items():
  t+=f'## {k}\n\n'+('确定性排队及分位数。' if zh else 'Deterministic queue and quantiles.')+f'\n\n`python lab/b10a1_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：合成时钟和工作负载。' if zh else 'Limitations: synthetic clock and workload.')+'\n\n'
 from b10a2a_labs import LABS as B10A2a_LABS
 for k,fn in B10A2a_LABS.items():
  t+=f'## {k}\n\n'+('共享瓶颈及队列积压。' if zh else 'Shared bottleneck and backlog.')+f'\n\n`python lab/b10a2a_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：合成数据和确定性算术。' if zh else 'Limitations: synthetic data and deterministic arithmetic.')+'\n\n'
 from b10a2b_labs import LABS as B10A2b_LABS
 for k,fn in B10A2b_LABS.items():
  t+=f'## {k}\n\n'+('业务结果、跨度并集与告警判定。' if zh else 'Business outcomes, span union and alert classification.')+f'\n\n`python lab/b10a2b_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：合成数据和确定性算术。' if zh else 'Limitations: synthetic data and deterministic arithmetic.')+'\n\n'
 from b10b1_labs import LABS as B10B1_LABS
 for k,fn in B10B1_LABS.items():
  t+=f'## {k}\n\n'+('SQLite备份恢复与模拟渠道对账。' if zh else 'SQLite backup/restore and simulated channel reconciliation.')+f'\n\n`python lab/b10b1_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：隔离数据库及合成渠道和时钟。' if zh else 'Limitations: isolated database and simulated channel and clock.')+'\n\n'
 from b10b2_labs import LABS as B10B2_LABS
 for k,fn in B10B2_LABS.items():
  t+=f'## {k}\n\n'+('SQLite条件更新与合成恢复门禁。' if zh else 'SQLite conditional update and synthetic recovery gate.')+f'\n\n`python lab/b10b2_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：隔离数据库及合成身份与时钟。' if zh else 'Limitations: isolated database and synthetic identity and clock.')+'\n\n'
 from b11a1_labs import LABS as B11A1_LABS
 for k,fn in B11A1_LABS.items():
  t+=f'## {k}\n\n'+('确定性分段成本及审查队列。' if zh else 'Deterministic piecewise costs and review queue.')+f'\n\n`python lab/b11a1_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：合成需求和成本。' if zh else 'Limitations: synthetic demand and costs.')+'\n\n'
 from b11a2_labs import LABS as B11A2_LABS
 for k,fn in B11A2_LABS.items():
  t+=f'## {k}\n\n'+('确定性现金流与条件投资。' if zh else 'Deterministic cash flows and conditional investment.')+f'\n\n`python lab/b11a2_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：合成现金流及概率。' if zh else 'Limitations: synthetic cash flows and probabilities.')+'\n\n'
 from b11b1_labs import LABS as B11B1_LABS
 for k,fn in B11B1_LABS.items():
  t+=f'## {k}\n\n'+('精确成本比较与SQLite/JSON迁移。' if zh else 'Exact cost comparison and SQLite/JSON migration.')+f'\n\n`python lab/b11b1_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：合成成本及本地迁移。' if zh else 'Limitations: synthetic costs and local migration.')+'\n\n'
 from b11b2_labs import LABS as B11B2_LABS
 for k,fn in B11B2_LABS.items():
  t+=f'## {k}\n\n'+('精确债务经济模型及版本化退款规则实验。' if zh else 'Exact debt economics and versioned refund rule experiment.')+f'\n\n`python lab/b11b2_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：合成成本、概率及纯函数。' if zh else 'Limitations: synthetic costs, probabilities and pure functions.')+'\n\n'
 from b11b3_labs import LABS as B11B3_LABS
 for k,fn in B11B3_LABS.items():
  t+=f'## {k}\n\n'+('精确条件现金流及独立交接实验。' if zh else 'Exact conditional cash flows and independent handover experiment.')+f'\n\n`python lab/b11b3_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：合成权利标记及本地运行。' if zh else 'Limitations: synthetic rights markers and local execution.')+'\n\n'
 from b12a1_labs import LABS as B12A1_LABS
 for k,fn in B12A1_LABS.items():
  t+=f'## {k}\n\n'+('概率、缓存和验收门禁的确定性模型。' if zh else 'Deterministic model of probabilities, cache and acceptance gates.')+f'\n\n`python lab/b12a1_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：合成概率与任务结果。' if zh else 'Limitations: synthetic probabilities and task outcomes.')+'\n\n'
 from b12a2_labs import LABS as B12A2_LABS
 for k,fn in B12A2_LABS.items():
  t+=f'## {k}\n\n'+('临时Python入口与合成检索/成本模型。' if zh else 'Temporary Python entry points and synthetic retrieval/cost models.')+f'\n\n`python lab/b12a2_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：固定候选补丁，未调用真实模型。' if zh else 'Limitations: fixed candidate patches; no actual model.')+'\n\n'
 from b12b1_labs import LABS as B12B1_LABS
 for k,fn in B12B1_LABS.items():
  t+=f'## {k}\n\n'+('SQLite恢复、代次与预算成本。' if zh else 'SQLite recovery, generation checks and budget costs.')+f'\n\n`python lab/b12b1_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：模拟中断与接管，未调用真实模型。' if zh else 'Limitations: simulated interruption and takeover; no actual model.')+'\n\n'
 from b12b2_labs import LABS as B12B2_LABS
 for k,fn in B12B2_LABS.items():
  t+=f'## {k}\n\n'+('共享错误、独立验收及受控写入。' if zh else 'Shared errors, independent acceptance and controlled writes.')+f'\n\n`python lab/b12b2_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：固定教学数据，未调用真实模型。' if zh else 'Limitations: fixed teaching data; no actual model.')+'\n\n'
 from b12b3_labs import LABS as B12B3_LABS
 for k,fn in B12B3_LABS.items():
  t+=f'## {k}\n\n'+('授权检索、版本与发布门禁、路由和分层回归。' if zh else 'Authorized retrieval, versioned publication gates, routing and sliced regression.')+f'\n\n`python lab/b12b3_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：本地SQLite与合成数据；未调用真实模型或向量索引。' if zh else 'Limitations: local SQLite and synthetic data; no actual model or vector index.')+'\n\n'
 from b13a1_labs import LABS as B13A1_LABS
 for k,fn in B13A1_LABS.items():
  t+=f'## {k}\n\n'+('双资源组合与角色、版本、发布门禁。' if zh else 'Dual-resource portfolios and role, version and release gates.')+f'\n\n`python lab/b13a1_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：本地SQLite与合成身份；无实际IAM或生产操作。' if zh else 'Limitations: local SQLite and synthetic identities; no actual IAM or production action.')+'\n\n'
 from b13a2_labs import LABS as B13A2_LABS
 for k,fn in B13A2_LABS.items():
  t+=f'## {k}\n\n'+('规则选择、撤权、清单与预算。' if zh else 'Policy resolution, revocation, inventory and budget.')+f'\n\n`python lab/b13a2_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：本地SQLite、实际文件与合成规则；无实际IAM或生产操作。' if zh else 'Limitations: local SQLite, actual files and synthetic rules; no actual IAM or production action.')+'\n\n'
 from b13b1_labs import LABS as B13B1_LABS
 for k,fn in B13B1_LABS.items():
  t+=f'## {k}\n\n'+('任务依赖、Git工作区与组合验收。' if zh else 'Dependencies, Git worktrees and combined acceptance.')+f'\n\n`python lab/b13b1_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：本地Git和合成规则；无真实Agent并发或生产操作。' if zh else 'Limitations: local Git and synthetic rules; no real agent concurrency or production action.')+'\n\n'
 from b13b2_labs import LABS as B13B2_LABS
 for k,fn in B13B2_LABS.items():
  t+=f'## {k}\n\n'+('独立样本、指定变异与证据绑定。' if zh else 'Independent fixtures, specified mutants and evidence binding.')+f'\n\n`python lab/b13b2_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：纯函数教学标本；无真实模型、支付、并发或身份认证。' if zh else 'Limitations: pure-function fixtures; no actual model, payment, concurrency or identity authentication.')+'\n\n'
 from b13b3_labs import LABS as B13B3_LABS
 for k,fn in B13B3_LABS.items():
  t+=f'## {k}\n\n'+('事务门禁、预算、审批绑定、撤销与审计。' if zh else 'Transactional gate, budget, bound approvals, revocation and audit.')+f'\n\n`python lab/b13b3_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：本地SQLite顺序教学实验；无真实身份认证、外部令牌撤销、支付或并发测试。' if zh else 'Limitations: sequential local SQLite teaching lab; no live identity, external token revocation, payment or concurrent test.')+'\n\n'
 from b13b4_labs import LABS as B13B4_LABS
 for k,fn in B13B4_LABS.items():
  t+=f'## {k}\n\n'+('四工位队列、部署指标、返工与决策负荷、成本。' if zh else 'Four-stage flow, deployment metrics, rework, decision load and cost.')+f'\n\n`python lab/b13b4_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：确定性合成数据及精确分数；无实际人员、随机到达、生产事件或安全控制。' if zh else 'Limitations: deterministic synthetic data and exact fractions; no actual people, stochastic arrivals, production events or security controls.')+'\n\n'
 from b14a1_labs import LABS as B14A1_LABS
 for k,fn in B14A1_LABS.items():
  t+=f'## {k}\n\n'+('订单快照、重复事件、退款与逐项对账。' if zh else 'Order snapshot, replayed events, refunds and item-level reconciliation.')+f'\n\n`python lab/b14a1_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：本地SQLite顺序标本与合成渠道记录；无实际支付、签名、并发、银行流水或税务验证。' if zh else 'Limitations: sequential local SQLite with synthetic provider records; no real payment, signature, concurrency, bank or tax verification.')+'\n\n'
 from b14a2_labs import LABS as B14A2_LABS
 for k,fn in B14A2_LABS.items():
  t+=f'## {k}\n\n'+('独立固定规格与行为基线、遗漏路径、陈旧写入及迁移成本。' if zh else 'Separately fixed specification and behavior baseline, missed path, stale writes and migration cost.')+f'\n\n`python lab/b14a2_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：本地SQLite顺序标本；身份、规则、成本为合成；规格与实现同一作者；无并发、外部支付或分布式验证。' if zh else 'Limitations: sequential local SQLite; synthetic identity, rules and cost; specification and implementation by the same author; no concurrency, external payment or distributed validation.')+'\n\n'
 from b14a3_labs import LABS as B14A3_LABS
 for k,fn in B14A3_LABS.items():
  t+=f'## {k}\n\n'+('隔离恢复与合成渠道事实分类、授权补录及积压模型。' if zh else 'Isolated restoration, synthetic provider classification, authorized repair and backlog model.')+f'\n\n`python lab/b14a3_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：顺序本地SQLite，订单证据与规则为合成，同作者预期和实现；无真实渠道、并发、备份加密或合规验证。' if zh else 'Limitations: sequential local SQLite; synthetic order evidence and rules, same-author oracle and implementation; no actual provider, concurrency, backup encryption or compliance validation.')+'\n\n'
 from b14b1_labs import LABS as B14B1_LABS
 for k,fn in B14B1_LABS.items():
  t+=f'## {k}\n\n'+('版本化证据门禁、复核容量与现金情景。' if zh else 'Versioned evidence gates, review capacity and cash scenarios.')+f'\n\n`python lab/b14b1_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：顺序本地SQLite与合成证据，同作者预期和实现；不验证实际身份、合同权利、模型质量或企业财务。' if zh else 'Limitations: sequential local SQLite and synthetic evidence, same-author oracle and implementation; no actual identity, legal rights, model quality or corporate financial verification.')+'\n\n'
 from b14b2_labs import LABS as B14B2_LABS
 for k,fn in B14B2_LABS.items():
  t+=f'## {k}\n\n'+('版本化升级事项、裁定容量与完整成本。' if zh else 'Versioned escalation items, decision capacity and fully loaded cost.')+f'\n\n`python lab/b14b2_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：顺序本地SQLite与合成身份及证据，同作者预期和实现；不验证真实IAM、并发、模型或审批资格。' if zh else 'Limitations: sequential local SQLite and synthetic identity and evidence, same-author oracle and implementation; no actual IAM, concurrency, model or reviewer competence verification.')+'\n\n'
 from b14b3_labs import LABS as B14B3_LABS
 for k,fn in B14B3_LABS.items():
  t+=f'## {k}\n\n'+('交易差异、租户反例、版本门禁与精确经济模型。' if zh else 'Transaction discrepancies, tenant counterexample, version gates and exact economics.')+f'\n\n`python lab/b14b3_labs.py {k}`\n\n'
  t+=('实测输出：' if zh else 'Observed output: ')+f'`{fn()!r}`\n\n'
  t+=('局限：本地SQLite顺序标本及合成数据；同作者预期与实现；无真实渠道、认证、并发、迁移或模型隐私验证。' if zh else 'Limitations: sequential local SQLite and synthetic data, same-author oracle and implementation; no actual provider, authentication, concurrency, migration or model privacy validation.')+'\n\n'
 t+=('Java 17兼容标本：CarrierSpecimen.java 与 CancelSpecimen.java。可用 JDK 17+ 在临时目录编译并运行。' if zh else 'Java 17-compatible specimens: CarrierSpecimen.java and CancelSpecimen.java. Compile and run with JDK 17+ in a temporary directory.')+'\n\n'
 (p/'appendices'/f'labs_{lang}.md').write_text(t)
 t='# '+('测验与解析汇编' if zh else 'Questions and answer explanations')+'\n\n'
 for file in sorted((p/'chapters'/lang).glob('C*.md')):
  soup=BeautifulSoup(file.read_text(),'html.parser');qs=soup.find_all('details');t+=f'## {file.stem}\n\n'
  for q in qs:
   summary=q.find('summary'); question=summary.get_text(' ',strip=True);summary.extract();ans=q.get_text(' ',strip=True);t+=f'**{question}**\n\n{ans}\n\n'
 (p/'appendices'/f'answers_{lang}.md').write_text(t)
 t='# '+('术语与概念索引' if zh else 'Concept and terminology index')+'\n\n'+('416条索引；C02–C75（除样章C23/C28）的399张知识卡已填充，可见知识卡附录；其他卡仍需扩充。\n\n' if zh else '416 indexed concepts. The 399 cards for C02–C75 (excluding samples C23/C28) are expanded in the card appendix; the remainder still need expansion.\n\n')
 rows=list(csv.DictReader((p/'registry/concepts.tsv').open(),delimiter='\t'));t+='|ID|中文|English|'+('主章|暂定层级' if zh else 'Chapter|Provisional depth')+'|\n|---|---|---|---|---|\n'
 for r in rows:t+=f'|{r["id"]}|{r["term_zh"]}|{r["term_en"]}|[{r["owner_chapter"]}](#{r["owner_chapter"]})|{r["provisional_ceiling"]}|\n'
 (p/'appendices'/f'index_{lang}.md').write_text(t)
 t='# '+('参考资料与图像' if zh else 'Sources and imagery')+'\n\n'+('资料为研究与进一步阅读入口，登记来源不代表每个教材论断均经独立核证。\n\n' if zh else 'Research and further reading; registering a source does not establish independent verification of every textbook claim.\n\n')
 for r in csv.DictReader((p/'registry/sources.tsv').open(),delimiter='\t'):t+=f'**{r["id"]}** · [{r["title"]}]({r["url"]}) · {r["status"]}\n\n'
 t+='## '+('外部图像链接（未能下载嵌入）' if zh else 'External image links (download and embedding unavailable)')+'\n\n'
 t+='[Computer motherboard — Kurt Kaiser, CC0](https://commons.wikimedia.org/wiki/File:Computer_motherboard.jpg) · C03\n\n[Rear of rack at NERSC data center — Derrick Coetzee, CC0](https://commons.wikimedia.org/wiki/File:Rear_of_rack_at_NERSC_data_center_-_closeup.jpg) · C10\n\n[GitLab architecture overview](https://docs.gitlab.com/development/architecture/) · C27/C30\n\n'
 (p/'appendices'/f'sources_{lang}.md').write_text(t)
