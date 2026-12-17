# 工程微实验 / Engineering micro-labs

Use Python 3.10+ after extracting the source bundle. No network or production data; L36-02 additionally requires Git. Predict, run, observe, explain. These assertions verify teaching models only.

`python lab/labs.py`

Legacy micro-lab compatibility: in labs.py, L15–L20 suffix -01 moved to -02; L26-02 moved to L26-03. Other scripts cited in chapters are unchanged. Old commands still run and report the canonical ID.

## L02-01

Predict free shipping at three threshold prices.

`python lab/labs.py L02-01`

Observed result: `[False, True, True]`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L04-01

Does editing source change an already captured snapshot?

`python lab/labs.py L04-01`

Observed result: `({'version': 1}, {'version': 2})`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L05-01

Compare potential undirected connections for 10 and 20 modules.

`python lab/labs.py L05-01`

Observed result: `[45, 190]`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L09-01

Can an old client accept a response with a required field removed?

`python lab/labs.py L09-01`

Observed result: `[True, False]`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L11-01

Predict discount at the boundary.

`python lab/labs.py L11-01`

Observed result: `[999, 900, 901]`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L13-01

Compare sequential search at the tail with a dictionary lookup (not a benchmark).

`python lab/labs.py L13-01`

Observed result: `(1000, 999)`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L15-02

Count orders per customer using a join.

`python lab/labs.py L15-02`

Observed result: `[(1, 2), (2, 0)]`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L16-02

A duplicate primary key must be rejected.

`python lab/labs.py L16-02`

Observed result: `'duplicate rejected'`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L17-02

Compare NULL with zero in SQL aggregates.

`python lab/labs.py L17-02`

Observed result: `(3, 2, 5, 2.5)`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L18-02

Inspect SQLite query-plan changes; a plan is not elapsed time.

`python lab/labs.py L18-02`

Observed result: `('SCAN t', 'SEARCH t USING COVERING INDEX ix (k=?)')`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L19-02

Query a separate backup after dropping the original table.

`python lab/labs.py L19-02`

Observed result: `(9,)`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L20-02

Does changing the source automatically update a cached value?

`python lab/labs.py L20-02`

Observed result: `({'price': 120}, {'price': 100})`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L21-01

Can a refunded order transition directly to shipped?

`python lab/labs.py L21-01`

Observed result: `['refunded', 'shipped']`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L22-01

Compare per-line and aggregate rounding.

`python lab/labs.py L22-01`

Observed result: `('0.03', '0.02')`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L24-01

Simulate two stale reads versus a conditional update.

`python lab/labs.py L24-01`

Observed result: `(2, [1, 0])`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L26-01

Record a simulated refund once per operation ID.

`python lab/labs.py L26-01`

Observed result: `{'R1': 500, 'R2': 200}`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L26-03

Roll back the order and its outbox event together.

`python lab/labs.py L26-03`

Observed result: `[0, 0]`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L32-01

Compare an additive change with removing a required field.

`python lab/labs.py L32-01`

Observed result: `'additive example passed; removal failed'`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L38-01

Can an incorrect function pass a test with a bad oracle?

`python lab/labs.py L38-01`

Observed result: `(True, False)`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L40-01

A passing path test can miss a boundary value.

`python lab/labs.py L40-01`

Observed result: `'101 passes; 100 violates intended >=100 rule'`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L44-01

Authentication does not bypass resource-ownership checks.

`python lab/labs.py L44-01`

Observed result: `[True, False]`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L46-01

Verify a changed message fails a simulated HMAC check.

`python lab/labs.py L46-01`

Observed result: `[True, False]`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L49-01

Compute a mean and nearest-rank p95 for slow-tail data.

`python lab/labs.py L49-01`

Observed result: `(214.0, 2000)`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L50-01

Compare mean sojourn time in an ideal M/M/1 model.

`python lab/labs.py L50-01`

Observed result: `[0.02, 0.05, 0.2]`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L52-01

Compute a 30-day 99.9% time-based error budget.

`python lab/labs.py L52-01`

Observed result: `43.2`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L55-01

Discount two annual $8k savings against $20k initial cost.

`python lab/labs.py L55-01`

Observed result: `-6115.7`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L63-01

Compare model call count and unit cost.

`python lab/labs.py L63-01`

Observed result: `300.0`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L66-01

Compute the critical path of a simple fork/join.

`python lab/labs.py L66-01`

Observed result: `8`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L67-01

Compare independent errors with a perfectly shared error.

`python lab/labs.py L67-01`

Observed result: `[0.010000000000000002, 0.1]`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L69-01

Ten produced and four approved daily: backlog after five days?

`python lab/labs.py L69-01`

Observed result: `30`

Debrief: Which assumptions limit the conclusion? What further evidence is needed in production?

## L23-01

Local rollback does not reverse a simulated independent refund.

`python lab/lab23.py`

## L28-01

Isolate a provider field-name change.

`python lab/lab28.py`

## L02-02

Thresholds, item versus aggregate rounding, missing values.

`python lab/b01_labs.py L02-02`

Observed output: `{'per_item': '5.01', 'aggregate': '5.00', 'binary_sum': '0.30000000000000004', 'decimal_sum': '0.3', 'missing_is_zero': False, 'boundary_cases': 5}`

Limitation: isolated teaching lab; not production acceptance.

## L03-01

Cache hits, transfer and Amdahl model.

`python lab/b01_labs.py L03-01`

Observed output: `{'cache_ns': [6.0, 18.0], 'one_gpu_ms': 32, 'ten_gpu_ms': 50, 'ten_cpu_ms': 200, 'speedup': [3.571, 1.818]}`

Limitation: isolated teaching lab; not production acceptance.

## L04-02

