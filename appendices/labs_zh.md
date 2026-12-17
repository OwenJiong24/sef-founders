# 工程微实验 / Engineering micro-labs

请在解压项目包后使用 Python 3.10+。不需要联网或接触真实业务数据；L36-02 另需 Git。先预测，再执行，再解释。以下断言仅验证教学模型，不证明生产系统安全。

`python lab/labs.py`

旧版微实验命令兼容：L15–L20 的 -01 在 labs.py 中已迁移为 -02，L26-02 迁移为 L26-03。章节中的其他脚本命令不变。旧命令仍可运行，输出规范ID。

## L02-01

阈值的业务定义：先预测三个价格是否免运。

`python lab/labs.py L02-01`

观察结果：`[False, True, True]`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L04-01

源码与运行副本：修改源文本后，旧快照是否改变？

`python lab/labs.py L04-01`

观察结果：`({'version': 1}, {'version': 2})`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L05-01

复杂度：比较10和20模块潜在的无向连接数。

`python lab/labs.py L05-01`

观察结果：`[45, 190]`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L09-01

契约变更：旧客户端能否接受删掉字段的响应？

`python lab/labs.py L09-01`

观察结果：`[True, False]`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L11-01

条件分支：折扣逻辑在门槛处发生什么？

`python lab/labs.py L11-01`

观察结果：`[999, 900, 901]`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L13-01

搜索代价：比较顺序查找末尾元素与字典查找的语义。

`python lab/labs.py L13-01`

观察结果：`(1000, 999)`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L15-02

关系模型：一个客户对应几张订单？

`python lab/labs.py L15-02`

观察结果：`[(1, 2), (2, 0)]`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L16-02

约束：重复主键应被拒绝。

`python lab/labs.py L16-02`

观察结果：`'duplicate rejected'`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L17-02

SQL聚合：空值与零有何差别？

`python lab/labs.py L17-02`

观察结果：`(3, 2, 5, 2.5)`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L18-02

索引：观察 SQLite 查询计划变化，不把计划当耗时。

`python lab/labs.py L18-02`

观察结果：`('SCAN t', 'SEARCH t USING COVERING INDEX ix (k=?)')`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L19-02

备份恢复：删除原表后从独立内存副本查询。

`python lab/labs.py L19-02`

观察结果：`(9,)`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L20-02

缓存：源变化后缓存值是否自动变化？

`python lab/labs.py L20-02`

观察结果：`({'price': 120}, {'price': 100})`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L21-01

状态机：已退款订单能否再次发货？

`python lab/labs.py L21-01`

观察结果：`['refunded', 'shipped']`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L22-01

舍入：比较逐项与汇总后舍入。

`python lab/labs.py L22-01`

观察结果：`('0.03', '0.02')`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L24-01

超卖：模拟两次读同一库存，再比较条件更新。

`python lab/labs.py L24-01`

观察结果：`(2, [1, 0])`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L26-01

幂等：两个相同标识的模拟退款只记一次。

`python lab/labs.py L26-01`

观察结果：`{'R1': 500, 'R2': 200}`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L26-03

事务发件箱：失败后订单和事件同时回滚。

`python lab/labs.py L26-03`

观察结果：`[0, 0]`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L32-01

兼容性：旧版读取新增字段的对象，比较删字段。

`python lab/labs.py L32-01`

观察结果：`'additive example passed; removal failed'`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L38-01

规格错误：错误函数是否可能通过错误期望值？

`python lab/labs.py L38-01`

观察结果：`(True, False)`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L40-01

覆盖率：同一路径的测试无法覆盖边界值。

`python lab/labs.py L40-01`

观察结果：`'101 passes; 100 violates intended >=100 rule'`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L44-01

资源归属：登录成功后仍检查资源所有者。

`python lab/labs.py L44-01`

观察结果：`[True, False]`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L46-01

签名完整性：模拟共享密钥校验消息变化。

`python lab/labs.py L46-01`

观察结果：`[True, False]`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L49-01

分位数：少量慢请求对均值和尾延迟的影响。

`python lab/labs.py L49-01`

观察结果：`(214.0, 2000)`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L50-01

排队模型：观察简化 M/M/1 等待随负载上升。

`python lab/labs.py L50-01`

观察结果：`[0.02, 0.05, 0.2]`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L52-01

错误预算：30天按99.9%可用性计算。

`python lab/labs.py L52-01`

观察结果：`43.2`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L55-01

技术投资：折现两年每年8千与初始2万成本。

`python lab/labs.py L55-01`

观察结果：`-6115.7`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L63-01

模型预算：比较调用数与每次成本。

`python lab/labs.py L63-01`

观察结果：`300.0`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L66-01

任务依赖：并行分支的关键路径。

`python lab/labs.py L66-01`

观察结果：`8`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L67-01

相关错误：独立错率与完全共同错误。

`python lab/labs.py L67-01`

观察结果：`[0.010000000000000002, 0.1]`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L69-01

决策瓶颈：生产10项但每天审批4项，五天积压多少？

`python lab/labs.py L69-01`

观察结果：`30`

复盘：哪些假设限制了结论？实际生产环境还需要怎样的验证？

## L23-01

本地事务回滚无法撤销模拟外部退款。

`python lab/lab23.py`

## L28-01

接口字段变动的影响隔离。

`python lab/lab28.py`

## L02-02

阈值、逐笔与合计舍入、缺失值。

`python lab/b01_labs.py L02-02`

实测输出：`{'per_item': '5.01', 'aggregate': '5.00', 'binary_sum': '0.30000000000000004', 'decimal_sum': '0.3', 'missing_is_zero': False, 'boundary_cases': 5}`

局限：隔离教学实验；不构成生产验收。

