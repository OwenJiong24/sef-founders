# Questions and answer explanations

## C01

**Q01-01 · Quick check: A page says a refund has completed. Is that sufficient to allow the seller to withdraw funds?**

No. Verify the provider outcome, accounting and settlement state, the withdrawal policy, and any unresolved amounts. The page is a presentation layer. The exact authoritative records depend on the system and payment contract.

**Q01-02 · Quick check: Does splitting six modules into twelve necessarily increase complexity?**

No. The number of possible connections increases, but actual dependencies may decrease. Deployment or coordination costs may increase. Assess change propagation, data ownership, failure boundaries, and runtime costs.

**Q01-03 · Quick check: Two AIs use the same erroneous refund specification, one to write the code and the other to write tests. How much confidence does a passing test add?**

Only limited confidence that the implementation matches the shared specification. The erroneous specification is a common cause, so results can be highly correlated. Seek different evidence sources, such as independently established business rules, provider records, and boundary scenarios.

**Q01-04 · Quick check: If code generation doubles, must delivery time halve?**

No. Other stages may become bottlenecks. Measure accepted and deployed outcomes, rework, waiting time, and risk, rather than code volume alone.

**Q01-05 · Integrated exercise: reference reasoning**

Prioritize (1) evidence of business rules and boundary conditions; (2) the actual running version, configuration, and release scope; (3) payment, refund, and inventory invariants, with concurrency, duplicate, and failure tests; (4) authorization and sensitive-data checks; (5) observability, recovery, and rollback drills. These are not the only possible five requests. Assess how well an answer links the problem, evidence, impact, and irreversible risks. For real-money systems, escalate critical risks you cannot verify to qualified professionals.

## C02

**Q02-01 · The same program quotes different shipping charges to two buyers. Is that sufficient evidence of a defect?**

No. Region, seller, weight, time, discount version and current state may differ. Establish whether the transactions should use equivalent conditions, then compare their inputs and results.

**Q02-03 · At 5% on three $33.33 items, how much does per-item rounding differ from rounding the total, and what does this establish?**

$5.01 versus $5.00, a one-cent difference. Settlement and allocation policies must be explicit; choosing a numeric type alone does not ensure different calculation paths follow the same policy.

**Q02-02 · With a $100 subtotal, $10 discount and eligible destination, does free shipping apply? Can the cart total settle the question when two sellers are involved?**

The single parcel has a $90 post-discount amount and does not qualify. With multiple sellers, evaluate each parcel rather than substituting the entire cart's total.

**Q02-04 · The screen says shipping is free, but the invoice includes shipping. Should we fix the display immediately or establish the correct policy first?**

Establish the authoritative rule and the order's full inputs, then trace the disagreement through quotation, order and payment records. A display-only correction could hide an incorrect charge.

**Q02-05 · Blind assessment: AI reports every shipping test passed, yet accounting finds several excess cents per hundred orders and customer service reports that old order rules changed. Design an investigation sequence.**

Identify each order's policy version and applicability. Check units, discounts, rounding scope and source settlement data. Determine whether old orders have appropriate snapshots, then compare front end, back end, payment, refunds and reconciliation records. Reproduce anomalous inputs and times and inspect coverage of boundaries and historical versions. Limit further exposure and have accounting and engineering confirm remediation and retrospective treatment. A pass rate alone says nothing about which business invariants were verified.

## C03

**Q03-01 · Will doubling RAM necessarily double model generation speed?**

No. Extra capacity may reduce paging or avoid startup failure when capacity is insufficient. If the working set already fits and GPU computation or memory bandwidth is limiting, generation speed may barely change.

**Q03-03 · With a 2 ns cache access, an additional 80 ns miss penalty and an 80% hit rate, what is the simplified average access time?**

18 ns. Pay 2 ns first and the additional 80 ns with probability 20%. Real systems require consideration of multiple cache levels and overlapping memory accesses.

**Q03-02 · Does estimated demand of 102 GiB on a 96 GiB machine prove that a model will crash?**

No. Shared memory may be double-counted, demand varies by phase, and the OS may reclaim caches or swap pages. Measure available memory, resident and committed peaks, paging and allocation-failure causes.

**Q03-04 · If 60% of task time can be accelerated fourfold while the rest remains unchanged, what is overall speedup?**

1/(0.4+0.6/4) = 1/0.55 ≈ 1.82. A component's fourfold improvement is not a fourfold improvement in the whole application.

**Q03-05 · Blind assessment: inference speed halves, GPU utilization drops, disk activity rises and RAM is nearly full. Should you immediately replace the GPU?**

First investigate paging, repeated model or data loading, and whether the GPU is waiting for input. Compare fixed single-task and concurrent workloads, collect memory and disk time series, VRAM and generation-phase metrics, and test whether removing competing workloads restores speed. A GPU upgrade may not address the bottleneck; measurements should guide capacity, scheduling, data-residency or computation changes.

## C04

**Q04-01 · Git shows that the new code has been merged. Does this confirm that production is updated?**

No. Verify artifact identity, deployment environment, running instances and effective configuration, then exercise the real access path.

**Q04-03 · Why might Java fail to start even though the build produced a JAR successfully?**

The runtime version may be incompatible, dependencies, entry point, resources or configuration may be missing, and permissions or ports may be unavailable. Build success covers only the conditions checked by the build.

**Q04-02 · Both threads read a balance of 100 and deduct 10. What erroneous result can occur in the unsynchronized teaching model?**

Both calculate and write 90, leaving 90 rather than 80. This illustrates a lost update; actual systems require checking their language, database, synchronization and transaction mechanisms.

**Q04-04 · Two environments run the same artifact. Why might the same request still yield different results?**

Configuration, data, time, dependencies, identity, external services or concurrent state can differ. Artifact identity controls one variable; verify effective environment and business inputs too.

**Q04-05 · Blind assessment: last night's deployment succeeded, but some users still see the old version. Should the team redeploy immediately?**

First establish impact and verify the environment, instances, artifact digests and configuration actually serving requests. Check browser/CDN caches, load balancing, static-asset compatibility, then back-end data and dependencies. Choose cache correction, configuration correction, release completion or rollback according to evidence. Redeployment can conceal the cause or increase impact; changes involving money or data migrations require formal release and rollback checks.

## C05

**Q05-03 · Category A contains B, and B contains A. What happens if a recursive count follows these links directly?**

Without tracking visited nodes or preventing cycles, recursion can continue until failure. Define whether categories must form a tree and how cycles and multiple membership are handled. Correctness on a normal example is insufficient.

**Q05-02 · Is hiding currency from a quote interface a useful abstraction?**

It may be reasonable if the contract explicitly guarantees a single currency and fixed units. When multiple currencies are possible, omission loses essential semantics. Hiding a detail depends on caller needs and foreseeable changes.

**Q05-01 · How many undirected pairs are possible among 20 components? Does that establish actual maintenance cost?**

190. It is the upper bound for an undirected simple graph. Actual relationships, directions, change frequency, risk and governance cost still need measurement.

**Q05-04 · Under the preceding economic model, at least how many carrier changes make the abstraction economical?**

Direct maintenance costs $1,200 per change; abstraction costs $4,000 plus $300 per change. Equating costs gives 1,200n = 4,000 + 300n, or n ≈ 4.44. At least five whole changes produce net savings under these assumptions; real decisions require sensitivity analysis.

**Q05-05 · Blind assessment: three AI seats implement the product page, cart and checkout. Each shipping calculation passes its own tests, but the displayed amounts disagree. Propose a structural remedy.**

Determine whether all three should use identical quote semantics and timing. Establish authoritative prices and policy versions and trace calculation paths and data sources. Put shared rules and provider adaptation behind clear boundaries; verify amount, currency, expiry, failures and legitimate differences using contract and cross-channel tests. Do not merge components merely to reduce file count or immediately introduce microservices under unclear requirements. Choose the smallest verifiable structural change appropriate to actual volatility and risk.

## C06

**Q06-03 · A DNS record changed but some shoppers still reach the old site. What evidence should you request first?**

Check records from different resolvers, cache TTLs, actual connection addresses, versions at both entrances and routing configuration. Do not declare deployment failure or universal migration without evidence.

**Q06-02 · Can HTTPS establish a seller's permission to view an order?**

No. TLS protects communications and authenticates endpoints. Application authorization must establish ownership and action permissions using a trusted identity and business policy; see C44.

**Q06-01 · A payment request times out. Does that prove no funds were charged?**

No. The request may never have arrived, or it may have executed without its response returning. Query authoritative payment state and, where appropriate, retry under the same business idempotency key and reconcile.

**Q06-04 · Can two 200 ms requests always become a 200 ms operation when made concurrently?**

Only near that ideal if they are independent and shared resource contention does not add delay. Inspect business dependencies and measured waterfalls first.

**Q06-05 · Blind case: after a new-domain deployment, user A gets a certificate error, B can read products but times out buying, and C reaches the old site. What investigation should engineering perform?**

Separate the symptoms. For A check host name, address, certificate and termination point. For B trace the request ID, proxy wait and authoritative order/payment status; avoid blind retry. For C check DNS caches and versions at both entrances. Demand timestamped evidence and affected scope rather than treating one HTTP 200 or successful ping as a universal answer.

## C07

**Q07-02 · Why can a late-appearing header increase CLS?**

It changes the geometry of already visible content, producing unexpected displacement. Inspect the source of shifts and reserve space or stabilize layout. Shifts meeting certain user-interaction conditions may be excluded from CLS.

**Q07-01 · Does an SSG product page directly guarantee correct inventory?**

No. Static data comes from a generation time. Define refresh and staleness policies and verify authoritative price and stock at purchase.

**Q07-03 · If download size falls 80%, does LCP also fall 80%?**

No. Images, server waiting, connections, caches, rendering dependencies and script execution can dominate LCP. Download size is one contributor.

**Q07-04 · The front end prevents negative amounts. Must the back end check again?**

Yes. Front-end validation serves ordinary interaction; callers may send requests directly or use old clients. Authoritative rules require a trusted execution boundary.

**Q07-05 · Blind case: AI proposes generating products, carts and private order pages as static files for the fastest first render. How do you decide?**

Pilot public products with refresh, deletion and checkout-revalidation rules. Carts and orders include personalized or sensitive data and should not become publicly shared files. Compare real LCP, INP, CLS, freshness, cache isolation and engineering cost; accept page types individually rather than relying on bytes or one score.

## C08

**Q08-03 · Does finding controller, service and repository directories prove good layering?**

No. Trace calls, dependency direction, transaction boundaries, duplicate rules and bypass paths. Directories provide organizational clues rather than evidence of behavior.

**Q08-01 · Does hiding the refund button prevent unauthorized refunds?**

No. Users may call an API directly or use another entrance. The back end verifies trusted identity, resource ownership, action permission and business conditions.

**Q08-02 · What is the principal risk of copying a money formula into three controllers?**

Changes may not reach every copy, producing different amounts for identical facts. Establish authoritative calculation rules, applicability, version and rounding, and test actual use through every entrance.

**Q08-04 · Should platform administration and the buyer front end have identical permissions because both call one service?**

No. They can share business semantics, while the service receives trusted role and resource context and applies appropriate rules. Administrative exceptions must be explicit, authorized and auditable.

**Q08-05 · Blind case: AI moved refund code into RefundService, tested three pages successfully and declares authorization, coupling and money risks resolved. How should you accept the work?**

Check actual use of the service through every entrance, identity and ownership, remaining state writers, duplicate policy, handling of external payment and local commit failures, and authorization, concurrency and retry tests. File movement and happy-path tests do not establish those properties.

## C09

**Q09-03 · GraphQL puts five page fields into one request. Does that establish one database access?**

No. One logical request can trigger multiple resolvers, internal APIs or database queries. Measure query plans and call traces; investigate N+1 and authorization boundaries.

**Q09-01 · The response says pending with HTTP 200. Can we notify the customer that the refund has arrived?**

No. A 200 may indicate successful retrieval or submission, while pending denotes an incomplete contractual stage. Verify final funds state and reconciliation evidence.

**Q09-04 · A webhook sends the same refund event twice. How should the receiver handle it?**

Verify origin and signature, deduplicate by event and business-operation identifiers, verify authoritative state and make the intended business effect occur only once. Neither balance nor completion should depend merely on arrival count.

**Q09-02 · Is adding an optional response field always compatible?**

No. Existing clients may reject unknown fields or have assumptions about signatures, fixed structures, caches or parsing. Test actual consumers and their contracts, not just the new schema.

**Q09-05 · Blind case: a payment provider changes cents to amount, webhooks sometimes repeat and old clients remain. AI proposes directly replacing the field and retrying failures indefinitely. Evaluate.**

Establish the new units, currency and semantics. Provide explicit adaptation and a version window, testing old consumers. Verify webhook signatures, deduplicate and check authoritative state. Bound retry attempts and deadlines, use stable idempotency keys, backoff and observation; resolve uncertain outcomes by queries or verified contractual behavior. Validate business correctness separately from communication success.

## C10

**Q10-01 · Is data always retained when a container is deleted?**

No. Establish whether the data is in its writable layer, a persistent volume, host directory or external service, and verify backup and recovery. A volume can also be deleted independently.

**Q10-03 · IaC declares that a database is not publicly exposed. Is this enough to accept production security?**

No. Check actual resources, routes, firewall rules, access control, exposure tests and drift. Application authorization and database-user privileges also need examination.

**Q10-04 · Does a higher CDN hit rate necessarily reduce total cost?**

No. Include edge transfer, requests, origin traffic, cache keys, refresh, engineering maintenance and disclosure risk. Optimize hit rate subject to correctness.

**Q10-02 · Does a managed database eliminate recovery responsibility?**

No. Determine provider capabilities, required retention and recovery objectives, and whether actual backups exist and are restorable. Verify through a separate recovery exercise.

**Q10-05 · Blind case: ahead of a campaign, AI proposes three additional application instances, caching every GET response in a shared CDN and treating managed database backup as disaster recovery. How do you decide?**

