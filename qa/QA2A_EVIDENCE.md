# QA2A 风险优先证据复核（作者侧，非独立审查）
访问日期：2026-12-15。仅对下列明确范围作复核，不将来源可访问、结构一致或实验退出码视为整章验收。

| 对象 | 源及定位 | 复核结论与边界 |
|---|---|---|
| C18 S04 中英文 | SRC-113 https://www.sqlite.org/wal.html §2.2、§2.3 | SQLite WAL 允许读写并行但单写者；两语一致，未外推其他数据库；降低同步频率可能牺牲断电后的持久性。该段与文档相符。 |
| C26 S01 支付幂等段 | SRC-030 https://docs.stripe.com/api/idempotent_requests API v1/v2 说明 | 开始执行后保存 v1 结果、同键重试可返回500、参数冲突、至少24小时后删除、未开始执行的验证失败/并发冲突不保存；原文以可能被清除表达保守边界。v2 区别保留。未测试真实渠道。 |
| C26 Webhook段 | SRC-031 https://docs.stripe.com/webhooks Event delivery behaviors / Best practices | 不保证顺序、可能重复、需要验证来源；业务对象归属和持久接收是教学控制建议。两个不同事件ID可能表达重复业务事件，应以业务操作不变量补充事件ID去重（后续审核C26/C70全段及对应题卡）。 |
| CASE-G005 / CL-001, CL-002, CL-030, CL-054, CL-073, CL-074, CL-119 | SRC-015 https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/ 2017-02-10；导言、Broken recovery procedures、Restoration、Improving recovery procedures | 7条主张的关键事实与公司复盘相符；数据库修改丢失与代码仓库/Wiki未丢失有别；约六小时前快照和约18小时复制不等同于RPO/RTO目标；整改计划非执行结果。财务损失、留存及现行架构未据此推断。CL-031对外进度沟通及CL-113/114现行手册另行复核。 |

待处理：所有其余113条注册主张、新鲜度及授权检查、案例双语全文、全章技术语义审查。此表为局部证据复核，不更改历史注册表核验级别，不授予ACCEPTED状态。