## L03-01

缓存命中、数据传输与 Amdahl 模型。

`python lab/b01_labs.py L03-01`

实测输出：`{'cache_ns': [6.0, 18.0], 'one_gpu_ms': 32, 'ten_gpu_ms': 50, 'ten_cpu_ms': 200, 'speedup': [3.571, 1.818]}`

局限：隔离教学实验；不构成生产验收。

## L04-02

临时源文件与实际发布副本执行。

`python lab/b01_labs.py L04-02`

实测输出：`{'source_and_release_before': ['v2', 'v1'], 'release_after': 'v2'}`

局限：隔离教学实验；不构成生产验收。

## L05-02

统一契约与字段变化、无效输入。

`python lab/b01_labs.py L05-02`

实测输出：`{'stable_contract': {'amount_minor': 850, 'currency': 'USD'}, 'invalid_quotes_rejected': 2, 'six_change_saving_usd': 1400}`

局限：隔离教学实验；不构成生产验收。

## L06-01

相同超时、不同账本及幂等重试。

`python lab/b02_labs.py L06-01`

实测输出：`{'same_client_observation': 'timeout', 'possible_prior_ledger_amounts': [0, 2400], 'deduplicated_retry_amount_minor': 2400, 'serial_ms': 700}`

局限：本地教学模型，不连接生产、网络、真实支付或云服务。

## L07-01

初始HTML、静态价格与结账价格。

`python lab/b02_labs.py L07-01`

实测输出：`{'shell_text': [], 'static_text': ['Blue mug', '$24.00'], 'price_minor': [2400, 2600], 'ideal_transfer_saving_seconds': 1}`

局限：本地教学模型，不连接生产、网络、真实支付或云服务。

## L08-01

可信角色及业务政策；伪造输入。

`python lab/b02_labs.py L08-01`

实测输出：`{'role_results': ['accepted', 'accepted', 'forbidden'], 'shipped': 'policy_denied', 'first_year_shared_cost_usd': 3900}`

局限：本地教学模型，不连接生产、网络、真实支付或云服务。

## L09-02

幂等键与参数冲突；兼容解析。

`python lab/b02_labs.py L09-02`

实测输出：`{'effect_minor': 2400, 'different_amount': 'conflict', 'strict_additive_compatible': False, 'tolerant_additive_compatible': True}`

局限：本地教学模型，不连接生产、网络、真实支付或云服务。

## L10-01

临时数据、持久数据及缓存隔离。

`python lab/b02_labs.py L10-01`

实测输出：`{'ephemeral_removed': True, 'persistent_retained': True, 'unsafe_cache_leak_simulated': True, 'private_cache_bypassed': True, 'costs_usd': [800, 630]}`

局限：本地教学模型，不连接生产、网络、真实支付或云服务。

## L11-02

运费分支顺序、累加器和共享列表。

`python lab/b03_labs.py L11-02`

实测输出：`{'shipping_cents': [500, 0, 1500], 'wrong_remote_cents': 0, 'cart_totals': [8700, 3900, 4800], 'shared_tag': ['handmade', 'sale']}`

局限：本地教学标本，无生产数据、真实认证或支付。

## L12-01

对象状态、接口报价及异常语义。

`python lab/b03_labs.py L12-01`

实测输出：`{'independent_stock': [3, 10], 'aliased_stock': 2, 'quotes_cents': [500, 1100], 'wrong_failure': 0, 'explicit_failure': ['unavailable', None]}`

局限：本地教学标本，无生产数据、真实认证或支付。

## L13-02

线性与二分查找、复合键及成本。

`python lab/b03_labs.py L13-02`

实测输出：`{'last': ((True, 1024), (True, 11)), 'missing': ((False, 1024), (False, 11)), 'composite_key_records': 2, 'break_even_queries': 10000}`

局限：本地教学标本，无生产数据、真实认证或支付。

## L14-01

隔离SQLite、可信身份、时间边界及配置。

`python lab/b03_labs.py L14-01`

实测输出：`{'untrusted_field_found_order': True, 'trusted_identity_found_order': False, 'boundary_48h': True, 'after_boundary': False, 'override_changes_eligibility': True}`

局限：本地教学标本，无生产数据、真实认证或支付。

## L15-01

历史快照与目录改价。

`python lab/b04a_labs.py L15-01`

实测输出：`{'current': 14000, 'snapshot': 10000, 'unprotected_snapshot_after_edit': 12000}`

局限：内存SQLite合成数据；不是生产验收。

## L16-01

复合外键、非空及唯一约束。

`python lab/b04a_labs.py L16-01`

实测输出：`{'rejected': ['duplicate', 'orphan', 'mismatch', 'missing_qty'], 'check_only_allows_null': True, 'order_unique_indexes': 2, 'foreign_key_check': 'clean'}`

局限：内存SQLite合成数据；不是生产验收。

## L17-01

连接放大、预聚合、NULL与参数绑定。

`python lab/b04a_labs.py L17-01`

实测输出：`{'correct': 20000, 'fanout': 70000, 'distinct_amount': 10000, 'preaggregated': [('O1', 10000, 2, 3), ('O2', 10000, 1, 1)], 'left_join': [('A', 2, 2), ('B', 0, 1), ('C', 0, 1)], 'where_filtered': [('A', 2)], 'null_counts': (0, 1), 'bound_literal_matches': 0}`

局限：内存SQLite合成数据；不是生产验收。

## L18-01

索引执行计划、读取快照与写者竞争。

`python lab/b04b_labs.py L18-01`