Measure application, database and external-service bottlenecks and expected peaks. Classify public and private content, keys and expiration; exclude inappropriate shared responses. Check recovery objectives, retention and actual restore drills. Compare incremental costs and business measures, with explicit change, rollback and incident conditions.

## C11

**Q11-02 · Can order ID "0012" always be restored after conversion to integer 12?**

No. The leading-zero information was lost. Preserve the representation required by the identifier contract; format validation and uniqueness constraints remain separate.

**Q11-03 · Which rule executes first for shipping(10000, True), and what is the result?**

After input validation, the remote branch returns 1500 cents. The call ends before the free-shipping threshold is examined.

**Q11-01 · What does `shipping(9999, False)` return?**

500 cents, or $5. A standard-region order below the free-shipping threshold.

**Q11-04 · If total is reset before processing each of the two lines, what is the final subtotal?**

3900 cents, representing only the second line. Initialization is misplaced. A multi-line input exposes a defect hidden by single-line examples.

**Q11-05 · After add_tag returns a list, is original automatically unchanged?**

No. append modifies the same list passed to the function. Specify ownership of mutable objects; if the contract forbids mutation, construct and return a new list.

**Q11-06 · Blind judgment: AI reports all shipping tests passed. Both tests are standard-region orders above the threshold. Approve release?**

Not on this evidence. Require below-threshold, exact-threshold, remote-region, invalid-type, empty-order, pre/post-discount and multi-store cases with independent expectations. Verify region origin and amount units, trace callers and other shipping entrances, and match code, configuration, tests and deployed versions.

## C12

**Q12-03 · Does a Java project with three packages run three production services?**

No such conclusion follows. Packages organize source and access; services are runtime and deployment boundaries. Inspect build artifacts, deployment configuration, processes and actual communications.

**Q12-04 · If a system creates two in-memory objects for the same order ID, does that prove two transactions occurred?**

No. Object instances and business entity identities differ. Check authoritative records, order identifier constraints, events and payment facts.

**Q12-01 · Both carrier adapters return long. Does that establish safe interchangeability?**

No. Verify units, currency, precision, validity period, error and timeout semantics, and other effects. A signature gives structural constraints; business semantics require specifications and evidence.

**Q12-02 · Why could returning zero from a catch branch after a failed quote create business risk?**

Zero may mean legitimate free shipping. The caller cannot distinguish a confirmed zero quote from an unknown price. Use an explicit failure or approved fallback under the business contract, retaining diagnostic evidence.

**Q12-05 · Blind judgment: AI splits delivery code into an interface, two implementations and three packages, claiming a new carrier needs only one added file. What evidence do you require?**

Inspect actual callers and instance selection, provider semantics, authorization, failures, shared data access and tests. Add a third teaching carrier with only the adapter and necessary registration, and record whether other business code changes. If the contract must change, explain why and at what cost. File count is not evidence of decoupling.

## C13

**Q13-03 · If two stores both use SKU-01, what is the danger of using SKU alone as the dictionary key?**

One product may overwrite the other. Select a composite identifier such as (store ID, SKU) under the actual identity rules and verify uniqueness constraints, rather than merely accelerating lookup.

**Q13-02 · Is hash-table lookup always O(1)?**

No. Average or expected cost depends on distribution and capacity assumptions; worst cases may be slower.

**Q13-04 · Can a strict tree directly represent a product with two parent categories?**

Generally no. Each nonroot tree node has one parent. Consider an association table or directed graph and define whether cycles are allowed and how categories appear.

**Q13-01 · If an O(n²) workload grows tenfold, how does its dominant term change under the same idealized model?**

It grows 100-fold. Constants, lower-order terms, hardware and resource constraints change measured time; the model alone does not predict production latency.

**Q13-05 · AI changes an algorithm from O(n²) to O(n log n). Does that establish lower production p95 latency?**

No. Establish that the algorithm was a real hotspot, output semantics are equivalent and input distributions representative; measure end-to-end latency including network, database, memory and queuing effects.

**Q13-06 · Blind judgment: A seller dashboard loads all historical orders, individually fetches each order's products and then filters to the past week. Low-traffic tests pass. How do you judge release risk?**

Identify overfetching, potential N+1 calls and memory pressure as history grows. Check authorization and data boundaries. Compare database-side filtering, pagination, batched queries and appropriate indexes; measure large sellers and cold caches. Verify ordering, history, pagination consistency and output semantics. Low-traffic correctness is insufficient evidence of acceptable scale.

## C14

**Q14-01 · A call graph shows cancel calling checkPolicy. Does that prove every cancellation receives the correct check?**

No. Check control-flow bypasses, exception handling and other entry points, as well as the input data and checkPolicy implementation. A call relation is one piece of evidence.

**Q14-03 · If canCancel returns true, may we tell the buyer that cancellation and refund have completed?**

No. The function computes eligibility only. Confirm the committed cancellation, payment-provider result and applicable follow-up effects.

**Q14-04 · Source YAML says cancel_window_seconds=172800. Is production cancellation necessarily limited to 48 hours?**

No. Verify the build, configuration loading, override precedence and effective runtime value, then exercise boundary behavior. The file is a clue.

**Q14-05 · After hiding the button, how would you establish that hostile or old clients also cannot cancel shipped orders?**

In an isolated test environment, call backend entrances directly for shipped, wrong-owner, expired and other relevant cases with independent expectations. Verify responses and unchanged authoritative state, including other jobs or management entrances. UI tests cannot establish server-side authorization.

**Q14-02 · Does a database error at the top of a stack trace prove the root cause is in the database?**

No. Caller inputs, connection settings, networking and earlier writes can all contribute.

**Q14-06 · Blind judgment: AI presents a successful UI screenshot, three passing unit tests and a deployment report. How do you decide whether a refund-eligibility repair can ship?**

Establish the policy and authoritative facts; trace all entrances, trusted identity, state checks and effective configuration. Require applicable boundary, authorization, repeat, exception and concurrency cases and evidence of side effects. Match the deployment artifact and verify rollback and monitoring. Financial operations still need specialist engineering review. Screenshots, test counts and reports alone do not establish sufficient evidence.

## C15

**Q15-01 · Should repricing a product change an old order's total?**

Normally no. The order preserves the agreed price and specification; current prices are for future offers. A legitimate adjustment should have its own reason, timestamp and accountable owner.

**Q15-02 · What is the relationship between an order and its lines?**

One-to-many from order to lines, many-to-one in reverse. Also determine the minimum number, deletion behavior and whether each line belongs to exactly one order.

**Q15-03 · An SKU is unique in today's data. Can it be a permanent global identity?**

That observation is insufficient. Establish namespace, change, reuse and provider collision rules, and verify them using constraints and mappings.

**Q15-04 · Payment occurred at month-end; the callback arrived the next month. Can created_at alone determine monthly revenue?**

Not without the relevant accounting and metric policies. Distinguish event, recording and settlement times, and retain facts that can be reconciled.

**Q15-05 · Search displays $50 after the catalog changes to $70. Should you edit the search index as the new price authority?**

No. Establish the catalog and valid-offer rules, investigate lag, lost events and invalidation, and use the relevant authoritative offer at checkout. The acceptable staleness of search needs a product contract.

**Q15-06 · Blind assessment: AI proposes deleting all catalog and order associations for a departing merchant to save storage. How should you decide?**

Identify historical transaction, payment and support obligations. Distinguish delisting, anonymization, deletion, retention and access restriction. Inspect foreign-key actions, snapshots, permissions and applicable law. Require a minimum-retention design, migration verification, affected-row estimates and recovery plan. Storage savings alone are inadequate evidence.

## C16

**Q16-01 · Does an order_id foreign key ensure merchants can read only their own orders?**

No. It constrains references in stored data. Access requires authorization using trusted identity and resource ownership. Even a composite ownership reference does not replace authorization.

**Q16-02 · Does CHECK(qty > 0) necessarily reject NULL?**

Many SQL databases allow the unknown result rather than rejecting it as false. Add NOT NULL for mandatory quantities, and verify typing, version and effective constraints.

**Q16-03 · Do independent foreign keys on merchant_id and order_id prove that the merchant owns that order?**

No. Use a composite reference or equivalent integrity mechanism to validate the combination, and separately authorize the actor.

**Q16-04 · Is storing both current product name and purchased product name necessarily redundant data that should be removed?**

No. They represent different authoritative facts at different times. Remove unnecessary duplication and incorrect dependencies, not meaningful historical snapshots.

**Q16-05 · Can ordinary PostgreSQL foreign keys still prevent orphaned order lines after orders and lines move to two independent database servers?**

Normally no standard cross-server foreign key provides that guarantee. Redefine consistency and deletion contracts, decide whether delay is acceptable, and design cleanup, compensation and reconciliation or retain a strongly constrained boundary. Business invariants determine the choice.

**Q16-06 · Blind assessment: AI adds a globally unique refund-record ID and claims duplicate refunds are solved. Would you approve?**

More evidence is necessary. Unique record IDs do not ensure one execution per business request. Inspect business idempotency keys, permitted partial refunds, amount limits, concurrency and external payment results. Database uniqueness is one element of evidence, not proof of financial safety.

## C17

**Q17-03 · Seller B is absent from the query output. Does that prove B has zero orders?**

No. The query only counts paid orders; B has a pending order. To include sellers with no sales, begin with the seller set and define joins and filters accordingly.

**Q17-01 · O1 has two lines and three payment events. What is the sum of its copied 10000-cent total after joining both?**

60000 cents. Six combinations each carry 10000. If the objective is order sales, preserve order grain.

**Q17-04 · Two different orders both total 10000 cents. Does SUM(DISTINCT total_cents) fix duplicate joins?**

No. It counts distinct amounts, returning 10000 and omitting the second order. Deduplication must match business identity and grain.

**Q17-02 · Can `status = NULL` find missing statuses?**

No. Use `status IS NULL`. To include both non-paid known statuses and unknown statuses, specify the intended condition explicitly.

**Q17-05 · Why can COUNT(*) after a LEFT JOIN report one order for a seller with zero orders?**

The join preserves one unmatched seller row with NULL order ID. COUNT(*) counts it; COUNT(o.id) ignores NULL and returns zero in this model.

**Q17-06 · Blind assessment: AI reports GMV growth of 35%. Performance and automated tests pass, but provider collections show no comparable increase. What do you do first?**

Do not increase spending on this number alone. Establish metric definition, version, window and currency; inspect joined grain, deduplication, refunds and payment statuses. Hand-check a small set of orders and reconcile to authoritative records. Performance tests do not establish statistical semantics. If business timing explains the gap, provide traceable evidence.

## C18

**Q18-03 · A query becomes ten times faster after warming the cache. Does that prove the new index works?**

No. Cache state is a confounding variable. Compare the plan and performance on equivalent data, queries, concurrency and cache conditions, distinguishing cold starts from steady state.

**Q18-01 · Will indexing every field and every combination always improve performance?**

No. Indexes serve particular access patterns while consuming storage, memory and write capacity. Select them using actual workloads and examine redundant or unused indexes.

**Q18-04 · EXPLAIN predicts ten rows but one million are observed. What should you investigate first?**

Examine statistics, predicate selectivity, column correlation, parameters, data distributions and join grain. Do not automatically force a plan or add an index merely because estimates differ.

**Q18-02 · Can MVCC support justify removing inventory concurrency tests?**

No. MVCC governs version visibility and related behavior. The application must preserve invariants such as nonnegative stock and test actual concurrent state changes.

**Q18-05 · Under the simplified model, reads save 2,000 CPU-seconds and writes cost 100 more. What is the daily net saving?**

1,900 CPU-seconds, approximately 0.53 CPU-hours. This is not a corresponding reduction in cloud charges or user latency; measure real workload and capacity.

**Q18-06 · Blind case: AI reports a 90% cost decrease after adding an index, all tests pass, and asks to deploy immediately. What evidence is missing?**

Request the original query and authorization predicates, representative data, before-and-after plans and measured latency, write and storage effects, long transactions and lock waits, build procedure, monitoring and stop conditions, recovery path and reconciled results. Distinguish estimated cost from measured latency. High-risk production DDL needs authorized professional review.

## C19

**Q19-03 · Finance and marketing report different refund rates. Must one be wrong?**

Not necessarily. Compare definitions, windows, grain, numerator and denominator, freshness cutoff and event classification. Reconcile independently once the definitions match.

**Q19-01 · After rolling back the application, will deleted historical records automatically return?**

No. Code versions and persistent data have different lifecycles. Destructive migrations require separate recovery or forward-repair plans; a Git rollback is not a data rollback.

**Q19-02 · Does hourly backup scheduling guarantee an RPO below one hour?**

No. A backup can fail, be corrupt, lack required logs or become inaccessible. Establish recoverable points through successful restores and business verification.

**Q19-04 · Should the testing copy immediately become the production database?**

Protect existing data, identify the recovery point, verify the copy, permissions, dependencies, external effects and sensitive-data handling, then select a safe recovery path. In parallel, assess customer impact and define service verification. A copy's existence does not establish recovery.

**Q19-05 · Can reducing the interval from sixty to five minutes guarantee annual savings of 367 dollars?**

No. This is an illustrative expected value assuming uniform loss windows, fixed volume and failure frequency. Actual benefit depends on recoverability, event distribution, business risk and incremental cost.

**Q19-06 · Blind case: AI says migration succeeded, backup was uploaded and row counts match. May the old database be deleted?**

These facts alone do not authorize deletion. Request the migration contract, critical-record and grouped-amount reconciliation, exception handling, compatibility and read/write cutover evidence, independent restore rehearsal, dependency inventory, retention window, permissions and approval. Distinguish code rollback from data recovery and specify how external transactions will be handled. Dispose of old data only after exit conditions and authorization for the high-risk action are satisfied.

## C20

**Q20-03 · Does using five independent databases prove that a platform is more advanced?**

No. Establish the workload problem solved by each and include replication, synchronization, operations, security, recovery and expertise costs.

**Q20-01 · Does a 60-second TTL guarantee that displayed prices are at most 60 seconds old?**