Execute temporary source and a release copy.

`python lab/b01_labs.py L04-02`

Observed output: `{'source_and_release_before': ['v2', 'v1'], 'release_after': 'v2'}`

Limitation: isolated teaching lab; not production acceptance.

## L05-02

Common contract, changed fields and invalid input.

`python lab/b01_labs.py L05-02`

Observed output: `{'stable_contract': {'amount_minor': 850, 'currency': 'USD'}, 'invalid_quotes_rejected': 2, 'six_change_saving_usd': 1400}`

Limitation: isolated teaching lab; not production acceptance.

## L06-01

Identical timeout, different ledgers and deduplicated retry.

`python lab/b02_labs.py L06-01`

Observed output: `{'same_client_observation': 'timeout', 'possible_prior_ledger_amounts': [0, 2400], 'deduplicated_retry_amount_minor': 2400, 'serial_ms': 700}`

Limitation: local teaching model, no production, network, payment or cloud connection.

## L07-01

Initial HTML, static and checkout prices.

`python lab/b02_labs.py L07-01`

Observed output: `{'shell_text': [], 'static_text': ['Blue mug', '$24.00'], 'price_minor': [2400, 2600], 'ideal_transfer_saving_seconds': 1}`

Limitation: local teaching model, no production, network, payment or cloud connection.

## L08-01

Trusted roles and business policy; forged input.

`python lab/b02_labs.py L08-01`

Observed output: `{'role_results': ['accepted', 'accepted', 'forbidden'], 'shipped': 'policy_denied', 'first_year_shared_cost_usd': 3900}`

Limitation: local teaching model, no production, network, payment or cloud connection.

## L09-02

Idempotency keys and conflicts; compatible parsing.

`python lab/b02_labs.py L09-02`

Observed output: `{'effect_minor': 2400, 'different_amount': 'conflict', 'strict_additive_compatible': False, 'tolerant_additive_compatible': True}`

Limitation: local teaching model, no production, network, payment or cloud connection.

## L10-01

Temporary and persistent data, cache isolation.

`python lab/b02_labs.py L10-01`

Observed output: `{'ephemeral_removed': True, 'persistent_retained': True, 'unsafe_cache_leak_simulated': True, 'private_cache_bypassed': True, 'costs_usd': [800, 630]}`

Limitation: local teaching model, no production, network, payment or cloud connection.

## L11-02

Shipping rule order, accumulator and shared list.

`python lab/b03_labs.py L11-02`

Observed output: `{'shipping_cents': [500, 0, 1500], 'wrong_remote_cents': 0, 'cart_totals': [8700, 3900, 4800], 'shared_tag': ['handmade', 'sale']}`

Limitation: local teaching specimens; no production data, real authentication or payment.

## L12-01

Object state, interface quotations and failure semantics.

`python lab/b03_labs.py L12-01`

Observed output: `{'independent_stock': [3, 10], 'aliased_stock': 2, 'quotes_cents': [500, 1100], 'wrong_failure': 0, 'explicit_failure': ['unavailable', None]}`

Limitation: local teaching specimens; no production data, real authentication or payment.

## L13-02

Linear/binary lookup, composite keys and costs.

`python lab/b03_labs.py L13-02`

Observed output: `{'last': ((True, 1024), (True, 11)), 'missing': ((False, 1024), (False, 11)), 'composite_key_records': 2, 'break_even_queries': 10000}`

Limitation: local teaching specimens; no production data, real authentication or payment.

## L14-01

Isolated SQLite, trusted identity, time boundaries and configuration.

`python lab/b03_labs.py L14-01`

Observed output: `{'untrusted_field_found_order': True, 'trusted_identity_found_order': False, 'boundary_48h': True, 'after_boundary': False, 'override_changes_eligibility': True}`

Limitation: local teaching specimens; no production data, real authentication or payment.

## L15-01

Historical snapshots and catalog repricing.

`python lab/b04a_labs.py L15-01`

Observed output: `{'current': 14000, 'snapshot': 10000, 'unprotected_snapshot_after_edit': 12000}`

Limitation: synthetic in-memory SQLite; not production acceptance.

## L16-01

Composite foreign keys, nullability and uniqueness.

`python lab/b04a_labs.py L16-01`

Observed output: `{'rejected': ['duplicate', 'orphan', 'mismatch', 'missing_qty'], 'check_only_allows_null': True, 'order_unique_indexes': 2, 'foreign_key_check': 'clean'}`

Limitation: synthetic in-memory SQLite; not production acceptance.

## L17-01

Join fanout, preaggregation, NULL and binding.

`python lab/b04a_labs.py L17-01`

Observed output: `{'correct': 20000, 'fanout': 70000, 'distinct_amount': 10000, 'preaggregated': [('O1', 10000, 2, 3), ('O2', 10000, 1, 1)], 'left_join': [('A', 2, 2), ('B', 0, 1), ('C', 0, 1)], 'where_filtered': [('A', 2)], 'null_counts': (0, 1), 'bound_literal_matches': 0}`

Limitation: synthetic in-memory SQLite; not production acceptance.

## L18-01

Index plans, read snapshots and writer contention.

`python lab/b04b_labs.py L18-01`

Observed output: `{'before': ['SCAN orders', 'USE TEMP B-TREE FOR ORDER BY'], 'after': ['SEARCH orders USING COVERING INDEX idx_seller_time (seller_id=? AND created_at>?)'], 'matching_rows': 110, 'snapshot': [7, 7, 9], 'second_writer_busy': True}`

Limitation: SQLite and in-memory teaching models; not actual Redis, Elasticsearch or production acceptance.

## L19-01

Compatible backfill, exception isolation and independent restore.

`python lab/b04b_labs.py L19-01`