实测输出：`{'before': ['SCAN orders', 'USE TEMP B-TREE FOR ORDER BY'], 'after': ['SEARCH orders USING COVERING INDEX idx_seller_time (seller_id=? AND created_at>?)'], 'matching_rows': 110, 'snapshot': [7, 7, 9], 'second_writer_busy': True}`

局限：SQLite及内存教学模型；不是实际Redis、Elasticsearch或生产验收。

## L19-01

兼容回填、异常隔离及独立恢复。

`python lab/b04b_labs.py L19-01`

实测输出：`{'backfill_changes': [1, 0], 'unknown_currency': [2], 'live_total': 102199, 'restored_rows': [(1, 10000, 'USD'), (2, 2200, None)], 'integrity': 'ok'}`

局限：SQLite及内存教学模型；不是实际Redis、Elasticsearch或生产验收。

## L20-01

陈旧缓存、版本乱序、重建及召回。

`python lab/b04b_labs.py L20-01`

实测输出：`{'stale_price': 100, 'authority_price': 120, 'version_after_reorder': 2, 'missing_before_rebuild': ['B'], 'rebuild_equal': True, 'cosine': [0.8, 0.0], 'recall_at_10': 0.8}`

局限：SQLite及内存教学模型；不是实际Redis、Elasticsearch或生产验收。

## L21-02

迟到、重复、冲突与非法转换；通知身份与收款对象身份。

`python lab/b05a_labs.py L21-02`

实测输出：`{'duplicate': 'no change', 'conflict': 'detected', 'unauthorized': 'denied', 'same_object_cents': 4000, 'distinct_objects_cents': 8000, 'late_state': 'C', 'late_cases': [('late-payment', 'pay-1'), ('extra-payment', 'pay-2')]}`

局限：本地教学模型及SQLite，不代表生产引擎隔离或支付验证。

## L22-02

退款预留、确认与舍入守恒。

`python lab/b05a_labs.py L22-02`

实测输出：`{'unknown_available': 1000, 'confirmed': 3000, 'available_after_failure': 1000, 'discounts': [34, 33, 33], 'net': 200}`

局限：本地教学模型及SQLite，不代表生产引擎隔离或支付验证。

## L24-02

强制旧读取、真实SQLite双连接条件更新、写偏差模型。

`python lab/b05a_labs.py L24-02`

实测输出：`{'stale_orders': 2, 'conditional_affected': [1, 0], 'safe_orders': 1, 'two_connection_affected_sorted': [0, 1], 'write_skew_on_call': 0, 'common_order': ('X', 'Y')}`

局限：本地教学模型及SQLite，不代表生产引擎隔离或支付验证。

## L25-02

分区、版本乱序和积压算术。

`python lab/b05b_labs.py L25-02`

实测输出：`{'stale': 1, 'rejected': None, 'recovered': (2, 0), 'backlog': 12000, 'drain_seconds': 600}`

局限：内存模型及临时SQLite文件；无真实网络、消息服务或支付。

## L26-02

独立SQLite渠道账、丢响应、本地额度与发件箱原子保护、回滚、重发、收件箱内容冲突及核对。

`python lab/b05b_labs.py L26-02`

实测输出：`{'delivery_count': 2, 'local_effects': 1, 'parameter_conflict': True, 'local_over_capacity': 'rejected', 'inbox_payload_conflict': 'detected', 'confirmed_reserved_available': (3000, 0, 1000), 'wrong_key_negative_total': 6000}`

局限：内存模型及临时SQLite文件；无真实网络、消息服务或支付。

## L27-02

模拟依赖路径故障与调用计数。

`python lab/b06a_labs.py L27-02`

实测输出：`{'provider_down_sync': (0, 0, 103), 'provider_down_projection': (100, 0, 3), 'healthy_both_confirm_checkout': True}`

局限：教学模型及临时SQLite；无真实网络或支付。

## L29-02

SQLite订单快照、并发条件更新及退款预留。

`python lab/b06a_labs.py L29-02`

实测输出：`{'catalog_price': 5000, 'order_snapshot': 4000, 'naive_checks_both_pass': True, 'atomic_success_count': 1, 'new_reservations': 1, 'available': 1000}`

局限：教学模型及临时SQLite；无真实网络或支付。

## L30-02

架构成本、版本乱序和积压计算。

`python lab/b06b_labs.py L30-02`

实测输出：`{'whole': 3000, 'split': 2600, 'net': -250, 'success': '0.997002999', 'snapshot': (9, 4500), 'backlog': 1200, 'catchup_seconds': 60}`

局限：本地教学模型及内存SQLite；无真实网络或支付，非生产迁移验收。

## L31-02

支付适配器状态契约与版本化费率。

`python lab/b06b_labs.py L31-02`

实测输出：`{'sync': 'CAPTURED', 'async_result': 'PENDING', 'bad_mapping_detected': True, 'unknown_calls': ['O3'], 'old_fee': 1000, 'new_fee': 800}`

局限：本地教学模型及内存SQLite；无真实网络或支付，非生产迁移验收。

## L32-02

SQLite条件回填、逐键核对及旧读者失败。

`python lab/b06b_labs.py L32-02`

实测输出：`{'sqlite': '3.46.1', 'backfill_rows': [0, 1], 'states': [('A', 'REFUNDED'), ('B', 'NEW')], 'equal_total_wrong_keys': True, 'old_reader_blocked': True}`

局限：本地教学模型及内存SQLite；无真实网络或支付，非生产迁移验收。

## L33-02

发布决策表、零值和权限拒绝。

`python lab/b07a_labs.py L33-02`

实测输出：`{'cases_passed': 10, 'zero_expected': 0, 'truthiness_bug': 500, 'suspended_preserved': 'DRAFT'}`

局限：本地教学模型及内存SQLite；无实际身份服务、支付或生产迁移。

## L34-02