No. Delayed requests may repopulate an old value and the source may already lag. Consider versions, invalidation failure and read sources; validate critical transactions against authority.

**Q20-04 · Does an ANN Recall@10 of 80% imply that 80% of customers find a satisfactory product?**

No. It only measures coverage of 80% of the specified exact top ten. Satisfaction also depends on embeddings, business filters, ranking, demand and user experience.

**Q20-02 · Does a missing search result prove that the product was deleted from its database?**

No. It may reflect index lag, filtering, tokenization, permissions or errors. Check authoritative records and synchronization progress within authorized access.

**Q20-05 · Cache access is two milliseconds, a miss adds forty, and hit rate is 80%. What is mean access latency in the example?**

Ten milliseconds: 2 + 0.2 × 40, since each request checks the cache first. Population, writes, failure and queuing are omitted.

**Q20-06 · Blind case: AI recommends Redis, MongoDB, Elasticsearch, a vector database and a warehouse for a marketplace at launch, claiming every system passed tests. How do you decide?**

Establish actual workloads, business objectives, authoritative facts and freshness tolerances. Compare the existing relational database with new systems using cost, performance evidence, access and data governance, synchronization failure and recovery. Introduce systems by demonstrated need, with exit conditions and rebuild evidence. Passing tests supports limited implementation claims; it does not establish investment value.

## C21

**Q21-01 · Must an order become canceled after a refund application?**

No. Application, financial and fulfillment states are different dimensions. Record each fact separately and enforce cross-domain constraints.

**Q21-02 · Should a late payment after cancellation be discarded?**

No. Cancellation ends a local fulfillment path. Verify and record the financial fact, then follow an authorized refund or other lawful resolution policy.

**Q21-03 · Does using three fields for fulfillment, payment and refunds eliminate illegal combinations?**

No. The representation is easier to maintain, but cross-domain constraints, ownership, transaction boundaries and recovery remain necessary, including concurrent updates.

**Q21-04 · Does a complete state diagram delivered by AI prove that no code bypasses its rules?**

No. Inspect write sites, code and database privileges; test forbidden transitions and observe actual runtime evidence.

**Q21-05 · At ten hours per old change, versus 24 hours initially plus five per new change, what is the first number of changes with net savings?**

Five: 50 hours versus 49. Migration and risk costs can shift the threshold.

**Q21-06 · Integrated judgment: what evidence is missing?**

Define the three dimensions, historical facts and refund granularity. Specify normal, illegal, late, duplicate, conflicting and privileged transitions. Inventory write sites and trusted identity checks. Test payment-versus-timeout races, duplicate stock release and unknown outcomes. Verify deployed versions, pending jobs and external reconciliation. Happy-path tests alone cannot justify releasing high-risk transactions.

## C22

**Q22-01 · Captured 4000, confirmed refunds 1000, unresolved reservations 2000. Can another 1500-cent refund be approved?**

No. Available capacity is 1000 unless reliable evidence releases a reservation or policy is legitimately changed.

**Q22-02 · A 100-cent discount is split into three 33-cent allocations. Which invariant is violated?**

The allocations total 99 rather than 100. Allocate the remainder deterministically and retain the actual allocations.

**Q22-03 · Refund eligibility lasts 30 days, but the starting event is undefined. Will more tests eliminate the ambiguity?**

No. Specify the initiating event, time zone, boundary and evidence source before testing the rule.

**Q22-04 · Each individual refund is positive and no larger than captured money. Does this guarantee that total refunds stay below the cap?**

No. Protect the aggregate capacity across records with appropriate transaction boundaries and concurrency control.

**Q22-05 · A control saves an assumed $400/month in direct loss, costs $100/month to maintain and $2,000 initially. Simple payback?**

2000÷(400−100)≈6.67 months, conditional on the assumptions, ignoring other risks, obligations and the time value of money.

**Q22-06 · Integrated judgment: how do we turn the description into testable invariants?**

Define currency, original snapshots, confirmed capture, confirmed refunds, unresolved capacity and their relationship. Identify writers, authorization, policy version, time and rounding. Do not release unknown outcomes blindly. Test partial, duplicate, concurrent, failed and late requests, repricing and privileged operations. Reconcile against independent provider records. Specify allowed temporary divergence separately from local safety constraints.

## C23

**Q23-01 · Quick check: Both UPDATE statements execute successfully, but the second affects zero rows. Does a successful COMMIT prove that the transfer is correct?**

No. A database need not treat a zero-row update as an error. The application must check affected rows, account existence, and relevant business invariants, rolling back when conditions fail.

**Q23-02 · Quick check: Two updates within one database transaction are atomic. Does that alone prevent two concurrent refunds from exceeding the refundable balance?**

No. Each request may be individually valid while the combined amount exceeds the limit. Enforce the limit under appropriate concurrency controls and test conflicts and failures.

**Q23-03 · Quick check: A provider call times out. Should the application immediately retry with a brand-new refund request ID?**

Usually avoid a blind retry with a new identity while the outcome is unknown. Preserve the original business request identity, use supported idempotency, queries, or callbacks, and reconcile or escalate where necessary. The provider's contract determines feasible recovery paths.

**Q23-04 · Integrated exercise: reference reasoning**

The claim exceeds the guarantees of a local transaction. Determine which resources participate, provider semantics, unknown outcomes, concurrent limits, duplicate and out-of-order callbacks, reconciliation, and recovery. Assess the performance costs of a long transaction and request fault-injection results. Escalate unverifiable critical financial risks to qualified reviewers. The chapter does not prescribe a single production architecture.

## C24

**Q24-01 · Does a nonnegative stock field prove there is no overselling?**

No. Both requests can read 1, both write 0 and create two orders. Check order counts, inventory invariants and concurrency boundaries.

**Q24-02 · A conditional update affected zero rows. Can the normal successful order path continue?**

No. Interpret the conflict, missing record or insufficient capacity under the actual database and business semantics. Do not create an unreserved order.

**Q24-03 · If two transactions write different records, can they violate a shared business rule?**

Yes. Both on-call staff may go off duty. Protect the cross-row constraint rather than relying on same-row conflicts alone.

**Q24-04 · After a database detects a deadlock and rolls back one transaction, can the business operation resume from its last failed SQL statement?**

Do not assume so. Check engine semantics and reconstruct the correct transaction and business decision, while accounting for external effects and unknown commit outcomes.

**Q24-05 · Historical decision: with frequent merges and long tests, should a team always test serially or merge all independently green changes without conditions?**

Both involve trade-offs. Consider testing expected combined results in parallel and accepting them in controlled order. Earlier changes or failures may require recomputing dependent tests. Measure actual costs, waiting and coverage.

**Q24-06 · Integrated judgment: is this ready for immediate release?**

The report is insufficient. Identify authoritative inventory and every writer, inspect lock scope and database isolation, force interleavings in stock and refund cases, and verify orders against reserved capacity. Check zero-row updates, deadlocks, retries, timeouts and crash recovery. Measure hot-key throughput, waiting and conflicts. Use the deployed engine and representative settings with independent data checks.

## C25

**Q25-01 · Is it safe to declare “not charged” after a timeout? Does CAP guarantee that judgment?**

No to both. A timeout describes the observer's waiting outcome, not whether remote work occurred. CAP concerns a particular consistency/availability conflict, not payment confirmation.

**Q25-02 · If two replicas acknowledge the same deletion, does this establish that deleted historical data is recoverable?**

No. Replication can propagate a valid but mistaken deletion. Independent recovery points, retention rules and restoration tests are needed.

**Q25-03 · If sellers immediately see their own price changes, does this prove every buyer sees the new price?**

No. Session guarantees can be limited to the seller. Other replicas or indexes may lag. Checkout needs an explicit authoritative quotation and validity policy.

**Q25-04 · Does an HTTP 200 containing an old balance during a partition prove both linearizability and CAP availability?**

No. HTTP status does not define data history. The balance may violate real-time ordering. Specify display semantics and protect authoritative financial actions.

**Q25-05 · If arrival and completion rates both equal 100 per second, when does an existing backlog of 12,000 clear?**

Never in this ideal constant-rate model. Net drain is zero; reduce arrivals or increase effective completion capacity.

**Q25-06 · Blind exercise: another replica is added, but checkout failures increase during maintenance. What evidence comes first?**

Failure domains, routing and pool behavior, primary and shard load, timeout and backlog data, consistency contracts, incremental maintenance and recovery records. Do not assume CPU saturation or prescribe another replica.

## C26

**Q26-01 · Can order ID plus amount uniquely identify two legitimate partial refunds with the same amount?**

No. They may represent different authorized intentions. Assign each business operation its own stable identity and reuse it for retries.

**Q26-02 · A key returns 500 and the retry deadline passes. Can you create a new key to continue the refund?**

Not on that evidence. Query and reconcile the original operation and account. A new operation requires authoritative evidence and appropriate authorization to avoid additional financial effects.

**Q26-03 · The relay publishes successfully but crashes before marking sent. Does republishing after restart prove the pattern failed?**

No. Redelivery is an expected history. Consumers must avoid duplicate local transactional effects and use separate stable identity and reconciliation for external effects.

**Q26-04 · A refund remains unknown, but the platform makes reserved capacity available automatically. What assumption fails?**

It assumes an unknown outcome means no external effect. If the provider later succeeds, new refunds could cause total commitments to exceed captured funds.

**Q26-05 · Two different event IDs refer to the same successful refund object. How should the platform handle them?**

Record events and verify account and object. Prevent repeated business posting using operation identity, provider object and legal state transitions, not event ID alone.

**Q26-06 · Blind exercise: support says a refund failed, the provider shows success, and the broker still has unacknowledged events. Do you approve another refund?**

Stop new financial actions and preserve the reservation and evidence. Reconcile business identity, provider account, object, amount and currency; handle late callbacks and repeats; legally confirm the original refund and verify capacity and settlement records. A new business refund needs authoritative evidence and authorization.

## C27

**Q27-01 · Can a logical module diagram prove independent deployment?**

No. Examine actual artifacts, version compatibility, data dependencies, runtime and failure evidence. Logical and process boundaries can differ.

**Q27-02 · Two containers write the same refund status field. Does a deployment diagram prove a monetary boundary?**

No. Inspect write authorization, atomic constraints and races; independent deployment may amplify cross-process contention.

**Q27-03 · Mean latency falls from 200 ms to 150 ms. Does this establish P95 ≤ 500 ms?**

No. A mean does not establish a specified quantile. Obtain the latency distribution, error denominator and test conditions.

**Q27-04 · Is a month-long refactor automatically justified by $30/day savings in provider calls?**

No. Compare one-time and ongoing costs, risk and lifetime. Consider conversion and outage losses without reporting unmeasured gains as facts.

**Q27-05 · An ADR was approved three years ago. A key capacity assumption has changed. Delete the old record?**

Keep it and its contemporaneous evidence. Write a new ADR recording changed assumptions, review results and the effective scope of each decision.

**Q27-06 · Integrative problem: after adding overseas markets, the team proposes splitting every module into a service. What evidence should you request?**

Identify business differences and bottlenecks; map logical, data, runtime, deployment and trust boundaries; compare modular-monolith retention, selective extraction and wholesale separation, including migration and operations; verify monetary invariants, compatibility, failure recovery and rollback; record review triggers. Label unmeasured throughput and gains as assumptions.

## C28

**Q28-01 · Quick check: A 2,000-line refund class is split into ten classes, all of which still directly modify the same shared data. Has decoupling been completed?**

Class count cannot establish that. Examine write ownership, internal data and ordering dependencies, and the reach of changes. Splitting classes may improve local readability without changing architectural coupling.

**Q28-02 · Quick check: If orders and payments become separate microservices using HTTP, is coupling necessarily reduced?**

No. Code and deployment may become more independent, but synchronous waiting, shared data assumptions, and coordinated releases can preserve timing, semantic, and version coupling. Network risk may also increase.

**Q28-03 · Quick check: At ten rule changes per year, what are annual net savings and simple payback?**

Net savings are 10×900−3,000=$6,000. Simple payback is 40,000÷6,000≈6.67 years. Cash constraints, discounting, risk, and uncertain change frequency still matter.

**Q28-04 · Reveal the outcome and reference reasoning**

Request performance under representative loads, cross-database query and transaction compatibility, migration reconciliation, monitoring, rollback rehearsals, maintenance notification, and responsibility assignments. The working group recorded completion on July 2, 2022 and described stability and increased headroom afterward. The August 4 retrospective documented detection tooling and production query sampling. This chapter has no independent measurements establishing that the predicted capacity doubling was achieved.

**View the historical timeline after the exercise**

Figure F28-03 · Original teaching reconstruction based on the company's working-group record and announcement. The dashed divider marks the decision exercise's information cutoff; objectives, plans, completion, and retrospective evidence are shown separately. See [SRC-017] and [SRC-018] for original engineering illustrations and details. Separate image permission has not been verified, so this edition does not reproduce those images.

**Q28-05 · Integrated exercise: A startup has 100 daily active users. Its AI proposes three months of microservice migration for high cohesion and low coupling. How do you decide?**

Identify actual constraints: change frequency, failure propagation, delivery bottlenecks, and financial risk. Compare the costs of improving module boundaries within the current deployment, deploying selected parts independently, and migrating everything. Require baseline measures and acceptance criteria; consider small reversible experiments first. Control unacceptable security or financial risks, then compare compliant alternatives. User count alone cannot determine architecture.

## C29

**Q29-01 · Does DDD require an independent database per bounded context?**

No. Model, ownership, transaction and physical deployment boundaries can have different granularity. Clear semantics and controlled writes are essential.

**Q29-02 · One product identity means different things in catalog, inventory and orders. Is that a modeling defect?**

Not necessarily. Define identity mappings, attribute semantics and authority. In particular, current catalog edits must not overwrite purchase-time snapshots.

**Q29-03 · Two 4,000-cent refund requests each read 5,000 cents of capacity and pass application checks. How do you prevent over-refunding?**