Observed output: `{'backfill_changes': [1, 0], 'unknown_currency': [2], 'live_total': 102199, 'restored_rows': [(1, 10000, 'USD'), (2, 2200, None)], 'integrity': 'ok'}`

Limitation: SQLite and in-memory teaching models; not actual Redis, Elasticsearch or production acceptance.

## L20-01

Stale cache, reordered versions, rebuild and recall.

`python lab/b04b_labs.py L20-01`

Observed output: `{'stale_price': 100, 'authority_price': 120, 'version_after_reorder': 2, 'missing_before_rebuild': ['B'], 'rebuild_equal': True, 'cosine': [0.8, 0.0], 'recall_at_10': 0.8}`

Limitation: SQLite and in-memory teaching models; not actual Redis, Elasticsearch or production acceptance.

## L21-02

Late, duplicate, conflicting and illegal transitions; notification identity versus capture identity.

`python lab/b05a_labs.py L21-02`

Observed output: `{'duplicate': 'no change', 'conflict': 'detected', 'unauthorized': 'denied', 'same_object_cents': 4000, 'distinct_objects_cents': 8000, 'late_state': 'C', 'late_cases': [('late-payment', 'pay-1'), ('extra-payment', 'pay-2')]}`

Limitation: local models and SQLite; not production-engine isolation or payment validation.

## L22-02

Refund reservation, confirmation and rounding conservation.

`python lab/b05a_labs.py L22-02`

Observed output: `{'unknown_available': 1000, 'confirmed': 3000, 'available_after_failure': 1000, 'discounts': [34, 33, 33], 'net': 200}`

Limitation: local models and SQLite; not production-engine isolation or payment validation.

## L24-02

Forced stale reads, actual SQLite two-connection conditional writes, and write-skew model.

`python lab/b05a_labs.py L24-02`

Observed output: `{'stale_orders': 2, 'conditional_affected': [1, 0], 'safe_orders': 1, 'two_connection_affected_sorted': [0, 1], 'write_skew_on_call': 0, 'common_order': ('X', 'Y')}`

Limitation: local models and SQLite; not production-engine isolation or payment validation.

## L25-02

Partition, reordered versions and backlog arithmetic.

`python lab/b05b_labs.py L25-02`

Observed output: `{'stale': 1, 'rejected': None, 'recovered': (2, 0), 'backlog': 12000, 'drain_seconds': 600}`

Limitations: in-memory models and temporary SQLite files; no actual network, broker or payment.

## L26-02

Independent SQLite provider ledger, lost response, atomic local capacity and outbox, rollback, redelivery, inbox content conflict and reconciliation.

`python lab/b05b_labs.py L26-02`

Observed output: `{'delivery_count': 2, 'local_effects': 1, 'parameter_conflict': True, 'local_over_capacity': 'rejected', 'inbox_payload_conflict': 'detected', 'confirmed_reserved_available': (3000, 0, 1000), 'wrong_key_negative_total': 6000}`

Limitations: in-memory models and temporary SQLite files; no actual network, broker or payment.

## L27-02

Model dependency failure and call counts.

`python lab/b06a_labs.py L27-02`

Observed output: `{'provider_down_sync': (0, 0, 103), 'provider_down_projection': (100, 0, 3), 'healthy_both_confirm_checkout': True}`

Limitations: teaching model and temporary SQLite; no actual network or payment.

## L29-02

SQLite order snapshot, concurrent conditional updates and refund reservations.

`python lab/b06a_labs.py L29-02`

Observed output: `{'catalog_price': 5000, 'order_snapshot': 4000, 'naive_checks_both_pass': True, 'atomic_success_count': 1, 'new_reservations': 1, 'available': 1000}`

Limitations: teaching model and temporary SQLite; no actual network or payment.

## L30-02

Architecture cost, reordered snapshots and backlog arithmetic.

`python lab/b06b_labs.py L30-02`

Observed output: `{'whole': 3000, 'split': 2600, 'net': -250, 'success': '0.997002999', 'snapshot': (9, 4500), 'backlog': 1200, 'catchup_seconds': 60}`

Limitations: local teaching models and in-memory SQLite; no real network or payment, not production migration acceptance.

## L31-02

Payment adapter outcome contracts and versioned fees.

`python lab/b06b_labs.py L31-02`

Observed output: `{'sync': 'CAPTURED', 'async_result': 'PENDING', 'bad_mapping_detected': True, 'unknown_calls': ['O3'], 'old_fee': 1000, 'new_fee': 800}`

Limitations: local teaching models and in-memory SQLite; no real network or payment, not production migration acceptance.

## L32-02

SQLite conditional backfill, per-key reconciliation and old-reader failure.

`python lab/b06b_labs.py L32-02`

Observed output: `{'sqlite': '3.46.1', 'backfill_rows': [0, 1], 'states': [('A', 'REFUNDED'), ('B', 'NEW')], 'equal_total_wrong_keys': True, 'old_reader_blocked': True}`

Limitations: local teaching models and in-memory SQLite; no real network or payment, not production migration acceptance.

## L33-02

Publication decision table, zero and permission rejection.

`python lab/b07a_labs.py L33-02`

Observed output: `{'cases_passed': 10, 'zero_expected': 0, 'truthiness_bug': 500, 'suspended_preserved': 'DRAFT'}`

Limitations: local teaching model and in-memory SQLite; no real identity service, payment or production migration.

## L34-02

SQLite historical policy references, deletion protection, ownership and time boundary.

`python lab/b07a_labs.py L34-02`

Observed output: `{'sqlite': '3.46.1', 'wrong': [('A', 14), ('B', 14)], 'correct': [('A', 30), ('B', 14)], 'protected': 2, 'foreign_buyer': None, 'boundary': [False, True, True, False, False]}`