SQLite历史政策引用、删除保护、归属与时间边界。

`python lab/b07a_labs.py L34-02`

实测输出：`{'sqlite': '3.46.1', 'wrong': [('A', 14), ('B', 14)], 'correct': [('A', 30), ('B', 14)], 'protected': 2, 'foreign_buyer': None, 'boundary': [False, True, True, False, False]}`

局限：本地教学模型及内存SQLite；无实际身份服务、支付或生产迁移。

## L35-02

在制品限制、审查队列守恒和返工。

`python lab/b07b_labs.py L35-02`

实测输出：`{'unlimited': {'finished': 25, 'started_waiting': 75, 'unstarted': 0, 'daily': [(1, 20, 5, 15, 0), (2, 20, 5, 30, 0), (3, 20, 5, 45, 0), (4, 20, 5, 60, 0), (5, 20, 5, 75, 0)]}, 'limited': {'finished': 25, 'started_waiting': 5, 'unstarted': 70, 'daily': [(1, 10, 5, 5, 10), (2, 5, 5, 5, 25), (3, 5, 5, 5, 40), (4, 5, 5, 5, 55), (5, 5, 5, 5, 70)]}, 'rework': {'finished': 20, 'started_waiting': 6, 'unstarted': 74, 'daily': [(1, 10, 4, 6, 10), (2, 4, 4, 6, 26), (3, 4, 4, 6, 42), (4, 4, 4, 6, 58), (5, 4, 4, 6, 74)]}}`

局限：L35固定队列教学模型；L36需Git，临时仓库无网络、无托管平台、无实际支付或部署。

## L36-02

真实临时Git仓库：合并通过但独立运费验收失败，修复后通过。

`python lab/b07b_labs.py L36-02`

实测输出：`{'git': 'git version 2.47.3', 'branch_totals_cents': [5000, 5500], 'merge_parents': 2, 'both_ancestors': True, 'merge_total_cents': 4500, 'expected_cents': 5000, 'fixed_total_cents': 5000, 'distinct_commit_ids': True, 'clean_worktree': True}`

局限：L35固定队列教学模型；L36需Git，临时仓库无网络、无托管平台、无实际支付或部署。

## L37-02

实际执行临时产物、回退兼容及摘要核验。

`python lab/b07b2_labs.py L37-02`

实测输出：`{'artifact_promoted': True, 'old_reader_exit': 2, 'state_preserved': True, 'compatible_reader': 'CAPTURED', 'modified_digest_rejected': True, 'expected_additional_failures_full': 180, 'expected_additional_failures_canary': 18, 'aggregate_failure_percent': 0.95, 'no_trigger_50_probability': 0.605}`

局限：本地临时目录，无真实部署、网络或支付。

## L38-02

独立预期及有限状态反例搜索。

`python lab/b08a_labs.py L38-02`

实测输出：`{'circular_passed': 6, 'independent_failures_seconds': [1209601, 1296000], 'corrected_passed': 6, 'split_reachable_states': 11, 'split_counterexample': (('1:NEW->CHECKED', '2:NEW->CHECKED', '1:CHECKED->RESERVED', '2:CHECKED->RESERVED'), 12000), 'atomic_reachable_states': 5, 'atomic_counterexample': None, 'atomic_rejections_without_mutation': 2}`

局限：有限状态教学模型、虚构渠道契约及本地SQLite；非实际生产或形式化证明。

## L39-02

宽松替身、严格教学契约、真实SQLite提交和回滚。

`python lab/b08a_labs.py L39-02`

实测输出：`{'permissive_observed_cents': 60, 'strict_rejected_wrong': True, 'strict_accepted_correct': True, 'exceptions_observed': 2, 'persisted_after_faults': [('early', 6000)], 'duplicate_rejected': True, 'sqlite_version': '3.46.1', 'serial_seconds_before': 352, 'serial_seconds_after': 207, 'serial_seconds_saved': 145}`

局限：有限状态教学模型、虚构渠道契约及本地SQLite；非实际生产或形式化证明。

## L40-02

显式决策出口记录、四个手工变异及成对覆盖枚举。

`python lab/b08b1_labs.py L40-02`

实测输出：`{'decision_exits_each_suite': '2/2', 'killed': [[], ['nonzero_free', 'wrong_fee'], ['strict_threshold', 'nonzero_free', 'wrong_fee', 'allow_negative']], 'pair_counts': [4, 4, 4], 'missing_triples': [(0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 1)]}`

局限：本地教学模型，非实际覆盖工具或自动变异引擎。

## L41-02

三入口AST直接调用扫描、实际行为及候选摘要核验。

`python lab/b08b2_labs.py L41-02`

实测输出：`{'inventory': 3, 'direct_calls': ['new_api', 'seller_portal'], 'old_pass': 5, 'old_failure': [('legacy_task', 'store_B', True, (6000,))], 'new_pass': 6, 'old_digest_matches_new': False}`

局限：临时Python文件及内存教学模型；无真实支付或通用安全分析。

## L42-02

独立模拟账本：更换操作ID、稳定ID及内部重复记账。

`python lab/b08b2_labs.py L42-02`

实测输出：`{'new_id': (12000, 6000, 2, 1), 'stable_id': (6000, 6000, 1, 1), 'duplicate_local': (6000, 12000, 1, 2), 'diagnoses': ['provider_duplicate', 'one_each', 'local_duplicate']}`

局限：临时Python文件及内存教学模型；无真实支付或通用安全分析。

## L43-02

预测并枚举独立控制与共同原因的损害概率。

`python lab/b09a1_labs.py L43-02`