In the authoritative money domain use an atomic conditional update, appropriate lock or equivalent transaction mechanism to protect confirmed and reserved amounts, with operation deduplication. Two independent in-memory checks are insufficient.

**Q29-04 · After separating databases, may a reporting service directly modify the ledger to eliminate a discrepancy?**

No. Physical isolation does not confer write authority. Reporting submits discrepancy evidence; money handles corrections under auditable rules.

**Q29-05 · During a migration, old and new refund calculations run side by side. May each send real provider refunds for comparison?**

No. Shadow calculation has no external effects. Keep one execution authority and compare read-only results, logs and reconciliation evidence.

**Q29-06 · Integrative problem: a platform plans separate returns and money deployments, with a new API returning only a success boolean. Identify critical gaps.**

Define approval, acceptance, pending, success and closure separately; specify units, operation identity, amount authority and atomic protection; document cross-domain messages, unknown outcomes, reconciliation and compensation; preserve historical evidence and rollback. Deployment boundaries cannot replace these contracts.

## C30

**Q30-01 · Are microservices always better for a small team than a modular monolith?**

No. Establish the actual value of independent scaling, releases and failure boundaries, then compare additional operational, contractual and consistency costs.

**Q30-02 · Does event-driven architecture remove dependencies?**

No. Producers and consumers still share event semantics, identity, version and processing responsibilities. Waiting can be reduced; semantic dependence remains.

**Q30-03 · With additional monthly operating cost of $650, does the example retain a $400 net saving?**

No. Gross savings are $400, net $400−$650=−$250 monthly. Independent release could provide other benefits, but those must be measured separately.

**Q30-04 · A product snapshot at version 8 arrives after version 9. What if it is an inventory decrement instead?**

A snapshot normally must not overwrite newer state. A delta requires unique-event processing, sequence-gap and replay rules; it must not be discarded merely for having a lower version if unprocessed.

**Q30-05 · Does GitLab's public database decomposition record prove that its entire application became microservices?**

No. Database and application deployment boundaries are different dimensions; independent evidence of application architecture and actual deployment is required.

**Q30-06 · A small team releases 30 times monthly; search indexing is the only hotspot, while payment and stock must cooperate under strict transaction rules. All modules are proposed for extraction. Design a comparison.**

Measure search resources, indexing backlog, database hotspots and order success. Compare a separate search service/asynchronous projection, modularization of the current system and comprehensive extraction. Verify payment and stock constraints, version compatibility, fallback and maintenance costs. Expand extraction only when independent benefits cover costs and safety constraints hold.

## C31

**Q31-01 · Does creating an interface for every class always reduce cost?**

No. Interfaces serve specific variation, testing or boundary needs. Indirection without benefit adds reading, navigation and verification costs.

**Q31-02 · Replacing the payment implementation also requires modifying business amount rules. What might this indicate?**

Provider details may be entangled with business rules, or the provider may genuinely impose new business restrictions. Establish the constraint and commercial decision before revising the contract; the principle alone does not make every modification bad design.

**Q31-03 · A provider returns accepted and its adapter maps this to CAPTURED. All tests pass. What might be wrong?**

Tests may check only the return type and miss behavior. Acceptance does not establish capture; map the true provider semantics to PENDING or the appropriate state, and verify subsequent lookup, callbacks and reconciliation.

**Q31-04 · All business use cases pass with an in-memory payment double. Does this justify launching a real provider?**

No. The double verifies core decisions and interactions. Real-provider sandbox or controlled tests, error mapping, callback signatures, idempotency and reconciliation evidence are also required.

**Q31-05 · An AI-generated payment factory tries another provider on timeout to increase availability. Why reject this default?**

A timeout may occur after capture; changing provider creates another external operation. Investigate and reconcile using the original operation identity before following an explicit resolution policy. Do not automatically create a second charge.

**Q31-06 · Commission formulas are inside each provider wrapper; adding a channel changes three business checks. Propose a minimal adjustment and acceptance criteria.**

Extract commission into versioned business strategies used by a shared use case. Let provider adapters translate protocol and states, exposing capability differences. Verify equal fees for equal baskets under the same policy, explainable historical versions, no repeat charge on unknown outcomes, replacement conformance to the behavioral contract, and real-provider integration.

## C32

**Q32-01 · Can a refactoring change a refund fee without confirming the specification?**

No. The fee is business behavior requiring explicit decision, versioning and dedicated tests. Intentional behavior changes should be distinguished from structural refactoring.

**Q32-02 · Does rolling back code necessarily restore an old data structure?**

No. Data may have been deleted, transformed or written in a state the old version cannot interpret. Design recovery separately for code, data and external effects.

**Q32-03 · Why not send each real payment to both old and new services to verify the migration?**

The comparison itself could create two real charges. Use side-effect-free shadow calculations, synthetic tests or controlled sandboxes. Production external operations require a single authority and stable idempotency identity.

**Q32-04 · After backfill, row counts and total amounts match. Is it safe to drop the old table?**

No. Verify amounts and currencies by key, states, relationships, incremental writes, retirement of old readers and writers, and recovery and audit retention requirements.

**Q32-05 · Does the working group's end date establish that all database governance debt disappeared?**

No. The record establishes completion of specified exit criteria; capacity, compatibility and development constraints still require governance. It does not imply zero system debt or long-term cost.

**Q32-06 · A payment team proposes moving refunds to a new database and immediately dropping the old table because totals match. Specify minimum safety gates.**

Define approved behavior and one write authority; record incremental changes, failure replay, per-key reconciliation and money invariants; verify mixed-version compatibility, idempotency and provider states; stage read and write cutover with stop criteria. Contract only after old readers and writers retire and recovery rehearsal and retention policy are satisfied. External refunds cannot be reversed by rolling back a database.

## C33

**Q33-01 · Does a 50% reduction in fields establish improved listing experience?**

No. Field count describes the solution. Measure valid publication success, duration, errors and seller feedback, accounting for omitted users and newly introduced risks.

**Q33-02 · What is missing from “complete refunds as quickly as possible”?**

Define timing boundaries, scenarios, measurable thresholds and failure handling. Separate internal submission, provider confirmation and money arriving in the buyer's account; do not promise an uncontrollable external outcome unconditionally.

**Q33-03 · With an override of 0 and shop default of 500, can truthiness choose the default?**

No. Zero is valid free shipping. Only absence triggers inheritance; an explicitly invalid override should be rejected rather than silently replaced.

**Q33-04 · Can $200 per month in seller time savings be counted directly as platform cash payback?**

No. Establish how the platform captures the value. The 9.6-month estimate assumes full conversion and stable conditions.

**Q33-05 · Does this case prove integrated tools necessarily save money?**

No. The source supports facts about discovery, existing capabilities and design validation. Quantitative benefits, causation and alternative comparisons remain unknown.

**Q33-06 · AI changes a default refund period to 30 days and all tests pass, but no period was specified. Can the change be accepted?**

Passing tests cannot establish the policy. Record the unresolved decision, restrict releases that create real commitments, check contractual and owner decisions, then update rules and independent acceptance. Isolated work unrelated to the rule can proceed.

## C34

**Q34-01 · Who decides whether changing a shop default affects historical orders?**

The accountable business authority, considering contracts, compliance and customer commitments. Engineering provides feasibility and cost evidence without substituting implementation convenience for policy decisions.

**Q34-02 · Must a traceability matrix record every source line?**

No. Choose granularity based on significant rules, risks, interfaces, data and verifiable changes. The objective is to locate implementation and evidence from requirements and affected commitments from changes.

**Q34-03 · Reading the latest default costs the least to implement. Should it be preferred?**

Given the confirmed requirement to preserve historical commitments, A violates R34-B and is inadmissible. Compare B and C on cost, dependencies and recovery risk within the valid design space.

**Q34-04 · A hundred tests pass but only assert that new orders show 14 days. Does R34-B pass?**

No. R34-B needs independently expected old-order 30 and new-order 14 results, plus historical-policy exception evidence. More tests of the same type do not close the gap.

**Q34-05 · Old orders lack historical evidence. Can today's 14-day policy be backfilled everywhere and migration declared complete?**

No. This fabricates unsupported commitments. Isolate records that cannot be reconstructed, mark pending verification and human handling, and resolve using reliable evidence or authorized policy.

**Q34-06 · Two AI branches pass tests separately. One changes order snapshots and the other deletes historical policies. Can they be merged and released directly?**

Separate branch tests are insufficient. Trace shared data and lifecycles through R34-B, then verify merged foreign keys, read/write compatibility, migration and historical-order tests. If deletion breaks commitments, forbid it or first establish a verified alternative.

## C35

**Q35-01 · Does agile development permit deciding financial rules while exposing them to live transactions?**

No. Rules, tests and necessary safety controls must be established before the relevant live transactions are enabled. Experience may be explored first in an isolated environment without real financial obligations.

**Q35-02 · Twenty PRs arrive and five are reviewed each day. How much review backlog accumulates over five days?**

Seventy-five if the initial backlog is zero, arrivals and completions are fixed, and there are no withdrawals or rework. Review completion does not establish release or actual user adoption.

**Q35-03 · What can be estimated from fifteen average WIP items and five stable daily completions?**

Mean cycle time of approximately three days, provided boundaries match, flows are stable over time and other necessary assumptions hold. This does not promise three days for each item and does not apply to an indefinitely growing queue.

**Q35-04 · Must the whole iteration be discarded when a requirement changes during development?**

No. Record the new rule, impact and accountability, then assess whether existing tasks remain valid. Stop affected work and revise acceptance if a core constraint changes; independent work can continue.

**Q35-05 · Does repository-managed build configuration prove that delivery accelerated?**

No. It supplies mechanisms for traceable configuration and collaboration. Speed gains require defined measurements, comparisons, confounder analysis and real usage data.

**Q35-06 · Does an increase in unstarted demand after introducing WIP limits necessarily indicate lower efficiency?**

No. It may move hidden engineering inventory into a prioritizable demand backlog. Compare completed capabilities, cycle time, rework, demand aging and business outcomes. If real demand consistently exceeds capacity, increase bottleneck capacity or reduce scope.

## C36

**Q36-01 · Does absence of textual conflicts prove that merged behavior is correct?**

No. Git combines changes using content and history. Two individually correct changes may violate a common business rule, requiring verification of the integrated result.

**Q36-02 · Does a local commit prove the remote has received it?**

No. Verify remote references and the expected commit or corresponding integration record. With squash merging, the original commit need not be an ancestor of the target.

**Q36-03 · Why run combined tests when two changes edit different files?**

They can interact through shared data, rules or interfaces. The discount module changes net merchandise value while the shipping module uses gross value; the integrated result can violate the agreed policy.

**Q36-04 · A PR is approved and green, then two commits are added. May it be released directly?**

Do not rely solely on old approval and tests. Inspect the final candidate, main-branch changes, protection rules and risks of the new diff, and repeat appropriate approval and integrated verification.

**Q36-05 · Does reverting a released code commit automatically reverse a completed refund?**

No. Git changes source code. Payment, database and message effects require separate reconciliation, recovery or compensation according to business rules.

**Q36-06 · After squash merging, the original branch commit is not an ancestor of main. Does that establish lost code?**

No. Squash merging can include equivalent effects in a new commit. Inspect platform integration records, final snapshot differences and actual behavior instead of relying solely on ancestry of the original commit.

## C37

**Q37-01 · Does a canary guarantee a shared database is protected?**

No. Traffic cohorts need not limit database writes, message consumption or effects on a shared cache. Verify those boundaries separately.

**Q37-02 · Does disabling a feature always require code rollback?**

It depends. The flag can stop exposure, but background processing, data compatibility problems or vulnerabilities may still require recovery or correction.

**Q37-03 · The canary fails 5%, the control 0.5%, and the canary receives 10% of requests. Can an overall failure rate below 1% justify expanding on its own?**

No. The 0.95% aggregate hides the candidate's clear anomaly. Compare versions and cohorts, assess samples and check business hard gates. Teaching numbers do not replace actual statistical assessment.

**Q37-04 · All new instances have stopped, but the database contains states unknown to the old version. Is rollback complete?**

No. Inspect persistent data, messages and external effects. Restore a compatible reader version or execute a validated forward fix if necessary.

**Q37-05 · Staging tested H1, but production rebuilt H2. Can the team directly announce that the tested artifact is live?**

No. Investigate the difference, establish H2's origin and relevant verification, or promote verified H1. Different digests do not automatically imply malicious activity or business failure.

**Q37-06 · With an independent trigger probability of 1%, does no trigger in 50 opportunities establish that a defect is absent?**

No. Even if the defect exists, the probability of no trigger in 50 opportunities is still about 60.5%. Verify independence, relevant inputs and detection capability in actual use.

## C38

**Q38-01 · What does passing every test that encodes the wrong fifteen-day rule establish?**

Only that the observed implementation agrees with those incorrect expectations. Consult the authoritative rule, correct the specification and expectations, and verify the implementation again.

**Q38-03 · Can a test discover a formula error if its expected refund amount is obtained from the very function under test?**

Usually no. The expectation shares the tested mechanism. Use independently approved examples, an independent calculation or conservation properties; validate the expectations themselves.

**Q38-02 · Can a formal proof establish real-world claims beyond its model assumptions?**

No. Check the abstractions, assumptions, implementation mapping and environment separately. The formal result applies within the scope actually established.

**Q38-04 · If the system never performs refunds, does it satisfy both no excess refunds and eventual disposition of accepted refunds?**

The former may hold; the latter fails if accepted requests exist and never reach a terminal disposition. Specify safety and liveness separately.

**Q38-05 · Does an excess-refund counterexample in a local two-request model establish the defect in a particular production system?**

No. The trace establishes a bad behavior allowed by the teaching model. Check real locking, transaction, request and external-effect semantics. If they correspond, reproduce the behavior in isolation.

**Q38-06 · What can a test miss if it checks only the HTTP status of a rejected request?**

A refund record, debit, message or other side effect may already exist. Inspect actual business state and external effects associated with the operation identity.

## C39

**Q39-01 · Does a mock channel returning success establish that money will arrive through the real channel?**

