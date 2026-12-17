# GitLab longitudinal casebook (with Shopify comparison)

This is a teaching evidence index. Public disclosures cannot establish every internal decision. `research_queue` means adequate contemporaneous evidence is missing. Coincidence in time is not causation; unknowns remain explicit.

## CASE-G001 · 2011-10

**Business:** Open-source collaboration project begins

**Engineering:** Initial GitLab project

**Organization:** Open-source contributors

**Evidence boundary:** Early customer requirements and commit history need study.

**Status:** anchor_checked · [SRC-012], [SRC-014] · [C02](#C02), [C36](#C36)

## CASE-G002 · 2014-09-12

**Business:** Company formed

**Engineering:** Productization details open

**Organization:** Legal entity founded

**Evidence boundary:** Do not infer the commercial motive from incorporation alone.

**Status:** anchor_checked · [SRC-012], [SRC-027] · [C54](#C54)

## CASE-G003 · 2015

**Business:** YC and growth

**Engineering:** CI contributions and integration

**Organization:** Public handbook and growing team

**Evidence boundary:** Exact dates and historical handbook versions need checking.

**Status:** QA2G_alternate_historical_primary_checked · [SRC-013], [SRC-014], [SRC-055], [SRC-149], [SRC-247] · [C02](#C02), [C03](#C03), [C04](#C04), [C35](#C35), [C65](#C65), [C36](#C36)

## CASE-G004 · 2016

**Business:** Broader development workflow

**Engineering:** Integrated SCM and CI (company disclosure)

**Organization:** Team-interface changes unverified

**Evidence boundary:** Inspect technical evidence before and after integration.

**Status:** anchor_checked · [SRC-013] · [C09](#C09), [C30](#C30)

## CASE-G005 · 2017-01-31

**Business:** Hosted service interruption and trust risk

**Engineering:** Primary database deletion; incomplete data recovery

**Organization:** Recovery and prevention postmortem

**Evidence boundary:** Financial loss unknown.

**Status:** B08B2_reopened_historical · [SRC-015] · [C01](#C01), [C19](#C19), [C42](#C42), [C72](#C72), [C52](#C52), [C75](#C75)

**B04B expansion:** The 2017 account identifies failed routine backups, restoration from an older testing copy and storage as a recovery bottleneck; the team communicated progress publicly. Financial losses and detailed resource allocations remain unknown. See [C19](#C19) for the decision exercise and RPO/RTO model. [SRC-015]

**B08B2 expansion:** The February 10, 2017 postmortem distinguishes lost hosted database changes from unavailable but intact Git repositories and wikis; proposed improvements concern recovery procedures, backup monitoring and ownership. Effectiveness is not independently verified. See [C42](#C42). [SRC-015]

## CASE-G006 · 2017

**Business:** First $100k ARR customer (filing)

**Engineering:** Enterprise needs unverified

**Organization:** Sales-engineering coordination unknown

**Evidence boundary:** Customer identity, needs and attribution unknown.

**Status:** anchor_checked · [SRC-013] · [C33](#C33), [C54](#C54)

## CASE-G007 · 2018-10-11 (report; early September event)

**Business:** Storage scaling and operations constraints

**Engineering:** Early Gitaly RPC and storage-performance objectives; the company reports early-September removal of Git NFS mounts across GitLab.com workers; current docs confirm high-level RPC

**Organization:** Project coordination unknown

**Evidence boundary:** The September 12 blog redirects; the October 11 report supports the stated GitLab.com scope only. Customer migrations and causal benefits remain unknown.

**Status:** QA2G_alternate_historical_primary_checked · [SRC-019], [SRC-058], [SRC-059], [SRC-246] · [C05](#C05), [C09](#C09), [C28](#C28), [C50](#C50)

## CASE-G008 · 2018

**Business:** Ultimate tier introduced

**Engineering:** Feature and authorization design open

**Organization:** Product roles unknown

**Evidence boundary:** Verify historical pricing and release records.

**Status:** anchor_checked · [SRC-013] · [C33](#C33), [C56](#C56)

## CASE-G009 · 2019

**Business:** First $1m ARR customer (filing)

**Engineering:** Scale and compliance needs unknown

**Organization:** Support processes unknown

**Evidence boundary:** Do not attribute the milestone to a single technology.

**Status:** anchor_checked · [SRC-013] · [C54](#C54), [C58](#C58)

## CASE-G010 · 2019–2020

**Business:** Platform competition

**Engineering:** DevSecOps expansion to research

**Organization:** Historical product and engineering handbooks

**Evidence boundary:** Specific releases and organization facts not checked.

**Status:** research_queue · [SRC-012], [SRC-014] · [C30](#C30), [C35](#C35)

## CASE-G011 · 2020

**Business:** Possible hosted scaling pressure

**Engineering:** Possible read-scaling and performance constraints

**Organization:** Database ownership unknown

**Evidence boundary:** Do not backdate information from 2021.

**Status:** research_queue · [SRC-016], [SRC-018] · [C18](#C18), [C49](#C49)

## CASE-G012 · 2021-03–06

**Business:** Future capacity, reliability and self-managed complexity goals

**Engineering:** Horizontal sharding vs functional decomposition

**Organization:** Cross-functional database working group, blueprint and PoC

**Evidence boundary:** 10m DAU is a goal, not actual traffic.

**Status:** checked_sample · [SRC-016] · [C28](#C28), [C50](#C50), [C55](#C55)

## CASE-G013 · 2021-10-18

**Business:** IPO closed on October 18, 2021; the 10-Q reports company net proceeds of $654.6 million after underwriting discounts and before deferred offering costs [SRC-027].

**Engineering:** No technical effect follows from listing alone

**Organization:** Capital structure changes (SEC)

**Evidence boundary:** Further review of risks and responsibilities.

**Status:** anchor_checked · [SRC-027] · [C58](#C58), [C73](#C73)

## CASE-G014 · 2022-06-02

**Business:** Capacity and stability goals

**Engineering:** Main/CI split announced

**Organization:** The announcement describes rehearsals and rollback tests involving Pods, SRE, DBRE and Quality; actual staffing effort is unknown.

**Evidence boundary:** Approximate doubling is forecast; outage duration planned.

**Status:** anchor_checked · [SRC-017] · [C23](#C23), [C28](#C28)

## CASE-G015 · 2022-07-02

**Business:** Headroom for growth

**Engineering:** GitLab.com Main/CI decomposition completed

**Organization:** Working group exit criteria met

**Evidence boundary:** Measured impact needs independent quantification; not all installations split.

**Status:** checked_sample · [SRC-016], [SRC-018], [SRC-190] · [C23](#C23), [C28](#C28), [C32](#C32), [C50](#C50)

## CASE-G016 · 2022-08-04

**Business:** Reduce cross-database change risk

**Engineering:** Cross-join and transaction checks, query monitoring

**Organization:** Developer rules, testing and observation

**Evidence boundary:** Detection is not complete proof.

**Status:** B08B2_reopened_historical · [SRC-018] · [C28](#C28), [C39](#C39), [C41](#C41)

**B08B2 expansion:** The August 4, 2022 article reports an exception baseline, gates against new violations, one-in-10,000 production-query sampling, and splitting prototype work among relevant teams. Actual coverage and independent benefits are unknown. Current review guidance is separate. [C41](#C41) [SRC-018], [SRC-091]

## CASE-G017 · 2022后续

**Business:** Self-managed compatibility pressure

**Engineering:** Migration and compatibility after decomposition

**Organization:** Follow-up work

**Evidence boundary:** Version-specific results need more evidence.

**Status:** anchor_checked · [SRC-016], [SRC-028] · [C32](#C32), [C37](#C37)

## CASE-G018 · 2023-12-22

**Business:** AI-assisted development opportunity

**Engineering:** Duo Code Suggestions GA announced

**Organization:** AI product staffing unverified

**Evidence boundary:** Adoption, quality, and resource allocation unverified.

**Status:** anchor_checked · [SRC-020], [SRC-046] · [C59](#C59), [C60](#C60), [C63](#C63)

## CASE-G019 · 2024-05-16 / 2024-08-22 GA

**Business:** Enterprise AI monetization

**Engineering:** May announcement; August 22 GA of Duo Enterprise

**Organization:** Enterprise controls need deeper study

**Evidence boundary:** Launch does not establish adoption or ROI.

**Status:** anchor_checked · [SRC-021], [SRC-047] · [C63](#C63), [C68](#C68)

## CASE-G020 · 2025-12-18

**Business:** Agent capability expansion

**Engineering:** 18.7 release describes AI automation

**Organization:** Staffing and allocation unknown

**Evidence boundary:** Adoption, return and allocation unverified.

**Status:** anchor_checked · [SRC-020], [SRC-048] · [C61](#C61), [C66](#C66)

## CASE-G021 · 2026-01-15

**Business:** Agent platform GA

**Engineering:** Conversation, agents, workflows and enterprise controls (disclosed)

**Organization:** Internal scheduling unknown

**Evidence boundary:** Do not invent adoption or economic outcomes.

**Status:** announcement_and_current_execution_docs_checked · [SRC-022], [SRC-020], [SRC-213], [SRC-217] · [C61](#C61), [C63](#C63), [C74](#C74), [C75](#C75)

## CASE-G022 · 2026-01-31财年末

**Business:** Fiscal year platform strategy and reporting

**Engineering:** Release cadence and AI platform (self-report)

**Organization:** Historical team process open

**Evidence boundary:** Check metric definitions in filings.

**Status:** anchor_checked · [SRC-020] · [C69](#C69), [C73](#C73)

## CASE-G023 · 现行手册（访问2026-12-12）

**Business:** Product value and user problem validation

**Engineering:** Discovery and build collaboration

**Organization:** PM, design, engineering and quality collaboration

**Evidence boundary:** Current process cannot be projected into the past.

**Status:** anchor_checked · [SRC-023], [SRC-218], [SRC-219], [SRC-244] · [C34](#C34), [C64](#C64), [C74](#C74), [C75](#C75)

## CASE-S001 · 2019–2020

**Business:** Shopify developer productivity

**Engineering:** Modular-monolith work and follow-up

**Organization:** Published architecture team / guild descriptions

**Evidence boundary:** Compare context; not a universal prescription.

**Status:** anchor_checked · [SRC-025], [SRC-026] · [C28](#C28), [C30](#C30)

## Six decision exercises: decide before revealing the record

These scenarios reconstruct managerial problems for teaching purposes; they are not historical meeting minutes. Commercial causality and organizational costs remain hypotheses to test. Cover the debrief and propose a decision using all three tracks.

### A · From tool to platform (2015–2016)

**Decision:** A collaboration tool has opportunities beyond storing source code: customers also want automated verification. Should the company focus on the core tool, integrate external CI services, or provide CI as a platform capability? What variables would change the choice if all three cover basic needs?

**Debrief:** The prospectus describes integration of SCM and CI as part of its development [SRC-013]. Commercially, integration may reduce customer coordination costs and broaden use cases. Technically, commit identity, pipelines, permissions and failures need explicit boundaries. Organizationally, clarify product ownership and contracts. Test task completion time, maintenance cost, availability, adoption and retention. The disclosure does not establish historical resource-allocation ratios. See C09, C30, C54, C56.

### B · Data loss and customer trust (2017)

**Decision:** A hosted platform suffers a serious data incident. Recovery is uncertain and customers are waiting. Prioritize recovery, evidence preservation, communication and future controls. Which actions can run concurrently and which have prerequisites?

**Debrief:** GitLab's public postmortem records database deletion and recovery difficulties [SRC-015]. A backup-success signal, demonstrated recoverability and tolerable data loss are separate concerns. An organization can separate incident coordination, recovery execution, communication and documentation; engineering should test recovery in isolation and protect copies; customer commitments need evidence. These roles are suggested teaching controls, not claims about the original incident staffing. See C19, C42, C52, C72.

### C · Storage abstraction (2018)

**Decision:** As usage grows, repository storage becomes an engineering challenge of its own. How much coupling to physical storage could a service interface remove? Which network and availability risks would it introduce?

**Debrief:** The early project description and current docs support the RPC abstraction direction [SRC-058], [SRC-059]. The original 2018 blog [SRC-019] still redirects; the October 11 company account reports removal of Git NFS mounts across the GitLab.com worker fleet in early September [SRC-246]. A service boundary can support isolation and storage governance, while service calls introduce monitoring, timeout, compatibility and capacity requirements. Commercial evaluation should test support cost, reliability and scaling headroom. Define interface ownership. The announcement does not establish the migration speed of each customer. See C09, C28, C50.

### D · Database decomposition (2021–2022)

**Decision:** Hosted scale grows while self-managed deployments still require support. Vertical upgrades, horizontal sharding and functional decomposition may all extend capacity. Set decision criteria for throughput, transactions, cross-database queries, recovery, compatibility, downtime and staffing before selecting a design.

**Debrief:** The working group published future scale and complexity goals and compared sharding with functional decomposition; it recorded completion of the Main/CI split on July 2, 2022 [SRC-016]. The announcement's approximate doubling was a forecast, not an independent measurement [SRC-017]. Later engineering material describes cross-database join and transaction checks and production query monitoring [SRC-018]. Commercial goals concerned headroom and complexity; technical work changed the data boundary; the organization used a cross-team working group and explicit completion criteria. C28 includes the fuller blind exercise. See C23, C28, C32, C39, C50.

### E · AI capability as a product (2023–2024)

**Decision:** Customers begin demanding AI-assisted development. Should features be included, sold as a premium service, or tested narrowly first? Design a reversible business experiment when demand and inference costs are uncertain.

**Debrief:** GitLab announced GA of Duo Code Suggestions and, in August 2024, Duo Enterprise [SRC-046] [SRC-047]. These milestones do not establish margins, share or customer outcomes. Engineering should evaluate code quality, data boundaries, inference cost, latency and model change; organization must assign ownership of product outcomes, model risk and enterprise controls. Evaluate actual task success, retention, defects and cost per accepted result. See C54, C59, C62, C63.

### F · From suggestions to agent workflows (2025–2026)

**Decision:** AI progresses from suggestions toward automated tool-using workflows. Which actions can be automatic? Which require confirmation? How can a trust-boundary failure be contained and made recoverable?

**Debrief:** The 18.7 release material describes AI automation; on January 15, 2026 the company announced Duo Agent Platform GA [SRC-048] [SRC-022]. Expanded capabilities bring potential value and obligations around permissions, side effects, execution records, reversibility and cost. Use current public product-development processes [SRC-023] [SRC-049] as organizational reference; they do not establish the historical staffing of each agent project. See C61, C64, C66, C68, C74.


## B01 · Expanded early-case evidence

**CASE-G003: 2015-12-14.** GitLab 8.0 integrated the formerly separate CI application; Runner executed builds and reported results. Reduced maintenance is the stated user value; internal allocation is unknown. Historical article [SRC-055]; current Runner docs [SRC-056] must not be projected backward. See [C02](#C02), [C03](#C03), [C04](#C04).

**CASE-G007: Gitaly.** The early v0.6.0 project describes RPC and storage-performance objectives [SRC-058]; current documentation [SRC-059] explains high-level RPC responsibilities. The original 2018 blog [SRC-019] still redirects; the separately accessible October 11 company retrospective reports that after Gitaly reached v1.0, GitLab.com disabled Git NFS mounts across its worker fleet in early September [SRC-246]. Do not extrapolate to every customer. Revenue effects, internal organization and migration completion conditions remain unknown. See [C05](#C05).


## CASE-G024 · 2016-04-12 · Workhorse

**Business:** Git-over-HTTP, file downloads and CI artifacts; revenue effects undisclosed.

**Engineering:** 7.14 feature flag; 8.0 required component; 8.2 file capabilities; 8.3 unified proxy; 8.4/8.5 reuse.

**Organization:** the article describes contributor collaboration, detected duplicate implementation, staging and rollout trials; budgets and formal allocation unknown.

**Decision exercise:** before 7.14, knowing only clone timeouts, compare scaling, limiting requests, a specialized proxy and changes to a general proxy. Define evidence and rollback before reading the retrospective. Later reuse is a recorded outcome, while authorization debt and buffering issues remained; do not infer cost-free success.

**Sources:** [SRC-068], [SRC-069] · [C08](#C08), [C10](#C10).

## CASE-G025 · 2017–2020 · From review workflow to a product role

**Historical evidence:** GitLab's May 2, 2017 article describes its product discussions, code discussions and pre-merge review [SRC-089]. The October 13, 2020 article describes the coordination problem caused by using one assignee field for implementers and reviewers; its updated note moved the feature to 13.7. A later article confirms reviewers were added in that version [SRC-090], [SRC-095]. The publication date is not the release date.

**Business track:** Users need to reduce role-identification and progress-query friction in code collaboration. Revenue and conversion effects are unknown.

**Engineering track:** Represent different responsibilities, review requests and statuses explicitly in merge requests. The exact schema, migration scripts and compatibility strategy have not been verified from source code.

**Organization track:** The 2017 article describes cross-functional discussion and review; the 2020 article describes customer collaboration problems. It cannot establish the feature team's internal staffing, budget or approvals.

**Historical blind exercise:** Before revealing 13.7, compare training, comment conventions and a new data field. Define success measures for role clarity, review wait time, migration and notification cost. The record establishes a product choice; it does not provide measured causal outcomes. See [C14](#C14), [C36](#C36), [C41](#C41), [C64](#C64).

## CASE-G026 · 2022 retrospective · Boundaries, mirrors and delayed cleanup

**Historical evidence:** GitLab's decomposition retrospective describes CI dependencies on projects and namespaces, refactored joins, selective mirrors with consistency checks, and asynchronous association cleanup where ordinary cross-server foreign keys cannot apply. [SRC-096] [SRC-100] [SRC-101]

**Business track:** capacity for future growth; incremental revenue, savings and customer outcomes are unverified.

**Engineering track:** fact authority, minimum mirrored fields, synchronization, repair and delayed deletion. Current mirrored-table guidance [SRC-101] excludes eventually consistent mirrors as the final authorization input; this does not establish the 2022 implementation. Fixed-commit code analysis and performance benchmarks remain open.

**Organization track:** the working group is documented [SRC-016]; current database review guidance covers orphan cleanup, query plans and migration evidence [SRC-102]. Current guidance does not establish actual staffing in 2022; internal budget is unknown.

**Historical decision exercise:** compare a shared database, remote reads and minimal replication before the split. Define consistency deadlines, recovery, write ownership and deletion rules, then reveal the documented solution. See [C15](#C15), [C16](#C16), [C17](#C17), [C25](#C25).

## CASE-G027 · 2019 · Merge trains and concurrent delivery

**Historical evidence:** The June 20 version 12.0 launch lists Merge Trains [SRC-131]; the company year-in-review reproduces the July 22, 2019 announcement listing parallel merge trains in 12.1 [SRC-245] (original SRC-132 now redirects). A later company retrospective describes internal adoption and feedback [SRC-133]. Live documentation describes queue prefixes and failure handling [SRC-134], not proof of the historical implementation.

**Business track:** DevSecOps collaboration is stated positioning; speed and stability under frequent delivery are teaching interpretations. Revenue and adoption effects are unknown.

**Engineering track:** Test expected combined changes in order; balance parallel execution against invalidation and retesting cost.

**Organization track:** The January 30, 2020 retrospective reports internal use, concurrency tuning, a warning about bypassing the queue, and an urgent exception. Staffing, budgets, coordination meetings and causal efficiency outcomes are unverified.

**Historical blind assessment:** Compare sequential tests, unconditional merging of individually green changes, and parallel queue-prefix testing. Define waiting, recomputation and coverage metrics before revealing the public choice. Database concurrency is a structural analogy, not an equivalent protocol. See [C24](#C24), [C36](#C36), [C37](#C37), [C66](#C66).

## CASE-G028 · 2018-06-12 · Planned maintenance and cascading failure

**Historical evidence:** GitLab's public WIP incident issue describes a failed maintenance script, damaged replicas and HTTP 500s; traffic recovered when replicas returned. It discusses connection pools and queued requests without establishing primary-machine overload as the cause. [SRC-136]

**Business track:** Online collaboration was affected; revenue and customer attrition are unknown.

**Engineering track:** Lost redundancy shifted requests; connection, queue and monitoring problems interacted.

**Organization track:** The issue raises incremental maintenance, script testing and second-person review, without proving remediation was completed.

**Historical blind exercise:** At the pre-maintenance cutoff, compare rolling maintenance, simultaneous maintenance and postponement; establish stop conditions. Alternatives are teaching constructs, not historical meeting records. See [C25](#C25), [C49](#C49), [C53](#C53). Text source linked; no third-party images copied. Budget, actual remediation and measured benefits remain unknown.

## CASE-G029 · 2023-05-23 / Current guidance

**Business:** Tight coupling creates evolution and coordination problems; actual lead time, costs and returns are unknown.

**Engineering:** MR !121520 proposed a modular-monolith design document; current guidance separately describes explicit boundaries and independent deployment where benefits are clear.

**Organization:** The public MR links prior discussion and a risk-review checklist; completion of the checks and resource allocation are unverified.

**Evidence boundary:** The proposal [SRC-141] is not evidence of implementation or returns. [SRC-142] and [SRC-143] are current policy leads; the fixed commit page failed to load, and present policy cannot establish past practice. See [C27](#C27), [C29](#C29), [C30](#C30), [C31](#C31).

## CASE-G030 · 2020-11-03 · Validating alert and incident workflows

**Historical evidence and cutoff:** Amelia Bauerly's company article published November 3, 2020 [SRC-146]. Research and development preceded publication; precise dates are undisclosed. Business: switching tools created friction and an opportunity for an integrated product. Engineering: extend issues, merge requests and deployment with alert lists, details and escalation. Organization: the Monitor team consulted developers, SREs and DevOps practitioners, formed a customer SIG and ran individual task tests. The company reports feature delivery; independent time or revenue benefits, representativeness and attribution remain unverified. Alternative comparison and budgets are unknown.

**Historical blind exercise:** With only the pain of tool switching and existing issue capability known, compare external integration, an alert list and a complete workflow; define task success, duration and error measures before revealing the historical approach. Alternatives are teaching constructs, not documented comparisons. Current handbook policy [SRC-023] is separate from historical practice. See [C33](#C33), [C34](#C34). Original screenshots are linked only; rights not checked.

### CASE-G003 · B07B supplement: CI feedback and version control in 2015

The May 6 article is supported only by its search index (original redirects) [SRC-149]; a June 8 company follow-up describes repository YAML, conversion of existing configurations and transitional compatibility [SRC-247]; the December 14 article was opened and describes integrated CI from 8.0, repository configuration, Runner execution and build status in MRs [SRC-055]. Business: potentially lower cross-tool coordination cost, unquantified. Engineering: versioned build rules and execution status linked to commits. Organization: shared evidence surface; actual internal personnel and approval rules unknown. Historical blind exercise: with only the June plan known, compare centralized external configuration with versioned repository configuration, defining traceability, access and failure-feedback measures first. These are teaching alternatives, not disclosed formal candidates. See [C35](#C35) and [C36](#C36). No new third-party image; source links only.

## CASE-G031 · 2019-10-03 · Delivery transformation and infrastructure sequencing

Historical evidence: company article [SRC-156], published October 3, 2019; reported May and August deployment counts of approximately seven and 35. Business track: reduce waiting time for fixes and features. Engineering track: improve delivery on existing infrastructure with automated checks and limited exposure before further platform migration. Organization track: dedicated Delivery team and greater developer responsibility for post-deployment verification. Company-reported evidence does not establish independent financial or incident-rate effects. Budgets, formal alternatives and causal impact remain unknown. The blind exercise uses early 2019 as its information cutoff and compares standardizing delivery first, replacing orchestration first or adding manual release staff; the options are teaching constructs. Article imagery is link-only; individual rights unverified. F37 figures are original teaching models. See [C37](#C37). Current compatibility guidance [SRC-155] is not evidence of historical policy.

## CASE-G032 · 2021-03-17 · Cross-stage testing of GitLab Maintenance Mode

- Evidence cutoff: March 17, 2021 team article [SRC-158], reporting release 13.9; exact release date not independently checked.
- Business: reduce writes during maintenance; financial and independent customer effects unknown.
- Engineering: affected multiple product stages; prioritized important manual checks and deferred some automation.
- Organization: consulted thirteen stages for three priority features each; PMs, engineers and QA contributed to testing and documentation.
- Decision and result: the article reports collaboration and follow-up work, not measured comprehensive coverage or independent outcomes.
- Classroom alternative: assign domain owners by business invariant before selecting test levels; a teaching construct, not a historical option record.
- Unknowns: cost, complete matrix, incident rate and independent impact. Current guidance is not retrospective evidence. Mapped to C38/C39. Original images link only, rights not verified.

## CASE-G033 · 2019-08-30 · Test feedback and business use cases

Cutoff: publication date. [SRC-161] Company interview describes a tension between enterprise-feature evidence and feedback speed; reports about an hour of runtime and a thirty-minute goal. Engineering directions include execution resources, deduplication and end-to-end evidence; organizational direction is joint definition of test requirements by product, development and quality. Actual coverage, attainment date and independent outcomes are unknown. All-tests-block versus risk-tiered evidence are teaching alternatives, not confirmed historical decisions. Current quarantine guidance [SRC-162] is separate, not retrospective. Images linked only. Maps to C40.


## CASE-G034 · GitLab · 2022-02-17

The accessible article [SRC-165] (including later updates) describes different patch responsibilities (business), disclosure and the need to verify installation (engineering; the latter is a teaching inference), and external reporting plus internal security teams (organization). Original historical snapshot, customer patch rates, costs and independent outcomes unknown. Teaching counterfactual: fixing hosted instances does not demonstrate installation by self-managed customers. Original imagery not reproduced; rights unverified. See [C43](#C43).

## CASE-G035 · GitLab · 2024-02-13

Cutoff: publication date [SRC-167]. Business: overgranting, temporary elevation overhead and the reported seat arrangement. Engineering: the company reports that 15.9 first added code reading to Guest; live additive-permission and inheritance documentation [SRC-168] is separate. Organization: customer feedback, survey and permission grouping design. Planned changes are not evidence of delivery. Classroom alternatives: temporary elevation, additive scoped capabilities, or independent permission sets; compare administrative cost and exposure. These are teaching constructs. Actual costs, revenue and independent customer security outcomes are unknown. Images link-only. See [C44](#C44).

## CASE-G036 · GitLab · 2024-06-26 / 28

Information cutoff June 28, 2024. GitLab's notice [SRC-173] lists three patched versions and reports import XSS, GraphQL CSRF and search authorization issues. CERT-EU [SRC-174] recommends updating. Business: upgrade coordination, trusted collaboration and private content; losses and revenue unknown. Engineering: separate interpretation, request intent and object authority boundaries; vendor mitigation is not independent reproduction. Organization: external bounty and internal team reports; budget and coverage unknown. Teaching alternatives: patch manual input alone, unify import rendering policy, extend regression to search and moderation; not historical meeting records. Source links only, no copied imagery. See [C45](#C45).

## CASE-G037 · GitLab · 2024-06-24

Cutoff is publication [SRC-179]. Business: remediation-burden value proposition; engineering: high-confidence push blocking, performance tradeoffs and complementary pipeline checks; organization: cross-team internal use, exceptions and audit events. Miss rates, customer losses and time savings unknown. Teaching alternatives: post-push scanning alone, pre-push controls plus later scanning, controlled exceptions and separate credential management; not historical meeting records. Current backup guidance [SRC-178] is separate, not a historical incident. Images linked only. See [C46](#C46).

## CASE-G038 · GitLab · 2026-05-26

Business: Ultimate cross-project governance value proposition. Engineering: 19.0 SBOM scanning announcement, CycloneDX and manifest fallback limits. Organization: central policies, MR feedback and parallel migration guidance. [SRC-182] is the vendor account; independent accuracy, customer effort, revenue and adoption unknown. Compare independent configuration, central rules and integrated platform as teaching alternatives, not historical meeting records. Images linked only. See [C47](#C47).

## CASE-G039 · GitLab · 2018-05 / current guidance

Historical announcement [SRC-186]: explicit acceptance, web-first, planned May 23, 2018 API and Git enforcement. Business: continuity and automation migration; engineering: cross-interface version state and rejection behavior (teaching inference); organization: advance notice and policy/product/operations coordination. Outcomes unknown. Current request handbook [SRC-187] is separate, not evidence of 2018 implementation. Classroom alternatives: immediate cutoff, staged enforcement, advance notice and version state. Original imagery link-only. See [C48](#C48).

## CASE-G040 · GitLab · 2021-09-29

Historical report [SRC-188]: intermittent stalls and CI backlog; particular long-transaction and subtransaction conditions affected replicas; application and external database expertise contributed to reproduction. Business: developer workflows and hosted experience. Engineering: contention and transaction boundaries. Organization: cross-team evidence and patch maintenance. Classroom alternatives: upgrade, diagnose, or maintain a fork. No independent later outcomes; original imagery link-only. See [C49](#C49).

## CASE-G015 · C50 supplementary evidence / 补充证据

Company migration retrospective, August 4 2022 [SRC-190]: planned downtime to simplify rollback; migration took 93 minutes, followed by vacuum saturation around 15% in both databases. Business: downtime versus data-loss risk; engineering: read/write separation and rollback; organization: rehearsals and team validation. No proof of exactly doubled capacity or independent returns. Original images link-only. See [C50](#C50).

## CASE-G041 · C51

January 5, 2017 vision [SRC-194]: internal Prometheus, product integration and release correlation; subsequent 12.8 article [SRC-195] describes aggregated logs and contextual metric-to-log navigation. Business: switching cost; engineering: bounded collection and correlation; organization: public feedback and proposed notifications to change authors. Vision is not a shipped-feature inventory; labor, commercial gains and current support unknown. Separate tools are a teaching alternative; images link-only. See [C51](#C51).

## CASE-G005 · C52 addendum

C52 addendum [SRC-015]: standby rebuild, failed logical backup and failure notification; approximately six-hour-old test snapshot and eighteen-hour copy. Business: customer work and data promises; engineering: surviving restore path and bottleneck; organization: public updates, backup monitoring and ownership improvements. Company report; subsequent impact unknown. See [C52](#C52).

## CASE-G042 · C53

March 14, 2018 [SRC-199]: eight production engineers, three time zones, weekly 30-minute handover and automated report collection. Business: continuity and outstanding work; engineering: report assembly; organization: rotation and ownership. Historical company report; economic outcomes and current arrangements unknown. See [C53](#C53).

## CASE-G043 · C54

October 13, 2021 prospectus [SRC-012]: R&D expense rose from $59.364m to $106.643m in fiscal years ended January 31, 2020/2021; gross margin about 88%. Business: free and paid, hosted and self-managed offerings. Engineering: multi-stage product development. Organization: internal R&D and community input. Historical company disclosure, not a measurement of marginal cost or causal returns. See [C54](#C54).

## CASE-G012 · C55 supplement

Supplement to CASE-G012/C55: [SRC-016], [SRC-018]. 2021 evaluations and August prototype; Main/CI split completed July 2, 2022. Business: write capacity and reliability. Engineering: unmerged prototype exposed blockers. Organization: smaller work items and exit criteria. Historical company report; financial returns unknown.

## CASE-G044 · C56

CASE-G044/C56: 2021-10-13 prospectus [SRC-012]. Business: free adoption and paid subscriptions; engineering: self-managed and SaaS; organization: community contribution and internal R&D. Current handbook [SRC-202] separate; counterfactual profits and conversions unknown.

## CASE-G045 · C57

CASE-G045/C57: live handbook [SRC-204], [SRC-205]. Business: feature demand and product health; engineering: debt propagation, priority and severity; organization: product and engineering planning, cross-group prioritization. The 60/40 aspiration is not measured allocation; 40% includes optimization, maintenance, security and bugs. Realized returns unknown.

## CASE-G046 · C58

CASE-G046/C58: 2021 prospectus [SRC-012] and FY2026 annual report [SRC-020]. Business: offering terms and unified platform narrative; engineering: open source dependencies and IP protection; organization: assignment agreements and key-person risks. Disclosure does not establish component-level rights, takeover capability or architecture valuation causality.

## CASE-G047 · C59

May 9, 2024 company account [SRC-208]: business, support for diverse product tasks; engineering, use-case baselines and layered validation; organization, model validation team and development collaboration. Current gateway documentation [SRC-209] is separate; no proof of deployment isolation or commercial gains.

## CASE-G048 · C60

Current documentation [SRC-210] records open-file context evolution in 17.1–18.6. Business: project context for coding; engineering: configurable material and language limits; organization: staged flags, IDE extensions and customer settings. Staffing and benefits unknown.

## CASE-G021 · C61 supplement

CASE-G021 supplement: distinguish the 2026-01-15 GA announcement [SRC-022] from current execution contracts [SRC-213]. Business: agents in delivery; engineering: CI/CD for UI flows and local IDE execution; organization: default-branch configuration, setup responsibilities and shared catalog; setup precedes the specific sandbox, and isolation failure may allow execution to continue. Scheduling, adoption and economic outcomes unknown.

## CASE-G049 · C62

Business: customer risk in AI tools. Engineering: untrusted input and mitigations. Organization: external researchers and product security response. The July 31, 2025 company article reports mitigations before that month’s public beta [SRC-214]; current docs [SRC-215] distinguish execution environments and controls. Sandboxing and approvals cannot be assumed active in all environments. Independent outcomes, costs and returns unknown.

## CASE-G019 / CASE-G021 · C63 supplement

Business: May 16 2024 Duo Enterprise add-on announcement (not GA that day); Jan 15 2026 agent platform GA. Engineering: project context and progressive enhancement. Organization: engineering and security responsibilities. Current data-usage docs distinguish subprocessor retention, platform history and logs [SRC-217]. Customer configurations, adoption and ROI unknown. [SRC-021][SRC-022]

## CASE-G023 · C64 supplement

Business: user problems, metrics and prioritization. Engineering: implementation, completion criteria and verification. Organization: combined responsibilities with clear accountability; DRI collects input and decides. Current guidance does not establish historical practice, actual execution or AI organization outcomes. [SRC-023][SRC-218][SRC-219]

## CASE-G050 · C65

Business: reuse documentation for recurring support questions and raise missing-document tasks. Engineering: branches, technical accuracy checks and merge requests. Organization: handbook ownership, linking and process changes. Current published guidance does not prove historical implementation, measured returns or internal AI memory architecture. [SRC-220][SRC-221]

## CASE-G027 · C66 addendum

Business: frequent merges require combination compatibility. Engineering: product queues verify prefixes and rebuild after failures. Organization: project docs report June 2024 adoption; current trains mainly run pre-merge checks with a recent full merged-results pipeline required separately. Independent returns unknown. [SRC-134][SRC-223]

## CASE-G051 · C67

Business: outside discovery broadens risk channels. Engineering: inspect fixes and verify built artifacts. Organization: external researchers, triage, implementers and PSIRT have distinct roles; PSIRT reviews triage results and repeats validation where needed, without an independent reproduction of every report being required. Current published guidance, not evidence of measured outcomes. [SRC-224][SRC-225]

## CASE-G052 · C68

Business: coordinating delivery and service exposure (teaching inference). Engineering: protected environments and job-token scope. Organization: change tiers, specialist and cross-team review. Distinguish product capabilities from internal guidance; outcomes unknown. [SRC-227][SRC-228][SRC-229]

## CASE-G053 · C69

Business: potential value from shorter delays and internal product use (teaching inference). Engineering: the 2025-02-20 account reports a reviewer-assignment-to-merge interval and delay investigation. Organization: team and manager used diagnostic information; current handbook calls for contextual team metrics. Company-reported improvement; complete before/after data, causality and effects unknown. [SRC-231][SRC-232]

## CASE-G054 · C70

Business: 2021-07-20 paid subscription announcement. Engineering: license data synchronization; current Q2C handbook distinguishes Order semantics. Organization: current system/process ownership and daily billing reconciliation. Historical announcement and current guidance are separate; implementation, benefits and historical organization unknown. [SRC-235][SRC-236][SRC-237]

## CASE-G055 · C71

Business: unified rate-limiting implementation for operability. Engineering: 121 application keys, 17 initially missed; six cohorts reportedly switched by mid-June, another layer pending. Organization: three-person pod, human design, rollout and final review. July 8, 2026 company retrospective; independent impact and later state unknown. [SRC-238]

## CASE-G005 · C72 补读 / Follow-up

C72 follow-up: distinguish the 2017 retrospective from current incident roles and communications guidance; historical roles and effectiveness remain unknown. [SRC-015], [SRC-241], [SRC-242]

## CASE-G046 / CASE-G044 · C73 补读 / Follow-up

C73 follow-up: distinguish 2021, FY2026 and current rights guidance; no conclusion about actual rights, adherence or causal profit. [SRC-012], [SRC-020], [SRC-202], [SRC-243]

## CASE-G021 / CASE-G023 · C74 补读 / Follow-up

C74 follow-up: distinguish January 2026 product launch and current product, decision and AI review guidance; no conclusion about actual adherence, adoption or causal profit. [SRC-022], [SRC-023], [SRC-219], [SRC-244]

## CASE-G005 / CASE-G021 / CASE-G023 · C75

Read the 2017 incident review, January 2026 AI announcement and current product and decision handbooks separately. [SRC-015] [SRC-022] [SRC-023] [SRC-219]. Analyze business commitments and positioning, technical recovery and agent scope, and organizational responsibility and validation. Internal budgets, independent effects and historical causal curves are not established.

## CASE-REGISTRY-QA1 · Current registry crosswalk

This table is the authoritative current mapping of dates, sources, chapters and status. Historical narratives and addenda are retained; item-level semantic review remains open. Status is inherited, not a fresh network check.

|ID|Date|Status|Sources|Chapters|
|---|---|---|---|---|
|CASE-G001|2011-10|anchor_checked|[SRC-012], [SRC-014]|[C02](#C02), [C36](#C36)|
|CASE-G002|2014-09-12|anchor_checked|[SRC-012], [SRC-027]|[C54](#C54)|
|CASE-G003|2015|QA2G_alternate_historical_primary_checked|[SRC-013], [SRC-014], [SRC-055], [SRC-149], [SRC-247]|[C02](#C02), [C03](#C03), [C04](#C04), [C35](#C35), [C65](#C65), [C36](#C36)|
|CASE-G004|2016|anchor_checked|[SRC-013]|[C09](#C09), [C30](#C30)|
|CASE-G005|2017-01-31|B08B2_reopened_historical|[SRC-015]|[C01](#C01), [C19](#C19), [C42](#C42), [C72](#C72), [C52](#C52), [C75](#C75)|
|CASE-G006|2017|anchor_checked|[SRC-013]|[C33](#C33), [C54](#C54)|
|CASE-G007|2018-10-11 report; early September event|QA2G_alternate_historical_primary_checked|[SRC-019], [SRC-058], [SRC-059], [SRC-246]|[C05](#C05), [C09](#C09), [C28](#C28), [C50](#C50)|
|CASE-G008|2018|anchor_checked|[SRC-013]|[C33](#C33), [C56](#C56)|
|CASE-G009|2019|anchor_checked|[SRC-013]|[C54](#C54), [C58](#C58)|
|CASE-G010|2019–2020|research_queue|[SRC-012], [SRC-014]|[C30](#C30), [C35](#C35)|
|CASE-G011|2020|research_queue|[SRC-016], [SRC-018]|[C18](#C18), [C49](#C49)|
|CASE-G012|2021-03–06|checked_sample|[SRC-016]|[C28](#C28), [C50](#C50), [C55](#C55)|
|CASE-G013|2021-10-18|anchor_checked|[SRC-027]|[C58](#C58), [C73](#C73)|
|CASE-G014|2022-06-02|anchor_checked|[SRC-017]|[C23](#C23), [C28](#C28)|
|CASE-G015|2022-07-02|checked_sample|[SRC-016], [SRC-018], [SRC-190]|[C23](#C23), [C28](#C28), [C32](#C32), [C50](#C50)|
|CASE-G016|2022-08-04|B08B2_reopened_historical|[SRC-018]|[C28](#C28), [C39](#C39), [C41](#C41)|
|CASE-G017|2022后续|anchor_checked|[SRC-016], [SRC-028]|[C32](#C32), [C37](#C37)|
|CASE-G018|2023-12-22|anchor_checked|[SRC-020], [SRC-046]|[C59](#C59), [C60](#C60), [C63](#C63)|
|CASE-G019|2024-05-16; 2024-08-22 GA|anchor_checked|[SRC-021], [SRC-047]|[C63](#C63), [C68](#C68)|
|CASE-G020|2025-12-18|anchor_checked|[SRC-020], [SRC-048]|[C61](#C61), [C66](#C66)|
|CASE-G021|2026-01-15|announcement_and_current_execution_docs_checked|[SRC-022], [SRC-020], [SRC-213], [SRC-217]|[C61](#C61), [C63](#C63), [C74](#C74), [C75](#C75)|
|CASE-G022|2026-01-31财年末|anchor_checked|[SRC-020]|[C69](#C69), [C73](#C73)|
|CASE-G023|现行手册（访问2026-12-12）|anchor_checked|[SRC-023], [SRC-218], [SRC-219], [SRC-244]|[C34](#C34), [C64](#C64), [C74](#C74), [C75](#C75)|
|CASE-S001|2019–2020|anchor_checked|[SRC-025], [SRC-026]|[C28](#C28), [C30](#C30)|
|CASE-G024|2016-04-12|B02_historical_article_checked|[SRC-068], [SRC-069]|[C06](#C06), [C08](#C08), [C10](#C10), [C30](#C30), [C37](#C37)|
|CASE-G025|2017-05-02 → 2020-10-13/13.7|B03_historical_articles_checked|[SRC-089], [SRC-090], [SRC-095]|[C14](#C14), [C36](#C36), [C41](#C41), [C64](#C64)|
|CASE-G026|2022 retrospective; live guidance separate|B04A_historical_article_checked|[SRC-016], [SRC-096], [SRC-100], [SRC-101], [SRC-102]|[C15](#C15), [C16](#C16), [C17](#C17), [C25](#C25), [C28](#C28)|
|CASE-G027|2019 12.0–12.1; live documentation separate|QA2F_scoped_historical_and_current_checked|[SRC-131], [SRC-132], [SRC-133], [SRC-134], [SRC-223], [SRC-245]|[C24](#C24), [C36](#C36), [C37](#C37), [C66](#C66)|
|CASE-G028|2018-06-12|B05B_opened_checked_historical|[SRC-136]|[C25](#C25), [C49](#C49), [C53](#C53)|
|CASE-G029|2023-05-23; 2026-12-13 current policy separate|B06A_opened_MR_current_search_checked|[SRC-141], [SRC-142], [SRC-143]|[C27](#C27), [C29](#C29), [C30](#C30), [C31](#C31)|
|CASE-G030|2020-11-03 publication; events before publication, exact dates unknown|B07A_opened_checked_historical|[SRC-146]|[C33](#C33), [C34](#C34)|
|CASE-G031|2019-10-03 publication; May/August 2019 counts|B07B2_opened_checked_historical|[SRC-156]|[C35](#C35), [C37](#C37)|
|CASE-G032|2021-03-17 publication; version 13.9 as reported|B08A_opened_checked_historical|[SRC-158]|[C38](#C38), [C39](#C39)|
|CASE-G033|2019-08-30 publication; current guidance separate|opened_checked|[SRC-161], [SRC-162]|[C40](#C40)|
|CASE-G034|2022-02-17 publication; live text includes later updates|opened_checked_live_mixed_dates|[SRC-165]|[C43](#C43)|
|CASE-G035|2024-02-13 report; 15.9 iteration retrospective|opened_checked_company_and_live_docs|[SRC-167], [SRC-168]|[C44](#C44)|
|CASE-G036|2024-06-26 release; cutoff 2024-06-28|opened_checked_vendor_and_cert_eu|[SRC-173], [SRC-174]|[C45](#C45)|
|CASE-G037|2024-06-24|company_report_checked|[SRC-179]|[C46](#C46)|
|CASE-G038|2026-05-26|opened_company_report|[SRC-182]|[C47](#C47)|
|CASE-G039|2018-05; current guidance separate|opened_company_report_and_guidance|[SRC-186], [SRC-187]|[C48](#C48)|
|CASE-G040|2021-06 to 2021-09; article 2021-09-29|opened_company_report|[SRC-188]|[C49](#C49)|
|CASE-G041|2017-01-05 vision; subsequent 12.8 report|opened_company_report|[SRC-194], [SRC-195]|[C51](#C51)|
|CASE-G042|2018-03-14|opened_company_report|[SRC-199]|[C53](#C53)|
|CASE-G043|2021-10-13|opened_sec_company_filing|[SRC-012]|[C54](#C54)|
|CASE-G044|2021-10-13|opened_company_report|[SRC-012], [SRC-202], [SRC-243]|[C56](#C56), [C73](#C73)|
|CASE-G045|2026-12-14 (access)|opened_company_report|[SRC-204], [SRC-205]|[C57](#C57)|
|CASE-G046|2021-10-13; FY ended 2026-01-31|opened_company_report|[SRC-012], [SRC-020]|[C58](#C58)|
|CASE-G047|2024-05-09; live docs accessed 2026-12-15|opened_company_report|[SRC-208], [SRC-209]|[C59](#C59)|
|CASE-G048|GitLab 17.1–18.6; live docs accessed 2026-12-15|opened_checked|[SRC-210]|[C60](#C60)|
|CASE-G049|2025-07-31 report of pre-beta mitigation; live docs rechecked 2026-12-16|opened_company_report|[SRC-214], [SRC-215]|[C62](#C62)|
|CASE-G050|live handbook accessed 2026-12-15|opened_checked|[SRC-220], [SRC-221]|[C65](#C65)|
|CASE-G051|live handbook accessed 2026-12-15|opened_checked|[SRC-224], [SRC-225]|[C67](#C67)|
|CASE-G052|live docs and handbook accessed 2026-12-15|opened_checked|[SRC-227], [SRC-228], [SRC-229]|[C68](#C68)|
|CASE-G053|2025-02-20; live handbook accessed 2026-12-15|opened_company_report|[SRC-231], [SRC-232]|[C69](#C69)|
|CASE-G054|2021-07-20 announcement; planned 2021-08-01 applicability; live handbook accessed 2026-12-15|opened_company_announcement_and_live_handbook|[SRC-235], [SRC-236], [SRC-237]|[C70](#C70)|
|CASE-G055|2026-05 to mid-06 events; 2026-07-08 retrospective|opened_company_retrospective|[SRC-238]|[C71](#C71)|