Limitations: local teaching model and in-memory SQLite; no real identity service, payment or production migration.

## L35-02

WIP limit, review queue conservation and rework.

`python lab/b07b_labs.py L35-02`

Observed output: `{'unlimited': {'finished': 25, 'started_waiting': 75, 'unstarted': 0, 'daily': [(1, 20, 5, 15, 0), (2, 20, 5, 30, 0), (3, 20, 5, 45, 0), (4, 20, 5, 60, 0), (5, 20, 5, 75, 0)]}, 'limited': {'finished': 25, 'started_waiting': 5, 'unstarted': 70, 'daily': [(1, 10, 5, 5, 10), (2, 5, 5, 5, 25), (3, 5, 5, 5, 40), (4, 5, 5, 5, 55), (5, 5, 5, 5, 70)]}, 'rework': {'finished': 20, 'started_waiting': 6, 'unstarted': 74, 'daily': [(1, 10, 4, 6, 10), (2, 4, 4, 6, 26), (3, 4, 4, 6, 42), (4, 4, 4, 6, 58), (5, 4, 4, 6, 74)]}}`

Limitations: L35 fixed-queue model; L36 requires Git, uses a temporary repository without network, hosting platform, real payment or deployment.

## L36-02

Real temporary Git repository: clean merge fails independent shipping acceptance; correction passes.

`python lab/b07b_labs.py L36-02`

Observed output: `{'git': 'git version 2.47.3', 'branch_totals_cents': [5000, 5500], 'merge_parents': 2, 'both_ancestors': True, 'merge_total_cents': 4500, 'expected_cents': 5000, 'fixed_total_cents': 5000, 'distinct_commit_ids': True, 'clean_worktree': True}`

Limitations: L35 fixed-queue model; L36 requires Git, uses a temporary repository without network, hosting platform, real payment or deployment.

## L37-02

Execute temporary artifacts, check rollback compatibility and digests.

`python lab/b07b2_labs.py L37-02`

Observed output: `{'artifact_promoted': True, 'old_reader_exit': 2, 'state_preserved': True, 'compatible_reader': 'CAPTURED', 'modified_digest_rejected': True, 'expected_additional_failures_full': 180, 'expected_additional_failures_canary': 18, 'aggregate_failure_percent': 0.95, 'no_trigger_50_probability': 0.605}`

Limitations: local temporary directory, no actual deployment, network or payment.

## L38-02

Independent oracle and finite-state counterexample search.

`python lab/b08a_labs.py L38-02`

Observed output: `{'circular_passed': 6, 'independent_failures_seconds': [1209601, 1296000], 'corrected_passed': 6, 'split_reachable_states': 11, 'split_counterexample': (('1:NEW->CHECKED', '2:NEW->CHECKED', '1:CHECKED->RESERVED', '2:CHECKED->RESERVED'), 12000), 'atomic_reachable_states': 5, 'atomic_counterexample': None, 'atomic_rejections_without_mutation': 2}`

Limitations: finite-state teaching model, fictional provider contract and local SQLite; no production validation or formal proof.

## L39-02

Permissive double, strict teaching contract, real SQLite commit and rollback.

`python lab/b08a_labs.py L39-02`

Observed output: `{'permissive_observed_cents': 60, 'strict_rejected_wrong': True, 'strict_accepted_correct': True, 'exceptions_observed': 2, 'persisted_after_faults': [('early', 6000)], 'duplicate_rejected': True, 'sqlite_version': '3.46.1', 'serial_seconds_before': 352, 'serial_seconds_after': 207, 'serial_seconds_saved': 145}`

Limitations: finite-state teaching model, fictional provider contract and local SQLite; no production validation or formal proof.

## L40-02

Explicit decision exits, four manual mutants and pairwise enumeration.

`python lab/b08b1_labs.py L40-02`

Observed output: `{'decision_exits_each_suite': '2/2', 'killed': [[], ['nonzero_free', 'wrong_fee'], ['strict_threshold', 'nonzero_free', 'wrong_fee', 'allow_negative']], 'pair_counts': [4, 4, 4], 'missing_triples': [(0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 1)]}`

Limitations: local teaching model, no actual coverage tool or automated mutation engine.

## L41-02

Three-entry direct AST scan, executed behavior and candidate digest.

`python lab/b08b2_labs.py L41-02`

Observed output: `{'inventory': 3, 'direct_calls': ['new_api', 'seller_portal'], 'old_pass': 5, 'old_failure': [('legacy_task', 'store_B', True, (6000,))], 'new_pass': 6, 'old_digest_matches_new': False}`

Limitations: temporary Python files and in-memory models; no real payment or general security analysis.

## L42-02

Independent simulated ledgers: rekeying, stable ID and duplicate local recording.

`python lab/b08b2_labs.py L42-02`

Observed output: `{'new_id': (12000, 6000, 2, 1), 'stable_id': (6000, 6000, 1, 1), 'duplicate_local': (6000, 12000, 1, 2), 'diagnoses': ['provider_duplicate', 'one_each', 'local_duplicate']}`

Limitations: temporary Python files and in-memory models; no real payment or general security analysis.

## L43-02

Predict and enumerate harm probabilities for independent controls and common causes.

`python lab/b09a1_labs.py L43-02`

Observed output: `{'risk_basis_points': {'single': 1000, 'independent': 50, 'common_cause': 249, 'shared_policy': 1000}, 'expected_loss_cents_per_attempt': {'single': 100000, 'independent': 5000, 'common_cause': 24900, 'shared_policy': 100000}}`

Limitations: deterministic synthetic probabilities, not measured attack probabilities or production acceptance.

## L44-02