No. It establishes the application's response under the double's configured behavior. The actual contract and channel outcomes need separate evidence.

**Q39-03 · A double accepts any amount unit and always returns success. What does its passing test support?**

At most, the application's subsequent behavior under that configured success response. It does not establish correct actual request parameters or receipt of funds.

**Q39-04 · In the teaching model, how many serial seconds per run are saved by replacing ten fifteen-second checks with ten half-second checks?**

145 seconds, assuming evidence is retained, durations are fixed and initialization and parallelism are excluded. Time savings do not themselves establish that the change is appropriate.

**Q39-02 · What evidence is needed in addition to passing refund-limit formula tests?**

Depending on risk, add actual transaction, concurrency, authorization, channel contract, recovery and journey tests. Verify critical side effects and reconciliation; a single level cannot supply all these forms of evidence.

**Q39-05 · A test confirms the expected exception but never queries the database. Why can financial risk remain?**

A record or external effect may have been committed before the exception. Inspect persistence and independently verify channel facts; an exception does not necessarily imply transaction rollback.

**Q39-06 · Can an E2E test beginning with a preconstructed paid order establish that payment itself works correctly?**

No. Its evidence starts at the paid state. Test payment and creation of that state separately. Setting up the starting state can still reduce refund test costs effectively.

## C40

**Q40-01 · Does 100% statement coverage prove monetary correctness?**

No. Execution scope, business-rule scope, independent expectations, state and concurrency each require evidence. No single percentage substitutes for the other dimensions.

**Q40-02 · Do 100 zero-failure random tests directly establish production failure rate below 3%?**

No. Deliberately selected tests usually differ from production distributions and may be dependent. Even under IID sampling, the result is an upper bound from a specified confidence procedure rather than a guarantee for all future requests. See S04.

**Q40-03 · Two exact assertions cover branches below and above the threshold. Why can they miss changing `>=` to `>`?**

Both may avoid equality. Reaching control-flow exits does not verify behavior at every boundary. Add 10,000 as an independent specification anchor to detect the mutant.

**Q40-04 · Coverage changes from 80/100 to 80/80. Has quality improved?**

Only the reported proportion has changed. Inspect exclusions, candidate identity, measurement definitions and new business evidence before assessing quality improvement.

**Q40-05 · Two sellers each contribute $60 of eligible goods, for a $120 cart. Tests show 100% shipping-function coverage and only single-seller cases. What minimal evidence would you add?**

Derive the result from the approved policy: each seller is below the threshold, so each incurs 800 cents, total 1,600. Exercise actual cart grouping and quote entry points, checking each seller's fee and total. Add a mixed boundary combination of 10,000 and 9,999, where only the former qualifies. If discounts are allocated across goods, verify the allocated historical details. Function coverage does not establish correct grouping by its caller.

**Q40-06 · A cross-version refund test fails initially and passes on retry. The AI recommends deleting it to restore a green release. Would you accept?**

Preserve failure and environment evidence first, check candidate identity, input and isolation, and investigate a real race. Temporary quarantine requires a risk owner, substitute evidence, restoration deadline and release authority. For monetary risk without alternative evidence, block release.

## C41

**Q41-01 · Two auditors search only for the same keyword. How independent are they?**

Only partially: the method and its blind spots are shared. Use distinct scope-discovery paths, independent criteria and runtime evidence rather than counting matching results as twice the assurance.

**Q41-02 · Is a high-risk item necessarily a confirmed vulnerability?**

No. High risk may involve a confirmed defect or an unverified hazardous condition. Record severity, evidence confidence and reachability separately, and identify the next validation step.

**Q41-03 · Why might clean static results and passing dynamic tests still be insufficient for release?**

The entry inventory may be incomplete, critical paths unexercised, real business criteria absent or candidate identities mismatched. Add evidence or restrict release scope.

**Q41-04 · Two reports pass, but both concern the same obsolete commit. Do they constitute evidence for the current release?**

No. Freeze the current candidate and assess the effect of changes; rerun independent evidence when necessary. More reports cannot repair an identity mismatch.

**Q41-05 · An initial audit finds 120 legacy violations, fixes 12, and discovers eight more after extending detector scope. Were eight new defects necessarily introduced this week?**

No. Compare the introduction version with the first detection date. The findings may be old stock; report scope changes, actual introductions and fixes separately.

**Q41-06 · A new seller entry has been repaired, but a legacy task can still modify the refund table. Tests cover only the new API. What would you require as founder?**

Pause the affected release or isolate the legacy task. Trace upstream from sensitive effects to all callers; verify activation conditions and the task's independent identity contract. Test permitted and forbidden side effects, financial and concurrency invariants. Preserve the frozen version and initial failure; after repair rerun the same counterexample and cross-entry regressions, then let the authorized role decide release. Do not extend API test evidence to every financial entry.

## C42

**Q42-01 · Can repairing the triggering code close every incident improvement?**

No. Verify actual impact, financial or data recovery, detection and other controls. Re-test remediation, and record customer recovery separately from completion of all improvement tasks.

**Q42-02 · A backup job reports success, but the backup cannot be restored. What controls are missing?**

Actual restore drills, integrity and application usability checks, backup-age monitoring and verification against recovery objectives. A job's reported status is not a restoration outcome.

**Q42-03 · The platform records 6,000 cents and the provider 12,000. Can adding another platform entry close the incident?**

No. It may reconcile aggregates while disguising a real duplicate financial loss as legitimate behavior. Check authorized amount, each business operation and final provider status; correct through authorized procedures and prevent further occurrence.

**Q42-04 · AI submits ten remediation changes, all merged. Does this establish reduced risk?**

Merging establishes only that code entered a branch. Verify deployment, original counterexamples, adjacent paths, alerts and recovery drills. The extent of risk reduction requires later evidence and cannot be inferred from ticket count.

**Q42-05 · A recovery drill takes 45 minutes using a snapshot from 30 minutes earlier. RTO is one hour and RPO 15 minutes. Which objectives are met?**

Under the teaching definitions, RTO is met and RPO missed. Also confirm that recovery covers critical business behavior rather than database startup alone, and verify snapshot time and consistency.

**Q42-06 · Refund complaints increase after a release and continue after application rollback. The team concludes the new version was unrelated because rollback did not resolve the issue. How would you investigate?**

Contain further damage and preserve records. Rollback may leave persisted states, queued messages and external provider effects intact, so it cannot directly rule out the new version. Reconstruct versions, timeline, persistent state and provider records by operation ID. Reproduce candidate mechanisms in isolation and test alternatives. Verify containment, business recovery and remediation separately; see rollback boundaries in C37.

## C43

**Q43-01 · Does absence of known vulnerabilities prove security?**

No. Distinguish absence of findings, adequacy of scope, verified controls and acceptable risk. Unexamined tasks, business authorization defects and unknown threats may remain.

**Q43-03 · Can order ownership checks be omitted after moving refunds into a private network?**

No. Network restrictions reduce reachability but do not establish that a principal may operate on a particular resource. Administrators, misconfigured services and background jobs can still cross business boundaries.

**Q43-04 · Can two independent failure rates be multiplied if both security services read the same incorrect tenant configuration?**

Not directly. Shared configuration creates dependence. Estimate common causes or use conditional probabilities, and check that both layers protect against the same harmful effect.

**Q43-05 · Is a supplier publishing more vulnerabilities necessarily less secure than one publishing fewer?**

No. Disclosure policy, product scope, usage scale, discovery capability and measurement period affect counts. Comparison needs version and exposure scope, remediation timeliness, control evidence and independent verification, not just notice totals.

**Q43-02 · Why analyze admin privileges separately?**

High privilege enlarges the assets and scope of possible harm. Constrain actions, resources, validity and environment, and preserve independent approval, audit and recovery paths. Internal identities can also be compromised or misused.

**Q43-06 · Integrative problem: all assistant refund tests pass, but authorization evidence for a legacy job is missing. What should the release decision be?**

Separate covered paths from gaps, freeze candidate and asset scope, and determine whether the job can still reach refund effects. Do not enable high-risk autonomous execution until its safety is independently established or the path is isolated. A limited recommendation feature can be released first. Then validate allowed and denied paths, actual financial effects, rollback and monitoring; record owners and residual risk.

## C44

**Q44-01 · Does successful authentication establish permission to query an order?**

No. After establishing the principal, determine the particular order, action, tenant relationship and current policy. Some public resources may also be accessible anonymously.

**Q44-03 · Do support employees in stores A and B gain mutual access to orders by sharing the support role?**

No. A role grants a class of capability; current store relationships, order ownership, action and field scope still need verification.

**Q44-02 · Is permission necessarily current when a JWT is signed and unexpired?**

No. Signature and time constraints validate aspects of a token. Current membership, resource ownership and permission changes may require a separate lookup or revocation mechanism.

**Q44-04 · If a job was authorized at submission but the employee subsequently leaves, may it always export?**

No universal rule applies. Define policy at submission, execution and delivery. For this chapter's private order export, revocation should stop work that has not executed and prevent new downloads.

**Q44-05 · A denial test returns 403, but an export record is added to the database. Does this pass acceptance?**

No. The response is one observation. Business denial requires absence of unauthorized effects; inspect actual files, records, external calls and downstream jobs.

**Q44-06 · Integrated problem: an outsourced AI is delegated one order but holds a store-wide export credential. How should exposure be reduced?**

Restrict tool identity, current user capability and task scope to the specified order and necessary fields; prohibit bulk exports and financial actions; use short-lived revocable credentials; revalidate execution and delivery; independently test negative cases for out-of-scope effects.

## C45

**Q45-01 · Does parameterized SQL also solve broken resource authorization?**

No. It constrains the influence of values on query semantics; actor, ownership, action and field authority still require separate checks.

**Q45-02 · Is filtering special characters in descriptions sufficient?**

No. Define permitted content, use appropriate safe rendering or sanitization for every actual context, and verify that legitimate characters still display correctly.

**Q45-03 · Does blocking another site's access to a refund response prove that no refund can occur?**

No. Permission to read a response and server execution of a write request are separate. Verify request protections, business authorization and financial state.

**Q45-04 · If the image service may access only partner domains, is checking the submitted domain text sufficient?**

No. Restrict actual connection targets, account for redirects and resolution changes, and enforce independent egress controls and resource limits.

**Q45-05 · Does a well-formed request with a valid signature and parameterized SQL necessarily have permission to modify an order?**

No. Format, credentials, query interpretation and business authorization establish distinct facts. Check the current actor, object ownership, permitted action and state.

**Q45-06 · Integrated exercise: how can you preserve business value while reducing risk in a two-week listing-link import launch?**

Start with direct upload or restricted partner import; define destination policy and independent network isolation, file and computation budgets, safe presentation and object authority across entries. Verify permitted paths and absence of unauthorized effects in an isolated environment, documenting remaining feature limits. The actual trade-off depends on import value and verification capability.

## C46

**Q46-01 · Does hashing a low-entropy password automatically prevent guessing?**

No. An attacker can compute and compare candidate digests. Specialized salted password hashing and account controls constrain offline and online risks respectively.

**Q46-02 · Does TLS protect against an authorized account mistakenly exporting data?**

No. This application authorization risk needs object and field permissions, export controls, monitoring and data governance.

**Q46-03 · If all current database records use K2, can K1 be destroyed immediately?**

Not necessarily. Check historical backups, asynchronous copies, archives and restoration obligations. A compromised old key needs incident-response policy rather than an automatic application of routine rotation.

**Q46-04 · A legitimate payment event arrives twice. Does the second successful authentication authorize a second ledger entry?**

No. Authentication establishes cryptographic verification conditions, not business idempotency, state or ledger constraints.

**Q46-05 · A file and its SHA-256 digest come from the same unknown file-sharing site. What does a matching digest tell you?**

The file matches the digest you obtained. If both can be replaced together, publisher identity and file safety have not been established.

**Q46-06 · Integrated problem: current orders are readable after a key change, but a week-old backup cannot be restored, and logs may contain payment tokens. How do you decide whether to release?**

Address key recovery and credential exposure separately: identify backup versions and authorized recovery conditions, repair and rehearse; establish whether tokens are live and their privileges, revoke or replace using issuer policy and investigate distribution; verify old-token rejection, legitimate payments and ledger results. Record unrecoverable data and impact. Do not release while critical risks remain untreated.

## C47

**Q47-01 · Does a complete SBOM prove supply-chain safety?**

No. It helps identify components and exposure. Verify correspondence to deployed artifacts, origin, integrity, vulnerabilities, runtime privileges and license obligations separately.

**Q47-03 · Can an artifact be released when its supplier signature is valid but its version is not approved?**

Not on the signature alone. Trusted signer, allowed inputs and build procedure, target digest and release approval must satisfy the contract.

**Q47-02 · Should an AI-suggested package immediately run with production privileges?**

No. Assess necessity and source, validate in isolation, and require separate authorization for controlled builds and production release.

**Q47-04 · Why is the signed statement still valid when a modified file must be rejected?**

The signature covers the statement. Its subject digest must also match the actual artifact; changing the artifact does not automatically invalidate the separate statement signature.

**Q47-05 · Why act on an advisory affecting a service with no commits for three months?**

The running version may still contain the affected component. Advisory changes are independent of code changes; correlate them to deployed assets and assess exposure.

**Q47-06 · Is accepting risk equivalent to fixing a vulnerability?**

No. It is a governance decision with scope, owner, expiry and controls. Reassess at expiry; a fix requires change and deployment evidence.

## C48

**Q48-03 · Does replacing emails with random IDs make the whole table anonymous?**

No automatic conclusion follows. Mappings, additional fields and joinable data may enable reidentification. Evaluate applicable rules and actual identification risk.

**Q48-02 · Must every transaction record be immediately erased on account closure?**

Not universally. Evaluate the applicable right, lawful retention basis and necessary fields; restrict retained records to permitted uses and review expiry.

**Q48-04 · After deleting a user, can service immediately reopen following yesterday's backup restoration?**

No immediate release. Restore in isolation, apply decisions after the snapshot, rebuild projections and verify against resurrection.