实测输出：`{'risk_basis_points': {'single': 1000, 'independent': 50, 'common_cause': 249, 'shared_policy': 1000}, 'expected_loss_cents_per_attempt': {'single': 100000, 'independent': 5000, 'common_cause': 24900, 'shared_policy': 100000}}`

局限：确定性合成概率；不是实际攻击概率或生产安全验收。

## L44-02

预测跨店读取、撤权后导出及已生成私有结果的新读取拒绝；运行隔离SQLite，核对持久记录。

`python lab/b09a2_labs.py L44-02`

实测输出：`{'role_only_cross_store': True, 'scoped_cross_store': False, 'revoked_export': False, 'revoked_delivery': False, 'cross_requester_delivery': False, 'persisted_exports': [('allowed', 'synthetic B'), ('already-made', 'synthetic A')]}`

局限：可信身份标本、顺序SQLite，无真实认证、并发、文件交付或生产数据。

## L45-02

合法标点、参数绑定、资源范围、文本解析及虚构请求意图。

`python lab/b09a2b_labs.py L45-02`

实测输出：`{'bad_query': 'syntax_error', 'bound_shops': ['A', 'B'], 'scoped_shops': ['A'], 'raw_tags': ['b'], 'escaped_tags': [], 'literal_text': '<b>linen</b>', 'identity_only_effects': 2, 'combined_policy_effects': 1}`

局限：本地SQLite、HTMLParser和布尔模型；无真实浏览器安全测试、认证或网络。

## L46-02

认证加密绑定对象、修改拒绝、密钥退役与历史备份；HMAC重复消息。需 cryptography（见 requirements.txt）。

`python lab/b09b1_labs.py L46-02`

实测输出：`{'swapped_rejected': True, 'modified_rejected': True, 'current_readable_after_retirement': 2, 'backup_unavailable_after_retirement': 2, 'message_checks': [True, True, False], 'modeled_effects': 1}`

局限：实际AESGCM/HMAC库调用与内存教学模型；无KMS、真实身份、渠道协议、支付或联网。

## L47-02

实际Ed25519签名、产物摘要、输入策略和合成依赖图。

`python lab/b09b2a_labs.py L47-02`

实测输出：`{'approved': (True, True, True, True, True), 'disallowed_input': (True, True, False, True, False), 'unknown_key': (False, True, True, True, False), 'modified_artifact': (True, False, True, True, False), 'direct_matches': [], 'graph_matches': ['parser-C@1.4']}`

局限：合成文件和清单；无真实仓库、生产密钥、扫描器或SLSA认证。

## L48-02

实际SQLite备份恢复、删除决定重放、合法保留模型与合成供应商确认。

`python lab/b09b2b_labs.py L48-02`

实测输出：`{'after_deletion': [0, 0, 0], 'old_snapshot_resurrected': [1, 1, 1], 'after_replay': [0, 0, 0], 'other_subject_copies': [1, 1, 1], 'ledger': [('U1', 6000, 'restricted_accounting'), ('U2', 4000, 'ordinary')], 'replay_idempotent': True, 'before_confirmation': False, 'after_confirmation': True}`

局限：本地合成数据，无真实认证、供应商协议、法律裁定或加密备份。

## L49-02

确定性队列与延迟分位数模型。

`python lab/b10a1_labs.py L49-02`

实测输出：`{'open_normal': {'p95_ms': 10, 'max_wait_ms': 0, 'within_25_ms': 10}, 'open_burst': {'p95_ms': 55, 'max_wait_ms': 45, 'within_25_ms': 4}, 'closed_one_client': {'p95_ms': 10, 'max_wait_ms': 0, 'within_25_ms': 10}, 'equal_mean_ms': 295, 'p99_ms': [4000, 295]}`

局限：合成时钟与负载，不是实测服务器或随机排队模型验证。

## L50-02

共享容量、热点、冷缓存与队列积压模型。

`python lab/b10a2a_labs.py L50-02`

实测输出：`{'shared_caps_rps': [100, 200, 240, 240], 'n_plus_one': 4, 'n_plus_one_20pct_headroom': 5, 'hot_shard_limit_rps': 166.667, 'warm_db_reads_s': 100, 'cold_db_reads_s': 1000, 'cold_excess_s': 700, 'peak_backlog': 4000, 'backlog_after_13_min': 100, 'backlog_after_14_min': 0, 'ideal_drain_min': 13.333, 'fixed_cost_usd': 345.6, 'elastic_cost_usd': 201.6, 'saving_usd': 144.0, 'ideal_cores': 8}`

局限：合成数据及确定性算术，不是云服务器压测或费用报价。

## L51-02

合成业务结果、跨度并集、告警缺失判定与采样模型。

`python lab/b10a2b_labs.py L51-02`

实测输出：`{'http_error_pct': 0.0, 'overall_business_error_pct': 0.5, 'v42_business_error_pct': 50.0, 'span_sum_ms': 1650, 'span_union_ms': 1500, 'uncovered_root_ms': 300, 'alert_states': ['PAGE', 'NO_PAGE', 'UNKNOWN', 'NO_TRAFFIC'], 'sampling_all_missed_pct': 90.44, 'burn_rate': 14.4, 'budget_consumed_uniform_one_hour_pct': 2.0, 'base_label_combinations': 3600, 'with_user_label_upper_bound': 360000000}`

局限：合成数据及确定性算术，不是生产观测平台验证。

## L52-02

实际SQLite备份恢复与独立模拟渠道对账。

`python lab/b10b1_labs.py L52-02`

