# QA2E · 2026-12-16 原始证据局部审查

以下30项为作者侧注册主张逐项复核；核对中英章段与案例叙述的事实范围。公司披露、回顾、计划与当前文档分层；不等同整章审查、独立专家或实际生产验收。定位来自本轮打开的原始文档，动态页面行号可能变动。

| 主张 | 案例 | 来源及定位 | 判断与限制 |
|---|---|---|---|
| CL-003 | CASE-G012 | SRC-016 Attributes / Exit Criteria 3550–3563 | 10M DAU与自托管复杂度是设计目标；两路线确有PoC。 |
| CL-004 | CASE-G015 | SRC-016 Closing Summary 3565–3574; SRC-018 introduction 129–130 | 2022-07-02拆分，随后公司观察余量与稳定性；非独立收益。 |
| CL-005 | CASE-G016 | SRC-018 Chasing a moving target 184–192 | 三类检测机制确有描述，生产监测为采样；无穷尽保证。 |
| CL-006 | CASE-G014 | SRC-017 Impact 133–154 | 约2倍系事前容量预期，且最初限GitLab.com。 |
| CL-007 | CASE-G013 | SRC-027 Note on IPO 434, 611, 943 | 10月18日、654.6M及承销折扣/递延发行费用边界吻合；案例补足数字。 |
| CL-010 | CASE-G014 | SRC-017 maintenance window 133–139; rehearsals 171–191 | 7月2日维护窗口及最多120分钟中断为计划，跨团队预演为公司记录。 |
| CL-016 | CASE-G003 | SRC-055 Meet GitLab CI 147–150 | 8.0从独立CI应用集成；产品自述不证明节省量。 |
| CL-017 | CASE-G003 | SRC-055 151–161 | 提交/MR状态及Runner执行回报；非现代执行器能力全覆盖。 |
| CL-018 | CASE-G007 | SRC-058 raw v0.6.0 README What / Project Goals 9–29 | 恢复同一版本原始README；RPC和性能、NFS迁移是项目目标，不证完成。 |
| CL-019 | CASE-G007 | SRC-059 Gitaly 152–163 | 现行高层RPC及Git仓库存储协调，非其他数据，也非2018部署证明。 |
| CL-020 | CASE-G024 | SRC-068 A weekend project gets merged into master 153–159 | 7.14功能开关、8.0必需组件；历史作者叙述。 |
| CL-021 | CASE-G024 | SRC-068 Time for a new name 174–185 | 8.2 LFS/artifact重复实现合并；预算与正式编制未知。 |
| CL-022 | CASE-G024 | SRC-068 Betting the farm 252–254 | 8.3统一HTTP路由，8.4/8.5复用；无量化收益。 |
| CL-023 | CASE-G024 | SRC-068 What to do next 255–260 | 当时技术债、请求缓冲与贡献者扩展目标；不推断今日状态。 |
| CL-027 | CASE-G026 | SRC-096 Mirroring namespaces and projects 206–212; SRC-101 Consistency Checking 442–457 | 镜像与差异修复属实；现行最终一致镜像不能用于最终授权，已补充边界。 |
| CL-028 | CASE-G026 | SRC-096 Implementing loose foreign keys 199–205; SRC-100 Asynchronous approach 347–349 | 异步删除与普通外键的约束差别；不能保障即时资金不变量。 |
| CL-029 | CASE-G026 | SRC-102 Database Review Guidelines 578–589 | 旧表添加外键前清理孤儿记录、最终查询计划与迁移准备；现行指引非历史执行。 |
| CL-041 | CASE-G012 | SRC-016 Attributes 3543–3546, Exit Criteria 3560–3564 | 起止日期、PoC及退出表吻合，回顾页面不是当年所有信息可见的证明。 |
| CL-042 | CASE-G015 | SRC-018 129–150 | 主写入瓶颈与两个独立数据库迁移，未推出应用微服务。 |
| CL-045 | CASE-G003 | SRC-055 147–161 | 集成、仓库YAML、Runner及状态关联，未证全部安装的迁移。 |
| CL-053 | CASE-G016 | SRC-018 171–191 | 未合并PoC拆任务、例外清单阻止新违规、1/10000查询采样；非独立因果或随机覆盖证明。 |
| CL-077 | CASE-G043 | SRC-012 consolidated statement 434–440, MD&A 1970, 1999–2004 | 财年研发、毛利润及约88%毛利率吻合；不等同现金流。 |
| CL-078 | CASE-G043 | SRC-012 158, 1999–2004 | 平均研发人数增长87%与内部/外部研发策略；不等同外部贡献FTE。 |
| CL-079 | CASE-G012 | SRC-016 Exit Criteria 3558–3569 | 两方案春季评估/PoC、7月2日拆分；经济回报未知。 |
| CL-080 | CASE-G012 | SRC-018 Proving it can work 169–176 | 2021年8月原型未合并，拆为更小工作项并分给适当团队；成本未知。 |
| CL-081 | CASE-G044 | SRC-012 MD&A 1635–1642 | 免费及付费、自托管与SaaS；2600+贡献者不是等效人力。 |
| CL-082 | CASE-G044 | SRC-202 Software as a Service 3545–3557 | 开源承诺与托管限额区别；现行可变手册不回推历史。 |
| CL-085 | CASE-G046 | SRC-012 prospectus cover and summary 63, 158–160, 1638–1642 | 历史发行文件及统一平台叙事；不证明架构决定估值。 |
| CL-086 | CASE-G046 | SRC-020 Intellectual Property 495–500, Risks 929–933, 1160–1163 | 知识产权协议通常采用、开源及关键人员风险披露；未核具体合同。 |
| CL-115 | CASE-G046 | SRC-020 Open Source Philosophy 408–415, 633–635, 929–933, 952–954 | 免费/收费划分与外部贡献、分发及第三方技术风险，非风险已发生或因果收益。 |

## 未完成来源与补充说明
- SRC-019 搜索索引返回2018-09-12标题，但直接打开跳到分类页；SRC-058同标签原始README明确NFS目标，不能替代2018文章。CL-011继续待核。
- SRC-149原始链接跳转分类页，CL-046继续待核。
- EUR-Lex正式条文的ELI与CELEX入口仍返回机器人验证；搜索索引提供部分条文内容，不能代替逐条正式文本审核。不得使用改订英国GDPR文本冒充欧盟正式法规。
- C15增加权限时效的风险边界，CASE-G026同步；CASE-G013、G014附录及注册表补足证据。G1样章不改。
- SRC-058从仓库tree换为同一v0.6.0标签的raw README；保留ID，历史URL见旧版本。未引入第三方图片或长引文。