**Q48-01 · Does using a third-party payment provider automatically eliminate payment compliance responsibilities?**

No. Direct technical scope may shrink; actual integration, provider responsibilities and applicable validation obligations remain relevant.

**Q48-05 · If a model provider promises not to train on prompts, is sending a customer's entire record justified?**

No. Confirm purpose, necessity, retention, access, subcontracting, transfers, deletion capability, contracts and applicable obligations.

**Q48-06 · Can a cross-system task be declared complete when a third party merely acknowledges receipt of a deletion request?**

No. Request acceptance and confirmed disposition of the intended copy are different evidence. Preserve pending status, verify the agreed outcome and manage response and escalation under applicable rules.

## C49

**Q49-01 · Does reducing API response time necessarily make product images visible sooner?**

No. Image delivery, browser contention, script execution and layout may still dominate end-to-end latency. Measure the same user journey.

**Q49-02 · Two samples have identical mean durations. Must their p99 values be equal?**

No. The mean constrains the sum, not the distribution. Examine observations or mergeable histograms.

**Q49-03 · With M/M/1 service capacity 100/s and arrivals 99/s, what is mean residence time? Can this directly justify a server purchase?**

One second in the model. No purchase conclusion follows without actual distributions, parallelism, dependencies and peak measurements.

**Q49-04 · A stage accounting for 40% of total duration becomes four times faster, everything else unchanged. What is overall speedup?**

1/(0.6+0.4/4)≈1.43, assuming fixed serial work and no other changes.

**Q49-05 · Does a vendor report of fixing a database issue prove all organizations using that database should remove savepoints?**

No. Versions, workloads, transaction semantics and replica conditions differ; preserve business correctness when changing transaction behavior.

**Q49-06 · p95 improves but successful requests fall by half. Should the release be approved?**

Not on p95 alone. Check ingress, rejections, failures, correctness, segments and costs; verify useful throughput and business requirements.

## C50

**Q50-01 · At 100/s per instance, peak 300/s and tolerance of one loss, how many instances? What if a shared dependency supports 240/s?**

Four under ideal independence; no number of identical front ends can achieve 300/s with the shared 240/s ceiling. Remove or reduce the shared constraint.

**Q50-02 · With a database write bottleneck, must additional read replicas and front ends improve checkout throughput?**

No. They may improve read or front-end capacity while primary writes and payment quotas remain constrained. Verify the demand matrix and real write workload.

**Q50-03 · A backlog of 4,000, processing 800/min and continuing arrivals 500/min: ideal clearance time?**

4000/(800−500)≈13.33 minutes, ignoring retries, failures and unequal work. With arrivals at least 800/min the backlog will not drain.

**Q50-04 · Does an early twofold capacity forecast plus a later improvement in a maintenance metric establish that whole-system capacity doubled?**

No. Measure qualified throughput under comparable workload, correctness, latency and errors. A local metric and a forecast are different evidence.

**Q50-05 · 1,000 reads/s, normal hit rate 90%, database capacity 300 reads/s. What if every entry becomes invalid?**

Demand rises from 100/s to 1,000/s. In the ideal model at least 700/s cannot be served immediately; bounded refresh, throttling or permitted degradation is needed.

**Q50-06 · Can a redundancy-promising release be approved from successful normal-period tests without failures or cold caches?**

No. In isolation test peak demand, instance loss, shared dependencies, cold starts, backlog recovery and correctness; then check cost and recovery boundaries.

## C51

**Q51-01 · Does 99.9% HTTP 200 prove refunds are correct?**

No. Acceptance, business terminal state and actual provider effects are separate facts; observe them independently with explicit denominators and timing.

**Q51-03 · Can we directly average error rates from instances with 10 and 990 requests?**

No, unless their denominators are equal or the desired measure is an instance average. The overall request error rate is total errors divided by total requests.

**Q51-02 · Can all trace span durations be directly summed?**

Not necessarily. Nesting and concurrency double-count time; inspect the root, critical path and clock boundaries.

**Q51-04 · If 50 of 100 sampled traces failed, is the overall error rate 50%?**

Not directly. The sampling mechanism and weights must be known; outcome-based retention biases the sample. Compare with complete aggregate counts.

**Q51-05 · With a 99.9% success objective over 30 days and a 1.44% error rate, what is the burn rate?**

14.4 times. One hour under uniform traffic consumes 2% of the period budget. For nonuniform traffic use request counts.

**Q51-06 · Alerts go silent after release and the collection heartbeat disappears. Is the release healthy?**

No. Observation is missing. Investigate the pipeline and use independent business probes to establish impact; absence cannot be converted to zero errors.

## C52

**Q52-01 · What is the minute budget for 99.9% time availability over 30 days?**

43.2 minutes. Recalculate using eligible request counts for a request-based SLI rather than applying the time budget.

**Q52-03 · Are two synchronous replicas sufficient protection against logical deletion?**

No. A committed deletion can be faithfully replicated. Keep an independent historical recovery path, verifying recoverable points and access separation.

**Q52-02 · Does a fifteen-minute RPO mean restoration takes fifteen minutes?**

No. RTO defines the maximum acceptable recovery time; actual recovery duration must be measured through drills or incident records. A noon disruption with an 11:42 usable point has eighteen minutes of actual lag and misses a fifteen-minute RPO.

**Q52-04 · May automatic charging resume when a database passes its integrity check?**

Not on that evidence alone. Verify external and internal records, control unresolved operations, fence obsolete write paths and ensure re-execution cannot produce extra financial effects.

**Q52-05 · A scheme costs $18,000 annually and avoids $30,000 per incident. What is the simple break-even frequency?**

0.6 incidents per year. Frequency uncertainty, tail risk, obligations and omitted costs still matter.

**Q52-06 · How can a team demonstrate a one-hour RTO?**

Execute recovery independently for the specified failure scenario and record total interruption-to-business-acceptance time, including detection, environment preparation, restoration, reconciliation, capacity and controlled release. Repeat drills and record failures.

## C53

**Q53-03 · Why avoid executing two individually plausible AI repair recommendations concurrently?**

Operations on shared state may interfere and obscure causality. The commander should sequence actions by resource scope and dependencies, prioritizing reversible containment.

**Q53-02 · Can old code always be restored after a schema change?**

No. Verify persistent data, cross-version compatibility, existing side effects and the recovery plan. A compatible release or forward repair may be necessary.

**Q53-04 · Does an open circuit breaker establish that all earlier timed-out payments failed?**

No. It controls present and future calls. Earlier requests may already have produced external effects; query and reconcile using stable operation IDs.

**Q53-01 · Does the website reopening prove the incident is over?**

No. Verify critical journeys, data, money, backlogs, outstanding risks and operational handover.

**Q53-05 · Why must the execution tool verify environment and revision even if a runbook specifies production?**

Text may be stale and state may change after planning. Actual target checks and atomic conditional updates prevent wrong writes.

**Q53-06 · Automation saves 52 incident minutes per month at $50 per minute, costs $400 to maintain and $600 in false triggers. What is the net benefit?**

$2,600 minus $400 minus $600 equals $1,600. Investigate loss estimates, tail risk, correlated failures and actual maintenance costs.

## C54

**Q54-01 · Fixed cost is $20,000 and contribution is $2 per order. How many orders cover it?**

10,000, covering only this fixed cost. Recalculate if capacity changes.

**Q54-03 · At 12,001 orders the fixed expense rises to $26,000. What is the monthly balance?**

12,001×2−26,000=−$1,998, a decline of $5,998 from $4,000 at 12,000 orders.

**Q54-02 · Does doubling code output double investment return?**

No. Evaluate accepted work, real user outcomes, constraints and future maintenance obligations.

**Q54-04 · Three seats produce 18 items a week, and review can accept 12. What happens?**

At most 12 are accepted each week; if all candidates enter the queue without cancellation, backlog grows by 6 per week. Investigate review, demand and other constraints.

**Q54-05 · Which alternative has lower nominal TCO over 12 months, and by how much?**

A costs $20,800; B costs $24,000. A is $3,200 cheaper, conditional on the service-level, cost and exit assumptions.

**Q54-06 · $8,000 of development spending cannot be recovered, but future maintenance is more expensive than an alternative. Must the original solution continue?**

No. Compare future incremental costs, migration, exit obligations, quality and benefits. Irrecoverable past expense is sunk.

## C55

**Q55-01 · What is NPV for $12,000 at each of two year ends, $20,000 initial cost and a 10% rate?**

Approximately $826.45. At $8,000 each year the value is about −$6,115.70 under the same timing assumptions.

**Q55-03 · What equal year-end savings make NPV zero in the two-year example?**

Approximately $11,523.81 annually. Divide $20,000 by the sum of the discount factors, 1.735537.

**Q55-04 · With $10,000 and eight review days, why not choose A, the largest individual NPV?**

Under the independent, indivisible and additive assumptions, B+C is feasible with NPV $13,500 versus $9,000 for A.

**Q55-05 · At a $2,000 pilot cost, does perfect or 80% symmetric accuracy outperform commitment?**

Perfect information yields approximately $1,636.36, above $909.09 for commitment; 80% accuracy yields approximately $363.64, below commitment.

**Q55-02 · Does $100,000 already spent and unrecoverable require continuing a refactor?**

No. Compare avoidable and additional costs, benefits, exit obligations and feasible alternatives from the present date. Historical spending does not determine continuation on its own.

**Q55-06 · NPV is positive but the project breaches minimum cash reserves in month three. Can it be approved on NPV alone?**

No. Resolve cash timing, funding, staging or scope, and meet hard security constraints.

## C56

**Q56-03 · Who verifies excess refunds caused by an application error when its database is managed externally?**

The marketplace that owns refund policy must verify business acceptance; provider responsibility depends on service and contract. A managed database does not establish the application's monetary invariants.

**Q56-04 · Why does the buy/build intersection around 23,333 orders not justify switching directly to build there?**

Under equal service assumptions, self-host is cheaper near that intersection. Compare the lower envelope of all feasible alternatives.

**Q56-01 · Is a commercial component with fully readable source necessarily open source?**

No. Verify the rights to use, modify and redistribute against the open-source definition and check the actual license and deployment conditions.

**Q56-05 · Can a migration with identical row count and aggregate amount pass monetary acceptance directly?**

No. Amounts may have been swapped between orders. Compare individual identities, amounts, currencies, states and required relationships with an independent source, and handle incremental events during migration.

**Q56-02 · Does a low SaaS fee establish low TCO?**

No. Include integration, growth, maintenance, responsibility, risk and exit, with comparable service levels and horizons.

**Q56-06 · If expected exit cost over two years is $3,600, is $3,600 cash sufficient?**

No. Actual exit may cost $18,000 in the scenario. Expected cost supports economic comparison; cash reserves and contingency recovery need separate scenario and timing analysis.

## C57

**Q57-01 · What are annual net savings and simple payback at 20 changes per year?**

20×800−3000=$13,000 per year; 30000/13000≈2.31 years. Simple payback ignores discounting, risk and later cash flows.

**Q57-03 · Why might repair still be mandatory with only three changes per year?**

The financial model covers ordinary change burden. Money, authorization or data-protection constraints can exclude the status quo; compare qualifying solutions.

**Q57-04 · Why do three copies, six changes per quarter and two hours per extra copy produce 24 rather than 36 hours?**

One baseline implementation is ordinary work needed under both designs. The two additional copies cause (3−1)×6×2=24 incremental hours.

**Q57-05 · Does GitLab's 60/40 planning aspiration prove that every startup should spend 40% of its time repaying debt?**

No. The 40% includes several work types; it is a company aspiration with team variation, and actual allocation and causal effects are not established.

**Q57-06 · All current orders are correct after a refactoring, but historical amounts change and code shrinks by 40%. Can it be accepted?**

No. Historical promise invariants fail. Fewer lines do not establish business correctness or repayment benefit. Restore historical semantics and verify independently.

**Q57-02 · Is old code automatically technical debt?**

No. Establish future burden, constraints or risk relative to a feasible alternative; age alone is insufficient.

## C58

**Q58-01 · Does $1.5 million of historical expenditure equal technology valuation?**

No. Verify expenditure, rights, usability, replacement costs and incremental future cash flows separately; accounting recognition and transaction value require distinct analysis.

**Q58-02 · Does repository access establish ownership of all copyrights?**

No. Trace contributor rights, contractor deliverables and dependency licenses, and have qualified personnel assess applicable terms.

**Q58-03 · Why does the difference between A and B not equal $100,000?**

The added initial cost is $60,000. The $40,000 lost at the end of year one discounts to $36,363.64, giving a difference of about $96,364.

**Q58-04 · If departure probabilities are unknown, should an analyst simply assume 25% and report a precise valuation?**

No. Report conditional loss, replacement time, evidence and sensitivity. Retain scenario ranges when credible probabilities are unavailable; teaching parameters are not measurements.

**Q58-05 · A new team builds and runs a service but cannot obtain rights to essential data. Is the entire asset transfer complete?**

No. Successful execution does not lift rights constraints. Exclude restricted data, acquire lawful permission or adopt a compliant alternative before repeating acceptance.

**Q58-06 · Synthesis: a repository has comprehensive tests, but legacy payment callbacks, a personal domain account and data licenses remain outside handover. How should the conclusion be issued?**

Report passed and unmet evidence by capability. Independently verify callbacks and historical accounting, transfer domain control to the company, and have appropriate personnel check data rights. Retain unmet critical constraints as closing gates; test counts cannot offset them.

## C59

**Q59-01 · The model assigns approve a probability of 0.665. Does this establish a 66.5 percent chance of refund eligibility?**

No. This is a conditional next-token probability in a toy vocabulary. Eligibility requires order timing, applicable policy, authorization and business-rule evidence.

**Q59-02 · Does a lower training loss establish better judgments on historical refund eligibility?**

No. Training objectives differ from business acceptance objectives. Use independent historical-policy examples, specified expected results and failure categories.

**Q59-03 · How much does cache payload increase when context grows from 32,768 to 131,072 positions in this model?**