Predict cross-store reads, revoked exports and denied delivery of an already-created private result; run isolated SQLite and inspect persisted records.

`python lab/b09a2_labs.py L44-02`

Observed output: `{'role_only_cross_store': True, 'scoped_cross_store': False, 'revoked_export': False, 'revoked_delivery': False, 'cross_requester_delivery': False, 'persisted_exports': [('allowed', 'synthetic B'), ('already-made', 'synthetic A')]}`

Limitations: trusted identity fixtures, sequential SQLite; no real authentication, concurrency, file delivery or production data.

## L45-02

Legitimate punctuation, parameter binding, resource scope, markup parsing and fictional request intent.

`python lab/b09a2b_labs.py L45-02`

Observed output: `{'bad_query': 'syntax_error', 'bound_shops': ['A', 'B'], 'scoped_shops': ['A'], 'raw_tags': ['b'], 'escaped_tags': [], 'literal_text': '<b>linen</b>', 'identity_only_effects': 2, 'combined_policy_effects': 1}`

Limitations: local SQLite, HTMLParser and Boolean model; no actual browser security test, authentication or network.

## L46-02

Authenticated encryption with object binding, mutation rejection, key retirement and historical backups; repeated HMAC messages. Requires cryptography (requirements.txt).

`python lab/b09b1_labs.py L46-02`

Observed output: `{'swapped_rejected': True, 'modified_rejected': True, 'current_readable_after_retirement': 2, 'backup_unavailable_after_retirement': 2, 'message_checks': [True, True, False], 'modeled_effects': 1}`

Limitations: actual AESGCM/HMAC library calls and in-memory teaching model; no KMS, real identity, provider protocol, payment or network.

## L47-02

Actual Ed25519 signatures, subject digest, input policy and synthetic dependency graph.

`python lab/b09b2a_labs.py L47-02`

Observed output: `{'approved': (True, True, True, True, True), 'disallowed_input': (True, True, False, True, False), 'unknown_key': (False, True, True, True, False), 'modified_artifact': (True, False, True, True, False), 'direct_matches': [], 'graph_matches': ['parser-C@1.4']}`

Limitations: synthetic files and inventory; no real repository, production key, scanner or SLSA certification.

## L48-02

Actual SQLite backup/restore, disposition replay, restricted retention model and synthetic supplier confirmation.

`python lab/b09b2b_labs.py L48-02`

Observed output: `{'after_deletion': [0, 0, 0], 'old_snapshot_resurrected': [1, 1, 1], 'after_replay': [0, 0, 0], 'other_subject_copies': [1, 1, 1], 'ledger': [('U1', 6000, 'restricted_accounting'), ('U2', 4000, 'ordinary')], 'replay_idempotent': True, 'before_confirmation': False, 'after_confirmation': True}`

Limitations: synthetic local data; no actual authentication, provider protocol, legal determination or encrypted backup.

## L49-02

Deterministic queue and latency quantile model.

`python lab/b10a1_labs.py L49-02`

Observed output: `{'open_normal': {'p95_ms': 10, 'max_wait_ms': 0, 'within_25_ms': 10}, 'open_burst': {'p95_ms': 55, 'max_wait_ms': 45, 'within_25_ms': 4}, 'closed_one_client': {'p95_ms': 10, 'max_wait_ms': 0, 'within_25_ms': 10}, 'equal_mean_ms': 295, 'p99_ms': [4000, 295]}`

Limitations: synthetic clock and workload; no server benchmark or stochastic queue validation.

## L50-02

Shared capacity, hotspot, cold cache and backlog model.

`python lab/b10a2a_labs.py L50-02`

Observed output: `{'shared_caps_rps': [100, 200, 240, 240], 'n_plus_one': 4, 'n_plus_one_20pct_headroom': 5, 'hot_shard_limit_rps': 166.667, 'warm_db_reads_s': 100, 'cold_db_reads_s': 1000, 'cold_excess_s': 700, 'peak_backlog': 4000, 'backlog_after_13_min': 100, 'backlog_after_14_min': 0, 'ideal_drain_min': 13.333, 'fixed_cost_usd': 345.6, 'elastic_cost_usd': 201.6, 'saving_usd': 144.0, 'ideal_cores': 8}`

Limitations: synthetic inputs and deterministic arithmetic; no cloud benchmark or invoice.

## L51-02

Synthetic business outcomes, span union, missing-aware alerts and sampling.

`python lab/b10a2b_labs.py L51-02`

Observed output: `{'http_error_pct': 0.0, 'overall_business_error_pct': 0.5, 'v42_business_error_pct': 50.0, 'span_sum_ms': 1650, 'span_union_ms': 1500, 'uncovered_root_ms': 300, 'alert_states': ['PAGE', 'NO_PAGE', 'UNKNOWN', 'NO_TRAFFIC'], 'sampling_all_missed_pct': 90.44, 'burn_rate': 14.4, 'budget_consumed_uniform_one_hour_pct': 2.0, 'base_label_combinations': 3600, 'with_user_label_upper_bound': 360000000}`

Limitations: synthetic inputs and deterministic arithmetic; no production observability validation.

## L52-02

Real SQLite backup and restore with simulated independent payment reconciliation.

`python lab/b10b1_labs.py L52-02`

Observed output: `{'integrity': 'ok', 'missing_after_restore': ['B'], 'release_without_snapshot': False, 'release_wrong_amount': False, 'release_wrong_sku': False, 'release_existing_wrong_sku': False, 'release_after_reconcile': True, 'repeat_ok': True, 'final_orders': 2, 'final_cents': 11000, 'time_budget_minutes': 43.2, 'time_budget_consumed_pct': 23.15, 'request_budget_consumed_pct': 200, 'actual_recovery_point_lag_min': 18, 'rpo_15_met': False, 'actual_business_recovery_min': 50, 'rto_45_met': False}`

