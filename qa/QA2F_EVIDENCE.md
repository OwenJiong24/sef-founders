# QA2F · 2026-12-16 注册主张局部复核

以下为同一作者源证据复核，未构成整章验收、独立审查或实测。动态页行号为本次工具返回的定位。原URL见注册表。

|主张|来源定位|判断及边界|
|---|---|---|
|CL-009|SRC-025 Modular Monoliths / Componentization 83–124; SRC-026 Architecture Guild / Balance Encapsulation 132–146|2019选择保留单部署单元并分域，2020反思接口依赖及跨团队协作；公司经验非通用处方。|
|CL-015|SRC-023 Product Development Flow; SRC-049 Product Development Flow 3636–3640|现行跨产品、工程、UX、质量双轨流程；不回推历史实际执行。|
|CL-024|SRC-089 Who is involved / Our process 136–143|2017公开叙述的角色参与及issue/MR讨论分工；原文描述一般做法。|
|CL-025|SRC-090 introduction 129–133, 145–147|2020-10-13及延期编辑注；职责混淆、评审进度可见性；不将原预计日期当作实绩。|
|CL-026|SRC-095 Roman/Michael workflow 209–215|2021回顾确认13.7加入reviewer；无实际使用率或因果收益。|
|CL-032|SRC-131 12.0 announcement 110–112|6月20日公告列出功能；公告日期不必等于部署日期。|
|CL-033|SRC-245 Highlights from 2019, Merge trains keep your pipeline running 161–167; SRC-132 direct open redirected|改用可打开的公司年度回顾及其7月22日发布消息，确认12.1并行列车；原8月文章只保留未恢复记录。|
|CL-034|SRC-133 How the merge trains feature has evolved 145–149|公司称12.0后内部使用、反馈、调整并发及插队提示；无独立节省工时。|
|CL-035|SRC-136 Context 1–3|WIP报告描述维护脚本失败、副本损坏、主库承接查询及500错误；服务恢复自述不证明所有整改关闭。|
|CL-036|SRC-136 Themes 6–9|连接池与积压讨论，报告者未发现主库过载证据；候选解释。|
|CL-037|SRC-136 Themes 5–6|逐副本执行、预先测试、第二人审查均为问题；整改完成未知。|
|CL-038|SRC-141 MR overview 34–48|2023-05-23提交的文档提案及方向明确；不证部署完成。|
|CL-039|SRC-141 MR acceptance checklist 48–53|有前序讨论链接、风险清单；不证明所有检查完成。|
|CL-040|SRC-142 Objectives / Backend decomposition 3585–3594; SRC-143 Historical context 3523–3531|现行方向：明确边界、收益清晰才独立部署；现行文档还回顾至2024-05前域结构不清，未核固定历史版本。|
|CL-043|SRC-146 Validating the problem / solution 143–156|访谈对象、客户SIG及个别任务测试吻合；样本代表性及效果未知。|
|CL-044|SRC-146 147–148, 162–165|已有issue/MR/deploy及新增告警/事故工作流；非完整技术架构。|
|CL-047|SRC-156 The results 200–202|报告2019年5月约7次、8月35次GitLab.com部署；未证明因果或经济效益。|
|CL-048|SRC-156 Our new method 177–189, The results 200–202|现有基础设施上自动化、开发者人工验证和Delivery团队全量发布；不推断现行流程。|
|CL-049|SRC-158 Why was testing this feature hard? 134–139|多阶段影响与优先人工测试，部分自动化后续；未证明所有路径正确。|
|CL-050|SRC-158 Crowdsourcing 141–148|13个阶段、各三个优先功能、PM和工程师参与；不等于39个互异用例。|
|CL-051|SRC-161 Where we’re headed with testing 158|约1小时和30分钟目标明确，增加runner及去重为计划；不声称达到。|
|CL-052|SRC-162 Quarantined tests / Automatic retries 179–195|现行隔离、责任、重跑和升级指导；不倒推2019。|
|CL-071|SRC-194 GitLab monitoring vision 0.1 / MVP 134–161|2017愿景初稿，内部Prometheus与CE捆绑计划、生命周期集成目标；非已交付证明。|
|CL-072|SRC-195 Get started with logs / What’s next 148–159|12.8时期公司描述集中日志、指标到日志保留上下文及反馈；当前支持需另核。|
|CL-075|SRC-199 On-call handover 130–136|八人三时区、每周30分钟交接；2018公司自述。|
|CL-076|SRC-199 Automating the on-call handover 137–148|报告程序汇聚PagerDuty/Grafana/GitLab；无收益估计。|
|CL-097|SRC-218 Roles and Responsibilities 3551–3567|责任可合并，需明确责任归属；不证具体团队实践。|
|CL-101|SRC-134 Merge train pipeline behavior 148–179|前缀组合、并行执行及失败后后续重算；常规机制，不意味着所有配置均禁止绕行。|
|CL-102|SRC-223 Current usage 236–247|2024年6月采用列车及主要pre-merge-checks，另要求近期tier-3合并结果流水线；公司文档非执行日志。|

## 待核与限制

累计 105/120；剩 15 项：CL-008, CL-011, CL-012, CL-013, CL-014, CL-046, CL-083, CL-084, CL-099, CL-100, CL-107, CL-108, CL-111, CL-112, CL-116。
EUR-Lex正式HTML https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng 再次返回JavaScript/机器人验证；不标为核验完成。SRC-019/149原始恢复仍待做。
当前SRC-132原文重定向，替代主张CL-033使用独立注册的公司年度回顾；旧记录保留。