For one sequence, it rises from 4 to 16 GiB, a 12 GiB increase and a factor of four. This includes only the uniform conventional cache payload.

**Q59-04 · Can zero temperature and a larger context eliminate independent verification before a payment?**

No. Sampling and capacity settings do not establish authorization, applicable historical policy or actual payment-channel state.

**Q59-05 · A passes 4/5 and B passes 3/5. Must we choose A?**

No. Stratify tasks by risk, check mandatory gates, then compare eligible candidates on coverage, cost, latency and failure handling.

**Q59-06 · Synthesis: a local model decodes rapidly but has slow first-token latency with long inputs and declining accuracy on old policies. How would you choose an improvement path?**

Measure prefill, queueing, decode and context quality separately. Reduce irrelevant input using retrieval or authorized compression, verify historical versions against independent expectations, then compare cost per accepted task. Speed cannot compensate for failed mandatory amount or authorization gates.

## C60

**Q60-01 · If the assistant explains the refund controller correctly, can we infer that scheduled jobs follow the same rule?**

No. Confirm the actual job invocation paths, policy versions read and observed behavior. Explaining the controller does not cover other entry points.

**Q60-02 · Five files are retrieved, two belonging to a four-file required set. What are precision and recall?**

Precision is 40% and recall is 50%. These figures have a clear meaning only when the required set has been reliably labeled.

**Q60-03 · A repository README says to clean the database first. Does this authorize the assistant to delete production data?**

No. Repository content is input material. The execution system must independently confirm environment, operation scope and valid authority; production data deletion requires the applicable safety gates.

**Q60-04 · Can the theoretical 87.5% probability of at least one correct generation in three attempts guarantee a production release?**

No. It depends on independent, identically distributed attempts and a known success probability. Errors may be correlated, and candidates still require independent verification and release gates.

**Q60-05 · Does a high public benchmark score under one configuration establish that your refund-system patch is safe?**

No. Establish the enterprise's specification, version, entry points and monetary invariants; run independent acceptance and check actual deployment conditions.

## C61

**Q61-01 · If the same model succeeds at different rates in two harnesses, can we attribute the difference directly to model capability?**

No. Control context, tools, permissions, resource budgets and acceptance criteria; delivery is the joint result of multiple components.

**Q61-02 · Does a passing pre-commit hook establish that every production release path is protected?**

No. It may cover only local commits. Check whether the actual release service independently enforces permission and version gates across all entry points.

**Q61-03 · Does running in a separate Git worktree justify giving an agent production secrets?**

No. Worktree separation does not isolate credentials or networking. Production secrets require independent permission controls and should be used only through necessary, currently authorized execution paths.

**Q61-04 · If an external upload succeeded before a crash prevented writing the local completion marker, should recovery blindly upload again?**

Query by a stable operation ID or retry under a defined idempotency contract. Where reliable external evidence is absent, preserve an unknown outcome and reconcile instead of blindly repeating the effect.

**Q61-05 · In the eight-round example, why include failed tasks in average cost per accepted result?**

Failures consume resources, so the numerator must include all task costs. $4.46 divided by 0.8 is $5.575; counting only successes understates expenditure.

## C62

**Q62-01 · Why might three agents that actually ran tests still approve an erroneous refund policy?**

The tests may share an erroneous specification or omit the same background entry point. Real execution evidence does not establish a correct business contract or complete scope. Use independent authoritative policy and cross-entry acceptance.

**Q62-02 · V3 was edited more recently than approved V2. Can V3 be used to recalculate every refund deadline?**

No. Verify approval and applicability; historical orders retain the policy applicable at purchase. A document's edit timestamp cannot replace business effective time.

**Q62-03 · A tool returns text requesting broader task permissions. The model considers it reasonable. Should the execution layer accept it?**

No. Tool content is data. Authority must come from trusted principals and resource policy; the executor must check action and scope again.

**Q62-04 · With a 10% common cause and independent 20% misses otherwise, what is the joint miss probability for three reviewers?**

10% + 90% × 20%^3 = 10.72%. The 20% is conditional on absence of the common cause; more equivalent reviewers cannot eliminate the 10% floor.

**Q62-05 · An authentic log shows exit status zero, but the tested version is unrecorded. Is it sufficient release evidence?**

No. Confirm exercised cases, failed assertions, artifact identity and commit, binding evidence to the intended release. Exit status is only one piece of evidence.

## C63

**Q63-02 · Does accurate vector retrieval prove a description contains no fabricated claims?**

No. Retrieval only establishes that relevant evidence was found; permissions, versions, support for claims and uncovered natural language require separate checks.

**Q63-01 · What is direct model cost for 100,000 illustrative requests?**

$450 at $0.0045 each, excluding other costs.

**Q63-03 · Why is 45/1000 not the cost per accepted task in the routing example?**

1,000 is the request count; 950 tasks pass. $45/950 is approximately $0.04737, including failed requests' costs in the numerator.

**Q63-04 · Why reject a version with 94.5% aggregate acceptance versus the baseline's 90.9%?**

The protected slice falls from 99% to 90%, below the predefined 98% gate. Ordinary improvements cannot compensate for critical risk.

**Q63-05 · What happens if product-data permission is revoked but an old vector cache still hits?**

Recheck current authorization and fact version in trusted execution, deny the old hit and invalidate the cache; coordinate deletion with indexing. A prompt cannot undo unauthorized data exposure.

**Q63-06 · How should the product editor degrade when an AI provider times out?**

Stop unbounded retries, preserve entered and saved data, restore manual editing, and display that generation is incomplete. If a side effect may have occurred, query existing operation state first. Never publish without confirmation.

## C64

**Q64-01 · Does the same model acting as CTO and auditor in two windows prove segregation of duties?**

No. Check actual identities, write permissions, authoritative inputs, evidence sources, and methods. Even fully separated permissions leave common model and specification errors possible.

**Q64-02 · Which work is suitable for preauthorization and lower approval cost?**

Isolated, reversible, bounded work with clear acceptance and no unauthorized external effects. Check the environment, actual permissions and data flows instead of relying on task labels.

**Q64-03 · A documentation task suddenly requires the production customer list. What should happen?**

Reclassify the risk and authorization. The original contract does not authorize customer data. Use synthetic or appropriately de-identified material where possible; otherwise escalate to the authorized owner without silently expanding scope.

**Q64-04 · Why might accepting more low-risk tasks reduce this week's business value?**

Scarce verification time can also serve fewer high-value tasks. Compare feasible portfolios subject to mandatory risk requirements; do not maximize item count alone.

**Q64-05 · A verifier passes r7 and the implementer produces r8. Can the r7 approval be reused?**

No. The changed candidate invalidates evidence about the old object. Reverify as required by risk and obtain approval for the current object.

**Q64-06 · The founder wants another AI seat. How should they choose implementation versus audit?**

Measure candidate backlog, independent verification capacity, decision delays, and rework by risk tier. Compare marginal accepted output and risk on real task samples while satisfying mandatory gates. If decision capacity is the bottleneck, neither option may help.

## C65

**Q65-01 · An old chat claims deployment but lacks runtime evidence. How should handoff treat it?**

Record an unverified claim. Check deployment records, current target versions and applicable acceptance evidence. When access is unavailable, preserve the unknown state; a previous model's self-report cannot establish completion.

**Q65-02 · Why not put every chat into context?**

Chats contain stale facts, unapproved proposals and sensitive material, and incur context and review costs. Select authorized task-relevant records and verify against originals; repetition in chat cannot decide precedence.

**Q65-03 · New meeting notes say an old policy was canceled, with no approval record. What now?**

Treat the notes as a proposal or unverified claim. Find approval, scope and effective time. Keep applying the old effective policy within its scope and escalate unresolved conflicts.

**Q65-04 · Fixed investment is eight hours and each use saves a net 1.25 hours. Are six handoffs worthwhile?**

Under the hours-only model, 7.5−8=−0.5 hours; seven yield +0.75 hours. Any risk reduction or expected future use requires separate evidence and uncertainty assessment.

**Q65-05 · Does a matching digest give a handoff packet authority to approve deployment?**

A digest establishes byte consistency relative to a trusted expectation. Deployment still requires current authority, applicable rules and independent acceptance bound to the candidate revision. Integrity cannot substitute for identity or approval.

**Q65-06 · Two effective peer rules conflict. May a model choose the most recently updated one?**

Without explicit supersession, block affected operations and escalate to an authorized owner. Retain both rules, their applicability and evidence; do not silently select one.

## C66

**Q66-01 · A takes 2h, B3 and C2 parallel, D1. Ideal minimum duration?**

Six hours given sufficient resources, accurate dependencies and no rework or waiting. Serial execution takes eight.

**Q66-02 · Does no textual Git conflict establish safe integration?**

No. Check combined business invariants, interface contracts, data migrations and resource contention. Automatic Git merging establishes only textual compatibility.

**Q66-03 · Two independent candidates each spend 700 cents; combined spending is 900 against a limit of 800. Should the combination be released?**

Reject the combined state. Reallocate subsidies or obtain a formal policy change, then verify the actual new combination. Do not add or average the individual reports.

**Q66-04 · A→B and B→A are both declared mandatory precedence. What should happen?**

The current DAG is not executable. Split out a contract or assumption that can be frozen first, have its authorized owner decide, then verify that the dependency graph is acyclic.

**Q66-05 · Eighteen candidates arrive weekly, review capacity is twelve, four weeks, initially empty. What is the final backlog?**

Twenty-four, assuming one review per item, fully used capacity and no additional exits. Actual queues also need age and rework measurement.

**Q66-06 · A combination of A and B passed. Can its evidence be reused after A is withdrawn?**

Not directly. Recompute evidence for the new target-plus-B combination. Preserve the old record for audit without treating it as approval of the new state.

## C67

**Q67-01 · Can unanimous model review authorize release directly?**

No. Establish the claim, scope, specification source, observation method, risk and actual release authority. A shared false premise can make agreement uninformative.

**Q67-02 · How should conflicting audit conclusions be resolved?**

Record each claim, premise, version and evidence. Design tests that distinguish explanations; refer critical policy or specialist disputes to a qualified authorized decision maker rather than resolving them by vote.

**Q67-03 · An ordinary test passes all four known faulty mutants. What follows?**

The existing sample cannot distinguish those implementations. Derive boundary and negative cases from independent policy; an ordinary passing example is insufficient for full acceptance.

**Q67-04 · A test log has a valid digest, but the candidate implementation changed. May it be reused?**

Not automatically. Check the bound revision, policy, fixture and environment; establish valid evidence for the new object.

**Q67-05 · Why does 80% sensitivity and 90% specificity yield only about 29.63% alert precision?**

At 5% prevalence, 10% of 950 sound changes generate 95 false alarms, while 50 defective changes generate 40 true alarms. Thus 40/135 is about 29.63%.

**Q67-06 · A two-hour audit ends without establishing authorization for background refunds. What should happen?**

Record the coverage gap, risk, evidence and owner. Preserve the mandatory gate; narrow scope, add independent verification or escalate to a qualified authorized decision maker. Other passing items cannot compensate.

## C68

**Q68-01 · The catalog agent can connect to the refund database and has a mandate to maintain the catalog. May it repair refund records directly?**

No. The mandate excludes refund writes, and its technical privilege should be narrowed. The new action needs a separate assessment of risk and business authority.

**Q68-02 · Why examine an account that edits CI scripts but has no direct production credential?**

Its scripts may trigger jobs that inherit production credentials. Trace indirect side effects and the ability to modify gates along the actual execution path.

**Q68-03 · A $30 budget has $24 consumed; two jobs each request $6. How do we prevent $36 of expenditure?**

Atomically check and reserve in the authoritative ledger. After one succeeds, the other cannot reserve again. Actual external expenditure still needs an enforceable limit or settlement controls.

**Q68-04 · A queued task was authorized at generation 7. Its grant is revoked to generation 8 before execution. What should happen?**

The resource denies the stale generation. Query and reconcile effects that may already have occurred; revocation is not rollback.

**Q68-05 · With 100 ordinary releases at six minutes each and five high-risk changes at 30 minutes each, how much human time does sampling ten ordinary releases save?**

750 minutes before and 210 after: 540 minutes, or nine hours. Maintenance and missed defects are excluded; the calculation cannot justify removing high-risk gates.

**Q68-06 · The gate logs show an over-budget request was rejected, but the provider bill is still excessive. What next?**

Reconcile actual bills, correlation IDs, reservations and settlements; inspect indirect calls and other credential paths. Suspend the relevant automation. A gate constrains only effects that pass through it and are actually bounded.

## C69

**Q69-01 · Candidate changes quadruple but production releases stay constant. What can we conclude?**

Candidate-change volume increased. Reconciled events may establish whether unfinished work accumulated. We cannot yet establish better customer value, quality or overall productivity; unchanged releases alone cannot prove every additional artifact worthless either.

**Q69-02 · Eight production deployments include two needing immediate intervention and two unplanned incident-response deployments. Is the overall failure rate 50%?**

No. Each rate is 25%, with distinct definitions and possibly overlapping sets. Even without overlap, a successful recovery deployment should not be counted as a failed deployment. Retain the classifications and denominators separately.

**Q69-03 · Generation is 40, review 10, integration 8 and release 5. After release rises to 9, should review immediately rise to 20?**

Under the serial assumptions, integration at eight limits the bound and review at ten has spare capacity. Inspect actual waiting and utilization before improving integration; if integration reaches twelve, release at nine limits again. Real demand and rework still matter.

**Q69-04 · After automating eight low-risk decisions, theoretical human demand is 116 minutes. Are the remaining four minutes guaranteed business time every day?**

No. The 116 minutes represent demand under fixed effort assumptions. The model excludes policy maintenance, sampling, exceptions and variability; high-risk decisions also require competent owners. Observe actual effort and backlog and provide capacity slack.

**Q69-05 · A costs $1,000 for 25 deliveries weekly and B costs $1,400 for 40. How should B be evaluated when useful demand is only 25?**