Limitations: isolated SQLite and simulated channel and clock; no production recovery or payment validation.

## L53-02

Real SQLite conditional update, operation deduplication and synthetic recovery gate.

`python lab/b10b2_labs.py L53-02`

Observed output: `{'wrong_environment': 'denied', 'expired': 'denied', 'stale': 'denied', 'approved_revision': 8, 'replay': 'no_extra_write', 'id_conflict': 'denied', 'mutation_count': 1, 'audit_count': 7, 'healthy_unreconciled_release': False, 'all_three_release_conditions': True, 'modeled_waiting_slots': [200, 4], 'modeled_monthly_net_usd': 1600}`

Limitations: isolated SQLite and synthetic identity, clock and business evidence; no cloud IAM or distributed execution validation.

## L54-02

Deterministic piecewise costs, six-week review queue and TCO.

`python lab/b11a1_labs.py L54-02`

Observed output: `{'balance_cents': {5000: -1000000, 10000: 0, 12000: 400000, 12001: -199800, 13000: 0}, 'two_seats': {'generated': 72, 'accepted': 72, 'pending': 0}, 'three_seats': {'generated': 108, 'accepted': 72, 'pending': 36}, 'tco_dollars_A_B': {3: (12700, 10500), 12: (20800, 24000)}}`

Limitations: synthetic demand and cost; no real model, invoice or market outcomes.

## L55-02

Deterministic cash flows, constrained portfolios and conditional investment policies.

`python lab/b11a2_labs.py L55-02`

Observed output: `{'base_npv': 826.45, 'low_npv': -6115.7, 'delay_npv': -1066.87, 'break_even_annual': 11523.81, 'best_portfolio': (13500, ('B', 'C'), 10000, 8), 'direct': 909.09, 'perfect_pilot': 1636.36, 'noisy_pilot': 363.64, 'perfect_max_fee': 2727.27, 'noisy_max_fee': 1454.55, 'noisy_signal_values': [5200, -3200]}`

Limitations: synthetic cash flows and probabilities; no actual investment, invoices or market outcomes.

## L56-02

Exact cost comparison and SQLite/JSON migration.

`python lab/b11b1_labs.py L56-02`

Observed output: `{'cost_10k': [55200, 32800, 36400], 'cost_50k': [64800, 109600, 65200], 'crossovers': [13000.0, 23333.33, 49166.67], 'expected_exit': 3600, 'bad_aggregate': (2, 11000), 'mismatched_ids': ['A', 'B'], 'corrected_rows': 2, 'repeat_rows': 2}`

Limitations: synthetic costs and local migration; no real vendor or licensing compliance test.

## L57-02

Exact debt economics and versioned refund rule experiment.

`python lab/b11b2_labs.py L57-02`

Observed output: `{'npv_by_frequency': {3: -31492.11, 15: -7618.33, 20: 2329.08, 30: 22223.89}, 'break_even': 18.8293, 'delayed_npv': -6761.83, 'propagation_hours': [24, 36, 48, 60], 'residual_hours': [12, 12, 12, 12], 'migration_hours': 80, 'net_hours_released': 40, 'risk_additive': 700, 'risk_union': 500, 'missed_update': [('seller', 'v2', 2400, 3000)], 'shared_policy_mismatches': [], 'unversioned_history_mismatches': [('buyer', 'v1', 3000, 2400), ('support', 'v1', 3000, 2400), ('seller', 'v1', 3000, 2400)]}`

Limitations: synthetic costs, probabilities and pure functions; no production payments, concurrency, authorization or realized returns.

## L58-02

Exact conditional cash flows and independent handover experiment.

`python lab/b11b3_labs.py L58-02`

Observed output: `{'npv_before_price': [158948.16, 62584.52, 26220.89], 'A_B_gap': 96363.64, 'npv_after_price': [58948.16, -37415.48], 'expected_loss_reduction': 7500, 'presence_only_accepts_bad_packages': True, 'rights_missing': 'rejected', 'approved_digest_wrong_output': 'rejected', 'correct_clean_run': 'accepted', 'tampered_data': 'rejected'}`

Limitations: synthetic rights markers and local execution; no legal ownership or production takeover validation.

## L59-02

Deterministic model of probabilities, cache and acceptance gates.

`python lab/b12a1_labs.py L59-02`

Observed output: `{'wrong_candidate_T1': 0.665241, 'wrong_candidate_T0.5': 0.866813, 'attention_weighted': 14.25, 'KV_GiB': [1, 4, 16], 'four_128Ki_tokens_GiB': 64, 'latency_s': [18, 15], 'A_pass': 4, 'A_critical': False, 'B_pass': 3, 'B_critical': True}`

Limitations: synthetic probabilities and task outcomes; no actual model or hardware benchmark.

## L60-02

Real temporary Python entry points, retrieval and acceptance-cost models.

`python lab/b12a2_labs.py L60-02`

Observed output: `{'candidate_1': [True, True, False, False], 'candidate_2': [False, True, False, True], 'expected': [False, True, False, True], 'candidate_1_pass': 2, 'candidate_2_pass': 4, 'precision_recall': [[0.4, 0.5], [0.5, 1.0]], 'cost_per_acceptance': [12.5, 7.6], 'independent_three_attempts': 0.875}`

Limitations: fixed candidate patches and synthetic data; no actual model or production repository.

## L61-02

Real SQLite journal and simulated external service, generation checks and budget costs.

`python lab/b12b1_labs.py L61-02`

Observed output: `{'reports': 1, 'journal': 'done', 'changed_request_rejected': True, 'stale_writes': 0, 'current_writes': 1, '8_rounds': (4.1, 4.46, 5.575), '5_rounds': (3.5, 4.1, 5.125)}`