实测输出：`{'integrity': 'ok', 'missing_after_restore': ['B'], 'release_without_snapshot': False, 'release_wrong_amount': False, 'release_wrong_sku': False, 'release_existing_wrong_sku': False, 'release_after_reconcile': True, 'repeat_ok': True, 'final_orders': 2, 'final_cents': 11000, 'time_budget_minutes': 43.2, 'time_budget_consumed_pct': 23.15, 'request_budget_consumed_pct': 200, 'actual_recovery_point_lag_min': 18, 'rpo_15_met': False, 'actual_business_recovery_min': 50, 'rto_45_met': False}`

局限：隔离SQLite及合成渠道、时钟；不是生产恢复或支付验证。

## L53-02

实际SQLite条件更新、操作去重及合成恢复门禁。

`python lab/b10b2_labs.py L53-02`

实测输出：`{'wrong_environment': 'denied', 'expired': 'denied', 'stale': 'denied', 'approved_revision': 8, 'replay': 'no_extra_write', 'id_conflict': 'denied', 'mutation_count': 1, 'audit_count': 7, 'healthy_unreconciled_release': False, 'all_three_release_conditions': True, 'modeled_waiting_slots': [200, 4], 'modeled_monthly_net_usd': 1600}`

局限：隔离SQLite与合成身份、时钟和业务证据；未验证云权限或分布式执行。

## L54-02

确定性分段成本、六周审查队列及TCO。

`python lab/b11a1_labs.py L54-02`

实测输出：`{'balance_cents': {5000: -1000000, 10000: 0, 12000: 400000, 12001: -199800, 13000: 0}, 'two_seats': {'generated': 72, 'accepted': 72, 'pending': 0}, 'three_seats': {'generated': 108, 'accepted': 72, 'pending': 36}, 'tco_dollars_A_B': {3: (12700, 10500), 12: (20800, 24000)}}`

局限：合成需求与成本；无真实模型、账单或市场结果。

## L55-02

确定性现金流、约束组合与条件投资策略。

`python lab/b11a2_labs.py L55-02`

实测输出：`{'base_npv': 826.45, 'low_npv': -6115.7, 'delay_npv': -1066.87, 'break_even_annual': 11523.81, 'best_portfolio': (13500, ('B', 'C'), 10000, 8), 'direct': 909.09, 'perfect_pilot': 1636.36, 'noisy_pilot': 363.64, 'perfect_max_fee': 2727.27, 'noisy_max_fee': 1454.55, 'noisy_signal_values': [5200, -3200]}`

局限：合成现金流及概率；无实际投资、账单或市场结果。

## L56-02

精确成本比较与SQLite/JSON迁移。

`python lab/b11b1_labs.py L56-02`

实测输出：`{'cost_10k': [55200, 32800, 36400], 'cost_50k': [64800, 109600, 65200], 'crossovers': [13000.0, 23333.33, 49166.67], 'expected_exit': 3600, 'bad_aggregate': (2, 11000), 'mismatched_ids': ['A', 'B'], 'corrected_rows': 2, 'repeat_rows': 2}`

局限：合成成本和本地迁移；未测试实际供应商或许可合规。

## L57-02

精确债务经济模型及版本化退款规则实验。

`python lab/b11b2_labs.py L57-02`

实测输出：`{'npv_by_frequency': {3: -31492.11, 15: -7618.33, 20: 2329.08, 30: 22223.89}, 'break_even': 18.8293, 'delayed_npv': -6761.83, 'propagation_hours': [24, 36, 48, 60], 'residual_hours': [12, 12, 12, 12], 'migration_hours': 80, 'net_hours_released': 40, 'risk_additive': 700, 'risk_union': 500, 'missed_update': [('seller', 'v2', 2400, 3000)], 'shared_policy_mismatches': [], 'unversioned_history_mismatches': [('buyer', 'v1', 3000, 2400), ('support', 'v1', 3000, 2400), ('seller', 'v1', 3000, 2400)]}`

局限：合成成本、概率及纯函数；不验证真实支付、并发、授权或实际收益。

## L58-02

精确条件现金流及独立交接实验。

`python lab/b11b3_labs.py L58-02`

实测输出：`{'npv_before_price': [158948.16, 62584.52, 26220.89], 'A_B_gap': 96363.64, 'npv_after_price': [58948.16, -37415.48], 'expected_loss_reduction': 7500, 'presence_only_accepts_bad_packages': True, 'rights_missing': 'rejected', 'approved_digest_wrong_output': 'rejected', 'correct_clean_run': 'accepted', 'tampered_data': 'rejected'}`

局限：合成权利标记及本地运行；不验证法律所有权或生产接管。

## L59-02

概率、缓存和验收门禁的确定性模型。

`python lab/b12a1_labs.py L59-02`

实测输出：`{'wrong_candidate_T1': 0.665241, 'wrong_candidate_T0.5': 0.866813, 'attention_weighted': 14.25, 'KV_GiB': [1, 4, 16], 'four_128Ki_tokens_GiB': 64, 'latency_s': [18, 15], 'A_pass': 4, 'A_critical': False, 'B_pass': 3, 'B_critical': True}`

局限：合成概率和任务结果；无真实模型或硬件压测。

## L60-02

实际临时Python入口、检索和单位验收成本模型。

`python lab/b12a2_labs.py L60-02`

实测输出：`{'candidate_1': [True, True, False, False], 'candidate_2': [False, True, False, True], 'expected': [False, True, False, True], 'candidate_1_pass': 2, 'candidate_2_pass': 4, 'precision_recall': [[0.4, 0.5], [0.5, 1.0]], 'cost_per_acceptance': [12.5, 7.6], 'independent_three_attempts': 0.875}`

局限：固定候选补丁与合成数据；无真实模型或生产仓库。

## L61-02

真实SQLite日志与外部服务模拟、代次检查及预算成本。

`python lab/b12b1_labs.py L61-02`