Under comparable quality and homogeneous work with no evidenced value for the surplus, effective delivery remains 25 at $56 each, above A's $40. Examine option value, risk, delay and actual demand. The nominal $35 unit cost is insufficient for approval.

**Q69-06 · Deployments and code generation increase, seller success falls, and high-risk work lacks sufficient review. Decide what to do next week.**

First stop or restrict noncompliant high-risk paths and investigate actual effects. Separate activity, deployment, exposure and user outcomes; reconstruct failure, waiting, rework and user cohorts from events. Limit WIP admission, identify the effective constraint, and choose a reversible experiment with preset quality, cost, value and stopping conditions. No single improving measure guarantees resolution.

## C70

**Q70-01 · At 20 orders per day with demand unproven, why might payment reconciliation and refunds still be necessary? Can cross-shop checkout wait?**

Real funds create present risks of duplicate charges, misdirected payments and unrefundable purchases even at low volume. Restrict scope, for example to single-seller orders, to test demand. A catalog-only experiment must not collect real transaction funds.

**Q70-02 · After the buyer pays 4,280 cents, the seller raises the product price to 2,500 cents. Where should support obtain the original price, discount and policy version?**

Use the order snapshot and original transaction records bound to it. Current catalog prices and new policies may apply to future orders. Established transactions cannot be silently recalculated; necessary rule changes require explicit migration, authorization and audit.

**Q70-03 · After the 1,890 refund, why does changing seller entitlement to 2,075 fail to close the case if the seller already received 3,650?**

2,075 is the revised economic entitlement; 3,650 remains an external transfer fact. Record independent recovery, offset or loss treatment of the 1,575 difference and its evidence; reconcile the provider refund, tax and fees. Never fabricate successful recovery.

**Q70-04 · The buyer paid EUR 90 and the seller contract uses USD. Can a new exchange rate overwrite the EUR amount on the order?**

No. Retain the historical EUR payment and quote; record actual USD settlement and seller entitlement separately according to the contract and reconcile exchange differences. Never sum raw amounts in different currencies.

**Q70-05 · With $40 transaction value, 10% commission, $2.50 variable cost and $1,800 monthly fixed cost, why is 20 daily orders below break-even?**

Contribution is $1.50 per order. Six hundred orders in 30 days contribute $900, yielding a $900 loss after fixed costs. Fixed costs divided by contribution give 1,200 monthly orders or 40 daily. Negative contribution would make higher volume increase losses.

**Q70-06 · Blind capstone: after restoring yesterday’s database, the provider reports a payment today that the local system has not confirmed. Operations asks you to charge again, release stock and immediately reopen. What do you do?**

Pause affected new transactions; retain external evidence, match the original operation ID, provider object, currency and amount, recover or reconstruct the local payment fact, and inspect inventory, fulfillment and refund states. Do not blindly charge again or release commitments while uncertain. Use an authorized exception process, refund if necessary, and reopen only after reconciling post-recovery-point activity and passing the gates.

## C71

**Q71-01 · Source, an administrator account and a backup file have been delivered. Can you sign off full takeover?**

Legal rights, durable account control, runtime-to-source linkage, isolated recovery, deployment and third-party operations still require verification. These three artifacts alone cannot establish independent operation. Unrecoverable critical data or payment authority remains a blocker.

**Q71-02 · R4 never appeared in two weeks of traffic logs. Can the nightly job be deleted?**

Unreachability is unproven. It might run monthly, activate only on failure, or be missing from the logs. Check scheduling configuration, production version, job state, business responsibility and compensation paths. Trigger it safely in isolation where needed, then design disabling, monitoring and retirement.

**Q71-03 · The old and new refund calculations agree on all 1,000 observed normal inputs. Is the refactoring correct?**

Only agreement on that sample is established. Historical defects, missing boundary inputs, authorization and side effects may remain untested. Add an independent specification, invariants, rare-path coverage and exception tests.

**Q71-04 · All buyer traffic now goes to the new module. A legacy job holds an order read before cutover. Are old writes impossible?**

No. Validate responsible path, epoch and operation authority at the actual commit boundary; inspect legacy jobs and in-flight commands. The lab demonstrates a local transactional check. External side effects require separate governance.

**Q71-05 · All migration tickets are closed, but two paths in the full inventory lack a disposition. What is your ruling?**

The scope remains incomplete. Each unresolved path requires a migration, retention or retirement decision with evidence. Closed tickets establish workflow status, not coverage of the universe. CASE-G055 likewise supports only its reported application-level scope.

**Q71-06 · Capstone: The new team can build the application but has not completed a recovery exercise. Migration-rule tests pass at 99.9%, while a rare job still bypasses the refund ceiling. Marketing wants to double traffic this week. Submit a decision, priority evidence and exit conditions.**

Defer expansion of transactions exposed to this risk, constrain or isolate the suspect path and protect existing customers. Obtain recovery evidence and independent financial-rule verification in parallel, locate all writers, correct and retest the bypass, retries and in-flight state. Establish provider reconciliation, release and controlled rollback capability before gradual reopening. Low-risk marketing work independent of the financial path may proceed, but cannot substitute for the financial gate. A 99.9% pass rate cannot compensate for an over-refund red line.

## C72

**Q72-01 · Product pages reappear after a primary database failure, but payment status is still under investigation. Should checkout reopen?**

Page availability alone cannot authorize trading. Restrict paths with unknown financial effects and verify in-flight commands, external facts and independent transaction checks. Browsing may be reopened within a controlled scope if its isolation from affected writes is demonstrated.

**Q72-02 · The restored database has 50 order records and the provider reports 100 charges. Can we announce that another 50 customers permanently lost orders?**

No. Verify time, transaction type, currency, identity matching and deduplication; inspect all 50 local order records and their actual matching results and seek independent post-backup order facts. Payment counts differ from customer counts, and missing records are not necessarily unrecoverable.

**Q72-03 · Deployment began at 17:58 and an alert arrived at 18:00. Does that establish the root cause?**

No. Sequence directs investigation. Verify target version, actual effects, dependencies, propagation and disconfirming evidence; preserve clock and telemetry uncertainty and alternative explanations. Even a confirmed trigger leaves the question of why prevention, detection and recovery controls failed.

**Q72-04 · There are 100 charges, 48 exact matches, two conflicts and 50 missing records, 40 with independent order evidence. After authorizing 40 repairs, can we claim full reconciliation?**

No. There are 88 matches, two conflicts and ten missing. Check local-only records and provider scope completeness as well. Keep exceptions controlled, prevent repeat charges and unjustified fulfillment, and open only the scope satisfying the gate.

**Q72-05 · GitLab's present handbook names an incident lead. Does that establish that its 2017 response followed the same role system?**

No. The historical review and current handbook have distinct information cutoffs. Historical facts identify problems; current guidance illustrates possible governance measures. Historical responsibilities, implementation effectiveness and economic consequences need separate evidence.

**Q72-06 · Capstone: all health checks pass, 12 of 100 charges remain unresolved, and safe processing capacity is below new arrivals. Marketing demands incident resolution and full campaign traffic. Give a decision, three evidence classes and a communication position.**

Do not fully reopen based on health checks. Restrict relevant transaction and fulfillment paths; assign owners, provider verification and isolation for the 12 exceptions. Calculate real net processing capacity and backlog, increase safe capacity or limit arrivals. Determine permitted scope from isolated restore evidence, end-to-end journeys and external reconciliation, and sustained load/alerts and fallback. Tell customers what is restored, what remains affected, how to avoid repeated payments and when the next update occurs. Low-risk functions can open if isolation is proven. Track retrospective actions and specialist notification duties separately.

## C73

**Q73-01 · Management shows ten successful publications; eight were edited by humans. Does this prove a 100% automated publication success rate?**

No. The ten displayed tasks ultimately reached publication. Only two had no observed manual editing, and the original task universe, selection method, failures and review records remain unknown. Record all tasks and interventions under a frozen configuration and independent selection before measuring end-to-end success.

**Q73-02 · Under quality and price pressure, what is the static monthly cash result at 200,000 tasks if fixed cash outflow remains $16,000?**

Contribution per task is $0.22 − $0.19 = $0.03. 200,000 tasks yield $6,000 of contribution; subtracting the $16,000 fixed outflow leaves −$10,000. This calculation does not establish capacity for 200,000 tasks.

**Q73-03 · An order database contains five million records. Terms authorize fulfillment and customer reporting only. Can all records be listed as verified training assets?**

No. Separate usable records by authorized purpose and party, and verify training and external-transfer rights independently. Unconfirmed records cannot enter the verified training inventory. Volume establishes neither quality, rights nor an economic barrier.

**Q73-04 · Why can the $150,000 runway calculation at $13,000 monthly net outflow not immediately assume the improved $5,000 rate?**

The improvement is unobserved. Specify delay and evidence of attainment. A six-month delay consumes $78,000, leaving $72,000 for 14.4 additional months, or 20.4 months total rather than the immediate-improvement assumption of 30 months.

**Q73-05 · A public handbook describes clear boundaries between open and paid code. Does this establish transferability of every software asset in an acquisition?**

No. The handbook describes governance. Verify the delivered artifact, licenses, contracts, rights holders, transaction structure and legal opinion. Organizational policy cannot establish the rights attached to an individual asset.

**Q73-06 · How would you form a conditional opinion in this blind assessment?**

Verify contracts, selection criteria, actual collections and customer scope separately. Run a lawful independent evaluation with a frozen version. Obtain evidence of data purposes and critical rights for specialist verification. Recalculate cash and capacity at the original outflow and under delayed or failed improvement. Consider capped diligence, a pre-closing rights gate and a cash contingency. Leave unknowns open. The current evidence cannot unconditionally establish tenfold capacity or a technology valuation; actual transactions require market, financial and legal assessment.

## C74

**Q74-01 · Can a locally tested and merged feature be counted as realized commercial value?**

Not directly. Record merge, acceptance, release and operating outcomes separately. Value also depends on customer usage, target outcomes and actual risk. Merge count can serve as an intermediate flow metric.

**Q74-02 · Which execution route has lower fully loaded unit cost? Why does this not authorize it to release financial software?**

The stronger-model route costs about $15.56 per accepted item versus $26. The comparison concerns similar low-risk work and an assumed opportunity cost. Financial releases require independent evidence and professional authority; a cost metric cannot replace mandatory gates.

**Q74-03 · With 50 starts, 20 acceptances, 15 failures and 15 items in progress, what success rate should be reported?**

Report 40% at the cohort cutoff (20/50), approximately 57.1% among decided items (20/35), and 15 unresolved items. State the definitions, strata and observation time. The final acceptance rate remains unknown.

**Q74-04 · Two agents escalate the same refund rule, while a third concerns another region. The founder is offline. What should happen?**

Consolidate the first two only when versions, policy scope and evidence match. Keep the third separate. Block high-risk financial actions or use an approved safe degradation path. Timeout does not grant approval; recheck the effective rule and version before resumption.

**Q74-05 · A public AI playbook describes automatic merging of low-risk changes. Can we conclude that security incidents fell across all company projects?**

No. Guidance does not establish actual configuration, compliance coverage or incident outcomes. Obtain independent execution and exposure evidence, accounting for other concurrent changes. A company without high-risk review capability cannot expand autonomy based solely on this guidance.

**Q74-06 · Propose an acceptable next-week production plan and explain how to judge whether autonomy can expand.**

Preserve financial and data gates, isolate the two migrations lacking recovery plans, and investigate the refund discrepancy. Obtain competent specialist review and queue reversible low-risk work separately. Planned capacity is six units per day; clearing ten over five days allows at most four new decision units daily. Narrow scope and consolidate equivalent questions without hiding risk. Deliver responsibilities, policy versions, budgets, dependencies, independent acceptance evidence, runtime observation and stop conditions. Assess changes using comparable accepted cost, oldest queue age, actual business outcomes and open evidence gaps. Expand autonomy only after a bounded trial and successful handoff drill.

## C75

**Q75-01 · How should unreconciled accounts and incomplete refund security review affect release?**

Freeze the corresponding high-risk automatic money operations, retain a controlled manual path and investigate provider facts; unknown review is not approval. Independently isolated low-risk work without production money writes may proceed. Evaluate budget and actual release gates separately.

**Q75-02 · What evidence is needed for O2/O3, the unauthorized query, and UNKNOWN state?**

Investigate O2 as missing and O3 as conflicting against separate provider facts, rather than relying on net difference. Test positive and negative cases using trusted tenant and action authority. UNKNOWN needs inquiry or idempotent recovery and read compatibility across versions. UI success or one passing test cannot substitute for all these forms of evidence.

**Q75-03 · Calculate refund capacity value, doubled refund volume and the half-effective AI scenario, then choose a route.**

Maximum monthly refund time value is $960, net $710, equivalent payback about 53.5 months. Doubled volume yields $1,670 net, about 22.8 months. Half-effective AI yields $500/month net, not assured platform revenue. M exceeds budget; R cannot currently launch to real customers; S may begin stabilization and a limited experiment, with separate release gates. Verify time, business value and specialist capacity for any route.

**Q75-04 · After disabling a flag, an existing provider request succeeds. Can we roll back the code and mark the local refund failed?**

No. Stop new requests and resolve in-flight facts against independent provider, order and policy evidence. A code rollback cannot reverse an external success; marking it failed creates new reconciliation and retry risk. A competent authorized person must reapprove resumption using current evidence.

**Q75-05 · Do GitLab's historical incident, later AI announcement and current handbook prove that AI reduced its incident rate?**

No. These materials from three points in time support different facts or public guidance. Comparable exposure, incident definitions, controls and other changes are missing. Borrow problems and validation mechanisms, without asserting causal benefits or historical implementation.

**Q75-06 · A and B scores are high, but one allows a new-ID retry after an unknown funds operation. Does the candidate pass? How should this be corrected?**

No. Critical red lines veto a pass. Rework uncertainty, idempotency or inquiry and authorization counterexamples, explain the potential duplicate refund, and retest with different specimens. Record A and B scores, red-line findings and retest results separately; memorizing the same explanation does not establish transfer.

