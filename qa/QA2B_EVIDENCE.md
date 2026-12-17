# QA2B 风险优先技术与案例复核（作者侧）
范围：C26/C68/C70/C72 指定段落，章内及对应案例附录中英文；不构成整章、生产系统或独立专家验收。沿用QA2A历史记录。

| 主张 | 来源与定位（本轮重新打开） | 结论与保留条件 |
|---|---|---|
| CL-105 | SRC-227 https://docs.gitlab.com/ci/environments/deployment_approvals/ ; Configure deployment approvals, Allow self-approval, Approve or reject a deployment | 相符：Premium/Ultimate的受保护环境部署可阻断，触发人自审默认关闭但可配置，审批后还需手动启动；管理员另有权限。C68双语及附录描述没有承诺强制不可绕过。 |
| CL-106 | SRC-228 https://docs.gitlab.com/ci/jobs/ci_job_token/ ; introduction and Job token access; SRC-229 https://handbook.gitlab.com/handbook/engineering/infrastructure-platforms/change-management/ ; Criticality 2 / Approval | 相符：令牌短期有效、受触发者角色及资源范围限制；目标项目默认允许列表，有公开资源例外。C2数据库服务变更由DBRE审查，模型/模式变更有相应代码审查；平台领导复核来自不同团队。两种组织和产品控制不混为一谈。 |
| CL-109 | SRC-235 https://about.gitlab.com/blog/improved-billing-and-subscription-management/ ; 2021-07-20, What you need to know | 相符：公告将年度补缴调整为季度核对、推出云许可证等；2021-08-01起新客户适用，已有客户在续订时。C70两语及附录保留资格、时间与实施未知边界。 |
| CL-110 | SRC-236 https://handbook.gitlab.com/handbook/company/quote-to-cash/ ; systems and equivalent data objects, Order note, alignment plan; SRC-237 https://handbook.gitlab.com/handbook/finance/accounting/finance-ops/billing-ops/ ; Standard Operating Process and Functional Responsibilities | 相符：门户与计费系统订单概念不同；部分对齐是计划，不能当作已完成。计费手册说明日常账单核对及系统间对账；不证明执行率。C70双语及附录均区分当前指导与2021公告。 |
| CL-114 | SRC-242 https://handbook.gitlab.com/handbook/engineering/infrastructure-platforms/incident-management/roles/communications-lead/ ; Role Assignment, Communication Timing, Coordination Requirements, Scope Boundaries | 相符：角色按需分配，负责人可兼任；要求及时更新、与技术响应者和负责人协调、处理客户行动。C72双语及补读保持时间边界。 |
| CL-113 | SRC-241 https://handbook.gitlab.com/handbook/engineering/infrastructure-platforms/incident-management/ | 本轮打开失败；保留未核，不以SRC-242替代完整职责和解决声明的证据。 |

## 技术语义、数字及教学反例
- C26 S03/S05、Q26-05：中英文明确区分消息ID、操作ID、支付对象与状态守卫，两个不同事件ID可能描述同一退款，收件箱和本地效果必须同事务，外部调用不在其原子范围。C70 S03同样明确此区分；QA2A提出的补充已存在于正文，无需改写。C26和C70均保留未知结果，不用新键盲目重试。仅为作者语义检查，未实测真实渠道。
- C70 S03–S05、Q70-03/04/05：人工复算 4280−150=4130，4130−3650=480，1890=1750+140，3650−1575=2075，4280−1890=2390=2075+175+140，175−150=25；90/0.88≈102.27；600×1.50−1800=−900，1800/1.50=1200；1500/(20×30−100)=3。两语一致。可退额度示例2000<2×1500，正确要求原子预留；已付外部转账和卖方新权益不同，不能将记账改写当作实际追回。实际税与收入确认明确排除。
- SRC-233 https://docs.stripe.com/currencies 重新打开：交易币种、付款工具币种及结算币种不同，文档明确API单位及货币特殊情况；C70 S04所述范围相符。SRC-234基页只返回不同集成版本入口，尚未重新打开已登记的精确变体，不计为完成核验。
- C68 S06：审批是执行条件而非执行结果；产品允许自审配置及管理员权限，不可推断部署有绝对不可绕过性。当前章段谨慎表述，未发现必须改写的事实错误。

本轮新增5条注册主张局部复核，累计12/120，余108；独立审查仍待执行。其余全部主张、章段、图形、权利、题卡含义不可从局部通过推定。