实测输出：`{'reports': 1, 'journal': 'done', 'changed_request_rejected': True, 'stale_writes': 0, 'current_writes': 1, '8_rounds': (4.1, 4.46, 5.575), '5_rounds': (3.5, 4.1, 5.125)}`

局限：模拟中断与接管；无真实模型、并发租约或供应商。

## L62-02

共享错误规格、独立验收、受控模拟写入及相关概率模型。

`python lab/b12b2_labs.py L62-02`

实测输出：`{'shared_passes': [3, 3], 'independent_counterexamples': [('July', 15)], 'corrected_passes': 3, 'authorized_state': {'sandbox:A': 1, 'sandbox:B': 0}, 'joint_miss_percent': [13.6, 10.72, 10.144], 'marginal_benefit_usd': [14.4, 2.88], 'first_benefit_per_candidate_at_10pct': 1.44, 'stale_evidence_rejected': True}`

局限：固定教学数据；无真实模型、支付系统或实际攻击。

## L63-02

授权检索、事实版本与发布门禁、路由成本及分层回归。

`python lab/b12b3_labs.py L63-02`

实测输出：`{'retrieved': ['A1'], 'unsupported_claim': 'denied', 'cross_tenant': 'denied', 'stale_approval': 'denied', 'digest_mismatch': 'denied', 'publication_count': 1, 'replay': 'duplicate', 'changed_payload': 'conflict', 'revoked_high_score': 'excluded', 'direct_100k_usd': 450, 'routed_usd': 45, 'strong_usd': 99, 'accepted': 950, 'routed_unit_usd': 0.04737, 'strong_unit_usd': 0.10421, 'baseline_pct': 90.9, 'candidate_pct': 94.5, 'protected_pct': 90.0, 'rollout': 'denied'}`

局限：真实本地SQLite与合成数据；无真实模型、向量索引、并发或生产授权验证。

## L64-02

双资源组合与角色隔离、版本及发布门禁。

`python lab/b13a1_labs.py L64-02`

实测输出：`{'portfolio': (62, 22, 14, 6, 2), 'extra_decision_hour': (66, 15, 6, 6, 3), 'extra_review_hour': (66, 26, 18, 6, 2), 'low_risk_first': (54, 25, 18, 6, 1), 'gate': {'self_review': 'no_independent_evidence', 'wrong_verifier': 'no_independent_evidence', 'stale_revision': 'no_independent_evidence', 'wrong_approver': 'no_current_approval', 'expired': 'no_current_approval', 'wrong_environment': 'no_current_approval', 'wrong_release_role': 'wrong_release_role', 'valid': 'released', 'retry': 'duplicate', 'different_operation': 'already_released', 'conflict': 'operation_conflict'}, 'release_count': 1}`

局限：本地SQLite与合成角色；无真实IAM、签名、并发或外部发布验证。

## L65-02

规则选择、撤权、交接清单与上下文预算。

`python lab/b13a2_labs.py L65-02`

实测输出：`{'old_policy': ('D17', 500), 'new_policy': ('D19', 300), 'conflict': 'BLOCK_CONFLICT_OR_MISSING', 'visible': ['R1'], 'after_revoke': [], 'intact': 'READY_TO_VERIFY', 'stale': 'BLOCK_EVIDENCE', 'changed': 'BLOCK_ARTIFACT', 'missing': 'BLOCK_ARTIFACT', 'tampered': 'BLOCK_PACKET', 'net_6': '-1/2', 'net_7': '3/4', 'required_tokens_recency': 1500, 'required_tokens_priority': 6000}`

局限：本地SQLite、真实文件与合成规则；无真实IAM、签名、并发、模型或生产发布验证。

## L66-02

任务DAG、真实Git工作区与组合验收。

`python lab/b13b1_labs.py L66-02`

实测输出：`{'earliest_finish': {'A': 2, 'B': 5, 'C': 4, 'D': 6}, 'cycle_rejected': True, 'serial_hours': 8, 'parallel_hours': 6, 'backlog_after_four_weeks': {12: 0, 18: 24, 24: 48}, 'baseline': 500, 'A': 700, 'B': 700, 'clean_text_merge': True, 'combined': 900, 'combined_pass': False, 'revised_combination': 800, 'revised_pass': True, 'stale_evidence_rejected': True, 'independent_branch_evidence_rejected': True}`

局限：本地Git、合成规则；无真实托管合并队列、Agent并发或生产验证。

## L67-02

独立样本、指定变异与证据绑定。

`python lab/b13b2_labs.py L67-02`

实测输出：`{'narrow_killed': '0/4', 'expanded_killed': '4/4', 'equivalent_survives': True, 'counterexamples': {'boundary': ['exact'], 'prior': ['over_cap'], 'authorization': ['unauthorized'], 'settlement': ['unsettled']}, 'correct_pass': '6/6', 'stale_revision_policy_fixture_and_self_review': 'rejected', 'precision': '8/27', 'residual_given_negative': '2/173', 'net_teaching_dollars': 76380}`

局限：纯函数教学标本；无真实模型、支付、并发或身份认证。

## L68-02

事务门禁、预算、审批绑定、撤销与审计。

`python lab/b13b3_labs.py L68-02`

实测输出：`{'decisions': {'allow': 2, 'approval': 3, 'approval_key': 1, 'budget_or_count': 1, 'duplicate': 2, 'environment': 1, 'expired': 1, 'key_conflict': 1, 'per_action_cap': 1, 'revoked_or_stale': 3, 'scope': 1}, 'effects': 2, 'spent_cents': 3000, 'generation': 8, 'active': False, 'manual_minutes_before_after_saved': [750, 210, 540]}`

局限：本地SQLite顺序教学实验；无真实身份认证、外部令牌撤销、支付或并发测试。