Limitations: simulated interruption and takeover; no real model, concurrent lease or provider.

## L62-02

Shared erroneous specification, independent acceptance, controlled simulated write and correlated probabilities.

`python lab/b12b2_labs.py L62-02`

Observed output: `{'shared_passes': [3, 3], 'independent_counterexamples': [('July', 15)], 'corrected_passes': 3, 'authorized_state': {'sandbox:A': 1, 'sandbox:B': 0}, 'joint_miss_percent': [13.6, 10.72, 10.144], 'marginal_benefit_usd': [14.4, 2.88], 'first_benefit_per_candidate_at_10pct': 1.44, 'stale_evidence_rejected': True}`

Limitations: fixed teaching data; no actual model, payment system or attack.

## L63-02

Authorized retrieval, fact version and publication gates, routing cost and sliced regression.

`python lab/b12b3_labs.py L63-02`

Observed output: `{'retrieved': ['A1'], 'unsupported_claim': 'denied', 'cross_tenant': 'denied', 'stale_approval': 'denied', 'digest_mismatch': 'denied', 'publication_count': 1, 'replay': 'duplicate', 'changed_payload': 'conflict', 'revoked_high_score': 'excluded', 'direct_100k_usd': 450, 'routed_usd': 45, 'strong_usd': 99, 'accepted': 950, 'routed_unit_usd': 0.04737, 'strong_unit_usd': 0.10421, 'baseline_pct': 90.9, 'candidate_pct': 94.5, 'protected_pct': 90.0, 'rollout': 'denied'}`

Limitations: local SQLite and synthetic data; no real model, vector index, concurrent or production authorization test.

## L64-02

Dual-resource portfolios, role segregation, version and release gates.

`python lab/b13a1_labs.py L64-02`

Observed output: `{'portfolio': (62, 22, 14, 6, 2), 'extra_decision_hour': (66, 15, 6, 6, 3), 'extra_review_hour': (66, 26, 18, 6, 2), 'low_risk_first': (54, 25, 18, 6, 1), 'gate': {'self_review': 'no_independent_evidence', 'wrong_verifier': 'no_independent_evidence', 'stale_revision': 'no_independent_evidence', 'wrong_approver': 'no_current_approval', 'expired': 'no_current_approval', 'wrong_environment': 'no_current_approval', 'wrong_release_role': 'wrong_release_role', 'valid': 'released', 'retry': 'duplicate', 'different_operation': 'already_released', 'conflict': 'operation_conflict'}, 'release_count': 1}`

Limitations: local SQLite and synthetic identities; no real IAM, signatures, concurrency or external release.

## L65-02

Policy resolution, revocation, handoff inventory and context budget.

`python lab/b13a2_labs.py L65-02`

Observed output: `{'old_policy': ('D17', 500), 'new_policy': ('D19', 300), 'conflict': 'BLOCK_CONFLICT_OR_MISSING', 'visible': ['R1'], 'after_revoke': [], 'intact': 'READY_TO_VERIFY', 'stale': 'BLOCK_EVIDENCE', 'changed': 'BLOCK_ARTIFACT', 'missing': 'BLOCK_ARTIFACT', 'tampered': 'BLOCK_PACKET', 'net_6': '-1/2', 'net_7': '3/4', 'required_tokens_recency': 1500, 'required_tokens_priority': 6000}`

Limitations: local SQLite, actual files and synthetic rules; no real IAM, signatures, concurrency, model or production release.

## L66-02

Task DAG, actual Git worktrees and combined acceptance.

`python lab/b13b1_labs.py L66-02`

Observed output: `{'earliest_finish': {'A': 2, 'B': 5, 'C': 4, 'D': 6}, 'cycle_rejected': True, 'serial_hours': 8, 'parallel_hours': 6, 'backlog_after_four_weeks': {12: 0, 18: 24, 24: 48}, 'baseline': 500, 'A': 700, 'B': 700, 'clean_text_merge': True, 'combined': 900, 'combined_pass': False, 'revised_combination': 800, 'revised_pass': True, 'stale_evidence_rejected': True, 'independent_branch_evidence_rejected': True}`

Limitations: local Git, synthetic rules; no hosted merge queue, agent concurrency or production verification.

## L67-02

Independent fixtures, specified mutants and evidence binding.

`python lab/b13b2_labs.py L67-02`

Observed output: `{'narrow_killed': '0/4', 'expanded_killed': '4/4', 'equivalent_survives': True, 'counterexamples': {'boundary': ['exact'], 'prior': ['over_cap'], 'authorization': ['unauthorized'], 'settlement': ['unsettled']}, 'correct_pass': '6/6', 'stale_revision_policy_fixture_and_self_review': 'rejected', 'precision': '8/27', 'residual_given_negative': '2/173', 'net_teaching_dollars': 76380}`

Limitations: pure-function fixtures; no actual model, payment, concurrency or identity authentication.

## L68-02

Transactional gate, budget, bound approvals, revocation and audit.

`python lab/b13b3_labs.py L68-02`

Observed output: `{'decisions': {'allow': 2, 'approval': 3, 'approval_key': 1, 'budget_or_count': 1, 'duplicate': 2, 'environment': 1, 'expired': 1, 'key_conflict': 1, 'per_action_cap': 1, 'revoked_or_stale': 3, 'scope': 1}, 'effects': 2, 'spent_cents': 3000, 'generation': 8, 'active': False, 'manual_minutes_before_after_saved': [750, 210, 540]}`

Limitations: sequential local SQLite teaching lab; no live identity, external token revocation, payment or concurrent test.

## L69-02

Four-stage flow, deployment metrics, rework, decision load and cost.

