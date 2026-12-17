# Track A: independent technical strategy (120 minutes, 100 points)

Closed book; paper and ordinary calculator allowed. No AI, Internet, textbook, Track B or answers. All specimens are synthetic. This is a practice form related to C75. For formal assessment, a reviewer should supply an unseen equivalent form and record version and prior exposure.

## Given material
LoomMarket has $60,000 for 60 days with $15,000 reserved for emergencies. One primary route; technical review 10 hours/week, founder decisions 6 hours/week; external specialists unbooked. 1,200 orders/month, 96 manual refunds at 15 minutes and $40/hour each. AI forecast: 400 descriptions/month, ten minutes net seller time saved per item, $30/hour, $500/month additional platform cost. R automated refunds $38,000 and $250/month maintenance; M rewrite $55,000 with migration validation starting after day 60; S stabilization $28,000 including $4,000 isolated draft experiment.

|Order|Tenant|Captured cents|Independent provider successful refund cents|Local successful refund cents|
|---|---|---:|---:|---:|
|O1|A|10000|3000|3000|
|O2|A|8000|2000|No row|
|O3|B|5000|1000|1500|

Logged-in caller, trusted session tenant A, requests O3. `SELECT id, tenant_id, captured_cents FROM orders WHERE id=:requested_id;` Old consumer accepts only PENDING/SUCCEEDED/FAILED and throws on unknown enum; new writer proposes UNKNOWN. Provider request may succeed after client timeout. AI generator proposes reading full order and support records and publishing directly. Scan screenshot lacks build identity. CTO claims rewrite removes all legacy defects. No real provider or production access.

## A1 (20) Concepts
Explain business invariant, idempotency, trust boundary, compatibility and evidence independence, including mechanism and limits (4 each).

## A2 (25) Causal reasoning
Draw provider success with local timeout and safe recovery (10); classify O2/O3 and explain why net write-off is invalid (7); trace writer-first failure and safe migration order (8).

## A3 (20) Diagram and code reading
Draw transaction and AI flows with trust boundaries (10); locate SQL flaw, describe corrected query and positive/negative tests, including write authorization (10).

## A4 (20) Risk and decision
List five critical invariants (10); propose R/M/S release scopes, stop criteria and in-flight handling (10).

## A5 (15) Evidence limits
Calculate planned budget, monthly refund net equivalent and payback, half-effective AI scenario (6); weigh screenshot, provider record, specification, test and specialist review (5); recommendation, unknown and next evidence action (4).