## L69-02

四工位队列、部署指标、返工与决策负荷、成本。

`python lab/b13b4_labs.py L69-02`

实测输出：`{'flow': [(50, 350, [0, 300, 20, 30]), (50, 750, [0, 700, 20, 30]), (50, 0, [0, 0, 0, 0]), (80, 320, [0, 300, 20, 0]), (90, 310, [0, 300, 0, 10]), (30, 0, [0, 0, 0, 0])], 'metrics': ['6', '8', '60.0', '1/4', '1/4'], 'review_capacity': ['6', '105/16'], 'decision_minutes': (180, 116), 'unit_costs': ['40', '35', '80/3', '56']}`

局限：确定性合成数据及精确分数；无实际人员、随机到达、生产事件或安全控制。

## L70-02

订单快照、重复事件、退款与逐项对账。

`python lab/b14a1_labs.py L70-02`

实测输出：`{'snapshot_cents': 4280, 'stock': 0, 'capture': ['captured', 'duplicate_event', 'same_fact', 'mismatch', 'mismatch', 'payment_conflict', 'event_conflict'], 'unique_event_ids': 5, 'observations': 7, 'refund': ['recorded', 'duplicate', 'denied', 'conflict'], 'net_buyer_cents': 2390, 'seller_recovery_cents': 1575, 'contribution_after_refund_cents': 25, 'offsetting_errors': [10, -10], 'discount_allocation': [34, 33, 33], 'break_even_orders_per_day': [40, 80]}`

局限：本地SQLite顺序标本与合成渠道记录；无实际支付、签名、并发、银行流水或税务验证。

## L71-02

独立固定规格与行为基线、遗漏路径、陈旧写入及迁移成本。

`python lab/b14a2_labs.py L71-02`

实测输出：`{'missing_paths': ['nightly'], 'rule_delta': {'nightly': (1000, 900, 900)}, 'shadow_writes': 0, 'outcomes': ['accepted', 'stale_or_wrong_owner', 'replay', 'conflict', 'accepted', 'ceiling', 'stale_or_wrong_owner', 'invalid_amount'], 'refund_rows': 2, 'refund_total_cents': 300, 'year_costs_usd': [72000, 69000, 116000], 'incremental_with_incidents': 74000, 'payback_month': 11}`

局限：本地SQLite顺序标本；身份、规则、成本为合成；规格与实现同一作者；无并发、外部支付或分布式验证。

## L72-02

隔离恢复与合成渠道事实分类、授权补录及积压模型。

`python lab/b14a3_labs.py L72-02`

实测输出：`{'initial': {'match': 48, 'conflict': 2, 'missing': 50, 'local_only': 0}, 'repairs': [40, 0], 'order_collision_blocked': True, 'final': {'match': 88, 'conflict': 2, 'missing': 10, 'local_only': 0}, 'local_only_detected': True, 'snapshot_unchanged': True, 'provider_cents': 100000, 'backlog_hours': 4, 'overloaded_clearance': None, 'modeled_cost_usd': [3600, 2700]}`

局限：顺序本地SQLite，订单证据与规则为合成，同作者预期和实现；无真实渠道、并发、备份加密或合规验证。

## L73-02

版本化证据门禁、复核容量与现金情景。

`python lab/b14b1_labs.py L73-02`

实测输出：`{'initial': 'BLOCK missing B', 'stale_and_unverified': 'BLOCK', 'latest_failure': 'BLOCK D', 'new_version': 'BLOCK missing A', 'all_verified': 'PASS v2', 'expiry_and_new_unverified': 'BLOCK', 'cash_usd': [-11000, -2000, -13000, 2000], 'break_even_tasks': 120000, 'review_hours': '1250/3', 'gap_hours': '530/3', 'delayed_runway_months': '102/5'}`

局限：顺序本地SQLite与合成证据，同作者预期和实现；不验证实际身份、合同权利、模型质量或企业财务。

## L74-02

版本化升级事项、裁定容量与完整成本。

`python lab/b14b2_labs.py L74-02`

实测输出：`{'requests': 5, 'decision_groups': 4, 'approval_outcomes': ['blocked_role_or_evidence', 'blocked_role_or_evidence', 'approved', 'already_approved', 'stale_or_missing', 'blocked_role_or_evidence', 'approved', 'blocked_capacity'], 'current_approvals': 1, 'reopened': True, 'fully_loaded_usd': ['26', '140/9'], 'backlog_after_five_days': 10, 'recovery_queue': [10, 8, 6, 4, 2, 0], 'acceptance_ratios': ['2/5', '4/7']}`

局限：顺序本地SQLite与合成身份及证据，同作者预期和实现；不验证真实IAM、并发、模型或审批资格。

## L75-02

交易差异、租户反例、版本门禁与精确经济模型。

`python lab/b14b3_labs.py L75-02`

实测输出：`{'classifications': {'O1': 'match', 'O2': 'missing', 'O3': 'conflict'}, 'tenant_mutant_detected': True, 'release_gates': [False, True, False], 'unknown_policy': ['inquire', 'inquire', 'same_key_retry'], 'budget_usd': 45000, 'budget_feasible_routes': ['R', 'S'], 'S_headroom_usd': 17000, 'refund_net_equivalent_usd': [710, 1670], 'equivalent_payback_months': ['3800/71', '3800/167'], 'AI_net_equivalent_usd': [0, 500, 1500]}`

局限：本地SQLite顺序标本及合成数据；同作者预期与实现；无真实渠道、认证、并发、迁移或模型隐私验证。

Java 17兼容标本：CarrierSpecimen.java 与 CancelSpecimen.java。可用 JDK 17+ 在临时目录编译并运行。