`python lab/b13b4_labs.py L69-02`

Observed output: `{'flow': [(50, 350, [0, 300, 20, 30]), (50, 750, [0, 700, 20, 30]), (50, 0, [0, 0, 0, 0]), (80, 320, [0, 300, 20, 0]), (90, 310, [0, 300, 0, 10]), (30, 0, [0, 0, 0, 0])], 'metrics': ['6', '8', '60.0', '1/4', '1/4'], 'review_capacity': ['6', '105/16'], 'decision_minutes': (180, 116), 'unit_costs': ['40', '35', '80/3', '56']}`

Limitations: deterministic synthetic data and exact fractions; no actual people, stochastic arrivals, production events or security controls.

## L70-02

Order snapshot, replayed events, refunds and item-level reconciliation.

`python lab/b14a1_labs.py L70-02`

Observed output: `{'snapshot_cents': 4280, 'stock': 0, 'capture': ['captured', 'duplicate_event', 'same_fact', 'mismatch', 'mismatch', 'payment_conflict', 'event_conflict'], 'unique_event_ids': 5, 'observations': 7, 'refund': ['recorded', 'duplicate', 'denied', 'conflict'], 'net_buyer_cents': 2390, 'seller_recovery_cents': 1575, 'contribution_after_refund_cents': 25, 'offsetting_errors': [10, -10], 'discount_allocation': [34, 33, 33], 'break_even_orders_per_day': [40, 80]}`

Limitations: sequential local SQLite with synthetic provider records; no real payment, signature, concurrency, bank or tax verification.

## L71-02

Separately fixed specification and behavior baseline, missed path, stale writes and migration cost.

`python lab/b14a2_labs.py L71-02`

Observed output: `{'missing_paths': ['nightly'], 'rule_delta': {'nightly': (1000, 900, 900)}, 'shadow_writes': 0, 'outcomes': ['accepted', 'stale_or_wrong_owner', 'replay', 'conflict', 'accepted', 'ceiling', 'stale_or_wrong_owner', 'invalid_amount'], 'refund_rows': 2, 'refund_total_cents': 300, 'year_costs_usd': [72000, 69000, 116000], 'incremental_with_incidents': 74000, 'payback_month': 11}`

Limitations: sequential local SQLite; synthetic identity, rules and cost; specification and implementation by the same author; no concurrency, external payment or distributed validation.

## L72-02

Isolated restoration, synthetic provider classification, authorized repair and backlog model.

`python lab/b14a3_labs.py L72-02`

Observed output: `{'initial': {'match': 48, 'conflict': 2, 'missing': 50, 'local_only': 0}, 'repairs': [40, 0], 'order_collision_blocked': True, 'final': {'match': 88, 'conflict': 2, 'missing': 10, 'local_only': 0}, 'local_only_detected': True, 'snapshot_unchanged': True, 'provider_cents': 100000, 'backlog_hours': 4, 'overloaded_clearance': None, 'modeled_cost_usd': [3600, 2700]}`

Limitations: sequential local SQLite; synthetic order evidence and rules, same-author oracle and implementation; no actual provider, concurrency, backup encryption or compliance validation.

## L73-02

Versioned evidence gates, review capacity and cash scenarios.

`python lab/b14b1_labs.py L73-02`

Observed output: `{'initial': 'BLOCK missing B', 'stale_and_unverified': 'BLOCK', 'latest_failure': 'BLOCK D', 'new_version': 'BLOCK missing A', 'all_verified': 'PASS v2', 'expiry_and_new_unverified': 'BLOCK', 'cash_usd': [-11000, -2000, -13000, 2000], 'break_even_tasks': 120000, 'review_hours': '1250/3', 'gap_hours': '530/3', 'delayed_runway_months': '102/5'}`

Limitations: sequential local SQLite and synthetic evidence, same-author oracle and implementation; no actual identity, legal rights, model quality or corporate financial verification.

## L74-02

Versioned escalation items, decision capacity and fully loaded cost.

`python lab/b14b2_labs.py L74-02`

Observed output: `{'requests': 5, 'decision_groups': 4, 'approval_outcomes': ['blocked_role_or_evidence', 'blocked_role_or_evidence', 'approved', 'already_approved', 'stale_or_missing', 'blocked_role_or_evidence', 'approved', 'blocked_capacity'], 'current_approvals': 1, 'reopened': True, 'fully_loaded_usd': ['26', '140/9'], 'backlog_after_five_days': 10, 'recovery_queue': [10, 8, 6, 4, 2, 0], 'acceptance_ratios': ['2/5', '4/7']}`

Limitations: sequential local SQLite and synthetic identity and evidence, same-author oracle and implementation; no actual IAM, concurrency, model or reviewer competence verification.

## L75-02

Transaction discrepancies, tenant counterexample, version gates and exact economics.

`python lab/b14b3_labs.py L75-02`

Observed output: `{'classifications': {'O1': 'match', 'O2': 'missing', 'O3': 'conflict'}, 'tenant_mutant_detected': True, 'release_gates': [False, True, False], 'unknown_policy': ['inquire', 'inquire', 'same_key_retry'], 'budget_usd': 45000, 'budget_feasible_routes': ['R', 'S'], 'S_headroom_usd': 17000, 'refund_net_equivalent_usd': [710, 1670], 'equivalent_payback_months': ['3800/71', '3800/167'], 'AI_net_equivalent_usd': [0, 500, 1500]}`

Limitations: sequential local SQLite and synthetic data, same-author oracle and implementation; no actual provider, authentication, concurrency, migration or model privacy validation.

Java 17-compatible specimens: CarrierSpecimen.java and CancelSpecimen.java. Compile and run with JDK 17+ in a temporary directory.

