# QA2C 风险优先事实复核（2026-12-16，作者侧）
范围是登记主张对应的事实与双语章段、案例附录，不是整章通过或独立专家审查。

| 主张 | 重新打开的来源及定位 | 对照结果、范围 |
|---|---|---|
| CL-031 | SRC-015 https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/ ; Publication of the outage | 公司记录通过公开文档、视频直播及社交媒体更新恢复进展。C52/C72与CASE-G005补读相符；不推断客户留存或经济效果。 |
| CL-057 | SRC-167 https://about.gitlab.com/blog/how-to-tailor-gitlab-access-with-custom-roles/ ; 15.9 first iteration | 2024-02-13回顾的15.9初版允许Guest读取代码并保留文章所述Ultimate免费席位安排。C44 S05及CASE-G035双语一致；不外推现行计费。 |
| CL-058 | SRC-168 https://docs.gitlab.com/development/permissions/custom_roles/ ; Custom roles vs default roles / Technical overview | 文档描述组层级继承以及基础权限加额外能力，不能由自定义角色移除基础能力。C44双语与案例附录相符；仅所述成员角色模型。 |
| CL-059, CL-060 | SRC-173 https://docs.gitlab.com/releases/patches/patch-release-gitlab-17-1-1-released/ ; SRC-174 https://www.cert.europa.eu/publications/security-advisories/2024-064/ | 2024-06-26三个修复版本、三个所选高严重度问题及内外部报告渠道相符；CERT-EU于6月28日转述公告并建议更新。C45 S05/CASE-G036未宣称独立复现、实际利用或完整漏洞清单。 |
| CL-061, CL-062 | SRC-179 https://about.gitlab.com/blog/prevent-secret-leaks-in-source-code-with-gitlab-secret-push-protection/ ; How Secret Push Protection works / Audit events / Dogfooding | 2024-06-24 GA适用范围、高置信度匹配阻止及补充流水线扫描、跳过和排除及审计事件、内部关键项目采用均为该公司报告。C46与CASE-G037两语保留覆盖边界。 |
| CL-063, CL-064 | SRC-182 https://about.gitlab.com/blog/sbom-based-dependency-scanning/ ; How GitLab uncovers vulnerable dependencies / Supported languages and file formats / Configure dependency scanning once / Get started | 2026-05-26公告中19.0 GA、Ultimate、CycloneDX与扫描报告，以及缺少支持的锁文件或依赖图时回退到声明解析、集中策略、迁移并行运行均相符。C47与CASE-G038两语一致；回退不能发现传递依赖，GA公告不等于所有部署已更新。 |
| CL-067, CL-068 | SRC-188 https://about.gitlab.com/blog/why-we-spent-the-last-month-eliminating-postgresql-subtransactions/ ; The symptoms begin / experiments / What can we do about getting rid of Nessie? | 2021-09-29公司报告间歇停滞、CI积压及副本复现；比较消除SAVEPOINT、长事务、补丁，选择第一种。C49与CASE-G040双语限定为当时环境，不主张一般消除保存点。 |
| CL-069, CL-070 | SRC-190 https://about.gitlab.com/blog/path-to-decomposing-gitlab-database-part2/ ; Deciding between zero downtime and full downtime / Rehearsing the migration process / Tracking the results | 公司报告选择停机以降低回退难度、迁移用时93分钟、随后两库vacuum饱和度约15%。C50与CASE-G015补读两语相符；报告亦描述两小时停机方案，迁移用时不等同全部不可用时间；不能据此推断容量翻倍。 |
| CL-113 | SRC-241 https://handbook.gitlab.com/handbook/engineering/infrastructure-platforms/incident-management/ ; Lifecycle / Ownership / Incident Response Roles | 上轮访问失败已解除。现行手册描述反馈生命周期、事故负责人唯一解决声明权和技术/沟通职责；沟通角色按严重度或需要配置。C72 S06与CASE-G005补读相符；不倒推2017年流程。 |

本轮新增14条登记主张局部复核，累计26/120，94条待核。上述原始资料的公开事实与实际执行、独立效果及当前/历史适用性分开。

## 额外技术核验（不额外计入120条登记主张）
- C22 S05：PostgreSQL 18 §5.5.1 https://www.postgresql.org/docs/18/ddl-constraints.html 明确CHECK不能依赖其他行的数据以维持连续约束；CHECK对NULL也可满足，实际非空约束须另设。中英文已正确限定跨行金额守恒，建议后续教学审查在局部约束反例中强化NULL边界。C22计算复核：4000−3000=1000；34+33+33=100；66+67+67=200；20000×0.0005×40=400；2000/(400−100)=6.6667；82+10+5+3=100。
- C44 S03/S04：RFC 9700 §2.2/2.3/4.10 https://www.rfc-editor.org/rfc/rfc9700.html 推荐发送者约束、受众及权限限制；资源服务必须拒绝不符合受众的请求；不替代资源级授权。撤权后20分钟剩余窗口及1000×200=200000与单店200暴露上界在教学假设下成立；未运行真实OAuth服务。
- C52 S02–S07：Google示例政策 https://sre.google/workbook/error-budget-policy/ 确认四周窗口及P0/安全例外；AWS DR目标 https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/disaster-recovery-dr-objectives.html 确认RPO/RTO目标定义。复算43200×0.001=43.2，10/43.2≈23.148%；0.999×0.9995×0.999=0.9975019995；1−0.01²=0.9999；2 TB / 200 MB/s=10000秒；2×(40000−10000)−18000=42000；18000/30000=0.6。原中文示例“每个组件都超过99.9%”有两项实际等于99.9%，修为“达到或超过”；Q52-02两语均改为明确RTO是目标而非实测用时，避免教学歧义，答案册同步。未改动G1样章。
- C70 S04：SRC-234精确Checkout托管变体已重新打开 https://docs.stripe.com/connect/separate-charges-and-transfers.md?platform=web&integration=checkout&ui=stripe-hosted ; Issue refunds / Reverse transfers。退款不会自动逆转对应转账；平台余额承担此模式的费用、退款和拒付；冲销有余额或准备金等限制。章段两语保留产品、地区及真实可追回性边界。关闭上轮精确来源访问遗留，未执行真实支付。
