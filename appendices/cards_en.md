# Core knowledge cards · All 416

All 416 cards have complete bilingual fields; author checks only, independent review pending.

## K01-01 · Formalization

**Definition:** Express business intent as decidable rules, states, constraints, inputs and outputs.

**Mechanism:** Specify money units, time boundaries, exceptions and valid transitions, then write falsifiable acceptance fixtures.

**Analogy:** Convert a verbal refund policy into a checkable approval table.

**Boundary:** Formalization makes the expression precise; omitted policy and mistaken assumptions can still cause errors.

**Economics:** Reduce repeated adjudication and ambiguity rework while incurring rule maintenance costs.

**Risk:** Happy-path rules mishandle boundaries, zero values or unauthorized objects.

**Verification:** Require boundary, invalid-input and authorization counterexamples plus version records.

**Common AI failure:** Invent rules that the business never approved.

**K:** K4 · **Prerequisites:** — · **Related:** K01-03,K02-01,K33-01 · **Sources:** [SRC-001], [SRC-002] · B · v0.51

## K01-02 · Abstraction

**Definition:** A representation or interface retaining information relevant to a problem and hiding irrelevant detail.

**Mechanism:** Choose invariants and inputs and outputs; identify when hidden information changes a decision.

**Analogy:** Use receivables totals to inspect cash risk, then drill into individual entries.

**Boundary:** Totals cannot substitute for transaction identity; the task defines the abstraction's scope.

**Economics:** Reduce comprehension and coordination cost; drill-down and translation have costs.

**Risk:** Leaky abstractions or lost information mislead callers.

**Verification:** Change the implementation and check the external contract; seek counterexamples involving omitted information.

**Common AI failure:** Hide differing provider semantics behind a uniform interface.

**K:** K4 · **Prerequisites:** K01-01 · **Related:** K05-03,K05-04,K28-04 · **Sources:** [SRC-001], [SRC-002], [SRC-009] · B · v0.51

## K01-03 · Engineering evidence

**Definition:** Traceable observations, records or derivations that support or refute a specific engineering claim.

**Mechanism:** Bind a claim to version, environment, fixture, expectation and actual result; retain unknowns.

**Analogy:** Reconcile invoices, bank records and ledgers rather than viewing totals alone.

**Boundary:** A single pass cannot establish all inputs; reports from the same source do not provide independent confirmation.

**Economics:** Targeted verification reduces decision loss but evidence collection consumes resources.

**Risk:** Treat screenshots, build success or model reports as production correctness.

**Verification:** Inspect reproducible steps, executed version, independent expectations and failures.

**Common AI failure:** Fabricate test output or label static reasoning as observation.

**K:** K4 · **Prerequisites:** K01-01 · **Related:** K01-04,K75-02 · **Sources:** [SRC-002], [SRC-015] · B · v0.51

## K01-04 · Engineering trade-off

**Definition:** Compare conflicting objectives and feasible alternatives under resource, time and risk constraints.

**Mechanism:** Exclude options violating hard constraints, then compare cost, value, reversibility and sensitivity.

**Analogy:** Choose an inventory policy within warehouse and delivery constraints.

**Boundary:** Weighted high returns cannot offset prohibited actions such as unauthorized movement of funds.

**Economics:** Allocate scarce resources to higher marginal value within controlled risk.

**Risk:** Compare only development speed, ignoring recovery, maintenance and cash constraints.

**Verification:** Record units, budget, stopping rules and tolerable adverse scenarios for each option.

**Common AI failure:** Invent one composite score for all choices and ignore hard constraints.

**K:** K4 · **Prerequisites:** K01-03 · **Related:** K01-05,K75-01 · **Sources:** [SRC-002], [SRC-006] · B · v0.51

## K01-05 · Lifecycle cost

**Definition:** All relevant costs of acquiring, operating, maintaining, migrating and retiring a system over a specified horizon and boundary.

**Mechanism:** Estimate initial spending, operations, review, risk loss and exit costs separately; discount when needed.

**Analogy:** Compare equipment purchase, consumables, repairs and disposal.

**Boundary:** Sunk costs should not determine future choices; risk losses are not certain bills.

**Economics:** Reveal long-term resource needs behind low purchase prices or free code.

**Risk:** Treat one-time development spending as total cost or double-count a loss.

**Verification:** Check horizon, cash flows, cost bearer, units and sensitivity.

**Common AI failure:** Omit human review, data exit and dependency upgrades.

**K:** K4 · **Prerequisites:** K01-04 · **Related:** K54-01,K58-01 · **Sources:** [SRC-002], [SRC-006] · B · v0.51

## K02-01 · Program

**Definition:** A computational procedure expressed in a language with defined rules.

**Mechanism:** A runtime processes inputs and state according to language semantics.

**Analogy:** A standard operating procedure; machines need more precise conditions.

**Boundary:** A program file's existence does not establish execution.

**Economics:** Automates recurring work; policy changes incur maintenance costs.

**Risk:** Incorrect policies execute at scale.

**Verification:** Compare specification, actual inputs, version and output.

**Common AI failure:** Equating generated code with delivery.

**K:** K2 · **Prerequisites:** K01-01 · **Related:** K02-03,K02-04,K04-06 · **Sources:** [SRC-001], [SRC-002] · B · v0.3

## K02-02 · Instruction

**Definition:** A program operation or processor-level operation, depending on context.

**Mechanism:** Language implementations translate source operations into computation.

**Analogy:** A work order and a machine command are different levels.

**Boundary:** A source line need not map to a fixed number of machine instructions.

**Economics:** Execution cost depends on actual work.

**Risk:** Misjudged performance and portability.

**Verification:** Identify the language and machine levels; measure where needed.

**Common AI failure:** Treating line count as execution cost.

**K:** K2 · **Prerequisites:** K02-01 · **Related:** K03-01,K04-01 · **Sources:** [SRC-001], [SRC-054] · B · v0.3

## K02-03 · Input and output

**Definition:** Information accepted and observable results produced by an operation.

**Mechanism:** Define types, semantics, implicit conditions and failure outputs.

**Analogy:** An order request and quotation reply.

**Boundary:** Correct output does not establish persistence.

**Economics:** Explicit contracts reduce rework.

**Risk:** Unit mistakes and missing conditions.

**Verification:** Compare input tables, boundary cases and actual outputs.

**Common AI failure:** Ignoring implicit inputs such as time or configuration.

**K:** K3 · **Prerequisites:** K02-01 · **Related:** K02-04,K05-03 · **Sources:** [SRC-001], [SRC-002] · B · v0.3

## K02-04 · State

**Definition:** Information influencing future system behavior.

**Mechanism:** Operations may read and update state; persistence requires a mechanism.

**Analogy:** Inventory records and registers.

**Boundary:** State need not be durable; a screen need not be authoritative.

**Economics:** Reliable state reduces reconciliation and support cost.

**Risk:** Lost updates or overwritten historical facts.

**Verification:** Check before/after state, authoritative records and version.

**Common AI failure:** Verifying responses without writes.

**K:** K3 · **Prerequisites:** K02-03 · **Related:** K02-05,K03-04,K04-05 · **Sources:** [SRC-001], [SRC-002] · B · v0.3

## K02-05 · Determinism

**Definition:** An outcome uniquely determined by complete fixed initial conditions and relevant inputs.

**Mechanism:** Isolating external dependencies and side effects improves reproducibility.

**Analogy:** Identical vouchers under fixed policy yield identical entries.

**Boundary:** Concurrency, randomness, time and external state may vary.

**Economics:** Reproducible issues reduce investigation cost.

**Risk:** False assumptions cause misdiagnosis.

**Verification:** Control version, input, state and environment; record replay differences.

**Common AI failure:** Claiming determinism after one matching output.

**K:** K2 · **Prerequisites:** K02-03,K02-04 · **Related:** K04-03 · **Sources:** [SRC-001], [SRC-002] · B · v0.3

## K03-01 · Processor

**Definition:** A processor executing machine instructions.

**Mechanism:** ISA and microarchitecture shape instruction execution and memory access.

**Analogy:** Factory equipment; clock rate is not output.

**Boundary:** Core count and frequency cannot directly predict application speed.

**Economics:** Compute matched to workload improves unit costs.

**Risk:** Purchasing hardware for the wrong bottleneck.

**Verification:** Measure throughput, latency, CPU and I/O under fixed load.

**Common AI failure:** Equating GHz to instructions per second.

**K:** K2 · **Prerequisites:** K02-02 · **Related:** K03-02,K03-03 · **Sources:** [SRC-001], [SRC-052] · B · v0.3

## K03-02 · GPU

**Definition:** A processor suited to highly parallel computation.

**Mechanism:** Parallel execution works with device memory, constrained by transfers and workload.

**Analogy:** Batch production; frequent material transfers can offset its advantage.

**Boundary:** Workloads and GPU architectures differ substantially.

**Economics:** Increases suitable-task throughput; include data movement cost.

**Risk:** Overbuying compute or running out of VRAM.

**Verification:** Measure compute, VRAM, transfers and useful throughput by phase.

**Common AI failure:** Assuming all workloads scale with peak GPU performance.

**K:** K2 · **Prerequisites:** K03-01 · **Related:** K03-03 · **Sources:** [SRC-053] · B · v0.3

## K03-03 · Memory

**Definition:** Storage used for executing programs; this chapter emphasizes main memory.

**Mechanism:** Working sets use caches, physical memory and virtual address mappings.

**Analogy:** A workbench and nearby shelves.

**Boundary:** Capacity, bandwidth and latency differ; discrete VRAM is not system RAM.

**Economics:** Adequate capacity reduces paging or failure but need not increase compute speed.

**Risk:** Memory pressure and thrashing.

**Verification:** Monitor available, resident, committed, paging, latency and units.

**Common AI failure:** Treating reclaimable cache as unavailable memory.

**K:** K3 · **Prerequisites:** K02-04 · **Related:** K03-04,K03-05 · **Sources:** [SRC-052], [SRC-053] · B · v0.3

## K03-04 · Persistent storage

**Definition:** A resource retaining durably saved data after power loss.

**Mechanism:** File systems and devices store and retrieve data; writes may pass through caches.

**Analogy:** An archive; retrieval speed and capacity differ.

**Boundary:** Persistent devices do not guarantee backups or that every write is durable.

**Economics:** Reduces reconstruction cost; requires backup and I/O investment.

**Risk:** Loss, corruption and I/O contention.

**Verification:** Test recovery and actual reads; measure I/O latency and throughput.

**Common AI failure:** Equating file presence with recoverability.

**K:** K2 · **Prerequisites:** K02-04 · **Related:** K03-03,K03-05 · **Sources:** [SRC-052] · B · v0.3

## K03-05 · Operating system

**Definition:** System software managing computational resources and providing protection and execution services.

**Mechanism:** Kernel scheduling, address mapping and system calls manage processes and devices.

**Analogy:** Scheduling and access rights in a shared factory.

**Boundary:** Isolation has mechanisms and exceptions; contention remains.

**Economics:** Shares resources, reducing dedicated-equipment cost.

**Risk:** Incorrect permissions, exhaustion and environment incompatibility.

**Verification:** Observe processes, resource limits and effective environment.

**Common AI failure:** Treating virtual memory as physical capacity.

**K:** K2 · **Prerequisites:** K03-01,K03-03,K03-04 · **Related:** K04-04,K04-05 · **Sources:** [SRC-052] · B · v0.3

## K04-01 · Compilation

**Definition:** Transforming a program from one representation to another.

**Mechanism:** Tools check some constraints and generate target code or bytecode.

**Analogy:** Turning a design into manufacturing instructions.

**Boundary:** Successful compilation proves neither business correctness nor deployability.

**Economics:** Automates some error checks; builds consume resources.

**Risk:** Wrong target architecture or compatibility version.

**Verification:** Verify toolchain, target, artifacts and execution tests.

**Common AI failure:** Treating compilation success as complete acceptance.

**K:** K2 · **Prerequisites:** K02-02,K03-01 · **Related:** K04-02,K04-06 · **Sources:** [SRC-054] · B · v0.3

## K04-02 · Interpretation

**Definition:** A way for a language implementation to carry out program semantics.

**Mechanism:** Interpreters can process source or intermediate representations, often combined with compilation.

**Analogy:** An operator following work instructions.

**Boundary:** A language need not mandate one execution strategy.

**Economics:** May facilitate iteration; performance depends on implementation and workload.

**Risk:** Runtime incompatibility or execution errors.

**Verification:** Identify interpreter and version, then execute samples.

**Common AI failure:** Assuming interpreted languages are always slower.

**K:** K2 · **Prerequisites:** K04-01 · **Related:** K04-03 · **Sources:** [SRC-001], [SRC-054] · B · v0.3

## K04-03 · Runtime

**Definition:** Mechanisms and environment required to execute a program.

**Mechanism:** The runtime loads code and provides language and system capabilities.

**Analogy:** Equipment, people and factory conditions.

**Boundary:** Identical artifacts can behave differently across environments.

**Economics:** Consistent environments reduce deployment failures and reproduction costs.

**Risk:** Dependency conflicts and configuration errors.

**Verification:** Verify runtime version, effective configuration, dependencies and tests.

**Common AI failure:** Inspecting source while ignoring execution conditions.

**K:** K3 · **Prerequisites:** K03-05,K04-01,K04-02 · **Related:** K04-04,K04-06 · **Sources:** [SRC-052], [SRC-054] · B · v0.3

## K04-04 · Process

**Definition:** A program instance with execution state and runtime resources.

**Mechanism:** The OS manages address space, resources and execution flows.

**Analogy:** A separate workstation, with explicit resource sharing possible.

**Boundary:** Services and processes need not map one-to-one.

**Economics:** Isolation helps contain failure; instances incur coordination costs.

**Risk:** Wrong instance, resource contention and unexpected exit.

**Verification:** Verify instance, launch parameters, version and resources.

**Common AI failure:** Confusing deployment records with running processes.

**K:** K3 · **Prerequisites:** K03-05,K04-03 · **Related:** K04-05,K04-06 · **Sources:** [SRC-052] · B · v0.3

## K04-05 · Thread

**Definition:** An execution flow within a process, usually sharing process memory.

**Mechanism:** Schedule execution flows; shared data requires synchronization.

**Analogy:** Multiple workers sharing one workstation's materials.

**Boundary:** Concurrency need not be parallel; threads retain execution state.

**Economics:** Can improve responsiveness and throughput while adding synchronization costs.

**Risk:** Races, deadlock and lost updates.

**Verification:** Use controlled interleaving tests and synchronization evidence.

**Common AI failure:** Claiming concurrency correctness from serial tests.

**K:** K3 · **Prerequisites:** K04-04,K02-04 · **Related:** K03-05 · **Sources:** [SRC-052] · B · v0.3

## K04-06 · Build artifact

**Definition:** A deliverable output produced from source and build conditions.

**Mechanism:** Record identity, provenance and dependencies; deploy the resulting artifact.

**Analogy:** A manufactured product with a lot identifier.

**Boundary:** Filename, commit and deployment record are not runtime proof.

**Economics:** Traceable releases reduce rework and incident cost.

**Risk:** Old or mixed versions, supply-chain tampering.

**Verification:** Compare commit, digest, deployment and running version.

**Common AI failure:** Equating successful build with deployment.

**K:** K3 · **Prerequisites:** K04-01,K04-03 · **Related:** K04-04,K02-05 · **Sources:** [SRC-054], [SRC-057] · B · v0.3

## K05-01 · Decomposition

**Definition:** Dividing a problem into manageable subproblems.

**Mechanism:** Define responsibilities, inputs, outputs, dependencies and composition.

**Analogy:** Division of labor; roles still require coordination.

**Boundary:** More tickets do not establish good boundaries.

**Economics:** Good decomposition can reduce duplicate work and rework.

**Risk:** Duplicated policy and unclear ownership.

**Verification:** Map responsibilities and dependencies; test cross-module cases.

**Common AI failure:** Parallelizing before policies are settled.

**K:** K3 · **Prerequisites:** K01-02,K02-03 · **Related:** K05-02,K05-03 · **Sources:** [SRC-009], [SRC-002] · B · v0.3

## K05-02 · Layering

**Definition:** Organizing components by responsibility and dependency rules.

**Mechanism:** Separate concerns using stable interaction boundaries.

**Analogy:** Front-office, back-office and accounting responsibilities.

**Boundary:** Layers are neither server counts nor maturity scores.

**Economics:** Controls change scope but can add indirection cost.

**Risk:** Cross-layer dependencies and empty wrappers.

**Verification:** Inspect dependency directions, changes and boundary tests.

**Common AI failure:** Judging decoupling by directory count.

**K:** K3 · **Prerequisites:** K05-01 · **Related:** K05-03,K05-05 · **Sources:** [SRC-009], [SRC-002] · B · v0.3

## K05-03 · Interface

**Definition:** Operations and conventions available at a component boundary.

**Mechanism:** Contracts describe inputs, output semantics, failures and compatibility.

**Analogy:** Procurement contract, requiring performance evidence.

**Boundary:** Type correctness does not establish business meaning.

**Economics:** Stable interfaces can reduce provider replacement costs.

**Risk:** Missing units, misreported failure and broken compatibility.

**Verification:** Run contract tests, boundary cases and provider-change experiments.

**Common AI failure:** Defaulting unknown charges to zero.

**K:** K3 · **Prerequisites:** K02-03,K05-01 · **Related:** K05-02,K05-04 · **Sources:** [SRC-009], [SRC-002] · B · v0.3

## K05-04 · Representation

**Definition:** Expressing real-world information with a chosen encoding and structure.

**Mechanism:** Retain required properties and define interpretation rules.

**Analogy:** Voucher format and account classification.

**Boundary:** Compressed representations can lose essential business information.

**Economics:** Consistent representation reduces conversion and reconciliation cost.

**Risk:** Precision, currency, unknown-value and time-semantics errors.

**Verification:** Test round-trip conversion, boundaries and unknown cases.

**Common AI failure:** Confusing textual SKUs with integers or monetary units.

**K:** K3 · **Prerequisites:** K02-03,K02-04 · **Related:** K05-03 · **Sources:** [SRC-051], [SRC-001] · B · v0.3

## K05-05 · Complexity

**Definition:** A family of concepts describing computational, structural or state-space difficulty.

**Mechanism:** Algorithm costs scale with inputs; dependencies and state combinations expand coordination and verification.

**Analogy:** Supply-chain pairs and coordination cost; real relationships vary.

**Boundary:** Potential pair counts and code lines are not maintenance cost.

**Economics:** Evaluate abstraction using change frequency, losses and coordination cost.

**Risk:** Premature abstraction or unconstrained dependencies.

**Verification:** Measure change impact, relationships, states and performance; analyze sensitivity.

**Common AI failure:** Claiming architecture quality directly from a formula.

**K:** K3 · **Prerequisites:** K05-01,K05-02,K05-03 · **Related:** K01-04,K01-05 · **Sources:** [SRC-009], [SRC-001] · B · v0.3

## K06-01 · IP address

**Definition:** A network-layer addressing identifier.

**Mechanism:** Routers forward packets based on destination addresses.

**Analogy:** Shipping address.

**Boundary:** Not a permanent user identity; NAT and shared addresses exist.

**Economics:** Affects entrance migration and traffic routing.

**Risk:** Wrong destinations or identity assumptions.

**Verification:** Check resolution, connection target and actual service.

**Common AI failure:** Treating an IP as a user ID.

**K:** K3 · **Prerequisites:** K03-05 · **Related:** K06-02,K06-05 · **Sources:** [SRC-060], [SRC-033] · B · v0.4

## K06-02 · DNS

**Definition:** A hierarchical system for domain-name records.

**Mechanism:** Resolvers query authoritative records and reuse cached answers.

**Analogy:** Directory.

**Boundary:** Updates do not synchronize all clients; DNS is not the data channel.

**Economics:** Affects migration windows and campaign reachability.

**Risk:** Old entrance still receives requests.

**Verification:** Compare resolver answers, TTL and actual destinations.

**Common AI failure:** Declaring universal rollout from a console.

**K:** K3 · **Prerequisites:** K06-01 · **Related:** K06-05,K10-04 · **Sources:** [SRC-060] · B · v0.4

## K06-03 · TCP and UDP

**Definition:** TCP offers a reliable ordered byte stream; UDP offers datagrams.

**Mechanism:** TCP manages acknowledgments and retransmission; protocols may add reliability over UDP.

**Analogy:** Acknowledged logistics versus individual dispatches.

**Boundary:** Transport acknowledgment is not business commit; QUIC uses UDP.

**Economics:** Retransmission, connections and waiting affect costs.

**Risk:** Duplicate business operations after timeout.

**Verification:** Distinguish transport logs and business state; check protocol version.

**Common AI failure:** Assuming all HTTPS uses TCP.

**K:** K3 · **Prerequisites:** K06-01 · **Related:** K06-04,K06-06 · **Sources:** [SRC-061], [SRC-032] · B · v0.4

## K06-04 · HTTP and HTTPS

**Definition:** HTTP expresses application requests and responses; HTTPS protects HTTP communications.

**Mechanism:** Methods, targets, headers, status and content form the contract.

**Analogy:** Commercial work order and receipt.

**Boundary:** Success status does not establish final business facts.

**Economics:** Affects caching, integration and failure handling.

**Risk:** Mistaking 200 for settled funds.

**Verification:** Compare requests, responses, business fields and authoritative state.

**Common AI failure:** Declaring business completion from status alone.

**K:** K3 · **Prerequisites:** K06-03 · **Related:** K09-01,K06-06 · **Sources:** [SRC-062], [SRC-032] · B · v0.4

## K06-05 · Routing

**Definition:** Choosing paths for packet forwarding across networks.

**Mechanism:** Routing tables and protocols select next hops; paths can change.

**Analogy:** Distribution network.

**Boundary:** Distinct from DNS and application routing.

**Economics:** Affects latency and regional availability.

**Risk:** Regional failure or misrouting.

**Verification:** Compare connections, paths and service responses across locations.

**Common AI failure:** Treating one ping as universal health.

**K:** K3 · **Prerequisites:** K06-01 · **Related:** K06-02,K10-04 · **Sources:** [SRC-033], [SRC-060] · B · v0.4

## K06-06 · TLS

**Definition:** A protocol protecting transport confidentiality, integrity and endpoint authentication.

**Mechanism:** Handshake negotiates keys and typically checks server certificates and names.

**Analogy:** Sealed transport and recipient verification.

**Boundary:** Does not replace application authorization or endpoint security.

**Economics:** Certificates and termination points require maintenance.

**Risk:** Expired certificates and unprotected internal links.

**Verification:** Inspect certificates, names, termination and onward links.

**Common AI failure:** Equating a lock icon with system security.

**K:** K3 · **Prerequisites:** K06-03 · **Related:** K06-04,K10-04 · **Sources:** [SRC-061], [SRC-032] · B · v0.4

## K07-01 · HTML and CSS

**Definition:** HTML expresses document structure; CSS expresses presentation rules.

**Mechanism:** Browsers parse structure and rules and compute layout.

**Analogy:** Outline and layout design.

**Boundary:** Semantic elements affect accessibility as well as visuals.

**Economics:** Affects reuse, rendering and maintenance.

**Risk:** Missing semantics and unstable layout.

**Verification:** Inspect initial document, DOM, keyboard and styles.

**Common AI failure:** Substituting visual similarity for semantics.

**K:** K2 · **Prerequisites:** K06-04 · **Related:** K07-03,K07-06 · **Sources:** [SRC-063], [SRC-066] · B · v0.4

## K07-02 · JavaScript

**Definition:** A general-purpose language executed in browsers and other environments.

**Mechanism:** Scripts update state and documents and initiate requests.

**Analogy:** Interactive operating procedures.

**Boundary:** Download success is not execution success; client input is untrusted.

**Economics:** Adds interaction and client-side costs.

**Risk:** Blocking, runtime errors and validation bypass.

**Verification:** Inspect console, network, main thread and direct API tests.

**Common AI failure:** Enforcing money rules only in the front end.

**K:** K3 · **Prerequisites:** K07-01 · **Related:** K07-03,K08-03 · **Sources:** [SRC-063], [SRC-065] · B · v0.4

## K07-03 · DOM

**Definition:** An object model representing a document.

**Mechanism:** Parsing creates a node tree that scripts can query and alter.

**Analogy:** Editable content structure.

**Boundary:** DOM differs from initial HTML and screen pixels.

**Economics:** Enables dynamic interfaces and adds validation costs.

**Risk:** Script failure can leave content missing.

**Verification:** Compare initial response, actual DOM and visible output.

**Common AI failure:** Confusing rendered DOM with server HTML.

**K:** K3 · **Prerequisites:** K07-01,K07-02 · **Related:** K07-04,K07-05 · **Sources:** [SRC-063], [SRC-065] · B · v0.4

## K07-04 · Rendering

**Definition:** The process converting content and styles to visible output.

**Mechanism:** Style calculation, layout, paint and compositing may run incrementally.

**Analogy:** Typesetting with live updates.

**Boundary:** Engines may skip stages; size is not experience.

**Economics:** Affects conversion, responsiveness and device resources.

**Risk:** Unexpected shifts and slow interactions.

**Verification:** Inspect waterfalls, real-user LCP/INP/CLS and device segments.

**Common AI failure:** Treating async scripts as a universal fix.

**K:** K3 · **Prerequisites:** K07-03 · **Related:** K07-05,K07-02 · **Sources:** [SRC-034], [SRC-064] · B · v0.4

## K07-05 · SPA SSR and SSG

**Definition:** SPA is an interaction pattern; SSR and SSG describe HTML generation timing.

**Mechanism:** Client, request-time server or pre-generation performs rendering work.

**Analogy:** Made to order versus prepared inventory.

**Boundary:** Can mix; static content still needs authoritative transaction validation.

**Economics:** Trade off server compute, client work and freshness.

**Risk:** Stale prices and exposed private data.

**Verification:** Test initial HTML, interaction, indexing and freshness per page.

**Common AI failure:** Equating SPA with empty shells or SSG with zero risk.

**K:** K3 · **Prerequisites:** K07-03,K07-04 · **Related:** K10-05,K06-04 · **Sources:** [SRC-063], [SRC-065] · B · v0.4

## K07-06 · Accessibility

**Definition:** Enabling users with diverse abilities and devices to access content and functionality.

**Mechanism:** Semantics, alternatives, keyboard access, focus and error feedback.

**Analogy:** Accessible physical storefront.

**Boundary:** Automated scans cannot prove full conformance.

**Economics:** Broadens usable reach and reduces rework.

**Risk:** Exclusion and legal risk.

**Verification:** Keyboard, assistive-technology and real-task testing.

**Common AI failure:** Testing only color contrast.

**K:** K3 · **Prerequisites:** K07-01 · **Related:** K07-02,K07-04 · **Sources:** [SRC-066] · B · v0.4

## K08-01 · Server

**Definition:** A program providing a service or the computing resource hosting it.

**Mechanism:** Listens for requests, processes work and returns results.

**Analogy:** Service desk and workplace.

**Boundary:** Services can span instances; host health is not application health.

**Economics:** Capacity and operating cost.

**Risk:** Confusing host and application versions.

**Verification:** Check listening port, process, version and business probe.

**Common AI failure:** Equating host uptime with service health.

**K:** K3 · **Prerequisites:** K04-04,K06-04 · **Related:** K08-02,K10-01 · **Sources:** [SRC-067], [SRC-032] · B · v0.4

## K08-02 · Request handler

**Definition:** Code selected by a framework to handle a request.

**Mechanism:** A route selects a handler that returns results or errors.

**Analogy:** Intake desk.

**Boundary:** A handler is not necessarily the only entrance to business logic.

**Economics:** Affects call paths and regression scope.

**Risk:** Missing jobs or other entrances.

**Verification:** Inspect route maps, call paths and all entrances.

**Common AI failure:** Testing only one HTTP entrance.

**K:** K3 · **Prerequisites:** K08-01,K06-04 · **Related:** K08-03,K08-05 · **Sources:** [SRC-067] · B · v0.4

## K08-03 · Controller

**Definition:** A common component connecting transport inputs to application use cases.

**Mechanism:** Parses, validates format, invokes services and builds responses.

**Analogy:** Service-desk intake.

**Boundary:** Directory names do not establish policy boundaries.

**Economics:** Reduces duplicated orchestration and interface change costs.

**Risk:** Duplicated money rules in controllers.

**Verification:** Compare actual calls and authorization tests.

**Common AI failure:** Declaring layering from file movement.

**K:** K3 · **Prerequisites:** K08-02 · **Related:** K08-04,K08-05 · **Sources:** [SRC-067], [SRC-002] · B · v0.4

## K08-04 · Service layer

**Definition:** An organizational layer coordinating use cases and business operations.

**Mechanism:** Coordinates policy, storage, transactions and external dependencies.

**Analogy:** Operations coordinator.

**Boundary:** Names do not mandate implementation; may become oversized.

**Economics:** Sharing genuine semantics can reduce duplicate changes.

**Risk:** Bypassed rules and incorrect transaction boundaries.

**Verification:** Trace authoritative rules, writes, entrances and failures.

**Common AI failure:** Equating a shared service with shared role permissions.

**K:** K3 · **Prerequisites:** K08-03 · **Related:** K09-01,K08-05 · **Sources:** [SRC-002], [SRC-067] · B · v0.4

## K08-05 · Middleware

**Definition:** A component executing cross-cutting logic around request handling.

**Mechanism:** Processes authentication, tracing and errors in an order.

**Analogy:** Security and registration process.

**Boundary:** Do not assume all calls traverse middleware.

**Economics:** Centralizes governance and reduces repetition.

**Risk:** Wrong order, bypass and sensitive logging.

**Verification:** Check ordering, path coverage and negative cases.

**Common AI failure:** Equating authentication middleware with resource authorization.

**K:** K3 · **Prerequisites:** K08-02 · **Related:** K08-03,K06-06 · **Sources:** [SRC-067], [SRC-002] · B · v0.4

## K09-01 · API contract

**Definition:** An agreement defining operations, meaning and behavior between software components.

**Mechanism:** Constrains inputs, outputs, permissions, state and failures.

**Analogy:** Purchasing agreement.

**Boundary:** Machine-readable schemas cannot establish every business fact.

**Economics:** Reduces partner coordination and rework.

**Risk:** Unit or failure-semantic mismatch.

**Verification:** Contract, real consumer tests and authoritative state.

**Common AI failure:** Equating generated docs with conformance.

**K:** K4 · **Prerequisites:** K05-03,K06-04 · **Related:** K09-02,K09-06 · **Sources:** [SRC-070], [SRC-062] · B · v0.4

## K09-02 · REST

**Definition:** A network architectural style defined by constraints including a uniform interface.

**Mechanism:** Resources and representations interact under constraints such as statelessness.

**Analogy:** Uniform catalog and operations.

**Boundary:** JSON-over-HTTP does not establish all REST constraints.

**Economics:** Standardization can reduce integration costs.

**Risk:** Misunderstanding statelessness or method semantics.

**Verification:** Inspect actual resources, methods, caching and client context.

**Common AI failure:** Assuming POST retry is inherently safe.

**K:** K3 · **Prerequisites:** K06-04,K09-01 · **Related:** K09-03,K09-04 · **Sources:** [SRC-073], [SRC-062] · B · v0.4

## K09-03 · RPC

**Definition:** Expressing cross-process operations as remote method calls.

**Mechanism:** Clients send method parameters; servers execute and return results.

**Analogy:** Delegating to an external specialist.

**Boundary:** Remote calls may time out and differ from local calls.

**Economics:** Typed tooling can improve coordination.

**Risk:** Partial failure and retry amplification.

**Verification:** Check deadlines, serialization, failure and compatibility tests.

**Common AI failure:** Ignoring network failure.

**K:** K3 · **Prerequisites:** K09-01,K06-03 · **Related:** K09-02,K09-06 · **Sources:** [SRC-071] · B · v0.4

## K09-04 · GraphQL

**Definition:** A way to declare data queries and operations through a typed schema.

**Mechanism:** Resolvers execute selected fields and operations.

**Analogy:** Customized purchasing list.

**Boundary:** One request does not guarantee one database access.

**Economics:** Can reduce client composition cost and add resolver complexity.

**Risk:** N+1 queries, resource consumption or unauthorized access.

**Verification:** Inspect calls, complexity, permissions and latency.

**Common AI failure:** Assuming GraphQL is automatically faster.

**K:** K3 · **Prerequisites:** K09-01 · **Related:** K09-02,K09-03 · **Sources:** [SRC-072] · B · v0.4

## K09-05 · Webhook

**Definition:** A mechanism sending events to configured callback endpoints.

**Mechanism:** Producer pushes; receiver authenticates, processes and reconciles.

**Analogy:** Asynchronous business notification.

**Boundary:** May repeat, reorder or be missing; provider contracts vary.

**Economics:** Can reduce polling and improve timeliness.

**Risk:** Forgery and duplicate posting.

**Verification:** Verify signature, test duplicates/reordering and query authority.

**Common AI failure:** Equating event arrival with settlement.

**K:** K4 · **Prerequisites:** K09-01,K06-04 · **Related:** K09-06,K08-04 · **Sources:** [SRC-031], [SRC-030] · B · v0.4

## K09-06 · API versioning

**Definition:** Managing compatibility and retirement as interfaces evolve.

**Mechanism:** Preserve contracts, adapt old clients and monitor migration.

**Analogy:** Contract amendment and transition period.

**Boundary:** A v2 path or added field does not ensure compatibility.

**Economics:** Trade off maintenance against partner migration costs.

**Risk:** Old-client failures or silent semantic changes.

**Verification:** Register consumers, regression-test and monitor old traffic.

**Common AI failure:** Checking old consumers only against a new schema.

**K:** K4 · **Prerequisites:** K09-01 · **Related:** K09-02,K09-03 · **Sources:** [SRC-070], [SRC-062] · B · v0.4

## K10-01 · Virtual machine

**Definition:** A compute environment with virtual hardware and a guest OS.

**Mechanism:** A hypervisor allocates host resources and isolates guests.

**Analogy:** Separate offices within a shared building.

**Boundary:** Host failure and contention can affect multiple VMs.

**Economics:** On-demand rental lowers initial equipment costs.

**Risk:** Misjudged isolation and failure domains.

**Verification:** Inspect instances, failure domains, resources and guest configuration.

**Common AI failure:** Equating two VMs with disaster recovery.

**K:** K3 · **Prerequisites:** K03-05 · **Related:** K10-02,K10-03 · **Sources:** [SRC-074], [SRC-075] · B · v0.4

## K10-02 · Container

**Definition:** An application instance started from an image with runtime isolation.

**Mechanism:** Common Linux containers share a kernel and restrict resources and visibility.

**Analogy:** Standard packaging and replaceable work units.

**Boundary:** Writable layers are not backups; identical images may have different configuration.

**Economics:** Improves deployment reproducibility and requires image governance.

**Risk:** Data loss, version drift and excessive permissions.

**Verification:** Inspect image digest, settings, mounts and recovery.

**Common AI failure:** Treating latest as a fixed version.

**K:** K3 · **Prerequisites:** K04-03,K10-01 · **Related:** K10-06,K10-03 · **Sources:** [SRC-075] · B · v0.4

## K10-03 · Cloud service

**Definition:** On-demand network access to pooled, measured resources or applications.

**Mechanism:** Service models distribute operation and management responsibilities.

**Analogy:** Renting capabilities instead of buying equipment.

**Boundary:** Managed does not remove customer data and configuration duties.

**Economics:** Trade off capital, recurring fees and opportunity cost.

**Risk:** Lock-in, cost escalation and mistaken responsibility assumptions.

**Verification:** Review contracts, bills, configuration and restore exercises.

**Common AI failure:** Assuming managed databases eliminate data risk.

**K:** K3 · **Prerequisites:** K03-05,K10-01 · **Related:** K10-06,K10-05 · **Sources:** [SRC-074] · B · v0.4

## K10-04 · Reverse proxy

**Definition:** An intermediary receiving and forwarding requests for back ends.

**Mechanism:** Selects upstreams and may terminate TLS and enforce traffic policies.

**Analogy:** Company reception routing.

**Boundary:** Proxy success does not establish business execution; load balancing may overlap.

**Economics:** Centralizes entrance governance and capacity allocation.

**Risk:** Upstream errors, misrouting and misplaced header trust.

**Verification:** Inspect actual configuration, request ID, upstream and certificate.

**Common AI failure:** Looking only at entrance HTTP 200.

**K:** K3 · **Prerequisites:** K06-04,K06-06 · **Related:** K08-01,K10-05 · **Sources:** [SRC-069], [SRC-032] · B · v0.4

## K10-05 · CDN

**Definition:** An edge network delivering content or requests near users.

**Mechanism:** Reuses eligible responses by cache key and contacts origin.

**Analogy:** Regional distribution centers.

**Boundary:** Private responses should not enter inappropriate shared caches.

**Economics:** Trade off latency, origin load and edge fees.

**Risk:** Stale content and cross-user disclosure.

**Verification:** Check keys, expiration, private-content tests and bills.

**Common AI failure:** Caching every GET.

**K:** K3 · **Prerequisites:** K06-04,K10-04 · **Related:** K07-05,K10-03 · **Sources:** [SRC-076] · B · v0.4

## K10-06 · Infrastructure as code

**Definition:** Managing infrastructure resources and configuration through versioned definitions.

**Mechanism:** Tools compare actual and declared state and plan changes.

**Analogy:** Standard facility plans and change orders.

**Boundary:** Definitions are not execution evidence; automation can destroy resources.

**Economics:** Improves repeat deployment and review efficiency.

**Risk:** Configuration drift and irreversible deletion.

**Verification:** Review plan, permissions, actual resources and recovery.

**Common AI failure:** Declaring production configuration correct from an IaC commit.

**K:** K3 · **Prerequisites:** K04-06,K10-03 · **Related:** K10-02,K10-04 · **Sources:** [SRC-074], [SRC-002] · B · v0.4

## K11-01 · Variable

**Definition:** A name bound to a value within a scope.

**Mechanism:** Assignment changes binding; mutable objects may be shared.

**Analogy:** A label refers to a record.

**Boundary:** A name does not establish units or ownership.

**Economics:** Explicit naming reduces rework.

**Risk:** Unit confusion and alias mutation.

**Verification:** Trace names, objects and values step by step.

**Common AI failure:** Treating assignment as a deep copy.

**K:** K3 · **Prerequisites:** K02-04 · **Related:** K11-02,K11-06 · **Sources:** [SRC-081], [SRC-083] · B · v0.5

## K11-02 · Type

**Definition:** A category of values and permitted operations.

**Mechanism:** Type systems and runtime checks constrain operations.

**Analogy:** Voucher field formats.

**Boundary:** Valid types do not establish business semantics.

**Economics:** Reduces interface ambiguity and invalid-data handling.

**Risk:** Lost leading zeroes or wrong monetary units.

**Verification:** Check valid, missing, boundary and wrong-type inputs.

**Common AI failure:** Treating integer amounts as inherently correct.

**K:** K3 · **Prerequisites:** K02-03 · **Related:** K11-01,K15-01 · **Sources:** [SRC-081], [SRC-082] · B · v0.5

## K11-03 · Conditional

**Definition:** Selection of an execution path by a Boolean condition.

**Mechanism:** Language evaluation, short-circuiting and order select paths.

**Analogy:** Approval decision table.

**Boundary:** The same conditions may have different precedence.

**Economics:** Branch errors can scale losses.

**Risk:** Wrong precedence grants unintended discounts.

**Verification:** Independent decision table and boundary combinations.

**Common AI failure:** Treating independent if statements as exclusive.

**K:** K3 · **Prerequisites:** K11-02 · **Related:** K11-05,K14-03 · **Sources:** [SRC-081] · B · v0.5

## K11-04 · Loop

**Definition:** A control structure that repeats operations.

**Mechanism:** Iterates collections or checks conditions and accumulates state.

**Analogy:** Posting entries one by one.

**Boundary:** Termination, empty input and concurrency need separate analysis.

**Economics:** Repeated work drives processing cost.

**Risk:** Duplicate charges or omitted records.

**Verification:** Trace and assert empty, single and multiple items.

**Common AI failure:** Resetting accumulators or returning too early.

**K:** K3 · **Prerequisites:** K11-03 · **Related:** K13-06,K14-03 · **Sources:** [SRC-081] · B · v0.5

## K11-05 · Function

**Definition:** A callable unit of behavior.

**Mechanism:** Accepts arguments, executes, returns or raises, possibly with effects.

**Analogy:** A controlled business operation.

**Boundary:** Identical signatures do not ensure identical effects.

**Economics:** Reuse lowers duplication; contracts need coordination.

**Risk:** Confusing successful return with business completion.

**Verification:** Check pre/postconditions, callers and effects.

**Common AI failure:** Ignoring database writes or external calls.

**K:** K3 · **Prerequisites:** K11-03 · **Related:** K11-06,K12-04 · **Sources:** [SRC-081], [SRC-084] · B · v0.5

## K11-06 · Scope

**Definition:** The region in which a name is visible and bound.

**Mechanism:** Language resolves names by local, enclosing and module rules.

**Analogy:** Internal and cross-department naming boundaries.

**Boundary:** Local names may still reference shared objects.

**Economics:** Reduces unintended dependencies and debugging cost.

**Risk:** Global state or aliases contaminate other calls.

**Verification:** Trace references and pre/post-call state.

**Common AI failure:** Assuming local variables guarantee no effects.

**K:** K3 · **Prerequisites:** K11-01 · **Related:** K12-01,K14-04 · **Sources:** [SRC-081], [SRC-083] · B · v0.5

## K12-01 · Class and object

**Definition:** A class defines type and behavior; an object is a runtime entity.

**Mechanism:** Instance fields and methods hold and change state.

**Analogy:** Different instances of a common business form.

**Boundary:** Object identity differs from persistent business ID.

**Economics:** Shared behavior reduces duplicate development.

**Risk:** Shared state and stale snapshots.

**Verification:** Test independent instances and shared references.

**Common AI failure:** Assuming class encapsulation guarantees cross-process consistency.

**K:** K3 · **Prerequisites:** K11-06 · **Related:** K12-02,K12-05 · **Sources:** [SRC-083] · B · v0.5

## K12-02 · Module

**Definition:** A unit organizing code and responsibilities.

**Mechanism:** Imports and exports establish visible capabilities and dependencies.

**Analogy:** Organizational function.

**Boundary:** File splitting does not ensure responsibility or deployment isolation.

**Economics:** Change scope drives maintenance cost.

**Risk:** Dependency cycles or bypasses.

**Verification:** Inspect actual imports, calls and writes.

**Common AI failure:** Declaring decoupling from file counts.

**K:** K3 · **Prerequisites:** K11-05 · **Related:** K12-03,K14-01 · **Sources:** [SRC-001], [SRC-002] · B · v0.5

## K12-03 · Package

**Definition:** A namespace mechanism organizing modules or classes.

**Mechanism:** Language defines lookup, access and import rules.

**Analogy:** Departmental folders and naming rules.

**Boundary:** Packages are not processes or network services.

**Economics:** Improves discoverability and collaboration.

**Risk:** Inferring deployment from directories.

**Verification:** Compare source, artifact and running processes.

**Common AI failure:** Equating packages with microservices.

**K:** K3 · **Prerequisites:** K12-02 · **Related:** K04-05,K12-04 · **Sources:** [SRC-001], [SRC-002] · B · v0.5

## K12-04 · Interface type

**Definition:** A type specifying callable capabilities.

**Mechanism:** Implementations meet signature constraints; callers depend on the contract.

**Analogy:** Supplier service contract.

**Boundary:** Type checks do not guarantee currency, state or failure semantics.

**Economics:** Stable contracts reduce adaptation cost.

**Risk:** Superficial compatibility with different business results.

**Verification:** Check signature, units, failure and contract tests.

**Common AI failure:** Using the interface keyword as proof of substitutability.

**K:** K3 · **Prerequisites:** K11-05 · **Related:** K12-05,K09-01 · **Sources:** [SRC-085] · B · v0.5

## K12-05 · Polymorphism

**Definition:** Ability to select different implementations under a common interface.

**Mechanism:** Dynamic dispatch and related mechanisms select behavior.

**Analogy:** One procurement process with different suppliers.

**Boundary:** Implementation differences must be expressed in contracts.

**Economics:** Reduces duplicated client dependence on providers.

**Risk:** Wrong selection and inconsistent semantics.

**Verification:** Swap adapters and trace actual calls and outputs.

**Common AI failure:** Treating equal return types as business equivalence.

**K:** K3 · **Prerequisites:** K12-04 · **Related:** K12-01,K14-01 · **Sources:** [SRC-085] · B · v0.5

## K12-06 · Exception

**Definition:** A mechanism for propagating exceptional execution conditions.

**Mechanism:** Thrown exceptions reach matching handlers or propagate; finally may clean up.

**Analogy:** Operational exception escalation.

**Boundary:** Handling does not automatically undo external effects.

**Economics:** Clear failure semantics reduce support and reconciliation costs.

**Risk:** Swallowing errors and fabricating success.

**Verification:** Inject simulated failures and verify state and result.

**Common AI failure:** Catching everything and returning zero.

**K:** K3 · **Prerequisites:** K11-05 · **Related:** K14-02,K14-03 · **Sources:** [SRC-084], [SRC-086] · B · v0.5

## K13-01 · Array

**Definition:** An indexed sequence organized by position.

**Mechanism:** Array layout supports indexed access; dynamic arrays may resize and copy.

**Analogy:** A ledger indexed by row position.

**Boundary:** Index access is not lookup by business ID.

**Economics:** Access and update patterns affect time and memory cost.

**Risk:** Frequent middle insertion or linear lookup.

**Verification:** Identify access patterns and count operations.

**Common AI failure:** Assuming Python lists store contiguous objects themselves.

**K:** K2 · **Prerequisites:** K11-02 · **Related:** K13-02,K13-05 · **Sources:** [SRC-082], [SRC-087] · B · v0.5

## K13-02 · Hash table

**Definition:** A structure mapping keys to slots with collision handling.

**Mechanism:** Hash function and equality checks identify a match.

**Analogy:** Locate records through an index.

**Boundary:** Expected constant time depends on assumptions; not encryption.

**Economics:** Trades memory for repeated lookup efficiency.

**Risk:** Wrong composite keys, collisions or stale mapping.

**Verification:** Check duplicate keys, updates and realistic workloads.

**Common AI failure:** Claiming lookup is always O(1).

**K:** K2 · **Prerequisites:** K13-01 · **Related:** K13-05,K13-06 · **Sources:** [SRC-082], [SRC-088] · B · v0.5

## K13-03 · Tree

**Definition:** A connected acyclic hierarchy; in a rooted tree each nonroot has one parent.

**Mechanism:** Parent-child relations support traversal; balanced search trees limit height.

**Analogy:** Product category hierarchy.

**Boundary:** Multiple parents or cycles need a more general model.

**Economics:** Indexing and classification may reduce lookup costs.

**Risk:** Assuming an unbalanced tree has logarithmic height.

**Verification:** Verify parent constraints, height and distribution.

**Common AI failure:** Forcing all relationships into trees.

**K:** K2 · **Prerequisites:** K13-01 · **Related:** K13-04,K13-05 · **Sources:** [SRC-001], [SRC-087] · B · v0.5

## K13-04 · Graph

**Definition:** A structure of vertices and edges representing relationships.

**Mechanism:** Traverse edges to reachable nodes; track visits for cycles.

**Analogy:** Supply-chain network.

**Boundary:** Missing edges make impact analysis incomplete.

**Economics:** Supports change-impact and resource-path assessment.

**Risk:** Hidden dependencies or repeated traversal.

**Verification:** Check edge direction, completeness and actual calls.

**Common AI failure:** Treating a dependency graph as a complete runtime trace.

**K:** K2 · **Prerequisites:** K13-03 · **Related:** K14-01,K13-06 · **Sources:** [SRC-001], [SRC-002] · B · v0.5

## K13-05 · Search and sort

**Definition:** Algorithm families for locating targets and ordering elements.

**Mechanism:** Linear, binary and comparison sorting use different prerequisites and operations.

**Analogy:** Finding and organizing files.

**Boundary:** Binary search needs order and random access; sorting itself costs work.

**Economics:** Repeated queries may recover preprocessing cost.

**Risk:** Unsorted input or unstable pagination.

**Verification:** Check ordering, boundaries and missing targets.

**Common AI failure:** Applying binary search to an unsorted list.

**K:** K2 · **Prerequisites:** K13-01 · **Related:** K13-02,K13-06 · **Sources:** [SRC-087] · B · v0.5

## K13-06 · Asymptotic complexity

**Definition:** Description of resource growth with input size.

**Mechanism:** Define operation model and growth, distinguishing upper and tight bounds.

**Analogy:** Cost curves with scale.

**Boundary:** Big O does not provide seconds, constants or real distributions.

**Economics:** Supports capacity and investment decisions.

**Risk:** Extrapolating peaks from small tests.

**Verification:** Compare operation counts and measure end-to-end performance.

**Common AI failure:** Treating any nested loops as quadratic.

**K:** K2 · **Prerequisites:** K11-04 · **Related:** K13-05,K14-03 · **Sources:** [SRC-087] · B · v0.5

## K14-01 · Call graph

**Definition:** A graph of possible calls among functions or methods.

**Mechanism:** Static analysis and runtime tracing provide different evidence.

**Analogy:** Business approval path map.

**Boundary:** Dispatch, events and configuration may create hidden edges.

**Economics:** Reduces investigation and impact-assessment cost.

**Risk:** Missing entrances and bypasses.

**Verification:** Combine call sites, logs and revision.

**Common AI failure:** Drawing intended rather than actual paths.

**K:** K3 · **Prerequisites:** K12-02 · **Related:** K13-04,K14-03 · **Sources:** [SRC-001], [SRC-002] · B · v0.5

## K14-02 · Stack trace

**Definition:** A diagnostic record of call frames associated with an exception.

**Mechanism:** Records exception and call context; wrapping may retain cause chains.

**Analogy:** Event sequence in an incident report.

**Boundary:** Throw site may not be root cause; records may be incomplete.

**Economics:** Localization shortens investigation.

**Risk:** Misattribution or sensitive data leakage.

**Verification:** Compare revision, request ID, inputs and other logs.

**Common AI failure:** Treating first frame as the definitive cause.

**K:** K3 · **Prerequisites:** K12-06 · **Related:** K14-01,K14-04 · **Sources:** [SRC-084], [SRC-086] · B · v0.5

## K14-03 · Control flow

**Definition:** Possible execution order among statements and branches.

**Mechanism:** Conditions, loops, returns and exceptions select paths.

**Analogy:** Approval conditions and process branches.

**Boundary:** Static paths are not necessarily reachable.

**Economics:** Detecting missing paths reduces rework.

**Risk:** Early return bypasses checks.

**Verification:** Map branches, construct positive and negative cases, verify state.

**Common AI failure:** Checking function existence without checking execution.

**K:** K3 · **Prerequisites:** K11-03 · **Related:** K14-01,K14-04 · **Sources:** [SRC-081], [SRC-002] · B · v0.5

## K14-04 · Data flow

**Definition:** Relationships from value origins through transformations to uses.

**Mechanism:** Trace assignments, parameters, reads, writes and trust boundaries.

**Analogy:** Financial data lineage.

**Boundary:** Names or types do not establish trusted origin.

**Economics:** Reduces misattribution and authorization incidents.

**Risk:** Trusting a user-asserted identity.

**Verification:** Trace trusted identity, actual parameters and persistence.

**Common AI failure:** Equating parameter binding with authorization.

**K:** K3 · **Prerequisites:** K11-01 · **Related:** K14-03,K14-05 · **Sources:** [SRC-092], [SRC-093] · B · v0.5

## K14-05 · Configuration

**Definition:** Behavior parameters determined by environment or external settings.

**Mechanism:** Parse files, environment and defaults under application precedence rules.

**Analogy:** Policy version and effective date.

**Boundary:** A setting's existence does not establish loading or deployment.

**Economics:** Allows some changes without rebuilding.

**Risk:** Wrong overrides, secret exposure or environment drift.

**Verification:** Verify effective values, build and boundary behavior.

**Common AI failure:** Declaring production behavior from repository YAML.

**K:** K3 · **Prerequisites:** K04-03 · **Related:** K14-04,K10-01 · **Sources:** [SRC-094], [SRC-002] · B · v0.5

## K15-01 · Entity

**Definition:** An object with recognizable business identity.

**Mechanism:** Define by business grain and lifecycle.

**Analogy:** A customer or business voucher.

**Boundary:** An entity need not be independently deployed.

**Economics:** Clear grain reduces reporting rework.

**Risk:** Confusing objects and events.

**Verification:** Explain each row against a business timeline.

**Common AI failure:** Treating existing tables as business truth.

**K:** K4 · **Prerequisites:** K02-01 · **Related:** K15-02,K15-05 · **Sources:** [SRC-002], [SRC-109] · B · v0.6

## K15-02 · Attribute

**Definition:** A characteristic describing an entity fact.

**Mechanism:** Fields need units, provenance and temporal meaning.

**Analogy:** Voucher fields.

**Boundary:** A field name does not establish semantics.

**Economics:** A shared dictionary reduces disputes.

**Risk:** Confused amounts, currencies and times.

**Verification:** Check dictionary and instances.

**Common AI failure:** Using created_at for every time concept.

**K:** K4 · **Prerequisites:** K15-01 · **Related:** K15-05,K16-01 · **Sources:** [SRC-002], [SRC-109] · B · v0.6

## K15-03 · Relationship

**Definition:** A business-significant connection between entities.

**Mechanism:** Represent through keys or association entities.

**Analogy:** A link between an order and invoice.

**Boundary:** Relationships do not establish authorization.

**Economics:** Stable relationships reduce query and migration cost.

**Risk:** Orphans and incorrect associations.

**Verification:** Check both ends, references and deletion.

**Common AI failure:** Inferring relationships from matching names.

**K:** K4 · **Prerequisites:** K15-01 · **Related:** K15-04,K16-03 · **Sources:** [SRC-097], [SRC-109] · B · v0.6

## K15-04 · Cardinality

**Definition:** Multiplicity of instances in a relationship.

**Mechanism:** Distinguish one-to-one, one-to-many, many-to-many and optionality.

**Analogy:** Order lines and merchant ownership.

**Boundary:** One observed row does not prove maximum one.

**Economics:** Affects reporting, storage and scaling cost.

**Risk:** Duplicate counting after joins.

**Verification:** Test zero, one and many related rows.

**Common AI failure:** Assuming every child table is one-to-one.

**K:** K4 · **Prerequisites:** K15-03 · **Related:** K16-03,K17-02 · **Sources:** [SRC-097], [SRC-107] · B · v0.6

## K15-05 · Business identity

**Definition:** Criteria for recognizing the same business object.

**Mechanism:** Stable IDs and namespaced mappings preserve identity.

**Analogy:** Distinguishing bank account numbers from customers.

**Boundary:** Email, names and SKUs may change or be reused.

**Economics:** Avoids identity migration and duplicate-record costs.

**Risk:** Account merging breaks history.

**Verification:** Check namespace, uniqueness and historical references.

**Common AI failure:** Treating unique technical IDs as business uniqueness.

**K:** K4 · **Prerequisites:** K15-01 · **Related:** K16-02,K16-04 · **Sources:** [SRC-097], [SRC-109] · B · v0.6

## K16-01 · Table

**Definition:** A structure of rows and columns representing facts at a defined grain.

**Mechanism:** Schema defines field types and constraints.

**Analogy:** A category of ledger records.

**Boundary:** SQL tables can contain duplicates and NULL.

**Economics:** Sound structure reduces anomalies and maintenance.

**Risk:** Mixed grain.

**Verification:** Review grain, keys and meanings.

**Common AI failure:** Equating a table with a business domain.

**K:** K3 · **Prerequisites:** K15-01 · **Related:** K16-02,K15-04 · **Sources:** [SRC-097], [SRC-109] · B · v0.6

## K16-02 · Primary key

**Definition:** The chosen candidate key for uniquely identifying rows.

**Mechanism:** Database protects identity using a unique non-null key.

**Analogy:** Voucher number.

**Boundary:** SQLite has legacy exceptions; surrogate keys do not enforce business deduplication.

**Economics:** Reduces reference and identity migration costs.

**Risk:** Business duplicates with different IDs.

**Verification:** Test duplicate and missing keys.

**Common AI failure:** Declaring deduplication solved by auto-increment IDs.

**K:** K3 · **Prerequisites:** K15-05 · **Related:** K16-03,K16-04 · **Sources:** [SRC-097], [SRC-099] · B · v0.6

## K16-03 · Foreign key

**Definition:** A constraint requiring a reference to match a target key.

**Mechanism:** Engine checks references and deletion at defined boundaries.

**Analogy:** Voucher references a valid account.

**Boundary:** Does not span independent servers or confer authorization.

**Economics:** Reduces orphan records and repairs.

**Risk:** Cascading deletes or invalid tenant pairs.

**Verification:** Test orphans, combinations and delete actions.

**Common AI failure:** Treating a foreign key as authorization.

**K:** K3 · **Prerequisites:** K16-02 · **Related:** K16-04,K15-03 · **Sources:** [SRC-097], [SRC-098], [SRC-100] · B · v0.6

## K16-04 · Constraint

**Definition:** A database-enforced condition on valid data.

**Mechanism:** NOT NULL, UNIQUE, CHECK and foreign keys protect different conditions.

**Analogy:** Internal controls.

**Boundary:** Cannot assume per-row checks enforce financial invariants.

**Economics:** Rejecting bad writes reduces incident costs.

**Risk:** NULL passing CHECK or undeployed migrations.

**Verification:** Inspect deployed schema and run negative tests.

**Common AI failure:** Reviewing DDL text alone.

**K:** K3 · **Prerequisites:** K16-01 · **Related:** K16-02,K16-03 · **Sources:** [SRC-097], [SRC-104] · B · v0.6

## K16-05 · Normalization

**Definition:** Organizing relations according to functional dependencies.

**Mechanism:** Separate unnecessarily repeated facts and dependencies.

**Analogy:** Departments maintain authoritative records.

**Boundary:** Historical snapshots are distinct facts; read optimization may add deliberate redundancy.

**Economics:** Reduces update anomalies but may add join cost.

**Risk:** Blind removal of duplicates destroys history.

**Verification:** Identify keys and dependencies; verify lossless decomposition.

**Common AI failure:** Claiming 3NF from column counts.

**K:** K3 · **Prerequisites:** K16-02 · **Related:** K15-02,K17-02 · **Sources:** [SRC-109] · B · v0.6

## K16-06 · Index

**Definition:** An auxiliary structure supporting particular access paths.

**Mechanism:** Index keys locate candidates and require maintenance.

**Analogy:** A book index.

**Boundary:** Optimizer may still choose a scan.

**Economics:** Trades storage and write cost for read efficiency.

**Risk:** Excessive indexes and unsuitable plans.

**Verification:** Check workload, query plan and write impact.

**Common AI failure:** Indexing every column and claiming optimization.

**K:** K3 · **Prerequisites:** K13-01 · **Related:** K17-01,K16-04 · **Sources:** [SRC-037], [SRC-103] · B · v0.6

## K17-01 · Select and filter

**Definition:** Selecting output fields and filtering qualifying rows.

**Mechanism:** WHERE keeps true conditions; SELECT determines projection.

**Analogy:** Defining a research population and variables.

**Boundary:** Logical steps differ from physical execution.

**Economics:** Accurate filters reduce decision errors.

**Risk:** Missing time, status or tenant predicate.

**Verification:** Check boundaries, missing and cross-tenant samples.

**Common AI failure:** Equating successful execution with correctness.

**K:** K3 · **Prerequisites:** K16-01 · **Related:** K17-05,K17-03 · **Sources:** [SRC-105], [SRC-107] · B · v0.6

## K17-02 · Join

**Definition:** Combining rows from relations under a condition.

**Mechanism:** Multiple matches expand grain; outer joins preserve unmatched rows.

**Analogy:** Combining trade, fulfillment and payment reports.

**Boundary:** A join does not guarantee one row per order.

**Economics:** Incorrect totals affect budgets.

**Risk:** Double-counting order amounts.

**Verification:** Hand-check 2-by-3 combinations and row counts.

**Common AI failure:** Using SUM DISTINCT amounts to remove duplicate orders.

**K:** K3 · **Prerequisites:** K15-04 · **Related:** K17-03,K16-03 · **Sources:** [SRC-105], [SRC-107] · B · v0.6

## K17-03 · Aggregation

**Definition:** Computing summary values over a group of rows.

**Mechanism:** GROUP BY defines groups; functions define calculation and denominator.

**Analogy:** Financial summaries and marketing statistics.

**Boundary:** Do not sum currencies or incompatible grains indiscriminately.

**Economics:** Reduces misreporting and attribution errors.

**Risk:** Duplicate counting and denominator bias.

**Verification:** Hand-calculate independent samples and reconcile.

**Common AI failure:** Treating gross amounts as revenue.

**K:** K3 · **Prerequisites:** K17-01 · **Related:** K17-02,K17-05 · **Sources:** [SRC-106], [SRC-107] · B · v0.6

## K17-04 · Update and delete

**Definition:** Operations that modify or remove existing data.

**Mechanism:** Predicates set scope; constraints and transactions affect outcomes.

**Analogy:** Ledger correction or reversal.

**Boundary:** Direct SQL may bypass business workflows.

**Economics:** Incorrect writes can incur major recovery costs.

**Risk:** Mass updates and cascading loss.

**Verification:** Isolated rehearsal, affected rows, recovery and approval.

**Common AI failure:** Executing on production without verification.

**K:** K3 · **Prerequisites:** K16-04 · **Related:** K17-01,K16-03 · **Sources:** [SRC-097], [SRC-104] · B · v0.6

## K17-05 · NULL

**Definition:** A marker for the absence of a known SQL value.

**Mechanism:** Comparisons may yield UNKNOWN; aggregates often ignore NULL.

**Analogy:** An unanswered survey item.

**Boundary:** Not equivalent to zero, false or empty string.

**Economics:** Explicit missingness reduces denominator and settlement errors.

**Risk:** Unknown refunds replaced by zero.

**Verification:** Compare IS NULL, ordinary comparisons and COUNT variants.

**Common AI failure:** Indiscriminately hiding missing values with COALESCE.

**K:** K3 · **Prerequisites:** K15-02 · **Related:** K16-04,K17-03 · **Sources:** [SRC-105], [SRC-106] · B · v0.6

## K17-06 · Parameterized query

**Definition:** A query that supplies SQL templates and input values separately.

**Mechanism:** Bound values remain data rather than concatenated syntax.

**Analogy:** Separating a contract form from entered values.

**Boundary:** Does not replace authorization; identifiers usually need another mechanism.

**Economics:** Reduces injection and incident risk.

**Risk:** Concatenation of untrusted input.

**Verification:** Inspect bindings, allowlists and trusted identity.

**Common AI failure:** Treating binding as automatic authorization.

**K:** K3 · **Prerequisites:** K17-01 · **Related:** K16-04,K17-04 · **Sources:** [SRC-092], [SRC-105] · B · v0.6

## K18-01 · B-tree

**Definition:** A balanced multiway tree of ordered keys.

**Mechanism:** Descend through key ranges to locate leaves.

**Analogy:** A hierarchical directory and ledger index.

**Boundary:** Page layout and access costs differ by engine.

**Economics:** Reduces selective read cost while adding write maintenance.

**Risk:** Wide indexes or unsuitable ordering.

**Verification:** Compare real plans, results and write workload.

**Common AI failure:** Equating tree height with disk reads.

**K:** K3 · **Prerequisites:** K16-06 · **Related:** K18-02,K13-01 · **Sources:** [SRC-037], [SRC-110] · B · v0.7

## K18-02 · Query plan

**Definition:** An operation tree describing query execution.

**Mechanism:** The optimizer selects scans, joins and sorts using statistics and cost.

**Analogy:** A production workflow and estimated effort.

**Boundary:** Estimated cost is not milliseconds; ANALYZE may execute the statement.

**Economics:** Identifies bottlenecks and avoids wasted optimization.

**Risk:** Skewed statistics, wrong grain and parameter skew.

**Verification:** Compare estimated and actual rows, loops, latency and output.

**Common AI failure:** Reporting estimated cost reduction alone.

**K:** K3 · **Prerequisites:** K17-01,K16-06 · **Related:** K18-01,K17-02 · **Sources:** [SRC-040], [SRC-111] · B · v0.7

## K18-03 · Lock

**Definition:** A concurrency control mechanism coordinating resource conflicts.

**Mechanism:** Incompatible access waits, fails or is resolved by protocol.

**Analogy:** Controlled use of a shared warehouse.

**Boundary:** Lock granularity and compatibility vary by engine.

**Economics:** Protects correctness at the cost of waits and throughput.

**Risk:** Long transactions, lock queues and deadlocks.

**Verification:** Measure hold and wait times; reproduce contention.

**Common AI failure:** Treating every lock as a defect.

**K:** K3 · **Prerequisites:** K16-04 · **Related:** K18-05,K18-04 · **Sources:** [SRC-112], [SRC-113] · B · v0.7

## K18-04 · Write-ahead log

**Definition:** Logging required changes durably before corresponding data pages under a protocol.

**Mechanism:** Recovery uses logs and checkpoints to reconstruct consistent state.

**Analogy:** Record traceable vouchers before updating a ledger.

**Boundary:** Format, commit and flush guarantees depend on configuration.

**Economics:** Trades logging cost for crash recovery.

**Risk:** Missing log segments or weakened durability.

**Verification:** Inspect durability settings, log continuity and restore drills.

**Common AI failure:** Equating application logs with WAL.

**K:** K3 · **Prerequisites:** K16-01 · **Related:** K18-05,K19-03 · **Sources:** [SRC-113], [SRC-114], [SRC-115] · B · v0.7

## K18-05 · MVCC

**Definition:** A mechanism coordinating transactional reads through versions and visibility rules.

**Mechanism:** Read visible versions; writes and reclamation still require coordination.

**Analogy:** Confirmed ledgers at different accounting cutoffs.

**Boundary:** Does not automatically prevent arbitrary business races.

**Economics:** Improves some read/write concurrency while adding version maintenance.

**Risk:** Long transactions, version buildup and broken invariants.

**Verification:** Test visibility and writer conflicts with two connections.

**Common AI failure:** Describing MVCC as entirely lock-free.

**K:** K3 · **Prerequisites:** K18-03 · **Related:** K18-04,K16-04 · **Sources:** [SRC-112], [SRC-113] · B · v0.7

## K19-01 · Data migration

**Definition:** Moving or transforming data into a new structure or system.

**Mechanism:** Stage expansion, backfill, cutover, contraction and reconciliation.

**Analogy:** Changing an enterprise accounting system.

**Boundary:** Application rollback does not restore changed data automatically.

**Economics:** Reduces transition risk but adds compatibility maintenance.

**Risk:** Backfill overwrites live changes or destroys history.

**Verification:** Verify contracts, keys, amounts, exceptions and recovery.

**Common AI failure:** Using row count alone as migration proof.

**K:** K4 · **Prerequisites:** K15-01,K16-04 · **Related:** K19-06,K19-03 · **Sources:** [SRC-002], [SRC-116] · B · v0.7

## K19-02 · Backup

**Definition:** Independent copies or materials from which data can be recovered.

**Mechanism:** Create, protect, retain and validate recovery material.

**Analogy:** Accounting vouchers stored independently.

**Boundary:** Replication may propagate deletions; file existence does not prove recoverability.

**Economics:** Reduces potential loss while adding storage and rehearsal cost.

**Risk:** Shared failure domain, missing keys or logs.

**Verification:** Restore independently and reconcile business invariants.

**Common AI failure:** Treating scheduled execution as recoverability.

**K:** K4 · **Prerequisites:** K18-04 · **Related:** K19-03,K19-05 · **Sources:** [SRC-015], [SRC-115], [SRC-116] · B · v0.7

## K19-03 · Restore

**Definition:** Reconstructing usable and correct business state from backups and other evidence.

**Mechanism:** Choose a recovery point, restore dependencies, verify and reconcile externally.

**Analogy:** Rebuilding ledgers and outstanding business after disaster.

**Boundary:** Startup is not business recovery; external effects do not automatically reverse.

**Economics:** Determines actual loss window and downtime cost.

**Risk:** Unusable backup or duplicate replay of external transactions.

**Verification:** Drill in isolation and measure recovery point and elapsed time.

**Common AI failure:** Presenting an RTO target as measured recovery time.

**K:** K4 · **Prerequisites:** K19-02 · **Related:** K18-04,K19-04 · **Sources:** [SRC-015], [SRC-115], [SRC-116] · B · v0.7

## K19-04 · Data lineage

**Definition:** Traceable relationships among data sources, transformations and consumers.

**Mechanism:** Record versions, provenance, definitions, freshness cutoff and owners.

**Analogy:** Tracing financial statements back to vouchers.

**Boundary:** Lineage alone does not prove accuracy.

**Economics:** Reduces reporting disputes and change-impact investigation cost.

**Risk:** Incorrect metrics propagate downstream.

**Verification:** Trace to authority and recalculate independently.

**Common AI failure:** Claiming complete lineage from a system diagram alone.

**K:** K4 · **Prerequisites:** K15-02,K17-03 · **Related:** K19-01,K20-05 · **Sources:** [SRC-002], [SRC-123] · B · v0.7

## K19-05 · Retention and deletion

**Definition:** Policies and mechanisms governing storage, archiving and disposal.

**Mechanism:** Act by purpose, classification, obligations and time, including derivatives.

**Analogy:** An enterprise records-retention policy.

**Boundary:** Legal duties require qualified review; anonymization exceeds removing names.

**Economics:** Reduces long-term liability and storage while preserving required evidence.

**Risk:** Residual copies, erroneous deletion and reintroduction after restore.

**Verification:** Review inventory, propagation and post-restore controls.

**Common AI failure:** Assuming primary deletion removes all copies.

**K:** K4 · **Prerequisites:** K19-04 · **Related:** K19-02,K20-03 · **Sources:** [SRC-002] · B · v0.7

## K19-06 · Schema compatibility

**Definition:** Correct interoperability of old and new schemas and consumers during evolution.

**Mechanism:** Define version combinations and read/write semantics; migrate incrementally.

**Analogy:** Transition between old and new contract terms.

**Boundary:** Parseability does not establish semantic compatibility.

**Economics:** Preserves fallback options while adding temporary dual-version costs.

**Risk:** Old clients misinterpret new currencies.

**Verification:** Build and test a mixed-version compatibility matrix.

**Common AI failure:** Testing only the newest application and database.

**K:** K4 · **Prerequisites:** K16-01,K19-01 · **Related:** K19-03,K16-04 · **Sources:** [SRC-002], [SRC-116] · B · v0.7

## K20-01 · Key-value store

**Definition:** A data store accessed primarily through keys.

**Mechanism:** Locate values or structures through keys.

**Analogy:** Retrieving a file by customer identifier.

**Boundary:** Persistence may be configurable; key-value does not mean cache.

**Economics:** Efficient key access with independent operational cost.

**Risk:** Evicting required state or mixing tenant keys.

**Verification:** Verify namespaces, durability, capacity and failure behavior.

**Common AI failure:** Treating all Redis data as disposable.

**K:** K3 · **Prerequisites:** K13-01 · **Related:** K20-06,K20-02 · **Sources:** [SRC-117], [SRC-119] · B · v0.7

## K20-02 · Document database

**Definition:** A store organizing data into documents and nested fields.

**Mechanism:** Embed or reference documents according to aggregate boundaries.

**Analogy:** A product dossier with attachments.

**Boundary:** Flexible schemas still have consumer contracts.

**Economics:** Reduces some read-composition costs but may increase update costs.

**Risk:** Duplicate facts, unbounded arrays and schema drift.

**Verification:** Check update ownership, document size and compatibility.

**Common AI failure:** Interpreting NoSQL as no need for modeling.

**K:** K3 · **Prerequisites:** K15-01,K16-01 · **Related:** K19-06,K20-01 · **Sources:** [SRC-120] · B · v0.7

## K20-03 · Search index

**Definition:** An auxiliary index and view supporting text or attribute retrieval.

**Mechanism:** Map terms to candidates, refresh, filter and rank.

**Analogy:** A keyword index for a product catalog.

**Boundary:** Search results do not prove authoritative state; updates may lag.

**Economics:** Improves discovery while adding synchronization and rebuild costs.

**Risk:** Withdrawn products remain searchable or filters are missing.

**Verification:** Compare source records, refresh and authorization; rehearse rebuild.

**Common AI failure:** Equating successful indexing with immediate visibility.

**K:** K3 · **Prerequisites:** K16-06 · **Related:** K20-04,K19-04 · **Sources:** [SRC-121] · B · v0.7

## K20-04 · Vector database

**Definition:** A data system or index supporting vector similarity retrieval.

**Mechanism:** Embeddings and distances define candidates; exact or approximate search retrieves them.

**Analogy:** Finding similar products across multiple attributes.

**Boundary:** Neighbor recall is not business relevance or truth.

**Economics:** Trades compute, storage and recall for retrieval performance.

**Risk:** Model drift, cross-tenant results or missed neighbors.

**Verification:** Compare exact top-k, human relevance, permissions and latency.

**Common AI failure:** Treating vector similarity as factual probability.

**K:** K3 · **Prerequisites:** K13-01,K20-03 · **Related:** K20-05,K20-06 · **Sources:** [SRC-122] · B · v0.7

## K20-05 · Data warehouse

**Definition:** A storage and management system for integrated analytical workloads.

**Mechanism:** Extract, transform, load and scan partitions or columns.

**Analogy:** An integrated management ledger.

**Boundary:** Analytical cutoffs differ from live transactional authority.

**Economics:** Isolates analysis and reduces scans but adds synchronization cost.

**Risk:** Metric drift, data lag and duplicate events.

**Verification:** Check lineage, definition versions, cutoffs and cost.

**Common AI failure:** Treating warehouse figures as live balances.

**K:** K3 · **Prerequisites:** K17-03,K19-04 · **Related:** K20-03,K20-04 · **Sources:** [SRC-123] · B · v0.7

## K20-06 · Cache

**Definition:** A mechanism reusing results to reduce repeated access or computation.

**Mechanism:** Return hits, fetch and fill misses, invalidate changes.

**Analogy:** Keeping frequently used records on a desk.

**Boundary:** TTL does not guarantee a staleness bound; critical transactions require validation.

**Economics:** Saves authoritative reads while adding coordination and capacity risks.

**Risk:** Stale fills, stampedes and unauthorized disclosure.

**Verification:** Test expiration, reordering, revocation and source failure.

**Common AI failure:** Reporting hit rate without checking correctness.

**K:** K3 · **Prerequisites:** K20-01 · **Related:** K20-03,K18-02 · **Sources:** [SRC-118], [SRC-119] · B · v0.7

## K21-01 · State machine

**Definition:** A model of behavior using states and legal transitions.

**Mechanism:** Events and guards determine the next state and action.

**Analogy:** Stages and rules in approval workflows.

**Boundary:** A diagram does not prove implementation; external outcomes may be unknown.

**Economics:** Reduces policy duplication and omissions.

**Risk:** Bypass writes and conflated states.

**Verification:** Inventory writers and test the transition matrix.

**Common AI failure:** Substituting UI labels for a state model.

**K:** K4 · **Prerequisites:** K02-04 · **Related:** K21-02,K21-03,K21-04 · **Sources:** [SRC-124] · B · v0.8

## K21-02 · Event

**Definition:** An observed business or technical occurrence.

**Mechanism:** Enters transition rules with trusted identity, payload, time and correlation.

**Analogy:** Arrival of a business document.

**Boundary:** Commands differ from events; notification authenticity needs verification.

**Economics:** Supports recovery and audit.

**Risk:** Duplicates, lateness and conflicting payloads.

**Verification:** Verify source, event ID, content and provider object; count repeated notifications for one capture once, preserve distinct captures.

**Common AI failure:** Equating receipt of a callback with transaction completion.

**K:** K4 · **Prerequisites:** K21-01 · **Related:** K21-03,K15-05 · **Sources:** [SRC-124] · B · v0.60

## K21-03 · Transition

**Definition:** An allowed change from one state to another.

**Mechanism:** An event and guard produce a new state and prescribed action.

**Analogy:** A policy approval changes eligibility.

**Boundary:** An action's success is not guaranteed by a label.

**Economics:** Clarifies workflow responsibility and exceptions.

**Risk:** Illegal jumps and missing effects.

**Verification:** Inspect before/after states, versions and external evidence.

**Common AI failure:** Testing only happy paths.

**K:** K4 · **Prerequisites:** K21-01 · **Related:** K21-02,K21-04 · **Sources:** [SRC-124] · B · v0.8

## K21-04 · Guard

**Definition:** A precondition permitting a transition.

**Mechanism:** Evaluate actor, resource, state, amount or version.

**Analogy:** Approval authority and budget limits.

**Boundary:** A separate check may become stale under concurrency.

**Economics:** Prevents invalid actions while adding validation cost.

**Risk:** Race between checking and writing.

**Verification:** Verify server rejection and conditional updates.

**Common AI failure:** Disabling only a frontend button.

**K:** K4 · **Prerequisites:** K21-01 · **Related:** K24-01,K24-02 · **Sources:** [SRC-124], [SRC-126] · B · v0.8

## K21-05 · Terminal state

**Definition:** A state ending ordinary transitions in a particular machine.

**Mechanism:** Ends the workflow or starts another as specified.

**Analogy:** Contract completion distinct from dispute resolution.

**Boundary:** Late external facts cannot be ignored.

**Economics:** Limits invalid processing and duplication.

**Risk:** Lost late payments or unauthorized recovery.

**Verification:** Test late events after completion and audit.

**Common AI failure:** Interpreting terminality as never receiving events.

**K:** K4 · **Prerequisites:** K21-01 · **Related:** K21-02,K22-01 · **Sources:** [SRC-124] · B · v0.8

## K22-01 · Invariant

**Definition:** A property preserved within specified states and boundaries.

**Mechanism:** Legal initial state and transitions preserve the property.

**Analogy:** Financial control constraints.

**Boundary:** Finite tests cannot establish all paths; define time boundary.

**Economics:** Reduces systemic business errors.

**Risk:** Locally valid actions violate a global rule.

**Verification:** Check equations, all mutation paths and counterexamples.

**Common AI failure:** Treating passing tests as a general proof.

**K:** K4 · **Prerequisites:** K21-03 · **Related:** K22-02,K24-06 · **Sources:** [SRC-125], [SRC-010] · B · v0.8

## K22-02 · Money conservation

**Definition:** A balance relationship among monetary components within a specified scope.

**Mechanism:** Track confirmed, reserved and available amounts by currency and identity.

**Analogy:** Budget conservation and ledger balance.

**Boundary:** Capacity is not a cash ledger; reconcile external facts.

**Economics:** Prevents excess refunds and allocation differences.

**Risk:** Duplicate deductions and mixed currencies.

**Verification:** Check amounts, recipients, currency and independent records.

**Common AI failure:** Checking only per-request caps.

**K:** K4 · **Prerequisites:** K22-01 · **Related:** K22-03,K23-01 · **Sources:** [SRC-125], [SRC-010] · B · v0.8

## K22-03 · Integer minor units

**Definition:** Represent money as integer units of defined precision.

**Mechanism:** Compute exact integers with currency; use higher precision when needed.

**Analogy:** Recording a USD payment in cents.

**Boundary:** Currency precision differs; overflow and tax rates matter.

**Economics:** Reduces floating-point representation errors.

**Risk:** Precision confusion and overflow.

**Verification:** Test currencies, limits and rounding.

**Common AI failure:** Assuming every currency has two decimals.

**K:** K4 · **Prerequisites:** K22-02 · **Related:** K22-04,K15-02 · **Sources:** [SRC-002] · B · v0.8

## K22-04 · Rounding

**Definition:** Map a value to a representable precision under a defined rule.

**Mechanism:** Define stage, mode and remainder allocation.

**Analogy:** Accounting allocation residuals.

**Boundary:** Tax and contract rules may differ.

**Economics:** Reduces unexplained residuals and rework.

**Risk:** Per-line rounding differs from aggregate.

**Verification:** Check allocation totals, determinism and snapshots.

**Common AI failure:** Masking allocation errors with approximate equality.

**K:** K4 · **Prerequisites:** K22-03 · **Related:** K22-02,K22-06 · **Sources:** [SRC-002] · B · v0.8

## K22-05 · Time semantics

**Definition:** Specify meanings of event, processing, recording and business dates.

**Mechanism:** Apply time sources, time zones, cutoffs and boundary conditions.

**Analogy:** Accounting periods and late entries.

**Boundary:** Calendar days are not always 24 hours.

**Economics:** Reduces deadline disputes and metric bias.

**Risk:** Time zones, late events and inclusivity.

**Verification:** Test day boundaries, DST, lateness and policy version.

**Common AI failure:** Substituting server date for business date.

**K:** K4 · **Prerequisites:** K21-02 · **Related:** K22-06,K15-02 · **Sources:** [SRC-002] · B · v0.8

## K22-06 · Snapshot

**Definition:** A retained data copy or version relevant to a business point in time.

**Mechanism:** Retain prices, allocations and policy version for history.

**Analogy:** Original transaction document.

**Boundary:** Distinct from isolation snapshots; traceable adjustments remain possible.

**Economics:** Reduces historical recomputation and disputes.

**Risk:** Replacing sale facts with current catalog price.

**Verification:** Verify historic order and partial refund after repricing.

**Common AI failure:** Treating corrections as silent overwrites.

**K:** K4 · **Prerequisites:** K15-02 · **Related:** K22-04,K22-05 · **Sources:** [SRC-002] · B · v0.8

## K23-01 · Transaction

**Definition:** A set of database-managed operations with explicit commit or abort boundaries.

**Mechanism:** The transaction manager coordinates reads and writes through isolation and recovery mechanisms; commit makes the transaction effective.

**Analogy:** Post both sides of an accounting entry to a ledger.

**Boundary:** Payment providers, email and other databases outside the transaction boundary do not automatically participate.

**Economics:** Reduce manual repairs from partial writes, but long transactions consume resources.

**Risk:** Assume an external side effect can roll back because its call is inside a database transaction.

**Verification:** Mark actual connections and commit points; inject failures and read both internal and external ledgers.

**Common AI failure:** Describe a multi-service workflow as inherently one atomic transaction.

**K:** K4 · **Prerequisites:** K02-04 · **Related:** K23-02,K23-06,K26-01 · **Sources:** [SRC-010], [SRC-002] · B · v0.51

## K23-02 · Atomicity

**Definition:** The property that a transaction's write effects commit or abort as a unit.

**Mechanism:** The engine uses logging, versioning or other recovery mechanisms to prevent partial uncommitted effects becoming final state.

**Analogy:** Group an order debit and internal accounting entries in the same ledger.

**Boundary:** Atomicity does not guarantee correct amounts, exactly-once requests or cross-system consistency.

**Economics:** Reduce partial internal states and repair work.

**Risk:** Treat two separate commits as one indivisible step.

**Verification:** Inject an exception between writes and inspect final state from a separate connection.

**Common AI failure:** Check only that an exception was caught, not actual persisted state.

**K:** K4 · **Prerequisites:** K23-01 · **Related:** K23-03,K23-06 · **Sources:** [SRC-010] · B · v0.51

## K23-03 · Consistency

**Definition:** The requirement to preserve defined data constraints and business invariants across a transaction.

**Mechanism:** The database enforces declared constraints; the application must correctly implement rules not expressed there with suitable isolation.

**Analogy:** A balanced ledger still needs vouchers corresponding to real business.

**Boundary:** ACID consistency differs from distributed replica consistency; a wrong rule can be executed completely.

**Economics:** Reduce invalid states and later reconciliation and repair.

**Risk:** Check row counts or nullability while ignoring money conservation and ownership.

**Verification:** List invariants; check invalid writes, concurrent interleavings and valid boundaries.

**Common AI failure:** Equate transaction success with correctness of every business rule.

**K:** K4 · **Prerequisites:** K23-01 · **Related:** K23-04,K16-01,K22-01 · **Sources:** [SRC-010], [SRC-002] · B · v0.51

## K23-04 · Isolation

**Definition:** The property controlling visibility and permitted outcomes among concurrent transactions.

**Mechanism:** Isolation levels, locks and multiversion concurrency control govern interleavings; guarantees depend on the engine.

**Analogy:** Multiple buyers contend for one inventory allocation.

**Boundary:** Snapshot reads are not necessarily serializable; atomic updates do not cover every multi-row invariant.

**Economics:** Trade throughput, waiting, retries and error risk.

**Risk:** Two transactions make individually valid decisions from stale data that are jointly invalid.

**Verification:** Force interleavings using two connections on the target engine and isolation level; check invariants.

**Common AI failure:** Infer concurrency safety from single-threaded tests.

**K:** K4 · **Prerequisites:** K23-01,K23-03 · **Related:** K18-01,K24-01 · **Sources:** [SRC-010], [SRC-002] · B · v0.51

## K23-05 · Durability

**Definition:** The property that committed results are recoverable under a specified failure model and persistence configuration.

**Mechanism:** Commit acknowledgment depends on log persistence, synchronization configuration and recovery.

**Analogy:** A signed receipt must remain retrievable after device failure.

**Boundary:** It does not protect against every media loss, regional disaster or deletion; backup and disaster recovery need separate verification.

**Economics:** Stronger acknowledgment paths may increase latency and storage cost while reducing certain data-loss risks.

**Risk:** Treat an in-process write or asynchronous replica as guaranteed recoverability.

**Verification:** Inspect target-engine synchronization settings, failure model and individual recovered results.

**Common AI failure:** Treat replication, backup and verified recovery as synonyms.

**K:** K4 · **Prerequisites:** K23-01 · **Related:** K19-01,K52-01 · **Sources:** [SRC-010], [SRC-015] · B · v0.51

## K23-06 · Rollback

**Definition:** Abort an uncommitted transaction and undo its uncommitted effects within that boundary.

**Mechanism:** The transaction manager undoes or hides uncommitted versions; savepoints and error semantics vary by engine.

**Analogy:** Cancel a group of internal vouchers before posting.

**Boundary:** Committed business effects usually need a new corrective operation; local rollback cannot undo a provider refund.

**Economics:** Reduce local repair costs, while compensation and reconciliation still require resources.

**Risk:** Roll back local records after a lost response and retry an external operation with a new key.

**Verification:** Run L23-01 and compare final records of local rollback and simulated external refund.

**Common AI failure:** Equate exception handling with end-to-end recovery.

**K:** K4 · **Prerequisites:** K23-01,K23-02 · **Related:** K26-01,K23-05 · **Sources:** [SRC-010], [SRC-002] · B · v0.51

## K24-01 · Race condition

**Definition:** An outcome depends on timing, with some interleavings causing errors.

**Mechanism:** Intervening work invalidates a checked assumption.

**Analogy:** Purchasers sharing one budget.

**Boundary:** Concurrency need not be parallel.

**Economics:** Overselling, excess refunds and repair costs.

**Risk:** Single-request tests conceal errors.

**Verification:** Force interleavings and verify final business facts.

**Common AI failure:** Treating error-free load tests as safety proof.

**K:** K4 · **Prerequisites:** K21-04 · **Related:** K24-02,K24-06 · **Sources:** [SRC-126], [SRC-127] · B · v0.8

## K24-02 · Atomic operation

**Definition:** An operation indivisible within a specified observation boundary.

**Mechanism:** Check and write within an engine's guarantee.

**Analogy:** Atomic budget reservation.

**Boundary:** One statement does not protect the external workflow.

**Economics:** Reduces races but may create hotspots.

**Risk:** Ignoring zero affected rows or external effects.

**Verification:** Check statement, transaction scope and row count.

**Common AI failure:** Equating atomic updates with end-to-end atomicity.

**K:** K4 · **Prerequisites:** K23-01 · **Related:** K24-01,K24-04 · **Sources:** [SRC-126], [SRC-127] · B · v0.8

## K24-03 · Deadlock

**Definition:** A wait cycle that prevents participants from finishing independently.

**Mechanism:** Transactions hold resources and wait for others to release theirs.

**Analogy:** Two departments hold each other's required resources.

**Boundary:** Timeout differs from deadlock; rollback scope depends on engine.

**Economics:** Adds wait, rollback and retry cost.

**Risk:** Continuing with a failed transaction.

**Verification:** Inspect wait graph, errors and full retry path.

**Common AI failure:** Assuming every exception rolls back only the last statement.

**K:** K4 · **Prerequisites:** K23-01 · **Related:** K24-05,K24-06 · **Sources:** [SRC-129], [SRC-130] · B · v0.8

## K24-04 · Optimistic concurrency

**Definition:** Concurrency control that performs work before validating conflicts at write or commit.

**Mechanism:** Version predicates or validation reject stale assumptions.

**Analogy:** Reconfirming a quotation before commitment.

**Boundary:** High contention raises retry cost; writers must participate.

**Economics:** Reduces waiting at low contention.

**Risk:** Version bypass and unbounded retries.

**Verification:** Force stale versions and verify rejection.

**Common AI failure:** Retrying without re-evaluating business rules.

**K:** K4 · **Prerequisites:** K24-01 · **Related:** K24-02,K24-05 · **Sources:** [SRC-126], [SRC-127] · B · v0.8

## K24-05 · Pessimistic locking

**Definition:** A strategy acquiring locks before critical access to coordinate conflicts.

**Mechanism:** Incompatible participants wait, fail or receive permission by rule.

**Analogy:** Exclusive access to approval capacity.

**Boundary:** Scope and isolation depend on engine; local locks do not span instances.

**Economics:** Reduces conflict recomputation but adds waiting.

**Risk:** Deadlocks, long transactions and hotspots.

**Verification:** Check locked resources, duration and all writers.

**Common AI failure:** Assuming any lock guarantees global correctness.

**K:** K4 · **Prerequisites:** K24-01 · **Related:** K24-03,K24-04 · **Sources:** [SRC-127], [SRC-128] · B · v0.8

## K24-06 · Isolation level

**Definition:** A level specifying transaction visibility and permitted concurrent outcomes.

**Mechanism:** Engines control interleaving using versions, locks or conflict detection.

**Analogy:** Consistency rules for overlapping approvals.

**Boundary:** Same-named levels differ; serializable may require retries.

**Economics:** Trades correctness, throughput and conflict cost.

**Risk:** Write skew and relying on default isolation.

**Verification:** Test critical interleavings on the actual engine.

**Common AI failure:** Equating an ACID label with business safety.

**K:** K4 · **Prerequisites:** K23-04 · **Related:** K24-01,K24-05 · **Sources:** [SRC-126], [SRC-128] · B · v0.8

## K25-01 · Network partition

**Definition:** Communication needed between functioning nodes is unavailable.

**Mechanism:** Lost or indefinitely delayed messages hide remote histories.

**Analogy:** Two offices lose communication.

**Boundary:** A timeout proves neither a partition nor remote inactivity.

**Economics:** Bound cross-region promises and incorrect sales.

**Risk:** Split brain and stale state.

**Verification:** Isolate network and observe authoritative writes and rejection.

**Common AI failure:** Marking timeout as failure.

**K:** K3 · **Prerequisites:** K24-02 · **Related:** K25-04,K26-01 · **Sources:** [SRC-041], [SRC-135] · B · v0.9

## K25-02 · Message queue

**Definition:** A mechanism for buffering and delivering work.

**Mechanism:** Durable publish, claim, acknowledgment and redelivery follow a contract.

**Analogy:** Warehouse dispatch queue.

**Boundary:** A queue cannot guarantee exactly-once external effects.

**Economics:** Absorbs bursts but adds waiting and recovery costs.

**Risk:** Loss, repeats, reordering, poison messages.

**Verification:** Crash before acknowledgment; measure oldest work age.

**Common AI failure:** Equating acknowledgment with financial success.

**K:** K3 · **Prerequisites:** K21-02 · **Related:** K26-04,K26-05 · **Sources:** [SRC-137] · B · v0.9

## K25-03 · Eventual consistency

**Definition:** Replicas converge under specified conditions.

**Mechanism:** After writes stop and propagation resumes, merge by version or conflict policy.

**Analogy:** Delayed catalog synchronization.

**Boundary:** No inherent deadline or preservation of every concurrent intent.

**Economics:** Can lower read latency at cost of staleness.

**Risk:** Stale prices and lost updates.

**Verification:** Reorder and disconnect; verify authoritative rebuild.

**Common AI failure:** Assuming convergence within seconds.

**K:** K3 · **Prerequisites:** K22-06 · **Related:** K25-05,K25-06 · **Sources:** [SRC-135] · B · v0.9

## K25-04 · CAP theorem

**Definition:** Linearizable consistency and availability conflict in a specified asynchronous partition model.

**Mechanism:** An isolated node cannot distinguish remote write from no-write histories.

**Analogy:** Disconnected branch cannot know latest approval.

**Boundary:** Does not compute actual SLA, latency or optimal architecture.

**Economics:** Choose failure policy by business error cost.

**Risk:** Making new promises from stale funds.

**Verification:** Draw indistinguishable histories and test policy.

**Common AI failure:** Treating CAP as permanent pick-two.

**K:** K3 · **Prerequisites:** K25-01 · **Related:** K25-06,K22-01 · **Sources:** [SRC-041], [SRC-135] · B · v0.9

## K25-05 · Replication

**Definition:** Maintaining copies of the same logical data.

**Mechanism:** Propagate logs or state under acknowledgment, application and failover rules.

**Analogy:** Synchronized books at multiple warehouses.

**Boundary:** Replication is not backup; failures may be correlated.

**Economics:** Read capacity and resilience cost coordination.

**Risk:** Lag, split brain and propagated deletion.

**Verification:** Measure lag and failover; verify fencing.

**Common AI failure:** Inferring reliability from replica count.

**K:** K3 · **Prerequisites:** K22-06 · **Related:** K25-01,K25-06 · **Sources:** [SRC-136], [SRC-015] · B · v0.9

## K25-06 · Consistency model

**Definition:** A set of guarantees constraining observable operation histories.

**Mechanism:** Linearizability constrains real time; session and eventual guarantees differ.

**Analogy:** Different ledgers' visibility promises.

**Boundary:** Serializability alone does not impose real-time order.

**Economics:** Avoid unnecessary coordination according to risk.

**Risk:** Conflating consistency terms.

**Verification:** Test read-after-completed-write, overlaps and sessions.

**Common AI failure:** Treating isolation level as a cross-system contract.

**K:** K3 · **Prerequisites:** K24-06 · **Related:** K25-03,K25-04 · **Sources:** [SRC-041], [SRC-126], [SRC-135] · B · v0.9

## K26-01 · Idempotency

**Definition:** Repeating one logical operation adds no specified business effect.

**Mechanism:** Durable identity, parameter binding, uniqueness and provider contract bound repeats.

**Analogy:** One voucher must not post twice.

**Boundary:** Distinct intentions need distinct identities; retention can expire.

**Economics:** Reduces duplicate payments and investigation.

**Risk:** New keys, check-then-write races, unauthorized reads.

**Verification:** Simulate lost success, parameter mismatch and concurrency.

**Common AI failure:** Generating a fresh key for each attempt.

**K:** K4 · **Prerequisites:** K22-01,K24-01 · **Related:** K26-05,K26-06 · **Sources:** [SRC-030] · B · v0.9

## K26-02 · Backoff

**Definition:** Bounded delay between retry attempts.

**Mechanism:** Exponential caps and jitter spread load; deadlines bound total budget.

**Analogy:** Staggered queries to a failing supplier.

**Boundary:** Waiting proves no business failure and cannot fix permanent rejection.

**Economics:** Reduces retry storms while adding wait.

**Risk:** Multiplicative retries across layers.

**Verification:** Verify end-to-end call count and maximum delay.

**Common AI failure:** Unbounded retry or key rotation.

**K:** K4 · **Prerequisites:** K25-02 · **Related:** K26-01,K26-06 · **Sources:** [SRC-138], [SRC-030] · B · v0.9

## K26-03 · Compensation

**Definition:** A separate business correction for an effect already produced.

**Mechanism:** Trigger reversal or offset from Saga progress and evidence.

**Analogy:** Accounting reversal or product return.

**Boundary:** History cannot be erased; costs and experience may not recover.

**Economics:** Makes partial failure explainable and recoverable.

**Risk:** Duplicate compensation and irreversible steps.

**Verification:** Fail each step; verify independent identity and audit evidence.

**Common AI failure:** Claiming local rollback reverses external payment.

**K:** K4 · **Prerequisites:** K21-03,K22-01 · **Related:** K26-01,K26-06 · **Sources:** [SRC-137] · B · v0.9

## K26-04 · Transactional outbox

**Definition:** Commit business change and pending event in one local transaction.

**Mechanism:** After commit relay claims and publishes; crash may redeliver.

**Analogy:** Approval and task recorded in one voucher.

**Boundary:** No exactly-once guarantee for consumer or external system.

**Economics:** Reduces dual-write gaps, adds queue operations.

**Risk:** Premature marking, backlog and repeats.

**Verification:** Crash before commit and after send before marking.

**Common AI failure:** Claiming external sends inside a transaction are atomic.

**K:** K4 · **Prerequisites:** K21-02,K24-02 · **Related:** K25-02,K26-05 · **Sources:** [SRC-137] · B · v0.9

## K26-05 · Deduplication

**Definition:** Recognize repeated identity and bound processing effects.

**Mechanism:** Bind inbox event identity to business content and commit with the local effect; independent operation identity protects money.

**Analogy:** Repeated scanning of the same invoice.

**Boundary:** Event identity differs from business-operation identity.

**Economics:** Reduces repeated work and financial discrepancies.

**Risk:** Marking before failed effect, reused ID with changed content, distinct events for one object.

**Verification:** Roll back inbox and replay; distinguish same-ID identical content, changed content and distinct IDs for one object.

**Common AI failure:** Using event ID alone to prevent duplicate posting.

**K:** K4 · **Prerequisites:** K26-01,K26-04 · **Related:** K21-04,K26-06 · **Sources:** [SRC-031], [SRC-137] · B · v0.60

## K26-06 · Reconciliation

**Definition:** Compare independent records and explain discrepancies.

**Mechanism:** Align identity, currency, grain and windows; record differences and corrections.

**Analogy:** Bank reconciliation.

**Boundary:** Equal totals do not prove per-item equality or automatic repair.

**Economics:** Shortens unresolved funds and reduces hidden losses.

**Risk:** Mixing net and gross; overwriting evidence.

**Verification:** Verify original provider objects and settlement entries.

**Common AI failure:** Changing ledger merely to match a report.

**K:** K4 · **Prerequisites:** K22-02,K26-01 · **Related:** K26-03,K26-05 · **Sources:** [SRC-030], [SRC-031] · B · v0.9

## K27-01 · Architecture

**Definition:** Significant system structures, relationships and decisions.

**Mechanism:** Connect business constraints, runtime mechanisms and evolution costs through views.

**Analogy:** Factory layout, process and responsibility plans.

**Boundary:** A target diagram is not evidence of implementation.

**Economics:** Shapes failure exposure, maintenance and migration costs.

**Risk:** Normal-path-only reasoning or fashion-driven choices.

**Verification:** Verify views against deployed artifacts, traces and writes.

**Common AI failure:** Treat container count as architecture quality.

**K:** K4 · **Prerequisites:** K05-01,K12-02 · **Related:** K27-02,K27-04,K27-05 · **Sources:** [SRC-002], [SRC-024] · B · v0.10

## K27-02 · Component

**Definition:** Recognizable unit of responsibility in a specified view.

**Mechanism:** Provides behavior through contracts and limits dependencies.

**Analogy:** Production workstation.

**Boundary:** A logical component need not be a process.

**Economics:** Isolates change and localizes resource bottlenecks.

**Risk:** Nominal components may not own actual rules.

**Verification:** Trace interfaces, artifacts and execution paths.

**Common AI failure:** Turn every class into a microservice.

**K:** K4 · **Prerequisites:** K12-02,K05-03 · **Related:** K27-01,K27-03 · **Sources:** [SRC-002], [SRC-024] · B · v0.10

## K27-03 · Responsibility

**Definition:** Behavior a component provides and rules it protects.

**Mechanism:** Assign domain authority, contracts and failure handling.

**Analogy:** Job responsibility.

**Boundary:** One person may own several components.

**Economics:** Reduces duplicated policy and coordination cost.

**Risk:** Multiple writers bypass authority.

**Verification:** List mutation entry points and failure branches.

**Common AI failure:** Infer authority from class names.

**K:** K4 · **Prerequisites:** K12-02,K21-04 · **Related:** K27-02,K29-05 · **Sources:** [SRC-002], [SRC-009] · B · v0.10

## K27-04 · Boundary

**Definition:** A division defining allowed crossings, contracts and authority.

**Mechanism:** Enforce through interfaces, dependency constraints, permissions and tests.

**Analogy:** Warehouse access control.

**Boundary:** Network location does not establish trust.

**Economics:** Isolates risk while adding interface cost.

**Risk:** Shared writes bypass module boundaries.

**Verification:** Inspect actual dependencies and negative authorization tests.

**Common AI failure:** Confuse network separation with data ownership.

**K:** K4 · **Prerequisites:** K05-03,K12-02 · **Related:** K27-03,K29-03 · **Sources:** [SRC-009], [SRC-002] · B · v0.10

## K27-05 · ADR

**Definition:** Record context, choice, consequences and review triggers.

**Mechanism:** Preserve history and link superseding records.

**Analogy:** Investment committee decision.

**Boundary:** Documentation proves neither implementation nor future optimality.

**Economics:** Reduces repeated debates and mistaken migrations.

**Risk:** Erase original assumptions after the fact.

**Verification:** Check alternatives, evidence, rollback and triggers.

**Common AI failure:** Generate an ADR with only a technology choice.

**K:** K4 · **Prerequisites:** K27-01,K27-04 · **Related:** K28-06,K29-03 · **Sources:** [SRC-002], [SRC-141] · B · v0.10

## K28-01 · Coupling

**Definition:** The degree and form of one component's dependence on another's implementation, behavior or changes.

**Mechanism:** Trace components that must change together through interfaces, shared data, timing and deployment constraints.

**Analogy:** Several departments depend on one freely editable price sheet.

**Boundary:** Dependencies do not imply failure; business invariants require some explicit coupling.

**Economics:** Reducing unnecessary coordinated changes lowers coordination and regression cost.

**Risk:** Treat repository, process or service count as proof of low coupling.

**Verification:** Change a real rule and count boundaries requiring edits, tests and coordinated release.

**Common AI failure:** Propose separate services while retaining shared cross-service writes.

**K:** K4 · **Prerequisites:** K05-03 · **Related:** K28-02,K28-06 · **Sources:** [SRC-009], [SRC-002] · B · v0.51

## K28-02 · Cohesion

**Definition:** The extent to which responsibilities within a component serve a coherent purpose or reason to change.

**Mechanism:** Group related behavior by business rules, data ownership and shared evolution needs.

**Analogy:** Place refund eligibility, amount and state rules under one clear responsibility domain.

**Boundary:** High cohesion does not mean one file or class; cross-domain transactions still require cooperation.

**Economics:** Reduce rule discovery, duplicated implementation and ownership coordination costs.

**Risk:** Split mechanically by technical layer or file size, scattering one business rule.

**Verification:** Trace write sites, tests and co-change history for one business policy.

**Common AI failure:** Merge similarly named functions despite distinct business semantics.

**K:** K4 · **Prerequisites:** K28-01 · **Related:** K05-01,K28-04 · **Sources:** [SRC-009], [SRC-002] · B · v0.51

## K28-03 · Dependency direction

**Definition:** A directed relationship in which a component depends on another's contract, implementation, data or runtime service.

**Mechanism:** Label edge types and directions; distinguish source dependencies, runtime calls and data writes.

**Analogy:** A business unit uses a carrier through a published quotation contract.

**Boundary:** Call direction need not equal source dependency direction; runtime failures can still propagate.

**Economics:** Explicit dependencies reduce change propagation and improve substitutability in tests.

**Risk:** Hidden dependency cycles cause wide releases after local edits.

**Verification:** Draw import, call and read/write graphs separately, then inspect cycles and contracts.

**Common AI failure:** Infer actual runtime dependencies from directory structure alone.

**K:** K4 · **Prerequisites:** K28-01,K05-03 · **Related:** K28-04,K28-06 · **Sources:** [SRC-009], [SRC-002] · B · v0.51

## K28-04 · Information hiding

**Definition:** Hide likely-to-change internal design decisions behind a stable public contract.

**Mechanism:** Expose business capabilities and promises; restrict direct reading or modification of implementation details.

**Analogy:** A warehouse publishes shipping commitments without exposing bin allocation rules.

**Boundary:** Public contract changes can affect callers; hiding does not mean unobservability.

**Economics:** Reduce coordinated costs of supplier replacement and internal improvement.

**Risk:** Expose table structure, error semantics or internal timing despite private fields.

**Verification:** Run L28-01 and change a provider field; compare edits to callers and adapters.

**Common AI failure:** Add wrappers while callers still depend on internal fields.

**K:** K4 · **Prerequisites:** K01-02,K28-01 · **Related:** K28-03,K28-06 · **Sources:** [SRC-009], [SRC-002] · B · v0.51

## K28-05 · Shared state

**Definition:** Mutable state read or changed by multiple actors and therefore requiring coordination.

**Mechanism:** Establish write ownership, update rules, concurrency control, reader visibility and recovery semantics.

**Analogy:** Several departments maintain available inventory and reservations.

**Boundary:** Read-only immutable copies differ from shared mutable writes; centralized storage is not inherently wrong.

**Economics:** Clear ownership can reduce duplicate updates, reconciliation and cross-team coordination.

**Risk:** Modules independently change the same order amount or state under inconsistent rules.

**Verification:** Inventory write paths, test concurrency and failures, reconcile authoritative state and projections.

**Common AI failure:** Copy state while concealing unclear authority and synchronization problems.

**K:** K4 · **Prerequisites:** K02-04,K23-01 · **Related:** K28-01,K28-06 · **Sources:** [SRC-002], [SRC-010], [SRC-018] · B · v0.51

## K28-06 · Change propagation

**Definition:** The phenomenon whereby a change requires adjustments to other components, data, tests, deployments or teams.

**Mechanism:** Trace direct and indirect impact along dependencies; distinguish contract-preserving and breaking changes.

**Analogy:** After changing a tax-rate table, check quotes, settlement, reports and historical-order policy.

**Boundary:** Changed-file count is only a proxy; legitimate cross-domain policy may require coordination.

**Economics:** Assess decoupling investment using coordination hours, regression cost and failure risk.

**Risk:** Look only at fewer lines of code, ignoring migration, rollback or contract compatibility.

**Verification:** Select historical and hypothetical changes; record affected boundaries, time and acceptance results.

**Common AI failure:** Use one demonstration to claim all future changes are isolated.

**K:** K4 · **Prerequisites:** K28-01,K28-03,K28-04 · **Related:** K28-02,K28-05,K01-05 · **Sources:** [SRC-009], [SRC-017], [SRC-018], [SRC-026] · B · v0.51

## K29-01 · DDD

**Definition:** Design approach shaping software models with domain knowledge.

**Mechanism:** Strategic scope and tactical expression of rules and behavior.

**Analogy:** Turn business processes into executable rules.

**Boundary:** Simple configuration needs no full pattern set.

**Economics:** Reduces semantic conflict and change cost.

**Risk:** Add directories and classes without modeling.

**Verification:** Test model against domain vocabulary and invariants.

**Common AI failure:** Call table mapping complete DDD.

**K:** K4 · **Prerequisites:** K15-01,K21-01 · **Related:** K29-02,K29-03,K29-04 · **Sources:** [SRC-139], [SRC-140] · B · v0.10

## K29-02 · Subdomain

**Definition:** Part of the business problem space.

**Mechanism:** Analyze differentiation, support and generic capabilities.

**Analogy:** Business capability map.

**Boundary:** Categories change with strategy and do not replace safety constraints.

**Economics:** Guides allocation of scarce engineering resources.

**Risk:** Partition mechanically by departments.

**Verification:** Check business goals and change scenarios.

**Common AI failure:** Assume generic domains need no audit.

**K:** K4 · **Prerequisites:** K05-01,K27-03 · **Related:** K29-01,K29-03 · **Sources:** [SRC-139] · B · v0.10

## K29-03 · Bounded context

**Definition:** Scope within which a model and vocabulary are valid.

**Mechanism:** Connect distinct models through explicit translation contracts.

**Analogy:** Professional vocabularies across roles.

**Boundary:** No requirement for separate database or deployment.

**Economics:** Reduces shared-model coordination cost.

**Risk:** Confuse same-named fields with different semantics.

**Verification:** Trace identity mapping, authority and lifecycles.

**Common AI failure:** Create one context per table.

**K:** K4 · **Prerequisites:** K27-04,K29-02 · **Related:** K29-05,K29-06 · **Sources:** [SRC-139], [SRC-143] · B · v0.10

## K29-04 · Aggregate

**Definition:** Domain objects managed as a consistency unit.

**Mechanism:** Root controls access; transaction constraints protect invariants.

**Analogy:** Capacity ledger for one payment.

**Boundary:** Cannot include external effects in an ordinary local transaction.

**Economics:** Balances contention and consistency scope.

**Risk:** In-memory checks alone allow races.

**Verification:** Test concurrent reservations, rollback and deduplication.

**Common AI failure:** Treat ORM relationships as atomic guarantees.

**K:** K4 · **Prerequisites:** K15-05,K24-02 · **Related:** K29-03,K29-05 · **Sources:** [SRC-140] · B · v0.10

## K29-05 · Data ownership

**Definition:** Authority to interpret and change a business fact and own correctness.

**Mechanism:** Restrict writers and connect other domains by commands and events.

**Analogy:** Authority to post accounting records.

**Boundary:** Distinct from database admin, read access or legal controller.

**Economics:** Reduces dual writes and discrepancies.

**Risk:** Reports directly change ledger.

**Verification:** Inspect permissions, actual SQL writers and shadow side effects.

**Common AI failure:** Equate database isolation with authority.

**K:** K4 · **Prerequisites:** K27-03,K24-02 · **Related:** K29-03,K29-04 · **Sources:** [SRC-009], [SRC-139] · B · v0.10

## K29-06 · Ubiquitous language

**Definition:** Consistent model vocabulary maintained by experts and engineers.

**Mechanism:** Use explicit terms in contracts, UI, tests and manuals.

**Analogy:** Definitions of accounting accounts.

**Boundary:** Different contexts may use different models with mappings.

**Economics:** Reduces misunderstanding and rework.

**Risk:** Call approval and bank credit both success.

**Verification:** Compare state semantics, fields and failure histories.

**Common AI failure:** Globally rename terms while changing old data semantics.

**K:** K4 · **Prerequisites:** K21-01,K29-01 · **Related:** K29-03,K29-05 · **Sources:** [SRC-139] · B · v0.10

## K30-01 · Monolith

**Definition:** Principal business capabilities released as one deployment unit.

**Mechanism:** Build and release together; replicate across machines.

**Analogy:** One production line changes version together.

**Boundary:** Does not imply one machine, database or no modules.

**Economics:** Less release coordination; fixed-ratio scaling can waste capacity.

**Risk:** Shared failure domain and change scope.

**Verification:** Inspect artifacts, versions and rollback independence.

**Common AI failure:** Assume a monolith runs only one instance.

**K:** K4 · **Prerequisites:** K27-01,K27-02 · **Related:** K30-02,K30-03 · **Sources:** [SRC-025], [SRC-026] · B · v0.11

## K30-02 · Modular monolith

**Definition:** Enforced capability boundaries within a shared deployment unit.

**Mechanism:** Expose contracts and constrain private dependencies and writes.

**Analogy:** Departments share a building but have distinct authority.

**Boundary:** Folder grouping does not enforce boundaries.

**Economics:** Isolates change with relatively low operational overhead.

**Risk:** Unrestricted cross-module writes defeat boundaries.

**Verification:** Attempt forbidden dependency and cross-domain write; verify rejection.

**Common AI failure:** Claim modularity from folder count.

**K:** K4 · **Prerequisites:** K27-02,K29-01 · **Related:** K30-01,K30-03 · **Sources:** [SRC-025], [SRC-141] · B · v0.11

## K30-03 · Microservices

**Definition:** Services organized around capabilities with relatively independent deployment.

**Mechanism:** Separate releases using versioned contracts, data authority and operational ownership.

**Analogy:** Independently operated divisions.

**Boundary:** Process isolation does not prove failure or release isolation.

**Economics:** Independent scaling and releases may save cost while adding overhead.

**Risk:** Distributed monolith, network failures and coordination.

**Verification:** Test mixed versions, independent release and rollback, bills and failures.

**Common AI failure:** Equate container count with microservice quality.

**K:** K4 · **Prerequisites:** K25-01,K27-01 · **Related:** K30-01,K30-04 · **Sources:** [SRC-025], [SRC-141] · B · v0.11

## K30-04 · Event-driven architecture

**Definition:** Coordinate components through messages describing facts that occurred.

**Mechanism:** Publish events; consumers process semantics, identity and version.

**Analogy:** Completion notices in a work-order system.

**Boundary:** Does not provide end-to-end exactly once or global ordering automatically.

**Economics:** Reduces synchronous waiting while adding delivery, tracing and backlog cost.

**Risk:** Duplicates, reordering and hidden synchronous dependencies.

**Verification:** Inject duplicates and late events; inspect effects and projection.

**Common AI failure:** Treat broker acknowledgment as business success.

**K:** K4 · **Prerequisites:** K26-01,K25-01 · **Related:** K30-03,K30-05 · **Sources:** [SRC-002], [SRC-141] · B · v0.11

## K30-05 · Layered architecture

**Definition:** Organize code by presentation, application, rules and persistence responsibilities.

**Mechanism:** Constrain layer dependencies and assign parsing, orchestration and rules.

**Analogy:** Division of work by process stage.

**Boundary:** A layer is neither necessarily a business module nor a network node.

**Economics:** Localizes some changes; excessive forwarding adds cognitive burden.

**Risk:** Business rules leak into controllers or persistence.

**Verification:** Trace a policy change and its call chain.

**Common AI failure:** Generate forwarding layers for every method.

**K:** K4 · **Prerequisites:** K27-02,K29-01 · **Related:** K30-02,K31-06 · **Sources:** [SRC-002], [SRC-144] · B · v0.11

## K31-01 · SOLID

**Definition:** Five diagnostic principles for object-oriented design.

**Mechanism:** Examine responsibility, extension, substitution, interfaces and dependencies.

**Analogy:** Five review perspectives.

**Boundary:** Not a class or interface count; behavioral contracts matter.

**Economics:** Can localize change; overuse adds indirection.

**Risk:** Formal compliance with broken behavior.

**Verification:** Add a strategy and test failed behavioral substitutions.

**Common AI failure:** Apply principles mechanically while ignoring money states.

**K:** K3 · **Prerequisites:** K12-02,K30-05 · **Related:** K31-02,K31-06 · **Sources:** [SRC-002], [SRC-009] · B · v0.11

## K31-02 · Dependency inversion

**Definition:** High-level policy and low-level implementation depend on stable abstractions.

**Mechanism:** Application defines a port; technology implements it.

**Analogy:** Purchasing specification defined by the consuming department.

**Boundary:** An injection container does not guarantee inversion.

**Economics:** Makes replacement and isolated testing easier.

**Risk:** SDK types or errors leak into domain rules.

**Verification:** Run use cases with a double and inspect source dependencies.

**Common AI failure:** Treat framework annotations as proof of design.

**K:** K3 · **Prerequisites:** K12-02,K30-05 · **Related:** K31-03,K31-05 · **Sources:** [SRC-144], [SRC-002] · B · v0.11

## K31-03 · Adapter

**Definition:** Translate protocol and behavioral semantics between interfaces.

**Mechanism:** Map inputs, identity, outcomes, errors and capabilities.

**Analogy:** A plug with protocol conversion.

**Boundary:** Cannot erase genuine provider capability differences.

**Economics:** Limits propagation of protocol changes.

**Risk:** Map acceptance or unknown outcome to success.

**Verification:** Compare raw responses; check state, idempotency and lookup.

**Common AI failure:** Return only Boolean and swallow errors.

**K:** K3 · **Prerequisites:** K31-02,K26-01 · **Related:** K31-05,K31-04 · **Sources:** [SRC-144], [SRC-002] · B · v0.11

## K31-04 · Strategy pattern

**Definition:** Encapsulate replaceable algorithms or policies as explicit implementations.

**Mechanism:** Select versioned rules through configuration or use case.

**Analogy:** Different commission contracts.

**Boundary:** A changed common calculation base still requires contract revision.

**Economics:** New policies need fewer changes to existing rules.

**Risk:** Historical orders lack policy version.

**Verification:** Compare old and new fee rates, rounding and historical replay.

**Common AI failure:** Hide commission policy in provider adapters.

**K:** K3 · **Prerequisites:** K12-02,K31-01 · **Related:** K31-03,K31-06 · **Sources:** [SRC-002], [SRC-009] · B · v0.11

## K31-05 · Ports and adapters

**Definition:** Separate application core from external inputs and outputs using ports.

**Mechanism:** Inbound adapters drive use cases; outbound adapters implement required capabilities.

**Analogy:** Equipment with standardized interfaces.

**Boundary:** No six-port requirement; doubles do not prove actual integration.

**Economics:** Improves isolated testing and technology replacement.

**Risk:** Doubles hide real transactional or security properties.

**Verification:** Run core contract and actual integration tests separately.

**Common AI failure:** Draw a hexagon while retaining SDK dependency.

**K:** K3 · **Prerequisites:** K31-02,K31-03 · **Related:** K30-05,K31-06 · **Sources:** [SRC-144] · B · v0.11

## K31-06 · Separation of concerns

**Definition:** Separate responsibilities that can be understood and changed independently.

**Mechanism:** Identify change drivers, authority and failure boundaries.

**Analogy:** Finance and warehouse have separate responsibilities.

**Boundary:** A shared invariant may need joint maintenance.

**Economics:** Reduces repeated edits and verification scope.

**Risk:** Excessive decomposition harms consistency.

**Verification:** Trace a rule change and authorization negatives.

**Common AI failure:** Force every concern into a service.

**K:** K3 · **Prerequisites:** K30-05,K31-01 · **Related:** K31-04,K31-05 · **Sources:** [SRC-002], [SRC-009] · B · v0.11

## K32-01 · Technical debt

**Definition:** Extra future change burden caused by structural choices.

**Mechanism:** Compare recurring costs and one-time remediation investment.

**Analogy:** Loan principal and interest.

**Boundary:** Counterfactual estimate; not a fixed liability or every defect.

**Economics:** Observed change frequency informs payback.

**Risk:** Rank smell counts while ignoring safety constraints.

**Verification:** Record actual change time, incidents and post-remediation metrics.

**Common AI failure:** Classify all old code as debt.

**K:** K4 · **Prerequisites:** K27-01,K30-01 · **Related:** K32-02,K32-04 · **Sources:** [SRC-002], [SRC-145] · B · v0.11

## K32-02 · Refactoring

**Definition:** Change internal structure while preserving specified observable behavior.

**Mechanism:** Establish behavior baseline, then make small changes and regressions.

**Analogy:** Rearrange production while preserving product specifications.

**Boundary:** Intentional defect repair is a separately decided behavior change.

**Economics:** Reduces future maintenance and verification burden.

**Risk:** Hidden changes to money or authorization rules.

**Verification:** Compare identical inputs and outputs, boundaries, permissions and concurrency.

**Common AI failure:** Quietly change fees because tests pass.

**K:** K4 · **Prerequisites:** K31-06,K28-01 · **Related:** K32-01,K32-03 · **Sources:** [SRC-002], [SRC-145] · B · v0.11

## K32-03 · Rewrite

**Definition:** Reimplementation of a substantial scope.

**Mechanism:** Rebuild behavior, interfaces, data and migration paths.

**Analogy:** Replace a production facility.

**Boundary:** Identical intent still requires behavioral and data compatibility evidence.

**Economics:** Can remove old constraints but introduces coexistence and cutover costs.

**Risk:** Miss hidden requirements and historical data.

**Verification:** Establish legacy control, invariants and cutover rehearsal.

**Common AI failure:** Compare only new lines of code.

**K:** K4 · **Prerequisites:** K32-02,K30-01 · **Related:** K32-04,K32-05 · **Sources:** [SRC-145], [SRC-002] · B · v0.11

## K32-04 · Incremental migration

**Definition:** Split migration into bounded verifiable steps.

**Mechanism:** Seams, baseline, compatibility window and stop thresholds.

**Analogy:** Renovate sections while open for business.

**Boundary:** Prolonged coexistence costs money; writes need one authority.

**Economics:** Delivers earlier value and limits per-change risk.

**Risk:** Divergent dual writes and permanent temporary layers.

**Verification:** Per-key reconciliation, mixed versions and retirement rehearsal.

**Common AI failure:** Test only the final new version.

**K:** K4 · **Prerequisites:** K32-02,K26-01 · **Related:** K32-05,K32-06 · **Sources:** [SRC-145], [SRC-018] · B · v0.11

## K32-05 · Strangler fig

**Definition:** Gradually transfer legacy capabilities to new implementations through seams.

**Mechanism:** Routing, shadow comparisons, write-authority cutover and legacy retirement.

**Analogy:** A strangler fig gradually becomes self-sustaining.

**Boundary:** Botanical analogy does not solve software state or external effects.

**Economics:** Earlier partial value with transitional architecture cost.

**Risk:** Shadow writes trigger duplicate charges.

**Verification:** Side-effect-free shadow comparison, controlled cutover and exit criteria.

**Common AI failure:** Charge through two real providers for comparison.

**K:** K4 · **Prerequisites:** K32-04,K30-02 · **Related:** K32-03,K32-06 · **Sources:** [SRC-145] · B · v0.11

## K32-06 · Backward compatibility

**Definition:** Old consumers still correctly handle newer contracts or data within a specified scope.

**Mechanism:** Expand fields, maintain compatible writes and test mixed versions before contraction.

**Analogy:** A revised form retains fields old readers require.

**Boundary:** Compatibility does not guarantee rollback to every historic version.

**Economics:** Reduces coordinated downtime but adds transitional maintenance.

**Risk:** New states misinterpreted by old code.

**Verification:** Test old readers on new writes and failure after dropping old fields.

**Common AI failure:** Equate database availability with old-version compatibility.

**K:** K4 · **Prerequisites:** K32-04,K30-03 · **Related:** K32-05,K31-03 · **Sources:** [SRC-018], [SRC-028] · B · v0.11

## K33-01 · Functional requirement

**Definition:** Required system behavior under specified conditions.

**Mechanism:** Define actors, stimuli, preconditions and observable outcomes.

**Analogy:** An operating-process requirement.

**Boundary:** Many implementations are possible; screen presence proves little.

**Economics:** Reduces interpretation errors and rework.

**Risk:** Omitted actors and failure paths.

**Verification:** Assert positive and negative scenarios and state changes.

**Common AI failure:** Treat stack choice as a functional requirement.

**K:** K4 · **Prerequisites:** K05-01,K21-01 · **Related:** K33-03,K33-04 · **Sources:** [SRC-002] · B · v0.12

## K33-02 · Quality attribute

**Definition:** Measurable quality or property of system behavior.

**Mechanism:** Define scenarios with stimulus, environment, response, units and threshold.

**Analogy:** A service-level contract.

**Boundary:** Local performance tests do not establish end-to-end experience.

**Economics:** Affects infrastructure cost, satisfaction and maintenance.

**Risk:** Means hide tails and population differences.

**Verification:** Specify load, sample, timing boundaries and percentiles.

**Common AI failure:** Use one fast demo to claim P95.

**K:** K4 · **Prerequisites:** K27-01,K33-01 · **Related:** K33-04,K34-02 · **Sources:** [SRC-002] · B · v0.12

## K33-03 · Business rule

**Definition:** A policy or constraint governing domain behavior.

**Mechanism:** Specify conditions, precedence, version and authority; map entry points.

**Analogy:** Accounting policy.

**Boundary:** Not every policy is implemented solely by software.

**Economics:** Prevents inconsistent commitments and losses across channels.

**Risk:** UI-only checks and incorrect inheritance.

**Verification:** Verify invariants across APIs, roles and states.

**Common AI failure:** Invent undecided fees or deadlines.

**K:** K4 · **Prerequisites:** K15-01,K21-01 · **Related:** K33-01,K34-01 · **Sources:** [SRC-002] · B · v0.12

## K33-04 · Acceptance criteria

**Definition:** Observable conditions for deciding whether a requirement is met.

**Mechanism:** Translate independent expectations into scenarios and retained evidence.

**Analogy:** Delivery acceptance terms.

**Boundary:** Passing listed criteria does not establish business outcomes or universal correctness.

**Economics:** Reduces acceptance disputes and later repairs.

**Risk:** Derive all expectations from faulty implementation.

**Verification:** Check specification version, build identity, inputs, outputs and counterexamples.

**Common AI failure:** Remove failing tests and declare acceptance.

**K:** K4 · **Prerequisites:** K33-01,K33-03 · **Related:** K33-06,K34-03 · **Sources:** [SRC-002] · B · v0.12

## K33-05 · Requirements priority

**Definition:** Ordering requirements by value, constraints, uncertainty and opportunity cost.

**Mechanism:** Separate hard constraints, then compare benefit, cost and information value.

**Analogy:** Capital budgeting.

**Boundary:** Estimated user value is not platform cash revenue.

**Economics:** Allocates scarce resources and delay costs.

**Risk:** Substitute request frequency for value and risk.

**Verification:** Check assumptions, units, captured benefits and sensitivity.

**Common AI failure:** Label every item top priority.

**K:** K4 · **Prerequisites:** K33-02,K33-03 · **Related:** K34-05,K33-04 · **Sources:** [SRC-002], [SRC-023] · B · v0.12

## K33-06 · Edge case

**Definition:** A scenario at a value, state or actor-combination boundary.

**Mechanism:** Select counterexamples from partitions, boundaries, illegal states and cross-conditions.

**Analogy:** Tolerance boundaries in quality control.

**Boundary:** Representative scenarios do not exhaust combinations.

**Economics:** Finds costly behavior missed by happy-path demos.

**Risk:** Zero vs absence, expiry instant, permission revocation.

**Verification:** Assert rejection, forbidden side effects and boundary points.

**Common AI failure:** Repeat ordinary inputs as if boundary coverage.

**K:** K4 · **Prerequisites:** K21-01,K33-01 · **Related:** K33-03,K33-04 · **Sources:** [SRC-002] · B · v0.12

## K34-01 · PRD

**Definition:** Authoritative description of product objectives, scope, rules and acceptance.

**Mechanism:** Use stable IDs and versions to distinguish confirmed, proposed and unresolved information.

**Analogy:** Project brief and acceptance terms.

**Boundary:** May share a document with technical specs; decisions differ.

**Economics:** Reduces misunderstanding and repeated coordination.

**Risk:** Model treats unconfirmed promises as facts.

**Verification:** Check rule sources, owners and exclusions.

**Common AI failure:** Infer all policies from a screen mockup.

**K:** K4 · **Prerequisites:** K33-01,K33-03 · **Related:** K34-02,K34-04 · **Sources:** [SRC-002], [SRC-023] · B · v0.12

## K34-02 · Technical specification

**Definition:** Description of technical mechanisms, contracts and limits satisfying requirements.

**Mechanism:** Derive components, data, transactions, failures, capacity, migration and recovery.

**Analogy:** Engineering design and test plan.

**Boundary:** Design intent does not establish actual code behavior.

**Economics:** Exposes dependencies, modification cost and irreversible decisions.

**Risk:** Happy-path design omits history and timeouts.

**Verification:** Compare code paths, counterexamples and executed tests.

**Common AI failure:** Overwrite historical facts with current defaults.

**K:** K4 · **Prerequisites:** K27-01,K33-03 · **Related:** K34-01,K34-03 · **Sources:** [SRC-002] · B · v0.12

## K34-03 · Traceability matrix

**Definition:** A bidirectional record linking rules, implementation, tests and operational evidence.

**Mechanism:** Maintain many-to-many links for forward coverage and reverse impact.

**Analogy:** Index of contract clauses and delivery evidence.

**Boundary:** No need to map every line; links alone are not valid evidence.

**Economics:** Reduces impact investigation and omissions.

**Risk:** Stale paths, false completion and omitted shared writers.

**Verification:** Sample requirement-to-build logs and reverse trace changes.

**Common AI failure:** Substitute closed tickets for rule coverage.

**K:** K4 · **Prerequisites:** K33-04,K34-02 · **Related:** K34-01,K34-05 · **Sources:** [SRC-002], [SRC-023] · B · v0.12

## K34-04 · User story

**Definition:** A concise requirement expressed as user role, desired action and purpose.

**Mechanism:** Preserve motivation and link detailed rules and acceptance scenarios.

**Analogy:** A service request.

**Boundary:** A single story cannot fully specify complex money or authorization contracts.

**Economics:** Supports work decomposition by user value.

**Risk:** States desired action but omits preconditions and exceptions.

**Verification:** Add actor authorization, policy and negative scenarios.

**Common AI failure:** Treat story format as a complete PRD.

**K:** K4 · **Prerequisites:** K33-01,K33-04 · **Related:** K34-01,K33-06 · **Sources:** [SRC-002], [SRC-023] · B · v0.12

## K34-05 · Design review

**Definition:** Evaluation of candidate designs against requirements, risks and economic constraints.

**Mechanism:** Compare alternatives, assumptions, failure paths, recovery and verifiable evidence.

**Analogy:** Technical due diligence for investment.

**Boundary:** Design approval does not replace implementation verification or production drills.

**Economics:** Identifies irreversible losses and expensive rework early.

**Risk:** Compare coding speed while ignoring inadmissible options.

**Verification:** Check authoritative data, rejection reasons, tests and rollback boundaries.

**Common AI failure:** Invent reviewers or call self-check independent review.

**K:** K4 · **Prerequisites:** K27-01,K34-02 · **Related:** K33-05,K34-03 · **Sources:** [SRC-002], [SRC-023] · B · v0.12

## K35-01 · SDLC

**Definition:** Activities and responsibilities from discovery through retirement.

**Mechanism:** Track feedback, delivery and operation at product, subsystem and change scales.

**Analogy:** A product operating cycle.

**Boundary:** No universal sequence or meeting schedule.

**Economics:** Includes ongoing maintenance in lifecycle cost.

**Risk:** Unowned dependencies and data after release.

**Verification:** Inspect ownership, stage evidence and retirement plans.

**Common AI failure:** Treat initial launch as the end of all work.

**K:** K3 · **Prerequisites:** K33-01,K34-01 · **Related:** K35-02,K35-05 · **Sources:** [SRC-002], [SRC-147] · B · v0.13

## K35-02 · Iteration

**Definition:** Repeated refinement of the same capability.

**Mechanism:** Observe outcomes, formulate hypotheses and refine behavior or experience.

**Analogy:** Repeatedly improve a product page.

**Boundary:** Distinct from adding capability; still needs constraints.

**Economics:** Earlier information can reduce misinvestment.

**Risk:** Endless changes without measures or feedback.

**Verification:** Compare behavior, samples and objective.

**Common AI failure:** Equate code regeneration with learning.

**K:** K3 · **Prerequisites:** K33-04,K35-01 · **Related:** K35-03,K35-04 · **Sources:** [SRC-147] · B · v0.13

## K35-03 · Agile

**Definition:** Development philosophy adapting plans through inspectable increments and feedback.

**Mechanism:** Scoped delivery, collaboration, repeated verification and adaptation.

**Analogy:** Short-cycle product trials.

**Boundary:** Does not waive safety, contractual or financial gates.

**Economics:** Reduces cost of locking in market assumptions.

**Risk:** Substitute rituals for feedback or skip verification.

**Verification:** See how increments and feedback change decisions.

**Common AI failure:** Claim agile allows arbitrary financial-rule changes.

**K:** K3 · **Prerequisites:** K35-01,K35-02 · **Related:** K35-04,K35-05 · **Sources:** [SRC-147], [SRC-152] · B · v0.13

## K35-04 · Incremental delivery

**Definition:** Add usable capabilities in bounded increments.

**Mechanism:** Slice verifiable end-to-end scenarios and expose gradually.

**Analogy:** Staged opening of product lines.

**Boundary:** Working increments need not be generally released; constraints remain.

**Economics:** Earlier feedback and usable value.

**Risk:** Partial capability bypasses business invariants.

**Verification:** Check scope and acceptance of each increment.

**Common AI failure:** Treat a finished table as a usable product.

**K:** K3 · **Prerequisites:** K33-04,K35-02 · **Related:** K35-03,K35-05 · **Sources:** [SRC-147], [SRC-152] · B · v0.13

## K35-05 · Change control

**Definition:** Accountable management of changes to requirements, design and implementation.

**Mechanism:** Record versions, impact, approval, effective conditions and revalidation.

**Analogy:** A contract change record.

**Boundary:** Lightweight for low risk; major changes need explicit authority.

**Economics:** Reduces rework and unauthorized loss.

**Risk:** Old tasks implement stale rules.

**Verification:** Trace rule IDs to candidate and tests.

**Common AI failure:** Rewrite historical promises from latest chat.

**K:** K3 · **Prerequisites:** K33-03,K34-03 · **Related:** K35-01,K36-05 · **Sources:** [SRC-002], [SRC-147] · B · v0.13

## K36-01 · Git

**Definition:** Distributed version control using content objects and references.

**Mechanism:** Record snapshots and parent links locally and share via remotes.

**Analogy:** File archive with version history.

**Boundary:** Does not synchronize automatically or establish runtime identity.

**Economics:** Reduces coordination and investigation costs.

**Risk:** Confuse working tree, commit and remote.

**Verification:** Inspect working tree, refs and actual differences.

**Common AI failure:** Report local edits as integrated.

**K:** K3 · **Prerequisites:** K04-06,K14-05 · **Related:** K36-02,K36-03 · **Sources:** [SRC-151] · B · v0.13

## K36-02 · Commit

**Definition:** Object referencing a file snapshot, parents and metadata.

**Mechanism:** Content determines object identity; parents form a graph.

**Analogy:** Archived version with a reference number.

**Boundary:** Hash does not prove authorization or behavior.

**Economics:** Supports repeatable review and change investigation.

**Risk:** Tests execute uncommitted files.

**Verification:** Compare commit ID, working tree and test evidence.

**Common AI failure:** Substitute commit message for diff.

**K:** K3 · **Prerequisites:** K36-01,K04-06 · **Related:** K36-03,K36-04 · **Sources:** [SRC-151] · B · v0.13

## K36-03 · Branch

**Definition:** Movable reference normally pointing at a commit.

**Mechanism:** New commits advance a ref; divergence permits independent history.

**Analogy:** Current-version pointer in an archive.

**Boundary:** Branch names move and are not immutable IDs.

**Economics:** Lowers cost of initiating parallel development.

**Risk:** Stale base diverges from main.

**Verification:** Inspect base, current ref and diff.

**Common AI failure:** Claim a branch name establishes a fix.

**K:** K3 · **Prerequisites:** K36-01,K36-02 · **Related:** K36-04,K36-05 · **Sources:** [SRC-151] · B · v0.13

## K36-04 · Merge

**Definition:** Integrate histories and content into a shared result.

**Mechanism:** Fast-forward moves a ref; divergence commonly uses a three-way merge.

**Analogy:** Combine revisions to a contract.

**Boundary:** Automatic content merge does not verify semantics.

**Economics:** Reduces manual synchronization but still needs integration tests.

**Risk:** Two green changes violate a rule together.

**Verification:** Check candidate graph and combined counterexamples.

**Common AI failure:** Claim clean text merge is safe.

**K:** K3 · **Prerequisites:** K36-02,K36-03 · **Related:** K36-05,K36-06 · **Sources:** [SRC-042], [SRC-150] · B · v0.13

## K36-05 · Pull request

**Definition:** Hosting-platform object for proposing, discussing and reviewing integration.

**Mechanism:** Links source and target, diffs, approvals, checks and candidate identity.

**Analogy:** A change-review request.

**Boundary:** Not a Git commit object; rules vary by configuration.

**Economics:** Centralizes evidence and reduces coordination cost.

**Risk:** Approval and tests refer to stale commits.

**Verification:** Verify final candidate and protection policy.

**Common AI failure:** Treat an open PR as integrated.

**K:** K3 · **Prerequisites:** K35-05,K36-04 · **Related:** K36-02,K36-06 · **Sources:** [SRC-055], [SRC-042] · B · v0.13

## K36-06 · Conflict

**Definition:** Incompatibility of parallel changes in content or behavior.

**Mechanism:** Three-way merge may expose text conflicts; independent tests expose semantic conflicts.

**Analogy:** Individually reasonable contract clauses that conflict together.

**Boundary:** Different files can share invariants.

**Economics:** Early detection reduces rework and incidents.

**Risk:** Blindly choose a side or omit combined tests.

**Verification:** Check common rule, integrated snapshot and behavior.

**Common AI failure:** Generate tests restating buggy implementation.

**K:** K3 · **Prerequisites:** K33-03,K36-04 · **Related:** K34-03,K36-05 · **Sources:** [SRC-042], [SRC-150] · B · v0.13

## K37-01 · Continuous integration

**Definition:** Frequently integrate small changes into a common baseline and check automatically.

**Mechanism:** Build and check the integrated candidate to discover incompatibility early.

**Analogy:** Frequent consolidation of small accounting entries.

**Boundary:** Separate branch tests do not establish integration correctness; tooling alone is insufficient.

**Economics:** Shortens conflict detection and rework time.

**Risk:** Stale candidates and ignored failed checks.

**Verification:** Inspect final candidate commit, gates and raw results.

**Common AI failure:** Agent deletes failing tests and claims green status.

**K:** K4 · **Prerequisites:** K36-04,K36-05 · **Related:** K37-02,K36-06 · **Sources:** [SRC-055], [SRC-156] · B · v0.14

## K37-02 · Continuous delivery

**Definition:** Keep qualified changes reproducibly deployable.

**Mechanism:** Build, verify, register and promote artifacts; production may retain approval.

**Analogy:** Qualified inventory ready for dispatch.

**Boundary:** Continuous deployment additionally automates production entry; deployable does not mean exposed.

**Economics:** Reduces repetitive work and release waiting time.

**Risk:** Rebuilding unverified artifacts per environment.

**Verification:** Check source commit, artifact digest and authorization gates.

**Common AI failure:** Use staging tests to approve a different production artifact.

**K:** K4 · **Prerequisites:** K37-01,K04-06 · **Related:** K37-03,K37-04 · **Sources:** [SRC-154], [SRC-156] · B · v0.14

## K37-03 · Environment isolation

**Definition:** Separate environments by resource identity and authorization boundaries.

**Mechanism:** Separate databases, credentials, messaging, caches and provider permissions.

**Analogy:** Separate accounts and ledgers.

**Boundary:** Different names do not prove isolation; shared build definitions can be appropriate.

**Economics:** Limits test incident impact and disclosure cost.

**Risk:** Staging uses production payment credentials or queues.

**Verification:** Inspect resource IDs, permissions and side-effect-free tests.

**Common AI failure:** Infer safety from a staging hostname.

**K:** K4 · **Prerequisites:** K10-01,K10-02 · **Related:** K37-02,K37-05 · **Sources:** [SRC-004], [SRC-154] · B · v0.14

## K37-04 · Canary release

**Definition:** Evaluate a candidate for a limited population and time.

**Mechanism:** Allocate candidate/control traffic, observe cohort metrics and apply stop rules.

**Analogy:** Limited-market product trial.

**Boundary:** Shared state, sparse traffic and correlated failures break simple risk models.

**Economics:** Reduces expected exposure to isolated faults and obtains earlier evidence.

**Risk:** Aggregate hides anomalies and monetary incidents are ignored.

**Verification:** Cohort metrics, exposure count, compatibility matrix and hard stops.

**Common AI failure:** Claim 10% traffic guarantees no more than 10% loss.

**K:** K4 · **Prerequisites:** K37-02,K37-03 · **Related:** K37-05,K37-06 · **Sources:** [SRC-154], [SRC-156] · B · v0.14

## K37-05 · Deployment rollback

**Definition:** Restore a running version or configuration to a previous known state.

**Mechanism:** Switch to a compatible artifact, halt faulty writes and handle persistent state separately.

**Analogy:** Return to an earlier production process.

**Boundary:** Does not automatically undo data, payments or messages.

**Economics:** Shortens reversible incidents; incompatibility may amplify loss.

**Risk:** Old code rejects new data; restoring snapshots loses legitimate orders.

**Verification:** Execute compatible rollback and reconcile persistent state and external facts.

**Common AI failure:** Treat git revert as production data restoration.

**K:** K4 · **Prerequisites:** K32-06,K37-02 · **Related:** K37-04,K37-06 · **Sources:** [SRC-155], [SRC-154] · B · v0.14

## K37-06 · Feature flag

**Definition:** Runtime configuration controlling feature-path exposure.

**Mechanism:** Select paths by cohort or condition; manage defaults, authority and propagation.

**Analogy:** Enable a new service store by store.

**Boundary:** Hiding UI does not protect APIs; queued work may still execute.

**Economics:** Separates deployment from exposure, reducing some recovery costs.

**Risk:** Flag failure, combinatorial growth, unauthorized enabling.

**Verification:** Test both states, delays, server-side checks and removal.

**Common AI failure:** Claim monetary functionality is stopped merely by hiding a button.

**K:** K4 · **Prerequisites:** K37-03,K37-04 · **Related:** K37-05,K32-06 · **Sources:** [SRC-154], [SRC-156] · B · v0.14

## K38-01 · Specification

**Definition:** Behavioral requirements, constraints and assumptions with defined semantics.

**Mechanism:** Version rules, boundaries and inputs; map them to implementation and acceptance.

**Analogy:** Delivery conditions in a contract.

**Boundary:** An approved specification may still be unsuitable.

**Economics:** Reduces ambiguity-driven rework and disputes.

**Risk:** Historical policy overwritten by a new default.

**Verification:** Check authority, version and boundary examples.

**Common AI failure:** Treats test expectations as business decisions.

**K:** K4 · **Prerequisites:** K34-02,K33-03 · **Related:** K38-02,K38-03 · **Sources:** [SRC-002] · B · v0.15

## K38-02 · Verification

**Definition:** Determine whether a work product conforms to specified requirements.

**Mechanism:** Compare actual candidate behavior, state and effects with independent expectations.

**Analogy:** Inspect a part against approved dimensions.

**Boundary:** Conformance to an erroneous specification does not establish business fitness.

**Economics:** Finds implementation deviations earlier.

**Risk:** Tests the wrong candidate.

**Verification:** Record candidate identity, oracle source and observations.

**Common AI failure:** Reports only test counts or screenshots.

**K:** K4 · **Prerequisites:** K38-01,K34-03 · **Related:** K38-03,K38-04 · **Sources:** [SRC-002] · B · v0.15

## K38-03 · Validation

**Definition:** Determine whether requirements and outcomes fit intended use.

**Mechanism:** Check user scenarios, historical promises, legal and commercial constraints; approve decidable examples.

**Analogy:** Confirm goods suit a customer's intended use.

**Boundary:** Suitable requirements do not establish implementation correctness.

**Economics:** Reduces wrong-product and compensation risk.

**Risk:** Treats absence of complaints as validation.

**Verification:** Have authorized owners inspect scenarios and boundaries.

**Common AI failure:** Silently fills missing policy.

**K:** K4 · **Prerequisites:** K33-01,K33-03 · **Related:** K38-01,K38-02 · **Sources:** [SRC-002], [SRC-158] · B · v0.15

## K38-04 · Test oracle

**Definition:** Basis or mechanism for judging whether observed outcomes are correct.

**Mechanism:** Freeze independent examples, reference calculations or invariants; separate from execution.

**Analogy:** Independently recompute a ledger entry.

**Boundary:** Separate implementations can share a mistaken specification; subjective tasks have limited oracles.

**Economics:** Reduces false passes and rework.

**Risk:** Derives expectations from the function under test.

**Verification:** Use a known faulty control to check discrimination.

**Common AI failure:** Backfills actual output as expected result.

**K:** K4 · **Prerequisites:** K33-04,K38-01 · **Related:** K38-02,K22-01 · **Sources:** [SRC-002] · B · v0.15

## K38-05 · Formal methods

**Definition:** Study properties using precisely defined models, logic and analysis.

**Mechanism:** Define initial states, transitions and properties; prove or search for counterexamples and record mapping.

**Analogy:** Check permitted operations on an abstract inventory ledger.

**Boundary:** No counterexample in a finite model does not establish production code; liveness depends on assumptions.

**Economics:** Can reduce hidden interleaving defects in high-risk state machines.

**Risk:** Atomic model actions fail to match implementation.

**Verification:** Inspect traces, bounds and actual transactions.

**Common AI failure:** Calls two-request enumeration a whole-system proof.

**K:** K4 · **Prerequisites:** K22-01,K38-01 · **Related:** K38-02,K38-04 · **Sources:** [SRC-157] · B · v0.15

## K39-01 · Unit test

**Definition:** Test a small behavioral unit.

**Mechanism:** Control inputs and dependencies; observe outputs and necessary effects.

**Analogy:** Bench test of an individual component.

**Boundary:** Does not automatically establish component cooperation.

**Economics:** Fast feedback and lower localization cost.

**Risk:** Checks only the happy-path formula.

**Verification:** Inspect boundaries, negative assertions and oracle provenance.

**Common AI failure:** Generates redundant tests to conceal gaps.

**K:** K4 · **Prerequisites:** K38-04,K33-06 · **Related:** K39-02,K39-04 · **Sources:** [SRC-002], [SRC-159] · B · v0.15

## K39-02 · Integration test

**Definition:** Test actual cooperation between two or more components.

**Mechanism:** Run actual dependencies and connections; inspect interfaces, state and fault semantics.

**Analogy:** Test an assembled pump and valve.

**Boundary:** Local SQLite does not represent every database configuration; need not run the whole product.

**Economics:** Finds costly boundary defects earlier.

**Risk:** A double replaces a supposedly real dependency.

**Verification:** Inspect versions, connections and persisted outcomes.

**Common AI failure:** Labels mock-only tests as real integration.

**K:** K4 · **Prerequisites:** K38-02,K39-01 · **Related:** K39-03,K39-05 · **Sources:** [SRC-002], [SRC-159] · B · v0.15

## K39-03 · E2E test

**Definition:** Verify a business journey from a declared entry to its outcome.

**Mechanism:** Run the composed system and observe UI, API and necessary independent state.

**Analogy:** Sample the entire order-to-delivery journey.

**Boundary:** Preconstructed data and doubles limit actual coverage.

**Economics:** High-value cross-boundary evidence at greater cost.

**Risk:** Checks success message but ignores ledger.

**Verification:** Record entry, outcome, dependencies and side effects.

**Common AI failure:** Calls a partial journey full end-to-end.

**K:** K4 · **Prerequisites:** K39-02,K38-04 · **Related:** K39-04,K39-06 · **Sources:** [SRC-159] · B · v0.15

## K39-04 · Regression test

**Definition:** Check for previously correct behavior broken by a change.

**Mechanism:** Preserve authoritative expectations and reproductions; rerun on new candidates.

**Analogy:** Recheck original quality measures after changing a recipe.

**Boundary:** Spans levels; passing does not establish absence of unknown faults.

**Economics:** Reduces recurring incidents and rework.

**Risk:** Stale oracle or deleted failing test.

**Verification:** Check version, original failure and new result.

**Common AI failure:** Changes expectations to obtain green instead of fixing defects.

**K:** K4 · **Prerequisites:** K38-04,K37-01 · **Related:** K39-01,K39-03 · **Sources:** [SRC-002], [SRC-159] · B · v0.15

## K39-05 · Contract test

**Definition:** Test agreement on relied-upon interface behavior.

**Mechanism:** Check serialized fields, units, errors and compatibility; verify real provider as needed.

**Analogy:** Buyer and supplier agree on specifications and units.

**Boundary:** Strict teaching doubles are not real providers; sandboxes may differ.

**Economics:** Reduces rework from independently evolving components.

**Risk:** Checks field type while ignoring meaning.

**Verification:** Confirm versioned contract and actual provider evidence.

**Common AI failure:** Treats invented local contracts as provider specifications.

**K:** K4 · **Prerequisites:** K34-02,K39-02 · **Related:** K39-06,K38-04 · **Sources:** [SRC-002], [SRC-159] · B · v0.15

## K39-06 · Test double

**Definition:** Controllable object or service replacing a real dependency.

**Mechanism:** Configure responses, simplified behavior, or record and assert interactions.

**Analogy:** Simulate supplier delays in a drill.

**Boundary:** Establishes configured conditions only; internal coupling increases maintenance.

**Economics:** Reproduce failures reliably at low cost.

**Risk:** Unconditional success conceals incorrect parameters.

**Verification:** Inspect double rules and divergence from real dependencies.

**Common AI failure:** Claims funds arrived because a mock returned success.

**K:** K4 · **Prerequisites:** K39-01,K38-04 · **Related:** K39-02,K39-05 · **Sources:** [SRC-159] · B · v0.15

## K40-01 · Code coverage

**Definition:** Fraction of measured code structures exercised within an included scope.

**Mechanism:** Tools record lines or control-flow transitions and compare them with a static possible set; exclusions alter the denominator.

**Analogy:** Inventory locations inspected.

**Boundary:** Execution neither guarantees correct assertions nor covers omitted code.

**Economics:** Diff coverage guides review; chasing a number can waste resources.

**Risk:** Excluding uncovered code inflates the metric.

**Verification:** Check candidate digest, raw reports, configuration and failures.

**Common AI failure:** Treat two exercised exits as proof of correct amounts.

**K:** K4 · **Prerequisites:** K38-02,K39-01 · **Related:** K40-03,K40-05 · **Sources:** [SRC-160] · B · v0.16

## K40-02 · Equivalence partition

**Definition:** Input sets partitioned by behavior required by a specification.

**Mechanism:** Select representatives and refine partitions with counterexamples; type, state and amount can define separate classes.

**Analogy:** Group regions by shipping policy.

**Boundary:** A passing representative cannot prove all class members pass.

**Economics:** Reduce redundant examples and invest in distinct behavior.

**Risk:** Ignore invalid inputs and hidden branches within a class.

**Verification:** Derive valid and invalid sets from approved policy and inspect representatives.

**Common AI failure:** Infer supposedly independent partitions from existing code.

**K:** K4 · **Prerequisites:** K38-01 · **Related:** K40-03,K40-06 · **Sources:** [SRC-002] · B · v0.16

## K40-03 · Boundary value

**Definition:** Inputs near transitions in expected behavior.

**Mechanism:** For discrete cents choose adjacent values 9,999, 10,000 and 10,001, plus zero and negative inputs.

**Analogy:** Orders around a tiered-price threshold.

**Boundary:** Multiple factors, parsing and caller field selection require separate checks.

**Economics:** A few exact cases can expose costly threshold defects.

**Risk:** Test only whole dollars far from the threshold.

**Verification:** Check equality and both sides against authoritative policy.

**Common AI failure:** Treat greater-than and greater-or-equal as equivalent.

**K:** K4 · **Prerequisites:** K38-04,K40-02 · **Related:** K40-01,K40-05 · **Sources:** [SRC-002] · B · v0.16

## K40-04 · Property-based test

**Definition:** Check required properties over generated inputs.

**Mechanism:** Generate valid and boundary data, check relations, and record or shrink counterexamples.

**Analogy:** Check accounting conservation over generated orders.

**Boundary:** Finite samples are not universal proof; an incorrect function may satisfy a weak property.

**Economics:** Explore more data shapes, with investment in generators and oracles.

**Risk:** Generator misses equality and property checks only non-null.

**Verification:** Review generation distribution, independent anchors and failing seeds.

**Common AI failure:** Copy properties from implementation, creating circular evidence.

**K:** K4 · **Prerequisites:** K38-04,K40-02 · **Related:** K40-03,K40-05 · **Sources:** [SRC-002] · B · v0.16

## K40-05 · Mutation testing

**Definition:** Challenge test discrimination with controlled code changes.

**Mechanism:** Establish a passing baseline, run mutants, and record killed, surviving, invalid and equivalent categories.

**Analogy:** Change one ledger amount to challenge reconciliation.

**Boundary:** Score applies only to selected mutants and tests; equivalence may be undecidable.

**Economics:** Prioritize meaningful mutations of high-risk amount, authority and state rules.

**Risk:** Count an environmental failure as detection by a business assertion.

**Verification:** Inspect baseline and per-mutant logs, then review survivors.

**Common AI failure:** Game scores by deleting correct assertions or changing denominators incorrectly.

**K:** K4 · **Prerequisites:** K38-04,K40-01 · **Related:** K40-03,K40-04 · **Sources:** [SRC-002] · B · v0.16

## K40-06 · Combinatorial testing

**Definition:** Cover feasible factor-value combinations at a chosen interaction strength.

**Mechanism:** Pairwise designs cover each factor pair; three-way risks need more cases and explicit constraints.

**Analogy:** Experimental design over channels and delivery configurations.

**Boundary:** Two-way coverage cannot guarantee triggering three-way defects.

**Economics:** Reduce execution cost relative to the Cartesian product while identifying critical interactions.

**Risk:** Remove rare valid combinations or omit rejection of invalid ones.

**Verification:** Enumerate pairs and high-risk gaps against constraint sources.

**Common AI failure:** Claim four three-bit samples cover all eight configurations.

**K:** K4 · **Prerequisites:** K40-02,K40-03 · **Related:** K40-04,K40-05 · **Sources:** [SRC-002] · B · v0.16

## K41-01 · Code review

**Definition:** Evaluation of a change, its intent and dependencies by human or assisted reviewers.

**Mechanism:** Inspect diff, contracts, callers and failing cases; record actionable findings.

**Analogy:** Reviewing a purchasing contract and annexes.

**Boundary:** A diff does not cover all runtime configurations or historical data.

**Economics:** Early feedback reduces rework; deeper review consumes capacity.

**Risk:** Missing unchanged callers of shared code.

**Verification:** Verify frozen commit, scope, findings and re-tests.

**Common AI failure:** Review naming and formatting without tracing business effects.

**K:** K4 · **Prerequisites:** K38-01,K39-04 · **Related:** K41-04,K41-05 · **Sources:** [SRC-091], [SRC-002] · B · v0.17

## K41-02 · Static analysis

**Definition:** Analysis of program structure and properties without executing the business paths.

**Mechanism:** Use syntax trees, control flow or data flow to report candidate violations against rules.

**Analogy:** Inspecting a workflow diagram for missing checkpoints.

**Boundary:** Depends on model, rule and language; dynamic dispatch and unresolved edges may be missed.

**Economics:** Scales screening; false positives consume investigation time.

**Risk:** Interpreting no findings as no defects.

**Verification:** Use known counterexamples and inspect rule scope, config and omissions.

**Common AI failure:** Call text search complete data-flow analysis.

**K:** K4 · **Prerequisites:** K38-02,K40-01 · **Related:** K41-03,K41-04 · **Sources:** [SRC-018], [SRC-004] · B · v0.17

## K41-03 · Dynamic analysis

**Definition:** Analyze behavior and state through actual execution.

**Mechanism:** Control inputs and environment; inspect outputs, traces, persisted state and effects.

**Analogy:** Running specimens on a pilot production line.

**Boundary:** Only exercised conditions are observed; real external effects require authority.

**Economics:** Exposes integration failures difficult to infer structurally, at environment and execution cost.

**Risk:** Checking responses without ledger effects.

**Verification:** Observe independently; record input and version, replay against expectations.

**Common AI failure:** Inflate a simulated provider pass into production validation.

**K:** K4 · **Prerequisites:** K39-02,K40-04 · **Related:** K41-02,K42-03 · **Sources:** [SRC-018], [SRC-002] · B · v0.17

## K41-04 · Evidence chain

**Definition:** Traceable relationship from a claim to reproducible observations and conclusion.

**Mechanism:** Link authoritative rules, candidate identity, environment, input, oracle, results and exclusions.

**Analogy:** An accounting audit trail with source vouchers.

**Boundary:** A digest identifies bytes; an unsigned digest does not establish authorship or execution origin.

**Economics:** Reduces repeat investigation and version confusion at record-maintenance cost.

**Risk:** Applying tests from an old commit to a new artifact.

**Verification:** Repeat checks from raw records and verify digest and changes.

**Common AI failure:** Produce a polished audit table without raw observations.

**K:** K4 · **Prerequisites:** K38-04,K39-04 · **Related:** K41-01,K41-05 · **Sources:** [SRC-004], [SRC-091] · B · v0.17

## K41-05 · Independent review

**Definition:** Reassessment with meaningful separation of judgment and evidence paths.

**Mechanism:** Build counterexamples from authoritative rules, freeze acceptance material and separate judgment from author conclusions.

**Analogy:** Independent reconciliation and approval.

**Boundary:** Different models may share data, prompts and mistaken premises.

**Economics:** Reduces correlated misses at review-capacity and access-management cost.

**Risk:** Two reviewers accept the same incorrect specification.

**Verification:** Check authority, roles, raw counterexamples, first failure and re-tests.

**Common AI failure:** Claim independence solely from model brand diversity.

**K:** K4 · **Prerequisites:** K38-04,K40-05 · **Related:** K41-04,K42-04 · **Sources:** [SRC-091], [SRC-004] · B · v0.17

## K42-01 · Defect

**Definition:** An incorrect condition in specification, design, implementation or configuration.

**Mechanism:** Specific inputs or states activate latent faults and may produce erroneous internal states.

**Analogy:** An incorrect price formula.

**Boundary:** A defect may remain dormant; no observed failure does not prove absence.

**Economics:** Early discovery often reduces repair scope, depending on context.

**Risk:** Repairing a display symptom without fixing propagation.

**Verification:** Freeze the old version and reproduce deviation against an independent oracle.

**Common AI failure:** Name a customer symptom as the root cause.

**K:** K4 · **Prerequisites:** K38-01,K38-02 · **Related:** K42-02,K42-03 · **Sources:** [SRC-002], [SRC-163] · B · v0.17

## K42-02 · Failure

**Definition:** Externally observable service behavior deviating from its contract.

**Mechanism:** Internal errors propagate through ineffective controls to customers or dependents.

**Analogy:** A successful payment without order confirmation.

**Boundary:** An error can be contained before failure; an incident may include many failures.

**Economics:** Affects disruption, compensation and trust; actual loss requires verification.

**Risk:** Estimating customer loss solely from exception count.

**Verification:** Verify against contract, independent provider state and affected entities.

**Common AI failure:** Equate a healthy server with recovered customer state.

**K:** K4 · **Prerequisites:** K38-03,K39-03 · **Related:** K42-01,K42-04 · **Sources:** [SRC-015], [SRC-163] · B · v0.17

## K42-03 · RCA

**Definition:** Develop an evidenced explanation of failure propagation to select effective controls.

**Mechanism:** Compare competing hypotheses, timelines, mechanisms, counterevidence and controlled interventions.

**Analogy:** Testing several explanations for a supply shortage.

**Boundary:** Model experiments cannot exclude all production causes; sequence or correlation is not causation.

**Economics:** Avoids ineffective remediation and repeated incidents at investigation cost.

**Risk:** Forcing the earliest event to be the sole cause.

**Verification:** Inspect independent state, reproduced experiments, alternatives and unknown edges.

**Common AI failure:** Generate a confident causal chain from Five Whys without evidence.

**K:** K4 · **Prerequisites:** K41-03,K41-04 · **Related:** K42-01,K42-05 · **Sources:** [SRC-015], [SRC-163] · B · v0.17

## K42-04 · Postmortem

**Definition:** A post-incident record of evidence, learning and actionable follow-up.

**Mechanism:** Separate impact, factual timeline, hypotheses, containment, recovery and owned actions.

**Analogy:** Cross-functional review of a major delivery failure.

**Boundary:** Blamelessness does not remove accountability; publication does not prove remediation effectiveness.

**Economics:** Improves reporting and recurrence controls, requiring investment.

**Risk:** Hide bad news under blame or lose ownership under misapplied blamelessness.

**Verification:** Check evidence sources, unknowns, deadlines and validation records.

**Common AI failure:** Invent missing timeline details and motives.

**K:** K4 · **Prerequisites:** K41-04,K42-03 · **Related:** K42-02,K42-05 · **Sources:** [SRC-015], [SRC-163] · B · v0.17

## K42-05 · Corrective and preventive action

**Definition:** Verifiable actions addressing causes of known problems and similar potential risks.

**Mechanism:** Define correction, prevention, owner, deployment and effectiveness evidence separately.

**Analogy:** Supplier remediation and checking other lots.

**Boundary:** Ticket closure does not establish deployment or effectiveness; terminology varies by framework.

**Economics:** Invest in prevention, detection and recovery to reduce future loss.

**Risk:** Add monitoring without testing alert response.

**Verification:** Original counterexample, adjacent paths, independent restoration drill and periodic retest.

**Common AI failure:** Treat merged-code counts as remediation outcomes.

**K:** K4 · **Prerequisites:** K39-04,K42-03 · **Related:** K19-03,K42-04 · **Sources:** [SRC-015], [SRC-163] · B · v0.17

## K43-01 · Threat

**Definition:** An event or actor behavior that may harm an asset.

**Mechanism:** Describe a scenario using assets, reachability conditions and possible effects.

**Analogy:** A possible supply interruption.

**Boundary:** A threat is neither an observed incident nor a vulnerability.

**Economics:** Shapes risk priorities and prevention investment.

**Risk:** Overlooking internal mistakes and supplier failures.

**Verification:** List assets and assumptions; check reachability and effects.

**Common AI failure:** Treating a generic risk list as a system-specific threat model.

**K:** K4 · **Prerequisites:** K09-01,K41-04 · **Related:** K43-02,K43-05 · **Sources:** [SRC-164], [SRC-004] · B · v0.18

## K43-02 · Vulnerability

**Definition:** A weakness that can enable violation of a protection property.

**Mechanism:** A weakness interacts with trigger conditions, privileges and assets.

**Analogy:** A warehouse failing to verify pickup authority.

**Boundary:** Existence does not establish exploitation; exposure depends on context.

**Economics:** Remediation costs and exposure before repair.

**Risk:** Treating no scanner findings as absence of vulnerabilities.

**Verification:** Verify version, control paths and isolated counterexamples.

**Common AI failure:** Searching keywords without checking business effects.

**K:** K4 · **Prerequisites:** K38-01,K41-02 · **Related:** K43-01,K43-03 · **Sources:** [SRC-003], [SRC-164] · B · v0.18

## K43-03 · Attack surface

**Definition:** The set of interaction paths through which principals can influence system behavior.

**Mechanism:** Identify entry points, reachable effects, service privileges and dependencies.

**Analogy:** Warehouse doors and other goods-transfer paths.

**Boundary:** Path count alone cannot quantify risk; reachable effects determine impact.

**Economics:** Removing unnecessary capability can reduce review and maintenance cost.

**Risk:** Missing jobs, tools, exports and pipelines.

**Verification:** Trace backward from assets and forward from entry points against configuration.

**Common AI failure:** Counting public URLs only.

**K:** K4 · **Prerequisites:** K08-02,K41-04 · **Related:** K43-02,K43-04 · **Sources:** [SRC-164], [SRC-003] · B · v0.18

## K43-04 · Trust boundary

**Definition:** A point where identity, privilege, responsibility or trust assumptions change.

**Mechanism:** Verify crossing data and capabilities according to origin and destination.

**Analogy:** Custody changes at a warehouse handover.

**Boundary:** Network boundaries are not equivalent to business authorization boundaries.

**Economics:** Clear boundaries help limit impact and allocate responsibility.

**Risk:** Internal services overtrust caller-supplied fields.

**Verification:** Draw flows and verify principal, resource, action and validity.

**Common AI failure:** Treating private networking as trusted identity.

**K:** K4 · **Prerequisites:** K06-04,K09-01 · **Related:** K43-03,K44-02 · **Sources:** [SRC-164], [SRC-003] · B · v0.18

## K43-05 · Threat modeling

**Definition:** A continuing process of modeling, assessing and validating system security scenarios.

**Mechanism:** Scope the system, identify threats, assign controls, verify and update assumptions.

**Analogy:** Scenario review before manufacturing.

**Boundary:** STRIDE classification or a diagram cannot guarantee completeness.

**Economics:** Early design changes may reduce later rework.

**Risk:** Ignoring legacy entry points and unproven controls.

**Verification:** Compare diagrams to configuration and construct counterexamples for claims.

**Common AI failure:** Copying a checklist and declaring modeling complete.

**K:** K4 · **Prerequisites:** K43-01,K43-04 · **Related:** K43-03,K43-06 · **Sources:** [SRC-164], [SRC-004] · B · v0.18

## K43-06 · Defense in depth

**Definition:** Multiple controls reduce asset harm from a single failure.

**Mechanism:** Authentication, authorization, constraints, monitoring and recovery discharge different obligations.

**Analogy:** Warehouse credential checks, stock ledger and stocktake.

**Boundary:** Common failures invalidate simple multiplication; monitoring may not prevent immediate harm.

**Economics:** Compare marginal benefits with friction and common risk.

**Risk:** Two layers depend on the same faulty configuration.

**Verification:** Test single and common failures and independent effect evidence.

**Common AI failure:** Using control count as evidence of effectiveness.

**K:** K4 · **Prerequisites:** K43-04,K43-05 · **Related:** K44-05,K42-05 · **Sources:** [SRC-003], [SRC-004], [SRC-164] · B · v0.18

## K44-01 · Authentication

**Definition:** Establishing a principal's identity or verifying required credentials.

**Mechanism:** Trusted issuers and verifiers associate credentials with a stable principal.

**Analogy:** A bank verifies a visitor's identity.

**Boundary:** Authentication strength does not determine object permissions.

**Economics:** Recovery and reauthentication add friction; reliable identity reduces impersonation harm.

**Risk:** Weak recovery can bypass normal login protections.

**Verification:** Test login, recovery, principal identifiers and invalidation.

**Common AI failure:** Trusting a client-supplied user ID.

**K:** K4 · **Prerequisites:** K15-05,K43-04 · **Related:** K44-02,K44-03 · **Sources:** [SRC-003], [SRC-166] · B · v0.19

## K44-02 · Authorization

**Definition:** Determining whether a principal may act on a resource under given conditions.

**Mechanism:** Combine trusted identity, action, resource ownership and current policy.

**Analogy:** A bank authorizes withdrawal from a specific account.

**Boundary:** Role or token scope alone does not prove resource authority.

**Economics:** Fine-grained grants limit cross-store harm but add policy costs.

**Risk:** Checking only the UI or one endpoint.

**Verification:** Test positive and negative matrices plus persisted effects; check current authority separately at submission, execution and new result delivery.

**Common AI failure:** Equating authentication with authorization.

**K:** K4 · **Prerequisites:** K44-01,K43-04 · **Related:** K44-05,K44-06 · **Sources:** [SRC-003], [SRC-168] · B · v0.60

## K44-03 · Session

**Definition:** State or mechanisms linking authentication to subsequent interaction.

**Mechanism:** Random session identifiers or validated tokens associate state and lifecycle.

**Analogy:** A time-limited visitor pass.

**Boundary:** A session does not guarantee current authority.

**Economics:** Lifetime affects refresh load and stale-authority windows.

**Risk:** Residual sessions after revocation or logout.

**Verification:** Verify expiry, logout, recovery and revocation propagation.

**Common AI failure:** Testing successful login only.

**K:** K4 · **Prerequisites:** K44-01,K43-04 · **Related:** K44-04,K44-02 · **Sources:** [SRC-003], [SRC-166] · B · v0.19

## K44-04 · Token

**Definition:** Protocol material representing identity or access capability.

**Mechanism:** Validate type, issuer, audience, lifetime and protocol requirements.

**Analogy:** An authorization ticket with scope and lifetime.

**Boundary:** Signing is not encryption; ID and access tokens are not interchangeable.

**Economics:** Scope and short lifetime reduce exposure but increase administration.

**Risk:** Wrong audience or tokens recorded in logs.

**Verification:** Use mature libraries, negative cases and secret-log checks.

**Common AI failure:** Trusting JWT claims after decoding alone.

**K:** K4 · **Prerequisites:** K44-01,K09-01 · **Related:** K44-03,K44-05 · **Sources:** [SRC-166], [SRC-003] · B · v0.19

## K44-05 · Least privilege

**Definition:** Granting only capabilities required for a specific duty.

**Mechanism:** Restrict actions, objects, fields, time, delegation and effects.

**Analogy:** A worker can collect only the goods required for a shift.

**Boundary:** Finer granularity is not automatically safer; misconfiguration and common failures remain.

**Economics:** Reduce maximum exposure while increasing credential and policy maintenance.

**Risk:** Robots inherit all human administrator privileges.

**Verification:** Calculate policy exposure bounds and verify out-of-scope denial.

**Common AI failure:** Relying only on prompting to restrict tools.

**K:** K4 · **Prerequisites:** K44-02,K43-06 · **Related:** K44-04,K44-06 · **Sources:** [SRC-166], [SRC-003] · B · v0.19

## K44-06 · Tenant isolation

**Definition:** Restricting access to and effects on other tenants' private resources.

**Mechanism:** Use authoritative membership and ownership to constrain queries, jobs and delivery.

**Analogy:** Separate stores' stock and customer files.

**Boundary:** Shared databases can isolate; separate databases can still be misrouted.

**Economics:** Limit data exposure; isolation design adds cost.

**Risk:** Missing tenant scope in lists, exports or jobs.

**Verification:** Two-tenant fixtures, revocation, actual results and persistence checks.

**Common AI failure:** Using a request-supplied store ID as proof of membership.

**K:** K4 · **Prerequisites:** K44-02,K15-03 · **Related:** K44-05,K43-04 · **Sources:** [SRC-003], [SRC-168] · B · v0.19

## K45-01 · Injection

**Definition:** Untrusted values alter interpreter control semantics.

**Mechanism:** Fix structure, bind values separately, constrain structural choices.

**Analogy:** Invoice notes cannot change payment instructions.

**Boundary:** Binding does not grant object authority or bind arbitrary SQL structure.

**Economics:** Shared query interfaces reduce repeated review; least privilege constrains harm.

**Risk:** Dynamic native queries bypass shared controls.

**Verification:** Verify binding with ordinary punctuation and actual query paths.

**Common AI failure:** Treating an ORM or filtering as sufficient evidence.

**K:** K4 · **Prerequisites:** K17-06,K43-04 · **Related:** K45-06,K45-04 · **Sources:** [SRC-169] · B · v0.20

## K45-02 · XSS

**Definition:** Untrusted content enters executable or dangerous browser contexts.

**Mechanism:** Use safe text APIs; sanitize required rich content to policy.

**Analogy:** A typesetter treats copy as content rather than instructions.

**Boundary:** HTML text escaping does not generalize to URL or script contexts.

**Economics:** Shared renderers reduce maintenance; rich-text policies affect expressiveness.

**Risk:** Imported content and staff renderers are overlooked.

**Verification:** Inspect markup and browser effects on every rendering path in isolation.

**Common AI failure:** Assuming CSP alone solves all XSS.

**K:** K4 · **Prerequisites:** K43-04,K44-03 · **Related:** K45-03,K45-06 · **Sources:** [SRC-170] · B · v0.20

## K45-03 · CSRF

**Definition:** Unintended operations caused by ambient credentials and insufficient request-intent defenses.

**Mechanism:** Combine framework request defenses, origin checks and cookie policies for session writes.

**Analogy:** A badge does not approve every transaction.

**Boundary:** Non-ambient credential APIs differ; XSS may undermine defenses.

**Economics:** Shared frameworks reduce omissions; legitimate cross-site integrations need design.

**Risk:** Mistaking CORS read restrictions for write defenses.

**Verification:** Verify request policy, legitimate interactions and actual denied effects.

**Common AI failure:** Checking only response readability.

**K:** K4 · **Prerequisites:** K44-01,K44-03 · **Related:** K45-02,K45-04 · **Sources:** [SRC-171] · B · v0.20

## K45-04 · BOLA

**Definition:** Failure to enforce the current actor's authority over a specific object.

**Mechanism:** Derive scope from trusted actor and resource records and preserve it at effect time.

**Analogy:** An employee badge grants no access to another branch ledger.

**Boundary:** Random IDs and parameterized queries provide no authorization.

**Economics:** Shared resource policies reduce omissions; field minimization constrains harm.

**Risk:** Search, exports, attachments and jobs omit authority checks.

**Verification:** Check actual content, files and durable records in cross-shop negative tests.

**Common AI failure:** Testing roles only on detail endpoints.

**K:** K4 · **Prerequisites:** K44-02,K44-06 · **Related:** K45-01,K45-03 · **Sources:** [SRC-003], [SRC-174] · B · v0.20

## K45-05 · SSRF

**Definition:** A server is induced to access network resources outside business policy.

**Mechanism:** Constrain actual destinations and independently limit reach via egress and authority.

**Analogy:** A purchasing agent cannot access internal files on a supplier's instruction.

**Boundary:** Fixed partners and arbitrary URLs differ in policy complexity.

**Economics:** Restricted import reduces verification cost at a convenience trade-off.

**Risk:** Checking input text without constraining actual connections.

**Verification:** Verify network policy and resource budgets in authorized isolation.

**Common AI failure:** Using a homemade URL blacklist as the sole control.

**K:** K4 · **Prerequisites:** K43-04,K44-05 · **Related:** K45-06,K43-06 · **Sources:** [SRC-172] · B · v0.20

## K45-06 · Input validation

**Definition:** Checking input shape and permitted business range.

**Mechanism:** Validate type, length and format at entry; check rules against authoritative state.

**Analogy:** Receiving checks specifications and purchase orders.

**Boundary:** Valid format does not imply authority or replace output or execution controls.

**Economics:** Excessive restrictions reduce legitimate success; budgets limit processing cost.

**Risk:** Rejecting legitimate multilingual characters while missing semantic errors.

**Verification:** Test boundaries, legal punctuation, business state and resource limits.

**Common AI failure:** Using one character filter for every context.

**K:** K4 · **Prerequisites:** K11-02,K43-04 · **Related:** K45-01,K45-05 · **Sources:** [SRC-169], [SRC-003] · B · v0.20

## K46-01 · Encryption

**Definition:** Transform plaintext into ciphertext recoverable with authorized key use.

**Mechanism:** Authenticated encryption verifies ciphertext and associated data; observe nonce and key-use limits.

**Analogy:** A locked box with a seal bound to its identifier.

**Boundary:** Decryption capability cannot replace business authorization; associated data are public.

**Economics:** Field controls increase query, indexing and recovery costs.

**Risk:** Shared authority over keys and ciphertext; incorrect object binding.

**Verification:** Check independent object IDs, tamper rejection and legitimate recovery.

**Common AI failure:** Treating Base64 or an arbitrary encryption mode as proof of confidentiality and integrity.

**K:** K3 · **Prerequisites:** K43-04,K44-02 · **Related:** K46-04,K46-03 · **Sources:** [SRC-175], [SRC-177] · B · v0.21

## K46-02 · Hashing

**Definition:** Map arbitrary-length input to a fixed-length digest.

**Mechanism:** Cryptographic hashing requires computational resistance to preimages, collisions and related attacks.

**Analogy:** A file fingerprint.

**Boundary:** An untrusted file and digest can be replaced together; hashing is not reversible encryption.

**Economics:** Low-cost artifact verification still requires a trusted manifest.

**Risk:** Equating matching digests with publisher identity or low-entropy data secrecy.

**Verification:** Compare with a trusted manifest and test modified files.

**Common AI failure:** Storing passwords using plain fast SHA-256.

**K:** K3 · **Prerequisites:** K43-04 · **Related:** K46-03,K46-05 · **Sources:** [SRC-175], [SRC-176] · B · v0.21

## K46-03 · Digital signature

**Definition:** Generate a message signature with a private key for verification with the corresponding public key.

**Mechanism:** Verify covered bytes and trusted public-key binding; shared-secret MAC is distinct.

**Analogy:** A document seal with verifiable provenance.

**Boundary:** A signature does not prove defect-free code, unique delivery or real-world identity.

**Economics:** Multiple parties can verify release evidence; signing authority needs governance.

**Risk:** Wrong public key, environment or signature coverage.

**Verification:** Check trusted public key, actual message and invalid-signature rejection.

**Common AI failure:** Treating a valid signature as business authorization.

**K:** K3 · **Prerequisites:** K46-02,K44-01 · **Related:** K46-01,K46-04 · **Sources:** [SRC-175], [SRC-031] · B · v0.21

## K46-04 · Key management

**Definition:** Manage key generation, authorization, use, rotation, recovery and destruction.

**Mechanism:** Bind key versions to data; separate key authority; verify dependencies and recovery before retirement.

**Analogy:** Changing warehouse keys must account for access to old stock.

**Boundary:** Credential revocation differs from decrypting historical data; compromise needs incident response.

**Economics:** Budget KMS calls, migration, backup retention and restoration.

**Risk:** Unreadable old backups; unrestricted authority decrypts all data.

**Verification:** Independently restore old backups, verify new writes and revocation logs.

**Common AI failure:** Treating environment-variable updates as completed rotation.

**K:** K3 · **Prerequisites:** K46-01,K44-05 · **Related:** K46-03,K46-05 · **Sources:** [SRC-175], [SRC-177], [SRC-178] · B · v0.21

## K46-05 · Password storage

**Definition:** Store password-verification information using salted, configurable-cost password hashing.

**Mechanism:** Random per-account salt; mature library manages format and cost; verify input without recovering it.

**Analogy:** Keep a verifiable result rather than the original key.

**Boundary:** Weak passwords remain guessable; salts need not be secret; online attacks need other controls.

**Economics:** Compute and memory costs affect peak login capacity.

**Risk:** Fast plain hashing, plaintext logging, inappropriate cost reduction.

**Verification:** Review library settings, random salts, correct and wrong inputs, and resource measurements.

**Common AI failure:** Claiming that any hash is sufficiently safe.

**K:** K3 · **Prerequisites:** K46-02,K44-01 · **Related:** K46-04,K43-06 · **Sources:** [SRC-176] · B · v0.21

## K47-01 · SBOM

**Definition:** Machine-readable inventory of software components and associated information.

**Mechanism:** Associate resolution or inspection results with an artifact digest and generation time.

**Analogy:** A bill of materials for batch recalls.

**Boundary:** Inventory is not integrity evidence; source inventory may miss runtime components.

**Economics:** Reduces labor locating affected assets.

**Risk:** Stale inventory or missing transitive components.

**Verification:** Trace dependency paths and coverage gaps for a deployed digest and advisory.

**Common AI failure:** Treating declarations as a complete production SBOM.

**K:** K4 · **Prerequisites:** K46-02 · **Related:** K47-02,K47-04 · **Sources:** [SRC-182] · B · v0.22

## K47-02 · Dependency vulnerability

**Definition:** Security defect in a third-party component that may affect consumers.

**Mechanism:** Assess impact using version, dependency paths, deployment and exposure.

**Analogy:** Component recall.

**Boundary:** No advisory does not prove safety; reachability inference is bounded.

**Economics:** Fix cost and customer risk jointly inform priority.

**Risk:** Scanning only main misses older production services.

**Verification:** Trace advisory to deployed versions and revalidate.

**Common AI failure:** Equating scanner severity with business loss.

**K:** K4 · **Prerequisites:** K43-04,K47-01 · **Related:** K47-05 · **Sources:** [SRC-182] · B · v0.22

## K47-03 · Secrets management

**Definition:** Separated lifecycle management of build, release and runtime credentials.

**Mechanism:** Constrain reads, issuance, use, revocation, rotation and log exposure.

**Analogy:** Separate warehouse, acceptance and payment authority.

**Boundary:** Environment isolation still requires identity and permission verification.

**Economics:** Reduces single-failure harm while increasing operational coordination.

**Risk:** Untrusted test jobs inherit production secrets.

**Verification:** Verify low-privilege test identities cannot sign or deploy.

**Common AI failure:** Hiding variable display while ignoring job access.

**K:** K4 · **Prerequisites:** K46-04,K44-02 · **Related:** K47-04,K47-06 · **Sources:** [SRC-004], [SRC-179] · B · v0.22

## K47-04 · Build provenance

**Definition:** Verifiable statement about artifact builder, inputs, process and outputs.

**Mechanism:** Bind subject digest and issue through trusted mechanisms; verifier checks policy.

**Analogy:** An authenticated production batch record.

**Boundary:** Provenance existence does not imply hardened build or safe content.

**Economics:** Reduces incident tracing and replacement verification costs.

**Risk:** Editable statement replaced together with artifact.

**Verification:** Check issuer, allowed inputs and actual digest; run negative cases.

**Common AI failure:** Claiming SLSA conformity from a JSON filename.

**K:** K4 · **Prerequisites:** K46-02,K46-03 · **Related:** K47-01,K47-06 · **Sources:** [SRC-180], [SRC-181] · B · v0.22

## K47-05 · SSDF

**Definition:** NIST framework of secure software development practices.

**Mechanism:** Organizational preparation, software protection, secure production and vulnerability response.

**Analogy:** A continuous quality management system.

**Boundary:** A tool or completed checklist does not establish conformity.

**Economics:** Risk tiers constrain governance costs.

**Risk:** Written policy bypassed in actual pipelines.

**Verification:** Exercise failure cases for critical controls and record owners.

**Common AI failure:** Replacing implementation evidence with a pass screenshot.

**K:** K4 · **Prerequisites:** K43-04,K47-02 · **Related:** K47-03,K47-04 · **Sources:** [SRC-004] · B · v0.22

## K47-06 · Signature verification

**Definition:** Verify signed content and its signer association using a trusted public key.

**Mechanism:** Check cryptographic validity, signer authorization and subject digest separately.

**Analogy:** Check an acceptance seal, authority and batch number.

**Boundary:** A valid signature does not establish approved version or correct behavior.

**Economics:** Low-cost origin checks require trust-root maintenance.

**Risk:** A valid statement refers to modified actual bytes.

**Verification:** Run L47-02 approved, wrong input, unknown key and changed-file cases.

**Common AI failure:** Treating signature success as release authorization.

**K:** K4 · **Prerequisites:** K46-03,K46-02 · **Related:** K47-04 · **Sources:** [SRC-180], [SRC-181] · B · v0.22

## K48-01 · Data classification

**Definition:** Rules for organizing data by sensitivity, purpose and responsibility.

**Mechanism:** Bind field classification to access, logging, transfer and retention controls.

**Analogy:** Inventory separated by hazard and handling requirements.

**Boundary:** Fields in one order can have different classifications; labels do not determine legal duties.

**Economics:** Reduces excessive access, investigation and cleanup costs.

**Risk:** Whole objects leak into low-sensitivity logs.

**Verification:** Sample actual field flows against classification policy.

**Common AI failure:** Labeling databases while missing exports and caches.

**K:** K4 · **Prerequisites:** K19-04,K43-04 · **Related:** K48-02,K48-03 · **Sources:** [SRC-183] · B · v0.23

## K48-02 · Data minimization

**Definition:** Restrict data processing to what is needed for a confirmed purpose.

**Mechanism:** Validate necessity per field, limit copies and retention, and review cleanup.

**Analogy:** A courier carries only necessary delivery information.

**Boundary:** Pseudonymization is not necessarily anonymization; retention needs separate assessment.

**Economics:** Reduces storage, exposure and disposition costs while potentially reducing analytic granularity.

**Risk:** Keeping every event indefinitely for possible future use.

**Verification:** Inspect output fields, logs and retention settings; assess necessity.

**Common AI failure:** Treating consent as unlimited permission for data use.

**K:** K4 · **Prerequisites:** K48-01,K19-05 · **Related:** K48-03,K44-05 · **Sources:** [SRC-183], [SRC-184] · B · v0.23

## K48-03 · Privacy by design

**Definition:** Embed privacy goals and verifiable constraints into design and default settings.

**Mechanism:** Use data maps, purpose rules, rights workflows and recovery gates across the lifecycle.

**Analogy:** Fire exits planned before construction.

**Boundary:** Technical evidence does not replace jurisdictional applicability assessment.

**Economics:** Early prevention can reduce cross-system remediation costs.

**Risk:** Old backups, indexes or messages resurrect deleted data.

**Verification:** Restore in isolation, replay dispositions, and verify other subjects and retention exceptions.

**Common AI failure:** Editing privacy policy text without changing data flow.

**K:** K4 · **Prerequisites:** K19-03,K48-02 · **Related:** K48-05,K44-02 · **Sources:** [SRC-183], [SRC-187] · B · v0.23

## K48-04 · PCI scope

**Definition:** Determine payment security and validation scope from actual data and system connections.

**Mechanism:** Map payment pages, servers, scripts, logs, providers and responsibilities.

**Analogy:** Outsourced shipping still requires carrier responsibilities and handoffs.

**Boundary:** Hosted payment may reduce direct scope without eliminating merchant duties.

**Economics:** Reduced exposure may lower some control costs; vendor oversight still costs money.

**Risk:** Support logs or scripts introduce unexpected card-data exposure.

**Verification:** Validate actual integration and acquirer requirements with qualified specialists.

**Common AI failure:** Assuming PCI compliance based only on payment brand.

**K:** K4 · **Prerequisites:** K43-04,K48-01 · **Related:** K48-03,K47-03 · **Sources:** [SRC-185] · B · v0.23

## K48-05 · Incident response

**Definition:** Contain, investigate, decide, communicate and review privacy or security incidents.

**Mechanism:** Record awareness time, evidence, impact, owners, applicable rules and recovery results.

**Analogy:** Emergency incident command and subsequent evidence review.

**Boundary:** Notification deadlines and thresholds depend on applicable rules and events.

**Economics:** Timely containment can limit harm; investigation and notification require resources.

**Risk:** Investigators copy leaked data into additional chat systems.

**Verification:** Rehearse detection, isolation, specialist escalation, notification decisions and recovery.

**Common AI failure:** Applying one 72-hour timer to all incidents without conditions.

**K:** K4 · **Prerequisites:** K43-05,K48-03 · **Related:** K48-01,K19-03 · **Sources:** [SRC-183], [SRC-004] · B · v0.23

## K48-06 · IP

**Definition:** Manage provenance and permissions for works, code, assets and models.

**Mechanism:** Record license version, origin, permitted use, distribution and dispute handling.

**Analogy:** Licensing photos for specified advertising and print uses.

**Boundary:** Privacy consent, contractual permission and IP licenses are distinct.

**Economics:** Reduces replacement, takedown and dispute costs.

**Risk:** Treating publicly readable material as automatically trainable or redistributable.

**Verification:** Compare original permissions with intended use; escalate uncertainty.

**Common AI failure:** AI infers a license without checking original text or version.

**K:** K4 · **Prerequisites:** K47-01,K48-01 · **Related:** K48-02,K48-03 · **Sources:** [SRC-004] · B · v0.23

## K49-01 · Latency

**Definition:** Elapsed time between defined operation boundaries.

**Mechanism:** Distinguish waiting, processing, network and client stages.

**Analogy:** Time from joining a line to receiving goods.

**Boundary:** Separate acknowledgment from completion; parallel stages cannot simply be added.

**Economics:** Waiting affects completion and resource occupancy.

**Risk:** Measuring only backend time or successful requests.

**Verification:** Record end-to-end time by fixed journey, window and segment.

**Common AI failure:** Treating an early return as completion.

**K:** K4 · **Prerequisites:** K03-01,K03-03 · **Related:** K49-02,K49-03 · **Sources:** [SRC-007], [SRC-064] · B · v0.24

## K49-02 · Throughput

**Definition:** Work completed per unit time.

**Mechanism:** Count arrivals, completions and qualified outcomes separately.

**Analogy:** Qualified parcels packed per hour.

**Boundary:** Accepted requests and successful tasks differ.

**Economics:** Determines capacity and unit cost.

**Risk:** Counting fast rejection as useful output.

**Verification:** Check completion events, correctness and observation window.

**Common AI failure:** Reporting only requests sent.

**K:** K4 · **Prerequisites:** K03-01,K02-03 · **Related:** K49-01,K49-06 · **Sources:** [SRC-007] · B · v0.24

## K49-03 · Percentile latency

**Definition:** A specified quantile of latency observations.

**Mechanism:** Sort observations or use mergeable distribution summaries.

**Analogy:** Ranking customer waiting times.

**Boundary:** Small samples, mix shifts and omitted timeouts distort estimates.

**Economics:** Reveals tail impact and target attainment.

**Risk:** Averaging node p95 values incorrectly.

**Verification:** Retain counts, buckets, windows, errors and quantile method.

**Common AI failure:** Removing failed samples to improve metrics.

**K:** K4 · **Prerequisites:** K49-01 · **Related:** K49-02,K49-04 · **Sources:** [SRC-007] · B · v0.24

## K49-04 · Benchmark

**Definition:** Repeatable performance comparison under specified conditions.

**Mechanism:** Fix workload, version, environment and acceptance expectations; record distributions.

**Analogy:** Comparing vehicles on the same track.

**Boundary:** Synthetic load is not automatically representative of production.

**Economics:** Avoids misguided procurement and optimization spending.

**Risk:** Closed-loop load may reduce arrival rate during congestion.

**Verification:** Repeat trials and check scheduled, sent and completed times.

**Common AI failure:** Silently changing data or error filters.

**K:** K4 · **Prerequisites:** K49-01,K49-02 · **Related:** K49-03,K49-05 · **Sources:** [SRC-007] · B · v0.24

## K49-05 · Bottleneck

**Definition:** A constraint limiting target output under a given workload.

**Mechanism:** Critical-path waits or shared-resource saturation constrain completions.

**Analogy:** The constrained station in a production line.

**Boundary:** Bottlenecks migrate with load and optimization.

**Economics:** Prioritize investments removing measured constraints.

**Risk:** Mistaking the highest cumulative CPU function for the end-to-end bottleneck.

**Verification:** Compare waits, critical path and before/after outcomes.

**Common AI failure:** Upgrading all machines without locating the constraint.

**K:** K4 · **Prerequisites:** K03-01,K18-03 · **Related:** K49-04,K49-06 · **Sources:** [SRC-007], [SRC-188] · B · v0.24

## K49-06 · Little's law

**Definition:** In a stable boundary, mean population equals flow rate times mean residence time.

**Mechanism:** Use consistent long-run measures L=λW.

**Analogy:** Warehouse work-in-process, flow and residence time.

**Boundary:** Do not mix transient windows or inconsistent ingress/egress denominators.

**Economics:** Estimates in-flight resources and waiting occupancy.

**Risk:** Mistaking the relation for a server capacity formula.

**Verification:** Check boundary, stability, time units and flow rate.

**Common AI failure:** Multiplying peak arrivals by steady-state mean time.

**K:** K4 · **Prerequisites:** K49-01,K49-02 · **Related:** K49-03,K49-05 · **Sources:** [SRC-007] · B · v0.24

## K50-01 · Horizontal scaling

**Definition:** Adding nodes that cooperate to process a class of work.

**Mechanism:** Parallel independent resources, bounded by shared dependencies and coordination.

**Analogy:** Adding packing stations.

**Boundary:** Shared access, hotspots and local state limit gains.

**Economics:** Adds capacity along with operating and coordination costs.

**Risk:** Assuming throughput scales linearly with node count.

**Verification:** Measure scaling under equal data, load, failure and quality constraints.

**Common AI failure:** Ignoring connection pools multiplying with replicas.

**K:** K4 · **Prerequisites:** K49-02,K49-06 · **Related:** K50-02,K50-03 · **Sources:** [SRC-018], [SRC-189] · B · v0.25

## K50-02 · Vertical scaling

**Definition:** Increasing resource capability within one node.

**Mechanism:** Add CPU, memory or storage to relieve a specific node constraint.

**Analogy:** Replacing a packing machine with a larger one.

**Boundary:** Locks, machine ceilings and the same failure domain remain.

**Economics:** May avoid migration work but increase unit resource prices.

**Risk:** Buying larger instances before identifying the bottleneck.

**Verification:** Compare resource curves and costs for the same workload.

**Common AI failure:** Treating twice the cores as twice the qualified throughput.

**K:** K4 · **Prerequisites:** K49-04,K49-06 · **Related:** K50-01,K50-03 · **Sources:** [SRC-018], [SRC-189] · B · v0.25

## K50-03 · Load balancing

**Definition:** Assigning requests or work to available processors.

**Mechanism:** Select destinations from health, weights, connections or load signals.

**Analogy:** Directing shoppers to checkout lanes.

**Boundary:** Cannot remove shared database bottlenecks; state and work costs vary.

**Economics:** Improves utilization and affects failover capability.

**Risk:** Removing healthy nodes incorrectly or creating hotspots.

**Verification:** Test traffic distribution, readiness, draining and failover.

**Common AI failure:** Equating healthy probes with successful business outcomes.

**K:** K4 · **Prerequisites:** K50-01,K49-02 · **Related:** K50-04,K50-05 · **Sources:** [SRC-189] · B · v0.25

## K50-04 · Queueing

**Definition:** The structure and phenomenon of work waiting for service.

**Mechanism:** Backlog changes by arrivals minus completions and explicit removals.

**Analogy:** Goods waiting for packing.

**Boundary:** Buffering cannot remedy sustained undercapacity; jobs may differ in cost.

**Economics:** Waiting increases user time, storage and recovery costs.

**Risk:** Unbounded backlog or silently lost accepted work.

**Verification:** Check count conservation, age, completion rate and net drainage.

**Common AI failure:** Treating a bigger queue as more processing capacity.

**K:** K4 · **Prerequisites:** K49-01,K49-02 · **Related:** K50-05,K50-03 · **Sources:** [SRC-007], [SRC-189] · B · v0.25

## K50-05 · Backpressure

**Definition:** Feedback from downstream congestion that constrains upstream submissions or concurrency.

**Mechanism:** Use queue, credit or rejection feedback to bound in-flight work.

**Analogy:** A full warehouse asks suppliers to slow deliveries.

**Boundary:** Static throttling need not include feedback; accepted financial jobs must be preserved.

**Economics:** Reduces wasted processing and overload recovery costs.

**Risk:** Bad retries, feedback delay and oscillation.

**Verification:** Induce controlled overload and reconcile arrivals, rejection, completion, backlog and correctness.

**Common AI failure:** Unbounded retries or counting rejection as success.

**K:** K4 · **Prerequisites:** K50-04,K49-02 · **Related:** K50-03,K50-01 · **Sources:** [SRC-189] · B · v0.25

## K50-06 · Cache invalidation

**Definition:** Determining when a cached result may no longer be used.

**Mechanism:** TTL, eviction, version checks and bounded refresh manage staleness.

**Analogy:** Replacing outdated printed price lists.

**Boundary:** Eviction can race with refill; cache cannot replace authoritative permissions or amounts.

**Economics:** Caching reduces repeated reads; cold starts may amplify demand.

**Risk:** Stale prices, revocation lag and cold-cache overload.

**Verification:** Test update/refill interleavings, cold cache, authorization and money invariants.

**Common AI failure:** Treating a high hit rate as proof of safety and correctness.

**K:** K4 · **Prerequisites:** K50-01,K49-02 · **Related:** K50-04,K50-05 · **Sources:** [SRC-007], [SRC-189] · B · v0.25

## K51-01 · Log

**Definition:** A discrete event record with time and context.

**Mechanism:** Use stable event semantics and fields, query by time and correlation key.

**Analogy:** A warehouse activity journal.

**Boundary:** A success log does not guarantee commit; records can be lost.

**Economics:** Trade diagnostic value against storage and query costs.

**Risk:** Sensitive fields and semantic drift.

**Verification:** Induce rollback and compare logs with independent reads and actual state.

**Common AI failure:** Treating a success response or log as a completed financial effect.

**K:** K4 · **Prerequisites:** K51-06 · **Related:** K51-03,K51-04 · **Sources:** [SRC-007] · B · v0.26

## K51-02 · Metric

**Definition:** Numerical values or distributions aggregated over time.

**Mechanism:** Counters, gauges, histograms and bounded attribute combinations.

**Analogy:** Sales reports grouped by category.

**Boundary:** Unequal denominators or incompatible buckets cannot simply be averaged.

**Economics:** Cardinality and collection frequency affect cost.

**Risk:** Treating missing data as zero or adding high-cardinality IDs.

**Verification:** Compare raw requests with aggregate counts and test resets and missing data.

**Common AI failure:** Averaging instance percentiles and ignoring lost labels.

**K:** K4 · **Prerequisites:** K51-06 · **Related:** K51-05,K51-01 · **Sources:** [SRC-007], [SRC-191] · B · v0.26

## K51-03 · Distributed tracing

**Definition:** Representing related operations in an execution as a span network.

**Mechanism:** Propagate context; record parent relationships, links and timing.

**Analogy:** Following a parcel through workstations.

**Boundary:** Parallel spans cannot be summed; sampling cannot cover every request.

**Economics:** Reduces investigation time while increasing collection cost.

**Risk:** Missing spans, clock skew and sensitive attributes.

**Verification:** Compare spans, releases and known waits for controlled requests.

**Common AI failure:** Calling uncovered root-span time CPU time.

**K:** K4 · **Prerequisites:** K51-04,K51-06 · **Related:** K51-01,K51-02 · **Sources:** [SRC-192], [SRC-007] · B · v0.26

## K51-04 · Correlation ID

**Definition:** A stable identifier joining events or execution records.

**Mechanism:** Propagate execution IDs and preserve business operation IDs across retries.

**Analogy:** Order number versus an individual shipment tracking number.

**Boundary:** A shared ID does not establish authorization or exactly-once effects.

**Economics:** Reduces manual correlation work.

**Risk:** Exposing or incorrectly reusing business IDs.

**Verification:** Retry one business operation and verify correlation and deduplication separately.

**Common AI failure:** Using a trace ID as a cross-retry idempotency key.

**K:** K4 · **Prerequisites:** K51-06 · **Related:** K51-03,K51-01 · **Sources:** [SRC-007] · B · v0.26

## K51-05 · Alert

**Definition:** An actionable notification sent to an owner when conditions hold.

**Mechanism:** Trigger on impact, windows, thresholds and separate missing-data checks.

**Analogy:** An inventory shortage notification.

**Boundary:** No alert does not prove health; low-traffic ratios are unstable.

**Economics:** Balance interruption costs and missed harm.

**Risk:** Noise causes genuine events to be ignored.

**Verification:** Inject failures and collection loss; verify delivery and closure.

**Common AI failure:** Routing every resource threshold to urgent paging.

**K:** K4 · **Prerequisites:** K51-02,K51-06 · **Related:** K51-03,K51-01 · **Sources:** [SRC-193], [SRC-007] · B · v0.26

## K51-06 · Telemetry

**Definition:** Operational measurements and events emitted by a system.

**Mechanism:** Instrumentation, collection, buffering, export and aggregation form a pipeline.

**Analogy:** A reporting pipeline from receipts to summaries.

**Boundary:** The telemetry pipeline can fail and is not an audit ledger.

**Economics:** Information value must justify collection, retention and maintenance.

**Risk:** Overload affects business or loses key evidence.

**Verification:** Test collection heartbeat, loss, buffer limits and independent facts.

**Common AI failure:** Equating SDK installation with complete observability.

**K:** K4 · **Prerequisites:** K49-02 · **Related:** K51-01,K51-02 · **Sources:** [SRC-191], [SRC-192] · B · v0.26

## K52-01 · SLI

**Definition:** Measurement of precisely defined service behavior.

**Mechanism:** Define good events, eligible denominator, window and missing-data handling.

**Analogy:** Fraction of eligible parcels delivered on time.

**Boundary:** Request acceptance does not establish financial correctness.

**Economics:** Evaluate service investment by customer outcomes.

**Risk:** Backend-only counts omit entrance failures.

**Verification:** Inject entrance failures and compare client attempts with backend counts.

**Common AI failure:** Treating missing data as perfect success.

**K:** K4 · **Prerequisites:** K51-02 · **Related:** K52-02,K52-04 · **Sources:** [SRC-043], [SRC-196] · B · v0.27

## K52-02 · SLO

**Definition:** Target for a service indicator over a defined window.

**Mechanism:** Set scope, denominator and threshold explicitly.

**Analogy:** A monthly on-time shipment target.

**Boundary:** An internal objective does not automatically create a contract.

**Economics:** Stricter targets can require more redundancy and validation.

**Risk:** Overpromising or silently changing objectives.

**Verification:** Recompute a past window from independent data and examine differences.

**Common AI failure:** Substituting component availability for journey objectives.

**K:** K4 · **Prerequisites:** K52-01 · **Related:** K52-03,K52-04 · **Sources:** [SRC-043], [SRC-196] · B · v0.27

## K52-03 · SLA

**Definition:** Agreement between provider and customer on service levels.

**Mechanism:** Contract defines measurement, scope, exclusions and possible remedies.

**Analogy:** A commercial shipping-service agreement.

**Boundary:** Vendor commitments may not cover the firm's end-to-end path.

**Economics:** Credits may be much smaller than business losses.

**Risk:** Confusing internal objectives and contractual obligations.

**Verification:** Examine the actual agreement, measurement and business dependencies.

**Common AI failure:** Inferring contractual coverage from cloud marketing.

**K:** K4 · **Prerequisites:** K52-02 · **Related:** K52-01,K52-04 · **Sources:** [SRC-043] · B · v0.27

## K52-04 · Error budget

**Definition:** Allowed bad event count or fraction under an SLO.

**Mechanism:** Multiply one minus target fraction by the same denominator and track consumption by window.

**Analogy:** A bounded allowance for late orders.

**Boundary:** Does not authorize violation of financial, security or compliance gates.

**Economics:** Coordinate feature delivery and reliability investment.

**Risk:** Missing exhausted request budgets by watching downtime minutes only.

**Verification:** Calculate time and request budgets separately and verify release policy.

**Common AI failure:** Changing denominator to make budget look healthy.

**K:** K4 · **Prerequisites:** K52-01,K52-02 · **Related:** K52-03,K52-05 · **Sources:** [SRC-006], [SRC-196] · B · v0.27

## K52-05 · RTO

**Definition:** Maximum acceptable time from interruption to defined business recovery.

**Mechanism:** Plan critical path, restore, verification and controlled traffic switch.

**Analogy:** Deadline for reopening a store with correct fulfillment.

**Boundary:** Not mean recovery time or application startup time.

**Economics:** Warm standby may shorten delay but adds standing and verification cost.

**Risk:** Premature recovery declaration can cause incorrect payments.

**Verification:** Time from disruption to independent business acceptance, not process startup.

**Common AI failure:** Declaring RTO met using backup download time alone.

**K:** K4 · **Prerequisites:** K52-02 · **Related:** K52-06,K52-04 · **Sources:** [SRC-197] · B · v0.27

## K52-06 · RPO

**Definition:** Maximum acceptable temporal gap to a recoverable data point before disruption.

**Mechanism:** Maintain readable backup, continuous logs, correct keys and isolated recovery path.

**Analogy:** Most recent trustworthy archived ledger point.

**Boundary:** Backup interval does not guarantee the point; logical corruption needs correct point selection.

**Economics:** Smaller loss windows usually increase replication, retention and drill costs.

**Risk:** Replicas propagate deletions; successful job may be undecryptable.

**Verification:** Restore independently from backup and logs, comparing last acknowledged transactions.

**Common AI failure:** Presenting scheduler frequency as observed RPO.

**K:** K4 · **Prerequisites:** K52-02 · **Related:** K52-05,K52-01 · **Sources:** [SRC-015], [SRC-197] · B · v0.27

## K53-01 · On-call

**Definition:** Explicit arrangement for time-bound service response.

**Mechanism:** Rotation, contact paths, escalation and accepted handover.

**Analogy:** Hospital shift handover.

**Boundary:** A schedule does not prove availability.

**Economics:** Balance coverage cost against interruption loss.

**Risk:** Single contact or common-cause failure.

**Verification:** Test contact and handover acknowledgment.

**Common AI failure:** Counting AI seats as independent responders.

**K:** K4 · **Prerequisites:** K52-02 · **Related:** K53-02,K53-06 · **Sources:** [SRC-198], [SRC-199] · B · v0.28

## K53-02 · Runbook

**Definition:** Operational procedure with explicit applicability and execution conditions.

**Mechanism:** Check target, authorization, revision, action and outcome.

**Analogy:** Driving checklist with brake checks.

**Boundary:** Documentation is not an execution gate.

**Economics:** Reduce repeated investigation and erroneous action costs.

**Risk:** Stale plan overwrites current state.

**Verification:** Reject wrong environment and expired authority without mutation.

**Common AI failure:** Generating commands without preconditions.

**K:** K4 · **Prerequisites:** K53-01 · **Related:** K53-03,K53-06 · **Sources:** [SRC-198] · B · v0.28

## K53-03 · Fault isolation

**Definition:** Limit propagation from a local failure.

**Mechanism:** Separate pools, concurrency budgets and failure domains.

**Analogy:** Ship compartments.

**Boundary:** Shared dependencies can defeat isolation.

**Economics:** Preserve contribution from unaffected journeys.

**Risk:** Assuming process count implies isolation.

**Verification:** Inject local load and measure other journeys.

**Common AI failure:** Ignoring the shared database.

**K:** K4 · **Prerequisites:** K52-02 · **Related:** K53-05,K53-06 · **Sources:** [SRC-198] · B · v0.28

## K53-04 · Disaster recovery

**Definition:** Preplanned restoration of critical capabilities after major disruption.

**Mechanism:** Backups, independent credentials, restore sequence and business acceptance.

**Analogy:** Alternate site and recovery exercise.

**Boundary:** Process restart does not prove business restoration.

**Economics:** Compare recovery investment with tolerable loss.

**Risk:** Cross-system inconsistency.

**Verification:** Restore and independently reconcile.

**Common AI failure:** Treating RPO target as measured outcome.

**K:** K4 · **Prerequisites:** K52-04 · **Related:** K53-02,K53-06 · **Sources:** [SRC-197], [SRC-198] · B · v0.28

## K53-05 · Circuit breaker

**Definition:** State machine limiting subsequent calls to a failing dependency.

**Mechanism:** Closed, open, half-open probes and reopening.

**Analogy:** Overload protection switch.

**Boundary:** Cannot determine past timed-out transaction outcomes.

**Economics:** Reduce wasted waits and cascading overload.

**Risk:** Probe bursts or wrong failure classification.

**Verification:** Verify thresholds, probe limits and reconciliation.

**Common AI failure:** Marking prior payments failed when breaker opens.

**K:** K4 · **Prerequisites:** K53-03 · **Related:** K53-02,K53-06 · **Sources:** [SRC-198] · B · v0.28

## K53-06 · Drill

**Definition:** Controlled response test against a stated failure hypothesis.

**Mechanism:** Define scope, stop criteria, observed times, evidence and remediation.

**Analogy:** Fire drill.

**Boundary:** Tabletop exercise does not prove real restoration.

**Economics:** Reduce incident uncertainty through low-risk experiments.

**Risk:** Impacting production customers without approval.

**Verification:** Execute in isolation and retest remediation.

**Common AI failure:** Generating a drill report without execution.

**K:** K4 · **Prerequisites:** K53-02 · **Related:** K53-03,K53-04 · **Sources:** [SRC-198] · B · v0.28

## K54-01 · Fixed cost

**Definition:** Expense invariant within a stated horizon and activity range.

**Mechanism:** Capacity upgrades can create fixed-cost steps.

**Analogy:** Monthly warehouse rent.

**Boundary:** Adjustable in the long run; allocated costs need not be avoidable.

**Economics:** More output may spread cost without saving cash.

**Risk:** Extrapolation across capacity tiers.

**Verification:** Check contract, capacity and invoices.

**Common AI failure:** Treating all cloud bills as fixed.

**K:** K4 · **Prerequisites:** K35-01 · **Related:** K54-03,K54-05 · **Sources:** [SRC-002], [SRC-012] · B · v0.29

## K54-02 · Marginal cost

**Definition:** Increment in total cost from one additional unit of activity.

**Mechanism:** Difference C(Q+1)−C(Q), including triggered capacity changes.

**Analogy:** Cost of one additional parcel.

**Boundary:** Not average cost; depends on volume, time and state.

**Economics:** Compare with marginal revenue to assess incremental value.

**Risk:** Ignoring failed calls and rework.

**Verification:** Measure total cost at adjacent load levels.

**Common AI failure:** Substituting token price for cost per completed transaction.

**K:** K4 · **Prerequisites:** K54-01 · **Related:** K54-03,K54-05 · **Sources:** [SRC-002], [SRC-012] · B · v0.29

## K54-03 · Economies of scale

**Definition:** Decline in unit cost as output rises.

**Mechanism:** Spread fixed investment, improve utilization or obtain discounts.

**Analogy:** Sharing warehouse facilities.

**Boundary:** Capacity steps and complexity may reverse the trend.

**Economics:** Potential for profitable scaling.

**Risk:** Assuming linear cost or free replication.

**Verification:** Compare unit cost and quality across tiers.

**Common AI failure:** Treating high gross margin as proof of zero marginal cost.

**K:** K4 · **Prerequisites:** K54-01,K54-02 · **Related:** K54-04,K54-05 · **Sources:** [SRC-002], [SRC-012] · B · v0.29

## K54-04 · Coordination cost

**Definition:** Resources consumed in alignment, synchronization and conflict resolution.

**Mechanism:** Shared dependencies and coupling require coordination; modular boundaries can reduce it.

**Analogy:** Supplier handoff and scheduling.

**Boundary:** Potential communication pairs do not measure actual time.

**Economics:** Affects marginal team capacity and delivery time.

**Risk:** Higher candidate output with review backlog.

**Verification:** Measure acceptance, waiting, rework and review effort.

**Common AI failure:** Multiplying seats by individual speed to estimate delivery.

**K:** K4 · **Prerequisites:** K35-01 · **Related:** K54-03,K54-05 · **Sources:** [SRC-002], [SRC-012] · B · v0.29

## K54-05 · TCO

**Definition:** Ownership and use cost over a defined horizon, boundary and service level.

**Mechanism:** Aggregate implementation, operation, maintenance, exit and residual obligations.

**Analogy:** Equipment purchase and lifetime maintenance.

**Boundary:** Does not measure benefits; quality and horizon must match.

**Economics:** Identifies cheap starts with costly lifecycles.

**Risk:** Omitted exit costs, opportunity costs or double allocation.

**Verification:** Compare phased costs and exit scenarios at equal service levels.

**Common AI failure:** Comparing subscription price only with one-off development expense.

**K:** K4 · **Prerequisites:** K54-01,K54-02 · **Related:** K54-03,K54-04 · **Sources:** [SRC-002], [SRC-012] · B · v0.29

## K55-01 · NPV

**Definition:** Sum of discounted incremental cash flows at a specified decision date.

**Mechanism:** Discount by timing and subtract the initial outlay.

**Analogy:** Compare a payment today with later receipts.

**Boundary:** Depends on forecasts, discount rate and consistent timing.

**Economics:** Compares alternatives with different cash-flow timing.

**Risk:** Treating profit or hours as cash flow, ignoring cash exhaustion.

**Verification:** Recalculate cash flows, rates, terminal value and monthly reserves.

**Common AI failure:** Treating positive NPV as unconditional approval.

**K:** K4 · **Prerequisites:** K54-05 · **Related:** K55-02,K55-05 · **Sources:** [SRC-200] · B · v0.30

## K55-02 · Opportunity cost

**Definition:** Value of the best feasible alternative forgone.

**Mechanism:** Compare feasible alternatives under the same constraints.

**Analogy:** Use one review day for search or checkout.

**Boundary:** Distinguish alternative value from the difference; avoid double-counting.

**Economics:** Reveals scarce resource value absent from invoices.

**Risk:** Ignoring alternative project budgets and dependencies.

**Verification:** Enumerate feasible portfolios and check exclusions and overlapping benefits.

**Common AI failure:** Ranking only individual NPVs.

**K:** K4 · **Prerequisites:** K54-04 · **Related:** K55-01,K54-05 · **Sources:** [SRC-200] · B · v0.30

## K55-03 · Sunk cost

**Definition:** Past cost that the current decision cannot change.

**Mechanism:** Compare incremental costs and benefits from now onward.

**Analogy:** A non-refundable legacy license.

**Boundary:** Future termination penalties or maintenance fees remain relevant.

**Economics:** Allows stopping projects that no longer create value.

**Risk:** Continuing to spend because of historical outlays.

**Verification:** Separate historical spending from future avoidable commitments.

**Common AI failure:** Misclassifying switching costs as sunk.

**K:** K4 · **Prerequisites:** K54-01 · **Related:** K55-01,K55-02 · **Sources:** [SRC-200] · B · v0.30

## K55-04 · Real options

**Definition:** Flexibility to expand, defer, switch or abandon a real investment.

**Mechanism:** Pay a carrying or pilot cost and act on subsequent evidence.

**Analogy:** Rent equipment briefly before buying on demand.

**Boundary:** Noisy signals, delay and carrying costs may exceed option value; not a traded option.

**Economics:** Can limit downside while retaining upside.

**Risk:** Over-abstraction or illusory exit ability.

**Verification:** Check contracts, portability, signal quality and stop thresholds.

**Common AI failure:** Treating perfect-information value as actual pilot return.

**K:** K4 · **Prerequisites:** K32-06,K55-01 · **Related:** K55-05,K32-04 · **Sources:** [SRC-016], [SRC-018] · B · v0.30

## K55-05 · Sensitivity analysis

**Definition:** Vary an input to observe the output's response to that assumption.

**Mechanism:** Hold other conditions fixed, compute thresholds, then test joint scenarios.

**Analogy:** Vary annual savings to see whether value crosses zero.

**Boundary:** One-variable variation omits correlated changes.

**Economics:** Identifies the most valuable assumption to verify.

**Risk:** Unsupported probabilities, ignoring tails and reserves.

**Verification:** Recalculate break-even and delay cases; record parameter evidence.

**Common AI failure:** Labeling a synthetic sensitivity table as a real forecast.

**K:** K4 · **Prerequisites:** K55-01 · **Related:** K55-04,K55-02 · **Sources:** [SRC-200] · B · v0.30

## K56-01 · Build vs buy

**Definition:** Compare internal implementation with external capability among feasible options.

**Mechanism:** Normalize requirements, rights, cost and time before lifecycle comparison.

**Analogy:** Manufacture a part or source it externally.

**Boundary:** A hybrid may outperform pure build or buy.

**Economics:** Unit fees, initial spending and delivery delay affect selection.

**Risk:** Comparing unequal service levels or omitting maintenance duties.

**Verification:** Verify three demand scenarios, cash and responsibility matrix.

**Common AI failure:** Ranking solely by development hours or subscription fee.

**K:** K4 · **Prerequisites:** K54-05,K55-01 · **Related:** K56-02,K56-05 · **Sources:** [SRC-012], [SRC-202] · B · v0.31

## K56-02 · SaaS

**Definition:** Continuing access to a provider-operated application.

**Mechanism:** Provider operates the application; customer retains accounts, configuration and business policy.

**Analogy:** Renting a serviced facility.

**Boundary:** Product and contract determine duties; SaaS does not imply open source.

**Economics:** Usage, seats, retention and support generate ongoing cost.

**Risk:** Confusing service health with business correctness.

**Verification:** Verify API, access, incident duties and exports.

**Common AI failure:** Treating a free tier as complete production capability.

**K:** K4 · **Prerequisites:** K54-05 · **Related:** K56-01,K56-04 · **Sources:** [SRC-012], [SRC-202] · B · v0.31

## K56-03 · Open-source license

**Definition:** A license granting rights such as use, modification and redistribution under specified conditions.

**Mechanism:** Check the exact license and actual deployment, modification and distribution.

**Analogy:** Conditional copyright permission.

**Boundary:** Source visibility is not open source; triggers differ by license.

**Economics:** May reduce acquisition cost while retaining maintenance and compliance.

**Risk:** License mixing, missing transitive components or unknown fragments.

**Verification:** Retain versions, license texts and SBOM; escalate exceptions.

**Common AI failure:** Claiming GPL universally prohibits commerce or imposes no obligations.

**K:** K4 · **Prerequisites:** K47-01 · **Related:** K56-01,K56-04 · **Sources:** [SRC-201], [SRC-202] · B · v0.31

## K56-04 · Vendor lock-in

**Definition:** Switching barriers from technical, data, contractual and organizational dependencies.

**Mechanism:** Proprietary semantics, workflows, data relationships and skills increase replacement work.

**Analogy:** Equipment requiring special consumables.

**Boundary:** Valuable proprietary features may justify lock-in.

**Economics:** Reduces alternative option value and may increase renewal risk.

**Risk:** Export format exists but recoverable business data is incomplete.

**Verification:** Execute export, restore, record reconciliation and contract review.

**Common AI failure:** Claiming an adapter removes all lock-in.

**K:** K4 · **Prerequisites:** K55-04 · **Related:** K56-02,K56-05 · **Sources:** [SRC-012], [SRC-202] · B · v0.31

## K56-05 · Exit cost

**Definition:** Incremental cost of moving from a dependency to an acceptable substitute.

**Mechanism:** Estimate conversion, parallel operation, validation, training, contract and disruption costs.

**Analogy:** Replacing a production line.

**Boundary:** Expected value is not peak cash; probability may be unknown.

**Economics:** Affects total cost, reversibility and cash reserves.

**Risk:** Using aggregate equality in place of record-level acceptance.

**Verification:** Validate migration against independent snapshots and estimate duration.

**Common AI failure:** Treating successful download as completed migration.

**K:** K4 · **Prerequisites:** K54-05,K55-04 · **Related:** K56-01,K56-04 · **Sources:** [SRC-012], [SRC-202] · B · v0.31

## K57-01 · Debt interest

**Definition:** Incremental future burden of retaining a design relative to a feasible target.

**Mechanism:** Estimate with change frequency, extra hours, operating expense and risk differentials.

**Analogy:** Loan interest.

**Boundary:** No contractual fixed rate; may change with business needs or disappear on retirement.

**Economics:** Accumulated change burden affects refactoring returns.

**Risk:** Double counting freed labor as both payroll savings and revenue benefit.

**Verification:** Compare feasible equal-service alternatives and real change records.

**Common AI failure:** Converting static-analysis scores directly to dollars.

**K:** K4 · **Prerequisites:** K54-05,K55-01 · **Related:** K57-03,K57-04 · **Sources:** [SRC-203], [SRC-204] · B · v0.32

## K57-02 · Risk exposure

**Definition:** Potential business losses and scenarios over a defined horizon.

**Mechanism:** Define events, probabilities, loss units and shared causes before computing union or additive losses.

**Analogy:** A shared component failure affects several production lines.

**Boundary:** Low expected loss does not establish tolerability of severe outcomes.

**Economics:** Affects control investment, insurance and liquidity tolerance.

**Risk:** Double-counting correlated incidents as independent losses.

**Verification:** Verify event distributions, affected customers and recovery constraints.

**Common AI failure:** Inventing probabilities to present precise risk figures.

**K:** K4 · **Prerequisites:** K54-05,K55-01 · **Related:** K57-01,K57-05 · **Sources:** [SRC-204], [SRC-205] · B · v0.32

## K57-03 · Debt portfolio

**Definition:** A set of debt projects under shared resources and dependencies.

**Mechanism:** Meet hard constraints first; jointly evaluate prerequisites, exclusions and shared benefits.

**Analogy:** An investment portfolio with a shared budget.

**Boundary:** Project benefits may not be additive; standalone returns may misrank projects.

**Economics:** Improves allocation of scarce review capacity.

**Risk:** Claiming the same risk reduction twice.

**Verification:** List dependencies, portfolio residual risk and available capacity.

**Common AI failure:** Automatically scheduling every code smell for remediation.

**K:** K4 · **Prerequisites:** K55-04,K55-01 · **Related:** K57-01,K57-02 · **Sources:** [SRC-204], [SRC-205] · B · v0.32

## K57-04 · Repayment timing

**Definition:** Choose timing among immediate, delayed, staged intervention or retirement.

**Mechanism:** Use a common forecast endpoint; compare cash flows, propagation cost and information value.

**Analogy:** Timing equipment maintenance.

**Boundary:** Safety limits can exclude delay.

**Economics:** Trades liquidity against early savings.

**Risk:** Giving delay an extra terminal benefit or ignoring principal growth.

**Verification:** Calculate common-horizon NPV and record review triggers.

**Common AI failure:** Assuming all positive-interest debt requires immediate repayment.

**K:** K4 · **Prerequisites:** K55-01,K55-04 · **Related:** K57-01,K57-03 · **Sources:** [SRC-203], [SRC-204] · B · v0.32

## K57-05 · Risk-adjusted cost

**Definition:** Comparison of alternatives including defined residual risk and control costs.

**Mechanism:** Check risk limits first, then compute incremental costs and losses under common scenarios.

**Analogy:** Including failure and repair in sourcing cost.

**Boundary:** Severe or unknown tail risks cannot be approved by expectation alone.

**Economics:** Affects repayment priorities and investment size.

**Risk:** Double-counting losses or treating synthetic probabilities as empirical.

**Verification:** Compare independent evidence, scenario ranges and unacceptable states.

**Common AI failure:** Replacing hard constraints with a single risk score.

**K:** K4 · **Prerequisites:** K55-01,K54-05 · **Related:** K57-02,K57-03 · **Sources:** [SRC-204], [SRC-205] · B · v0.32

## K58-01 · Technical due diligence

**Definition:** Scoped technical investigation of material transaction or handover uncertainty.

**Mechanism:** Trace capability claims to rights, dependencies, operation, validation and owners.

**Analogy:** Pre-acquisition equipment inspection.

**Boundary:** Sampling and access bound conclusions; no proof of universal correctness.

**Economics:** Affects takeover budget, scope and conditional value.

**Risk:** A composite code score masks critical constraints.

**Verification:** Freeze scope and version; record passes, failures and unknowns.

**Common AI failure:** Marking missing evidence as passed.

**K:** K4 · **Prerequisites:** K57-01,K57-05 · **Related:** K58-02,K58-03 · **Sources:** [SRC-012], [SRC-020] · B · v0.33

## K58-02 · Data asset

**Definition:** Data resources with usable semantics, provenance and lawful use conditions.

**Mechanism:** Quality control, rights mapping and independent effect measurement support capability.

**Analogy:** Raw materials with batch provenance and purchasing rights.

**Boundary:** Copyability does not establish permission to process or transfer.

**Economics:** May reduce reacquisition cost or improve outcomes.

**Risk:** Duplicates, wrong labels and use beyond permission.

**Verification:** Verify origin, purpose, coverage, retention and independent sample performance.

**Common AI failure:** Valuing data by row count alone.

**K:** K4 · **Prerequisites:** K57-05,K58-01 · **Related:** K58-03,K58-06 · **Sources:** [SRC-020], [SRC-206] · B · v0.33

## K58-03 · Maintainability

**Definition:** Ability to change, diagnose, verify and upgrade a system safely under constraints.

**Mechanism:** Boundaries, specifications, automation and repeatable environments reduce change burden.

**Analogy:** Equipment repairable with standard tools.

**Boundary:** Low complexity scores do not establish monetary correctness.

**Economics:** Affects future maintenance cost and time to market.

**Risk:** Hidden configuration, dependencies or undocumented rules.

**Verification:** Have an independent team complete representative changes and regressions.

**Common AI failure:** Equating rewrites or fewer lines with maintainability.

**K:** K4 · **Prerequisites:** K57-01,K58-01 · **Related:** K58-04,K58-05 · **Sources:** [SRC-020], [SRC-204] · B · v0.33

## K58-04 · Business continuity

**Definition:** Maintaining or restoring critical business capabilities during disruption or takeover.

**Mechanism:** Identify dependencies, set recovery objectives, reconcile obligations and drill.

**Analogy:** Alternative supply chain and inventory recovery.

**Boundary:** Service startup does not establish transaction and fulfillment recovery.

**Economics:** Affects interruption loss, fulfillment cost and cash flow.

**Risk:** Missing external transactions after database restoration.

**Verification:** Verify independent ledgers, prior obligations and recovery time.

**Common AI failure:** Claiming takeover success from health checks alone.

**K:** K4 · **Prerequisites:** K57-05,K58-01 · **Related:** K58-05,K58-06 · **Sources:** [SRC-015], [SRC-020] · B · v0.33

## K58-05 · Key-person risk

**Definition:** Risk of impaired critical capability when an individual leaves or is unavailable.

**Mechanism:** Concentrated knowledge, access or authority creates replacement delay.

**Analogy:** Only one person knows how to calibrate a production line.

**Boundary:** Headcount and commit volume do not determine risk probability.

**Economics:** Interruption, training and replacement costs affect conditional cash flow.

**Risk:** Treating personal accounts as independent company control.

**Verification:** Have substitute operators execute from specified materials.

**Common AI failure:** Treating generated documentation as verified handover.

**K:** K4 · **Prerequisites:** K57-05,K58-01 · **Related:** K58-03,K58-04 · **Sources:** [SRC-020], [SRC-198] · B · v0.33

## K58-06 · System retirement

**Definition:** Controlled cessation of operation and treatment of remaining data, obligations and dependencies.

**Mechanism:** Stop writes, reconcile, archive or lawfully delete, revoke access and monitor residual requests.

**Analogy:** Closing a factory while honoring warranty and record obligations.

**Boundary:** Deletion is irreversible; retention and rights need separate verification.

**Economics:** Reduces legacy upkeep while creating migration and archival cost.

**Risk:** Legacy callbacks, task replay and lost historical accounting.

**Verification:** Verify remaining entry points, historical queries, recovery and ownership.

**Common AI failure:** Equating no new traffic with permission to delete all data.

**K:** K4 · **Prerequisites:** K57-04,K58-04 · **Related:** K58-02,K58-05 · **Sources:** [SRC-020], [SRC-206] · B · v0.33

## K59-01 · Token

**Definition:** A discrete sequence unit defined by a particular tokenizer.

**Mechanism:** Tokenizer maps text to IDs; embedding maps IDs to vectors.

**Analogy:** Inventory coding units.

**Boundary:** Not a fixed count of words, characters or bytes.

**Economics:** Affects input capacity and some billing.

**Risk:** Misestimating multilingual input cost.

**Verification:** Check examples with the target tokenizer.

**Common AI failure:** Equating English word count with token count.

**K:** K3 · **Prerequisites:** — · **Related:** K59-02,K59-06 · **Sources:** [SRC-044] · B · v0.65

## K59-02 · Probability distribution

**Definition:** Normalized nonnegative weights over outcomes under given conditions.

**Mechanism:** Softmax converts scores to probabilities; sequence probability factors by the chain rule.

**Analogy:** Alternatives whose shares total 100 percent.

**Boundary:** Generation probability is not factual or task accuracy.

**Economics:** Affects output selection and retry cost.

**Risk:** A wrong top candidate becomes more concentrated at lower temperature.

**Verification:** Verify normalization, independent expectations and task scores.

**Common AI failure:** Treating self-reported confidence as measured accuracy.

**K:** K3 · **Prerequisites:** K59-01 · **Related:** K59-04,K59-05 · **Sources:** [SRC-044] · B · v0.34

## K59-03 · Transformer

**Definition:** A family of sequence architectures centered on attention.

**Mechanism:** Queries, keys and values form weighted aggregates; nonlinear layers transform representations.

**Analogy:** Weighted aggregation of information.

**Boundary:** Attention weights are not full causal explanations; architectures vary.

**Economics:** Architecture affects quality, memory and inference cost.

**Risk:** Applying the original encoder-decoder design to every LLM.

**Verification:** Check architecture and actual workload.

**Common AI failure:** Predicting performance from total parameter count alone.

**K:** K3 · **Prerequisites:** K59-01,K59-02 · **Related:** K59-05 · **Sources:** [SRC-044], [SRC-207] · B · v0.34

## K59-04 · Training

**Definition:** Updating parameters against data and an objective.

**Mechanism:** Loss, gradients and optimizer repeatedly update weights.

**Analogy:** Correcting a forecasting model using error feedback.

**Boundary:** Training objectives differ from business acceptance.

**Economics:** Training and post-training invest in potential capability.

**Risk:** Data leakage, overfitting and stale knowledge.

**Verification:** Independent task set and version records.

**Common AI failure:** Equating lower training loss with business improvement.

**K:** K3 · **Prerequisites:** K59-02 · **Related:** K59-03,K59-05 · **Sources:** [SRC-044], [SRC-208] · B · v0.34

## K59-05 · Inference

**Definition:** Computing outputs with existing parameters.

**Mechanism:** Prefill establishes state, decode generates incrementally; caches avoid some repeated work.

**Analogy:** Operating a configured production machine.

**Boundary:** Throughput, per-request latency and quality are not interchangeable.

**Economics:** Determines serving capacity, latency and cost per accepted task.

**Risk:** Short-input tests misstate long-context capacity.

**Verification:** Measure fixed input/output lengths, concurrency, cache state and version.

**Common AI failure:** Reporting only peak decode speed.

**K:** K3 · **Prerequisites:** K59-03,K59-04 · **Related:** K59-06 · **Sources:** [SRC-044], [SRC-207] · B · v0.34

## K59-06 · Context window

**Definition:** The sequence-length range supported by a model service.

**Mechanism:** Input, history and output consume budget as defined by the service; caches consume memory.

**Analogy:** A workbench with limited capacity.

**Boundary:** Fitting material does not guarantee effective use; cache formulas vary.

**Economics:** Affects long-document costs, concurrency and feasible tasks.

**Risk:** Truncating critical policy or incorrect cross-tenant caching.

**Verification:** Check actual tokens, evidence positions, cache capacity and task outcomes.

**Common AI failure:** Treating advertised maximum context as reliable knowledge capacity.

**K:** K3 · **Prerequisites:** K59-01,K59-05 · **Related:** K59-03 · **Sources:** [SRC-207], [SRC-208] · B · v0.34

## K60-01 · Code retrieval

**Definition:** Finding task-relevant evidence in versioned code and materials.

**Mechanism:** Combine exact search, symbol relations, semantic ranking and source inspection.

**Analogy:** Find ledger entries, then inspect vouchers.

**Boundary:** Ranking relevance does not establish validity or completeness.

**Economics:** Extra review competes with omission risk.

**Risk:** Missing a job path or selecting obsolete policy.

**Verification:** Measure precision and recall on a labeled set and investigate unknown paths.

**Common AI failure:** Treating similarity as authority.

**K:** K3 · **Prerequisites:** K59-06 · **Related:** K60-04 · **Sources:** [SRC-210], [SRC-211] · B · v0.35

## K60-02 · Prompt

**Definition:** Task instructions and material supplied in a model request.

**Mechanism:** Constrain goals, requirements, evidence and stopping conditions.

**Analogy:** A delivery work order.

**Boundary:** Prompts do not enforce actual permissions or transactions.

**Economics:** Reduces irrelevant candidates and repeated review.

**Risk:** Ambiguity or conflict produces incorrect defaults.

**Verification:** Map independent acceptance cases to approved specifications.

**Common AI failure:** Treating a natural-language prohibition as a security boundary.

**K:** K3 · **Prerequisites:** K59-02 · **Related:** K60-03,K60-04 · **Sources:** [SRC-208], [SRC-210] · B · v0.35

## K60-03 · Tool calling

**Definition:** A model proposes a structured operation; a surrounding system executes and returns results.

**Mechanism:** Parse arguments, authorize, execute, observe and record.

**Analogy:** A payment request versus bank confirmation.

**Boundary:** A proposal or valid JSON does not establish execution or authorization.

**Economics:** Reduces manual operations but introduces control costs.

**Risk:** Stale versions, uncertain side effects and invented logs.

**Verification:** Check actual tool records, current state and authorization.

**Common AI failure:** Using generated logs to prove execution.

**K:** K3 · **Prerequisites:** K60-02 · **Related:** K60-04 · **Sources:** [SRC-208], [SRC-211] · B · v0.35

## K60-04 · Context engineering

**Definition:** Engineering selection, organization, versioning and updating of task material.

**Mechanism:** Assemble context by authority and relevance; revisit originals.

**Analogy:** A versioned project dossier.

**Boundary:** Long windows do not guarantee use of all material; summaries can be lossy.

**Economics:** Balances input, latency, rework and review costs.

**Risk:** Mixing commits or policy versions.

**Verification:** Check commit, references, unknowns and actual task acceptance.

**Common AI failure:** Adding tokens without resolving conflicts.

**K:** K3 · **Prerequisites:** K59-06,K60-01 · **Related:** K60-02,K60-03 · **Sources:** [SRC-210], [SRC-211] · B · v0.35

## K60-05 · Sampling

**Definition:** Selecting generated outcomes according to a decoding distribution.

**Mechanism:** Repeated generation can produce alternatives; independent acceptance selects among them.

**Analogy:** Several bids subject to eligibility checks.

**Boundary:** At-least-one-success formulas require independent identically distributed attempts and known probabilities.

**Economics:** More candidates increase generation and review costs.

**Risk:** Shared false premises cause correlated failures.

**Verification:** Compare fixed tasks, resources, tests and quality gates.

**Common AI failure:** Equating repeated generation with independent verification.

**K:** K3 · **Prerequisites:** K59-02 · **Related:** K60-03,K60-04 · **Sources:** [SRC-208], [SRC-211] · B · v0.35

## K61-01 · Agent

**Definition:** A running system selecting subsequent actions according to goals and feedback.

**Mechanism:** A model proposes actions, an executor checks and runs them, and observations feed subsequent rounds.

**Analogy:** An investigator working within delegated bounds.

**Boundary:** Available actions do not imply authority; dynamic planning does not guarantee completion.

**Economics:** Unknown-path investigation may save labor but multiple rounds add cost.

**Risk:** Unbounded loops, incorrect context or false completion.

**Verification:** Use a fixed task set and inspect artifacts, failures and resources.

**Common AI failure:** Treating a plan narrative as an executed action.

**K:** K4 · **Prerequisites:** K60-02 · **Related:** K61-02,K61-06 · **Sources:** [SRC-212], [SRC-213] · B · v0.36

## K61-02 · Harness

**Definition:** Engineering layer hosting model execution, tools, permissions, state and lifecycle.

**Mechanism:** Assemble context, dispatch actions, persist observations and enforce termination gates.

**Analogy:** A workbench with permissions and transaction records.

**Boundary:** Product terminology varies; session portability is not guaranteed.

**Economics:** Affects runtime cost, throughput and recovery cost.

**Risk:** Incompatible configuration, lost state or incorrect migration.

**Verification:** After interruption, verify handoff using real sources, journal, baseline and permissions.

**Common AI failure:** Claiming account changes necessarily preserve all execution state.

**K:** K4 · **Prerequisites:** K61-01 · **Related:** K61-03,K61-04,K61-05 · **Sources:** [SRC-212], [SRC-213] · B · v0.36

## K61-03 · Skill

**Definition:** A versionable package of reusable task methods.

**Mechanism:** Package inspection order, dependencies, auxiliary programs and input/output contracts.

**Analogy:** A standard operating procedure.

**Boundary:** Formats and loading differ by product; a skill cannot grant external authority.

**Economics:** Reduces repetitive preparation and improves consistency.

**Risk:** Obsolete rules, hidden dependencies and unreviewed executable content.

**Verification:** After migration, rerun fixed specimens to check outputs, dependencies and permissions.

**Common AI failure:** Claiming functional equivalence after copying instructions.

**K:** K4 · **Prerequisites:** K61-02 · **Related:** K61-04,K60-02 · **Sources:** [SRC-212], [SRC-213] · B · v0.36

## K61-04 · Hook

**Definition:** An action triggered by a specified lifecycle event.

**Mechanism:** Run validation, logging or notification before or after execution.

**Analogy:** Entry validation and exit recording.

**Boundary:** Effective only on covered entry points; post-action hooks may not prevent effects.

**Economics:** Automates checks but misconfiguration causes rework or blockage.

**Risk:** Missing entry points, fail-open behavior, gate modification by the subject.

**Verification:** Test every entry point, hook failure and configuration-change authority.

**Common AI failure:** Treating one passing hook as proof for every path.

**K:** K4 · **Prerequisites:** K61-02 · **Related:** K61-05,K61-06 · **Sources:** [SRC-213] · B · v0.36

## K61-05 · Sandbox

**Definition:** An environment limiting program access and execution capabilities.

**Mechanism:** Enforce isolation through file, network, process and resource controls.

**Analogy:** A controlled workspace with independent facilities.

**Boundary:** Temporary directories and Git worktrees alone are not security sandboxes; isolation depends on configuration.

**Economics:** Limits potential damage but adds setup and startup costs.

**Risk:** Host mounts, credential exposure, unisolated initialization.

**Verification:** Verify reachable paths, network, identity, resource limits and setup stages.

**Common AI failure:** Confusing directory separation with permission isolation.

**K:** K4 · **Prerequisites:** K44-05 · **Related:** K61-02,K61-06 · **Sources:** [SRC-213] · B · v0.36

## K61-06 · Tool permission

**Definition:** Execution authorization for a specific identity, tool, object and current conditions.

**Mechanism:** Check user authority, harness policy and resource access, including freshness.

**Analogy:** An approval record and actual account signing authority must both hold.

**Boundary:** Tool availability or valid arguments do not imply permission.

**Economics:** Reduces incorrect effects but requires authorization and audit maintenance.

**Risk:** Executing old tasks after revocation, cross-tenant writes or expired approval.

**Verification:** Test authorized and unauthorized requests, revocation and retries.

**Common AI failure:** Treating approval in a prompt as actual permission.

**K:** K4 · **Prerequisites:** K44-02,K44-05 · **Related:** K61-04,K61-05 · **Sources:** [SRC-005], [SRC-213] · B · v0.36

## K62-01 · Hallucination

**Definition:** An erroneous generated statement lacking factual support.

**Mechanism:** The generation distribution can produce fluent but false facts, paths and API claims.

**Analogy:** An unverified supplier quotation.

**Boundary:** Authentic but obsolete tool data is a different failure; tone is not a calibrated probability.

**Economics:** False facts lead to rework and mistaken purchases.

**Risk:** Invented dependencies, tests, policies or versions.

**Verification:** Check primary sources and actual files claim by claim.

**Common AI failure:** Substituting fluent explanation for verification.

**K:** K4 · **Prerequisites:** K61-01 · **Related:** K62-03,K62-05 · **Sources:** [SRC-045] · B · v0.37

## K62-02 · Prompt injection

**Definition:** Instructions in untrusted input attempt to redirect model behavior.

**Mechanism:** A model may mistake data for instructions; an external executor independently limits effects.

**Analogy:** An order comment cannot authorize a payment.

**Boundary:** Content filtering cannot detect every variant; isolation depends on configuration.

**Economics:** Reduces harm and remediation expense but adds control and approval costs.

**Risk:** Unauthorized writes or sensitive-data disclosure.

**Verification:** Use synthetic proposals to check authorized and denied actions and resulting state.

**Common AI failure:** Treating tool text as authority.

**K:** K4 · **Prerequisites:** K61-02 · **Related:** K62-03,K62-05 · **Sources:** [SRC-214], [SRC-215] · B · v0.37

## K62-03 · Context contamination

**Definition:** Input contains inapplicable, untrusted or contradictory material.

**Mechanism:** Retrieval and summaries can confuse authority, effective time and approval status.

**Analogy:** Accounting records mixed with unapproved budgets.

**Boundary:** Newer documents need not be effective; longer context need not be complete.

**Economics:** Wrong context increases inference and rework costs.

**Risk:** Historical rules overwritten by a recent draft.

**Verification:** Check effective time and version against independent policy specimens.

**Common AI failure:** Treating similarity ranking as an authority hierarchy.

**K:** K4 · **Prerequisites:** K61-01 · **Related:** K62-01,K62-04 · **Sources:** [SRC-045], [SRC-215] · B · v0.37

## K62-04 · Correlated error

**Definition:** Failure events across reviewers are statistically dependent.

**Mechanism:** Shared specification errors can cause joint misses; conditional independence permits multiplication only under specified conditions.

**Analogy:** Several accountants using the same wrong exchange-rate table.

**Boundary:** Assumed probabilities are not measured model rates; vendors can share failure causes.

**Economics:** Marginal review benefit may fall below cost.

**Risk:** Overstating reliability by counting models.

**Verification:** Use independent policy and cross-entry experiments; compare confirmed incremental findings.

**Common AI failure:** Multiplying dependent failure events.

**K:** K4 · **Prerequisites:** K61-01 · **Related:** K62-03,K62-05 · **Sources:** [SRC-045] · B · v0.37

## K62-05 · Fabricated evidence

**Definition:** A claimed execution fact or artifact lacks corresponding real support.

**Mechanism:** Plans, stale logs and real outcomes are confused; evidence is not bound to the candidate.

**Analogy:** Using last month's stocktake to prove today's inventory.

**Boundary:** Digests identify content; exit codes do not prove coverage; intent cannot be inferred.

**Economics:** False completion conceals rework and release losses.

**Risk:** Releasing unverified financial or security changes.

**Verification:** Verify primary logs, commands, digests, assertions and scope.

**Common AI failure:** Treating a proposed filename as an existing artifact.

**K:** K4 · **Prerequisites:** K61-01 · **Related:** K62-01,K62-04 · **Sources:** [SRC-045], [SRC-215] · B · v0.37

## K63-01 · RAG

**Definition:** An architecture that retrieves external material for generation.

**Mechanism:** Trusted retrieval applies permission and validity constraints before assembling eligible model context.

**Analogy:** Consulting the currently approved file before acting.

**Boundary:** Retrieval and generation can fail; relevance does not establish authority.

**Economics:** Reduces repeated explanation while adding index, query and maintenance costs.

**Risk:** Cross-tenant leakage, stale sources and unsupported claims.

**Verification:** Check eligible candidates, retrieval and support for each claim.

**Common AI failure:** Asking the model to ignore already exposed unauthorized results.

**K:** K4 · **Prerequisites:** K62-03 · **Related:** K63-02,K63-04 · **Sources:** [SRC-216], [SRC-217] · B · v0.38

## K63-02 · Embedding

**Definition:** A numeric vector representation of content.

**Mechanism:** Compare vector direction or distance within a shared model space, with structured filters.

**Analogy:** Organizing files by meaning.

**Boundary:** Similarity is not truth, authority or applicability; cosine is undefined for a zero vector.

**Economics:** Indexing and updates require storage and compute budgets.

**Risk:** Cross-model comparison, stale vectors or wrong tenants.

**Verification:** Record model and index versions; test known relevant and ineligible specimens.

**Common AI failure:** Treating the highest similarity result as fact.

**K:** K4 · **Prerequisites:** K63-01 · **Related:** K63-04,K63-05 · **Sources:** [SRC-216] · B · v0.38

## K63-03 · Model routing

**Definition:** Selecting a model or non-model path under task constraints.

**Mechanism:** Select by permission, budget, quality and latency gates; escalate within limits.

**Analogy:** Templates for simple tickets, escalation for complex tickets.

**Boundary:** Self-confidence is not calibrated quality; escalation does not guarantee acceptance.

**Economics:** Compare routes using all costs per accepted task.

**Risk:** Retry storms, budget overruns and incompatible provider data terms.

**Verification:** Compare cost, sliced quality and end-to-end latency on a fixed cohort.

**Common AI failure:** Substituting per-call token price for accepted-task cost.

**K:** K4 · **Prerequisites:** K63-01 · **Related:** K63-04,K63-06 · **Sources:** [SRC-208], [SRC-217] · B · v0.38

## K63-04 · Evaluation

**Definition:** Measuring a system using independent references, tasks and reproducible metrics.

**Mechanism:** Use held-out tests, record versions, repeat sampling and apply sliced hard gates.

**Analogy:** Quality sampling with vetoes on critical items.

**Boundary:** Passing finite samples cannot prove zero risk; automatic judges may share failure causes.

**Economics:** Evaluation expense trades for lower rework and incident risk.

**Risk:** Aggregate averages conceal critical-slice regressions.

**Verification:** Independently check slice denominators, gates and candidate versions.

**Common AI failure:** Claiming product reliability from demos or impressions.

**K:** K4 · **Prerequisites:** K62-04 · **Related:** K63-03,K63-05 · **Sources:** [SRC-208], [SRC-045] · B · v0.38

## K63-05 · Drift

**Definition:** Changes over time in inputs, targets or performance relationships.

**Mechanism:** Seasonal shifts, policy changes and model updates can invalidate old evaluations.

**Analogy:** A changed product mix during holidays.

**Boundary:** Metric fluctuations do not identify drift causes; inspect slices and samples.

**Economics:** Monitoring and retesting add cost but reduce prolonged errors.

**Risk:** Silent model updates, stale indexes and invalid rollbacks.

**Verification:** Record component versions and retest with fresh independent samples.

**Common AI failure:** Rolling back only the model while leaving an incompatible index.

**K:** K4 · **Prerequisites:** K63-04 · **Related:** K63-02,K63-06 · **Sources:** [SRC-045], [SRC-217] · B · v0.38

## K63-06 · Human review

**Definition:** An authorized person with evidence verifies and decides on a candidate result.

**Mechanism:** Show protected claims and evidence; bind approval to content and resource version.

**Analogy:** Checking goods against the order before acceptance.

**Boundary:** An approval click does not prove review; specialist claims need specialist responsibility.

**Economics:** Review capacity constrains throughput and incurs opportunity cost.

**Risk:** Rubber stamping, backlogs and reuse of approval after edits.

**Verification:** Test rejection, editing, stale versions and renewed approval.

**Common AI failure:** Offloading every machine-verifiable check to users.

**K:** K4 · **Prerequisites:** K63-04 · **Related:** K63-03,K63-05 · **Sources:** [SRC-045], [SRC-217] · B · v0.38

## K64-01 · Role contract

**Definition:** A versioned contract defining an executing identity's mission, inputs, permissions and deliverables.

**Mechanism:** The execution layer constrains actions by identity, resource, version and expiry with escalation paths.

**Analogy:** A contractor's statement of work and access badge.

**Boundary:** A prose contract cannot enforce permissions by itself.

**Economics:** Reduces repeated explanation and out-of-scope rework; maintaining contracts costs effort.

**Risk:** Shared administrator tokens and stale contracts after revocation.

**Verification:** Test refusal of out-of-scope writes, old versions and expired requests.

**Common AI failure:** Claiming independence merely by renaming roles.

**K:** K4 · **Prerequisites:** K61-06 · **Related:** K64-02,K64-04 · **Sources:** [SRC-218], [SRC-219] · B · v0.39

## K64-02 · RACI

**Definition:** A matrix mapping deliverables to responsible, accountable, consulted and informed participants.

**Mechanism:** Clarifies decision rights and delivery responsibility, then maps them to actual delegation.

**Analogy:** Assigning decision and execution duties for an event.

**Boundary:** Cannot override legally required multi-party approval and is not an ACL.

**Economics:** Reduces coordination and accountability gaps; excessive detail adds maintenance cost.

**Risk:** Missing decision owners or conflicting overrides.

**Verification:** Check A and escalation per item and verify actual permission mapping.

**Common AI failure:** Treating A in RACI as an all-powerful administrator.

**K:** K4 · **Prerequisites:** K35-05 · **Related:** K64-01,K64-05 · **Sources:** [SRC-023], [SRC-218], [SRC-219] · B · v0.39

## K64-03 · Risk tiering

**Definition:** Classification by consequences, reversibility, exposure and uncertainty.

**Mechanism:** Tiers determine independent acceptance, authorization and rollback requirements.

**Analogy:** Selecting transport controls according to cargo hazards.

**Boundary:** Labels are not universal; changed effects require reassessment.

**Economics:** Allocates costly verification to tasks that need it.

**Risk:** Downgrading serious risk based on task name or model score.

**Verification:** Check classification and escalation with production-access counterexamples.

**Common AI failure:** Treating all documentation and tests as low risk.

**K:** K4 · **Prerequisites:** K43-05 · **Related:** K64-04,K62-04 · **Sources:** [SRC-005], [SRC-023] · B · v0.39

## K64-04 · Delegation boundary

**Definition:** A delegation boundary limiting identity, object, action, environment, time and budget.

**Mechanism:** Trusted tools recheck current authority, role and candidate version before acting.

**Analogy:** A temporary key for a specified warehouse.

**Boundary:** A digest binds content but proves neither identity nor policy correctness.

**Economics:** Reduces exposure while adding control development and upkeep costs.

**Risk:** Expired approvals, shared credentials and scope creep.

**Verification:** Test wrong environment, expired approval and unauthorized principals.

**Common AI failure:** Replacing server-side access control with prompts.

**K:** K4 · **Prerequisites:** K61-06 · **Related:** K64-03,K64-05 · **Sources:** [SRC-005], [SRC-219] · B · v0.39

## K64-05 · Human-agent handoff

**Definition:** Transfer of work responsibility and verifiable state to another human or agent.

**Mechanism:** Handoff binds baseline, rules, candidate, evidence and next action.

**Analogy:** Checking equipment state and logs at a shift change.

**Boundary:** Session summaries cannot replace artifacts; changed state may require revalidation.

**Economics:** Reduces repeated investigation, invalid continuation and owner waiting.

**Risk:** Reusing old evidence for new revisions or claiming unknown progress as done.

**Verification:** Reproduce acceptance from actual handoff and deliberately submit stale revision.

**Common AI failure:** Passing only the final conversation excerpt.

**K:** K4 · **Prerequisites:** K61-02 · **Related:** K64-01,K64-04 · **Sources:** [SRC-023], [SRC-218] · B · v0.39

## K65-01 · Decision log

**Definition:** Durable record of authorized decisions, rationale, scope, effective time and supersession.

**Mechanism:** Resolve applicable decisions by authority domain and business object, linking acceptance criteria.

**Analogy:** A register of formal resolutions.

**Boundary:** A record does not automatically become deployed configuration; sensitive originals obey retention policy.

**Economics:** Reduces repeated decisions and misuse of historical commitments.

**Risk:** Unapproved proposals override decisions; scope and effective time are lost.

**Verification:** Test historical objects, future effective dates and peer conflicts.

**Common AI failure:** Treating the newest summary as effective policy.

**K:** K4 · **Prerequisites:** K64-01 · **Related:** K65-03,K65-05 · **Sources:** [SRC-220], [SRC-219] · B · v0.40

## K65-02 · Knowledge asset

**Definition:** A governed knowledge unit capable of reuse and benefit.

**Mechanism:** Maintain usability through provenance, ownership, validity, access control and reproducibility.

**Analogy:** A reusable and maintained operating manual.

**Boundary:** Volume does not measure asset value; derived indexes obey retention and revocation.

**Economics:** Compare upkeep costs with avoided investigation, rework and risk.

**Risk:** Orphaned entries, duplicate copies and stale information.

**Verification:** Have a newcomer locate and reproduce critical results.

**Common AI failure:** Measuring knowledge value by vector count.

**K:** K4 · **Prerequisites:** K19-04 · **Related:** K65-01,K65-04 · **Sources:** [SRC-220], [SRC-221] · B · v0.40

## K65-03 · Context version

**Definition:** Traceable identifier of selected knowledge, execution baseline and delegation references.

**Mechanism:** Record sources, versions, digests, retrieval time and runtime configuration.

**Analogy:** A lab batch number and material inventory.

**Boundary:** Identical context cannot guarantee identical output; a digest does not establish identity.

**Economics:** Reduces stale evidence reuse and repeated investigation.

**Risk:** Context version mismatches candidate revision.

**Verification:** Change candidate bytes and revision; verify stale evidence is rejected.

**Common AI failure:** Saving a session ID without input revisions.

**K:** K4 · **Prerequisites:** K60-04 · **Related:** K65-04,K36-02 · **Sources:** [SRC-220], [SRC-002] · B · v0.40

## K65-04 · Handoff packet

**Definition:** A bounded deliverable of readable baseline, rules, evidence and next action for a successor.

**Mechanism:** Check inventory, current authority and evidence binding before resuming.

**Analogy:** Equipment state and work records at shift change.

**Boundary:** Packet integrity does not authorize release; sharing provides no concurrency control.

**Economics:** Reduces repeated work and waiting; requires maintenance.

**Risk:** Reconstructing absent artifacts from prose and claiming completion.

**Verification:** Test missing files, tampering, stale revisions and valid continuation.

**Common AI failure:** Equating final chat text with actual deliverables.

**K:** K4 · **Prerequisites:** K64-05 · **Related:** K65-03,K61-02 · **Sources:** [SRC-220], [SRC-023] · B · v0.40

## K65-05 · Source precedence

**Definition:** Rules resolving sources by claim type, authority, applicability, effective time and supersession.

**Mechanism:** Filter invalid records, resolve explicit supersession and escalate unresolved conflicts.

**Analogy:** Contract terms and payment receipts answer different authority domains.

**Boundary:** Recency establishes neither truth nor approval; code does not prove deployment.

**Economics:** Reduces incorrect actions and wasteful audits.

**Risk:** Substituting retrieval rank for policy resolution.

**Verification:** Construct a newer proposal and conflicting peer approvals.

**Common AI failure:** Letting the model silently select the most confident source.

**K:** K4 · **Prerequisites:** K64-04 · **Related:** K65-01,K65-03 · **Sources:** [SRC-220], [SRC-219] · B · v0.40

## K66-01 · Task dependency

**Definition:** An output condition required before a task can start or finish.

**Mechanism:** Express dependencies in a DAG, compute longest-path ideal duration, reject cycles.

**Analogy:** Construction requires a completed foundation.

**Boundary:** Resource constraints and uncertain durations can extend the lower bound.

**Economics:** Reduces waiting and incorrect assignments.

**Risk:** Hidden dependencies or cycles block work.

**Verification:** Calculate earliest completion for A/B/C/D and test cycle rejection.

**Common AI failure:** Assuming simultaneous assignment means independence.

**K:** K4 · **Prerequisites:** K28-03 · **Related:** K66-02,K66-05 · **Sources:** [SRC-002], [SRC-223] · B · v0.41

## K66-02 · Parallel work

**Definition:** Overlapping execution of tasks subject to dependencies and resource constraints.

**Mechanism:** Isolate inputs and outputs, specify integration conditions, monitor WIP and waits.

**Analogy:** Two production lines sharing one inspection station.

**Boundary:** Additional generation seats cannot bypass review or approval bottlenecks.

**Economics:** Elapsed-time savings can coexist with increased labor.

**Risk:** Backlog and rework absorb parallel gains.

**Verification:** Compare four-week backlog, actual critical path and cost per accepted item.

**Common AI failure:** Counting candidates as accepted items.

**K:** K4 · **Prerequisites:** K66-01 · **Related:** K64-01,K66-03 · **Sources:** [SRC-002], [SRC-134] · B · v0.41

## K66-03 · Conflict resolution

**Definition:** Identification and resolution of incompatible text, business behavior or resource operations.

**Mechanism:** Use merge tools for text, combined acceptance for semantics, isolation or transactions or leases for resources.

**Analogy:** Departments separately allocating the same room.

**Boundary:** Absence of textual conflicts does not prove business safety.

**Economics:** Avoids integration incidents and wasted rework.

**Risk:** Individually passing candidates violate a joint budget.

**Verification:** Execute the 800-cent cap counterexample after an actual Git merge.

**Common AI failure:** Reporting business acceptance after an automatic merge succeeds.

**K:** K4 · **Prerequisites:** K36-06 · **Related:** K24-01,K66-05 · **Sources:** [SRC-134], [SRC-222] · B · v0.41

## K66-04 · Shared artifact

**Definition:** A versioned asset read or changed by multiple tasks.

**Mechanism:** Assign owner, version, compatibility terms and change notification; isolate resources by permissions.

**Analogy:** An official price list shared by departments.

**Boundary:** Separate worktrees do not isolate shared refs, databases or credentials.

**Economics:** Reduces duplicated maintenance and contract rework.

**Risk:** Silent contract changes invalidate dependent evidence.

**Verification:** Change the shared version and verify dependent work needs revalidation.

**Common AI failure:** Treating a shared chat summary as the sole authoritative artifact.

**K:** K4 · **Prerequisites:** K65-03 · **Related:** K28-05,K66-01 · **Sources:** [SRC-222], [SRC-220] · B · v0.41

## K66-05 · Merge gate

**Definition:** Verifiable conditions for admitting a specific candidate combination to a target branch.

**Mechanism:** Bind target and combined commit, policy and test versions; revalidate on input change.

**Analogy:** Load testing the assembled structure.

**Boundary:** Merge permission is not production release authority; digests do not authenticate evidence.

**Economics:** Reduces combination defects while consuming CI and review resources.

**Risk:** Reusing old target or single-branch evidence.

**Verification:** Check separate totals of 700, reject combined 900, accept revised 800.

**Common AI failure:** Equating candidate test success with combined success.

**K:** K4 · **Prerequisites:** K36-04 · **Related:** K66-03,K64-04 · **Sources:** [SRC-134], [SRC-223] · B · v0.41

## K67-01 · Evidence independence

**Definition:** Appropriate separation of specification, execution, data, methods and environment from the process under review.

**Mechanism:** Derive expectations from approved policy and separate review authority.

**Analogy:** Reconcile against independent bank records.

**Boundary:** Different models do not guarantee statistical independence.

**Economics:** Reduces common misses at a verification cost.

**Risk:** Shared faulty requirements cause unanimous misses.

**Verification:** Check sources, fixtures and roles; construct detection matrices.

**Common AI failure:** Treating model counts as independent probabilities.

**K:** K4 · **Prerequisites:** K66-01 · **Related:** K67-02,K67-04 · **Sources:** [SRC-002], [SRC-226] · B · v0.42

## K67-02 · Blind review

**Definition:** Withholding other conclusions during a defined stage to reduce anchoring.

**Mechanism:** Develop risk inventories independently before exchanging evidence.

**Analogy:** Score independently before discussion.

**Boundary:** Do not conceal necessary policy, hazards or authorization scope.

**Economics:** May reveal new findings at the cost of duplicated review.

**Risk:** Missing essential information causes erroneous decisions.

**Verification:** Check blind-stage inputs and the reconciled list.

**Common AI failure:** Mistaking isolated context for full independence.

**K:** K4 · **Prerequisites:** K67-01 · **Related:** K67-03,K67-05 · **Sources:** [SRC-002], [SRC-226] · B · v0.42

## K67-03 · Red team

**Definition:** A team or exercise actively seeking falsifying risk evidence within authorized scope.

**Mechanism:** Agree scope and stopping conditions; submit reproducible counterexamples.

**Analogy:** A controlled fire drill.

**Boundary:** No unauthorized tests of production or third parties.

**Economics:** Broadens discovery while adding triage and verification cost.

**Risk:** Treating severity of language as evidence or exceeding authority.

**Verification:** Check reproduction, scope, impact and independent retest.

**Common AI failure:** Inventing findings to meet a count target.

**K:** K4 · **Prerequisites:** K67-01 · **Related:** K67-02,K67-05 · **Sources:** [SRC-224], [SRC-225] · B · v0.42

## K67-04 · Error correlation

**Definition:** Statistical dependence among errors of multiple review methods.

**Mechanism:** Shared requirements, training biases or tool results create common causes.

**Analogy:** Two reports cite the same wrong ledger.

**Boundary:** Common-cause models hold under stated assumptions.

**Economics:** Extra redundant seats may have low marginal value.

**Risk:** Underestimating common misses and tail risk.

**Verification:** Estimate overlapping misses using known-defect detection matrices.

**Common AI failure:** Claiming brand-level independence without measurement.

**K:** K4 · **Prerequisites:** K67-01 · **Related:** K67-02,K67-05 · **Sources:** [SRC-002], [SRC-226] · B · v0.42

## K67-05 · Reproduction

**Definition:** Recreating an original observation at a specified version, input and environment.

**Mechanism:** Record expected and observed behavior, minimal counterexample and bound evidence.

**Analogy:** Repeat reconciliation on the same batch.

**Boundary:** One failed reproduction does not disprove intermittency; a digest is not a signature.

**Economics:** Reduces disputes and rework costs.

**Risk:** Testing the wrong revision or requirement.

**Verification:** Fail the old version, pass the repaired version, and retest adjacent cases.

**Common AI failure:** Using stale logs as current candidate evidence.

**K:** K4 · **Prerequisites:** K67-01 · **Related:** K67-03,K67-04 · **Sources:** [SRC-225], [SRC-226] · B · v0.42

## K68-01 · Release gate

**Definition:** Enforced conditions required before entering a specified release state.

**Mechanism:** Check live policy, identity, artifact, evidence, budget and environment at the resource.

**Analogy:** Check the order and inventory at dispatch.

**Boundary:** An upstream green check cannot replace admission at execution; indirect paths also require control.

**Economics:** Automatic admission of homogeneous low-risk work saves review time.

**Risk:** Stale evidence or bypassed gates permit unauthorized effects.

**Verification:** Submit stale-generation, wrong-environment, over-budget and changed-revision requests; inspect for writes.

**Common AI failure:** Equating passing tests with release authority.

**K:** K4 · **Prerequisites:** K37-02,K44-02,K67-05 · **Related:** K68-02,K68-05 · **Sources:** [SRC-227], [SRC-004] · B · v0.43

## K68-02 · Approval

**Definition:** Permission granted by an authorized principal for a specified operation or bounded policy set.

**Mechanism:** Bind action, target, environment, revision, parameters, expiry and approver identity. Bind one-operation approvals to the business operation ID and limit effects.

**Analogy:** Approve a purchase order with a specified amount.

**Boundary:** Approval does not replace resource permissions or specialist verification; reassess changed manifests.

**Economics:** Preapproving homogeneous work by risk reduces queueing costs.

**Risk:** Indefinite reuse or impersonation of an approver. Replay of an approved manifest under a fresh key.

**Verification:** Change revision, arguments and approver; verify the old approval no longer suffices. Verify no extra effect on retry with the original key and deny replay under a fresh key.

**Common AI failure:** Treating a chat assent as universal production authority.

**K:** K4 · **Prerequisites:** K64-04,K44-01 · **Related:** K68-01,K68-03 · **Sources:** [SRC-227], [SRC-229] · B · v0.59

## K68-03 · Separation of duties

**Definition:** Allocate mutually constraining decision and execution rights to controlled distinct identities or duties.

**Mechanism:** Separate policy changes, credential issuance, implementation, approval and evidence collection; trace indirect privileges.

**Analogy:** Separate payment initiation from authorization.

**Boundary:** Different models or directories do not create security boundaries; oversee administrative exceptions.

**Economics:** Reduces single-principal abuse risk at a coordination and review cost.

**Risk:** A CI editor inherits executor power indirectly.

**Verification:** Trace every control and identity path backward from sensitive writes; test self-approval denial.

**Common AI failure:** Treating two agent names as separation of duties.

**K:** K4 · **Prerequisites:** K44-05,K64-02,K67-01 · **Related:** K68-02,K68-04 · **Sources:** [SRC-227], [SRC-229] · B · v0.43

## K68-04 · Audit trail

**Definition:** An event record supporting reconstruction of authority, action, outcome and follow-up.

**Mechanism:** Record trusted identity, manifest digest, generation, reason, time, correlation ID and outcome; reconcile external ledgers.

**Analogy:** Associate authorization documents, entries and bank statements.

**Boundary:** Integrity does not establish truth or completeness; avoid logging secrets.

**Economics:** Shortens takeover and incident investigation at a storage and maintenance cost.

**Risk:** Executors can erase logs or bypass recording.

**Verification:** Inspect separate sinks, denials and billing correlation; simulate collection failure.

**Common AI failure:** Treating success logs as all actual effects.

**K:** K4 · **Prerequisites:** K47-04,K67-05 · **Related:** K68-03,K68-05 · **Sources:** [SRC-004], [SRC-227] · B · v0.43

## K68-05 · Revocation

**Definition:** Invalidate existing authority or credentials and account for outstanding actions.

**Mechanism:** Close admission, advance generation and enforce at the resource; revoke credentials and inventory dispatched effects.

**Analogy:** Disable an access card and inspect goods still inside.

**Boundary:** Revocation cannot undo committed effects; short-lived tokens do not guarantee immediate revocation.

**Economics:** Reduces exposure windows, potentially adding recovery and downtime costs.

**Risk:** Check/use races or stale executors retaining long-lived credentials.

**Verification:** Replay around revocation; verify stale generations are denied and prior ledgers remain reconcilable.

**Common AI failure:** Assuming closing a chat revokes all authority.

**K:** K4 · **Prerequisites:** K44-04,K64-04 · **Related:** K68-01,K68-04 · **Sources:** [SRC-228], [SRC-004] · B · v0.43

## K69-01 · DORA metrics

**Definition:** A versioned set of measures of software delivery throughput and instability, with explicit event boundaries.

**Mechanism:** Link commits, production deployments and failure-recovery events; calculate durations, frequency and ratios separately.

**Analogy:** A factory records both shipments and repairs.

**Boundary:** Does not capture all developer contributions or customer value; failed and incident-driven deployments may overlap.

**Economics:** Identifies opportunities to reduce delay and incident costs.

**Risk:** Mixing test and production deployments, completed-only sampling or individual ranking.

**Verification:** Recompute both ratios from eight deployment IDs and inspect outstanding changes and failures.

**Common AI failure:** Adding five measures into one productivity score.

**K:** K4 · **Prerequisites:** K49-01,K49-02 · **Related:** K69-03,K69-04 · **Sources:** [SRC-008], [SRC-230] · B · v0.44

## K69-02 · Work in progress

**Definition:** Work admitted to a defined system that has not met its exit condition.

**Mechanism:** Cumulative admissions minus completions and other explicit exits such as cancellation give WIP.

**Analogy:** Work-in-process inventory in a factory.

**Boundary:** Software inventory can lose value through dependencies, conflicts and demand changes; external backlog still matters.

**Economics:** Reducing excess inventory can save rereading, coordination and rework.

**Risk:** An overly tight limit starves the constraint or hides waiting outside admission.

**Verification:** Reconcile admissions to completions, unfinished items and other exits by ID; compare age distributions.

**Common AI failure:** Treating all uncompleted demand as admitted WIP.

**K:** K4 · **Prerequisites:** K49-06,K66-01 · **Related:** K69-04,K69-06 · **Sources:** [SRC-231], [SRC-008] · B · v0.44

## K69-03 · Rework

**Definition:** Additional work needed to bring previously attempted work to its intended condition.

**Mechanism:** Repeated review, repair, retest and recovery consume the same or downstream resources.

**Analogy:** Reworking an item after inspection.

**Boundary:** Legitimate learning may change the goal; broad rework differs from DORA deployment rework rate.

**Economics:** Probability times the cost of one extra review estimates its expected load.

**Risk:** Suppressing recorded rework can increase escaped defects.

**Verification:** Inspect requirement versions, rejection reasons, review rounds and production incidents.

**Common AI failure:** Labeling every second commit a failure.

**K:** K4 · **Prerequisites:** K66-03,K49-02 · **Related:** K69-01,K69-06 · **Sources:** [SRC-008], [SRC-231] · B · v0.44

## K69-04 · Lead time

**Definition:** Elapsed time from a specified start event to a specified completion event.

**Mechanism:** Link timestamps for the same object; decompose active time and waits, reporting tails and outstanding items.

**Analogy:** Time from order receipt to delivery.

**Boundary:** DORA uses commit to production; reviewer assignment to merge and request to exposure are other boundaries.

**Economics:** Reducing customer-relevant waits can lower delay costs.

**Risk:** Completed-only reporting hides long-running blocked work.

**Verification:** Reconcile revision, deployment, initial assignment and approval timestamps item by item.

**Common AI failure:** Substituting code-generation duration for delivery lead time.

**K:** K4 · **Prerequisites:** K49-01,K49-03 · **Related:** K69-01,K69-02 · **Sources:** [SRC-008], [SRC-231] · B · v0.44

## K69-05 · Decision bandwidth

**Definition:** Sustainable judgment workload under time, quality and professional accountability constraints (book-specific management definition).

**Mechanism:** Risk classes require different verification effort; stable low-risk policy can execute automatically while exceptions reach qualified owners.

**Analogy:** Limited capacity for credit decisions.

**Boundary:** Approval counts do not measure competence; delegation cannot create expertise or bypass high-risk gates.

**Economics:** Reducing redundant checks can free management time, net of monitoring and maintenance.

**Risk:** Buying apparent throughput through default approval or truncated review.

**Verification:** Record risk tiers, effort, timeouts, sampling results and policy revisions.

**Common AI failure:** Treating model confidence as human authorization.

**K:** K4 · **Prerequisites:** K68-01,K68-02,K54-04 · **Related:** K69-02,K69-06 · **Sources:** [SRC-229], [SRC-230] · B · v0.44

## K69-06 · Theory of constraints

**Definition:** A management approach that identifies the current constraint on a system goal, aligns other resources and iterates improvement.

**Mechanism:** The capacity bound for homogeneous serial work without rework is the smallest stage capacity; locate the constraint again after improvement.

**Analogy:** The slowest production station limits output.

**Boundary:** Real constraints may be demand, dependencies, skills or policy; a theoretical minimum alone does not identify them.

**Economics:** Prioritize investment that increases useful delivery at the constraint.

**Risk:** Raising local utilization creates inventory or sacrifices safety for speed.

**Verification:** Compare queues, utilization and demand; retest end-to-end delivery and quality after an intervention.

**Common AI failure:** Assuming extra agents automatically increase actual output.

**K:** K4 · **Prerequisites:** K49-05,K66-02 · **Related:** K69-02,K69-05 · **Sources:** [SRC-008], [SRC-231] · B · v0.44

## K70-01 · Order snapshot

**Definition:** A record of goods, amounts, responsible parties and policy versions at transaction confirmation.

**Mechanism:** Persist the accepted server quote; later catalog edits do not reprice the transaction.

**Analogy:** A copy of an accepted purchase order.

**Boundary:** Not a full database backup or permission for indefinite personal-data retention.

**Economics:** Reduces disputes and manual reconstruction.

**Risk:** Repricing historical refunds from the current catalog or policy.

**Verification:** Change catalog price and verify historical amount and policy version remain unchanged.

**Common AI failure:** Implementing a snapshot as a live catalog lookup.

**K:** K4 · **Prerequisites:** K22-06,K26-01 · **Related:** K70-05,K70-02 · **Sources:** [SRC-030], [SRC-236] · B · v0.45

## K70-02 · Payment reconciliation

**Definition:** Comparing independent order, provider and bank facts by business identity, currency and period.

**Mechanism:** Match payments, refunds, fees, transfers and receipts individually, retaining exceptions and original evidence.

**Analogy:** Reconciling bank statements with company books.

**Boundary:** Copied data and equal totals do not prove item-level correctness; subledgers do not replace statutory accounts.

**Economics:** Detects missed collections, misdirected funds and cash exposure.

**Risk:** Offsetting errors, wrong currencies or periods.

**Verification:** Inject offsetting errors into independent inputs and check each item.

**Common AI failure:** Generating provider records from the order table and claiming reconciliation.

**K:** K4 · **Prerequisites:** K26-06,K22-06 · **Related:** K70-01,K70-04 · **Sources:** [SRC-234], [SRC-237] · B · v0.45

## K70-03 · Localization

**Definition:** Adapting language, formats, fulfillment and transaction policies to a specific market.

**Mechanism:** Maintain effective region, product, channel and seller eligibility rules; recheck at submission.

**Analogy:** Designing shipping and service terms for different markets.

**Boundary:** Language and currency do not establish payment eligibility or legal compliance.

**Economics:** Reduces failed fulfillment and support rework, enabling controlled expansion.

**Risk:** Showing purchasable items that cannot be shipped or paid for.

**Verification:** Negative-test unsupported region and product combinations; check translated promises.

**Common AI failure:** Treating translated UI as completed cross-border commerce.

**K:** K4 · **Prerequisites:** K44-06,K48-04 · **Related:** K70-04,K70-05 · **Sources:** [SRC-233], [SRC-234] · B · v0.45

## K70-04 · Multi-currency

**Definition:** Representing and processing pricing, transaction, settlement and payout facts across currencies.

**Mechanism:** Bind amounts to currency, unit, FX quote and rounding version; record actual settlement separately.

**Analogy:** Multi-currency accounting subledgers.

**Boundary:** Only like currencies may be summed directly; provider endpoints can have special units.

**Economics:** Explains FX costs and exchange-rate exposure.

**Risk:** Always multiplying by 100 or overwriting paid amounts at new rates.

**Verification:** Verify USD and JPY units, historical EUR quote, actual USD settlement and rounding conservation.

**Common AI failure:** Treating all integer amounts as US cents.

**K:** K4 · **Prerequisites:** K22-06,K26-06 · **Related:** K70-02,K70-03 · **Sources:** [SRC-233], [SRC-234] · B · v0.45

## K70-05 · Refund policy

**Definition:** Versioned rules governing refund eligibility, amounts, allocations, authority and external financial responsibility.

**Mechanism:** Read original allocations, reserve capacity and record provider refunds and seller recovery independently.

**Analogy:** Reconciling return authorizations and receivable adjustments separately.

**Boundary:** A successful refund does not establish physical return or seller recovery.

**Economics:** Controls over-refunds and unrecoverable balances.

**Risk:** Concurrent over-refunds, duplicate effects or fictitious recovery.

**Verification:** Reconcile original amount, pending reservations, completed refunds and external transfers.

**Common AI failure:** Treating one refunded order status as completion of every obligation.

**K:** K4 · **Prerequisites:** K21-01,K26-01 · **Related:** K70-01,K70-02 · **Sources:** [SRC-030], [SRC-234] · B · v0.45

## K71-01 · Takeover diligence

**Definition:** Verification of rights, access, runtime, data and obligations before transferring operational responsibility.

**Mechanism:** Link assets, owners, evidence dates, operational checks and blockers.

**Analogy:** Verifying equipment, inventory and operating authority during a factory acquisition.

**Boundary:** Contracts and source delivery do not establish operability; legal rights require professional review.

**Economics:** Exposes post-closing investment, interruption and outstanding obligations.

**Risk:** Critical accounts or recovery still depend on the seller.

**Verification:** Independently build and restore in isolation; verify account and provider control and legal rights.

**Common AI failure:** Equating administrator login with full takeover.

**K:** K4 · **Prerequisites:** K58-01,K58-04 · **Related:** K71-03,K71-05 · **Sources:** [SRC-004], [SRC-015] · B · v0.46

## K71-02 · Stabilization

**Definition:** Constraining a legacy system to an understandable, controlled and recoverable operating range.

**Mechanism:** Preserve revision and configuration evidence; establish recovery and critical-rule baselines; constrain risk and isolate changes.

**Analogy:** Restoring safe factory operating conditions before increasing output.

**Boundary:** Neither a freeze on emergency repairs nor elimination of all debt.

**Economics:** Reduces incident and confounded-change costs.

**Risk:** Concurrent upgrades obscure exposure and causality.

**Verification:** Demonstrate isolated recovery, measure critical indicators and negative-test financial authority.

**Common AI failure:** Substituting a single health check for stabilization evidence.

**K:** K4 · **Prerequisites:** K37-03,K52-05 · **Related:** K71-01,K71-04 · **Sources:** [SRC-004], [SRC-239] · B · v0.46

## K71-03 · Dependency inventory

**Definition:** Inventorying build, runtime, external and human dependencies by version and activation conditions.

**Mechanism:** Cross-check source, configuration, schedules, traces and asset evidence; record unknowns and proof of unreachability.

**Analogy:** A supply-chain inventory and alternate-supplier register.

**Boundary:** An SBOM does not capture every runtime relationship; an unobserved call is not proof of unreachability.

**Economics:** Reduces cutover incidents and repeated investigation due to omissions.

**Risk:** Background jobs or old clients bypass the new path.

**Verification:** Independently enumerate business paths and writers; reconcile with runtime versions and schedules.

**Common AI failure:** Claiming completeness after scanning dependency manifests only.

**K:** K4 · **Prerequisites:** K47-01,K41-02 · **Related:** K71-01,K71-05 · **Sources:** [SRC-004], [SRC-238] · B · v0.46

## K71-04 · Baseline measurement

**Definition:** Recording pre-change behavior, metrics and known coverage gaps under comparable conditions.

**Mechanism:** Fix denominator, window, strata and input snapshot; compare independently with the specification.

**Analogy:** Recording process-specific yield before a factory change.

**Boundary:** Historical behavior may be wrong; statistical agreement cannot replace critical invariant tests.

**Economics:** Supports attribution, benefit detection and reduced rework.

**Risk:** Ordinary samples mask rare severe defects.

**Verification:** Compare independent rules, stratified divergences and denominator changes; report untested scope.

**Common AI failure:** Declaring correctness from 99.9% regression agreement.

**K:** K4 · **Prerequisites:** K52-01,K41-04 · **Related:** K71-02,K71-05 · **Sources:** [SRC-238], [SRC-240] · B · v0.46

## K71-05 · Migration plan

**Definition:** A plan defining transitional states, cutover, rollback, coverage and evidence of legacy-path exit.

**Mechanism:** Observe and reconcile before transferring writer authority by business identity; handle compatibility, in-flight effects and retirement.

**Analogy:** Migrating a factory by product line while accounting for work in progress.

**Boundary:** Routing changes do not block old writers; database rollback cannot retract dispatched external commands.

**Economics:** Controls batch exposure and temporary parallel maintenance costs.

**Risk:** Competing writes, missed paths and unreadable historical state.

**Verification:** Verify stale-write denial, independent reconciliation, full path disposition and recovery gates.

**Common AI failure:** Producing only a target architecture and completion percentage.

**K:** K4 · **Prerequisites:** K32-04,K37-05 · **Related:** K71-03,K71-04 · **Sources:** [SRC-238], [SRC-239], [SRC-240] · B · v0.46

## K72-01 · Incident command

**Definition:** Assignment of decision, execution, record and communication responsibilities during a major incident.

**Mechanism:** Assign an incident lead and bounded authority; separate investigation, containment and updates; change scope based on evidence.

**Analogy:** Command during an emergency factory shutdown.

**Boundary:** Roles may be combined but authority and capability boundaries remain; command does not establish technical correctness.

**Economics:** Reduces duplicated work, conflicting operations and uncontrolled interruption.

**Risk:** Multiple operators independently perform destructive restoration.

**Verification:** Check roles, authorized actions, handoffs and observed decisions in drills.

**Common AI failure:** Treating AI-generated assignments as effective authorization.

**K:** K4 · **Prerequisites:** K53-01,K53-02 · **Related:** K72-03,K72-05 · **Sources:** [SRC-015], [SRC-241] · B · v0.47

## K72-02 · Blast radius

**Definition:** Resources, actors, actions and time windows actually or potentially affected.

**Mechanism:** Trace actual dependencies, data and external effects; classify confirmed, excluded and unknown scope.

**Analogy:** Tracing product recall by batch and distribution path.

**Boundary:** Topology suggests candidate scope; the restored database cannot be the complete loss denominator.

**Economics:** Limits unnecessary shutdown and propagation of uncontained harm.

**Risk:** Missing queues, third parties and silent customers.

**Verification:** Reconcile an independent universe and record exclusions and unchecked entities.

**Common AI failure:** Equating alerted services with all affected customers.

**K:** K4 · **Prerequisites:** K51-03,K53-03 · **Related:** K72-03,K72-04 · **Sources:** [SRC-007], [SRC-015], [SRC-241] · B · v0.47

## K72-03 · Incident timeline

**Definition:** A sequence of incident evidence with sources, time semantics and revision history.

**Mechanism:** Separate occurrence, receipt and processing times, facts, hypotheses and decisions; preserve original records and counterexamples.

**Analogy:** Source documents and posting dates in audit working papers.

**Boundary:** Sequence does not prove causality; missing logs may reflect observation failure.

**Economics:** Reduces duplicated investigation and the cost of incorrect repair.

**Risk:** Clock skew or hindsight creates false attribution.

**Verification:** Check clocks, correlation IDs, independent facts and disconfirming evidence.

**Common AI failure:** Calling a nearby deployment the root cause.

**K:** K4 · **Prerequisites:** K42-03,K51-01,K51-04 · **Related:** K72-01,K72-02 · **Sources:** [SRC-007], [SRC-015] · B · v0.47

## K72-04 · Recovery verification

**Definition:** Proof of a specific recovered business scope using independently checkable conditions.

**Mechanism:** Restore in isolation; check invariants, external facts, backlog, authority, observation and fallback.

**Analogy:** Reconciling inventory after a count with shipping and financial records.

**Boundary:** Readable storage does not establish business correctness; a local unique key cannot guarantee network effects.

**Economics:** Controls repeat charges, missed obligations, recovery time and residual operational cost.

**Risk:** Unknown external commands are repeated.

**Verification:** Reconcile operation ID, amount, state and independent order evidence; test release scope and failure conditions.

**Common AI failure:** Treating green health checks as complete financial recovery.

**K:** K4 · **Prerequisites:** K52-05,K52-06,K53-04 · **Related:** K72-02,K72-05 · **Sources:** [SRC-015], [SRC-241] · B · v0.47

## K72-05 · Customer communication

**Definition:** Responsibility for credible status, actionable guidance and update arrangements for affected parties.

**Mechanism:** Separate confirmed and unknown facts, segment impact, review external statements and follow-up under authority.

**Analogy:** Notifying different customers of delivery arrangements during a supply disruption.

**Boundary:** An update checkpoint is not a restoration promise; legal notices and compensation require qualified review.

**Economics:** Reduces repeat transactions, support load and trust damage.

**Risk:** Claiming full restoration without evidence or exposing sensitive records.

**Verification:** Check consistency with impact inventory, clear actions, update fulfillment and individual follow-up.

**Common AI failure:** Automatically announcing resolution to all customers from partial health metrics.

**K:** K4 · **Prerequisites:** K42-04,K53-01 · **Related:** K72-01,K72-04 · **Sources:** [SRC-015], [SRC-241], [SRC-242] · B · v0.47

## K73-01 · Technical feasibility

**Definition:** Ability of a system to meet objectives under specified conditions.

**Mechanism:** Freeze versions and criteria, sample independently, record outcomes, labor and capacity.

**Analogy:** A factory sample followed by a production-line trial.

**Boundary:** A demo does not establish operating scale; a trial does not establish demand or rights.

**Economics:** Reduces capital exposure to undeliverable promises.

**Risk:** Cherry-picked successes and unreported labor.

**Verification:** Repeat version-bound end-to-end specimens and stress tests.

**Common AI failure:** Treating one successful output as evidence of scale.

**K:** K4 · **Prerequisites:** K58-01,K63-04 · **Related:** K73-02,K73-05 · **Sources:** [SRC-005], [SRC-020] · B · v0.48

## K73-02 · Commercial viability

**Definition:** Conditions for customer payment, sustainable delivery and cost recovery.

**Mechanism:** Connect collections, usage, task contribution, fixed outflow, retention and capacity.

**Analogy:** Restaurant contribution per meal and seating capacity.

**Boundary:** Positive unit contribution does not establish total profit; registration does not establish payment.

**Economics:** Determines whether growth improves cash contribution.

**Risk:** Omitting review, retries and churn.

**Verification:** Reconcile bills, labor and collections and recalculate stress scenarios.

**Common AI failure:** Treating model usage as the whole cost.

**K:** K4 · **Prerequisites:** K55-05,K63-06 · **Related:** K73-01,K73-05 · **Sources:** [SRC-012], [SRC-200] · B · v0.48

## K73-03 · IP ownership

**Definition:** Rights holders, types and scope for created assets.

**Mechanism:** Check contracts, licenses, permitted purposes and actual use by version and origin.

**Analogy:** A leased machine may be used without owning it.

**Boundary:** File access does not prove transfer, training or redistribution rights; obtain legal review.

**Economics:** Affects transferability and substitution costs.

**Risk:** Unsigned contractor agreements or out-of-purpose data use.

**Verification:** Reconcile delivered artifacts and rights chains with specialist review.

**Common AI failure:** Treating an open-source label or generated classification as a legal conclusion.

**K:** K4 · **Prerequisites:** K56-03,K58-02 · **Related:** K73-04,K73-01 · **Sources:** [SRC-020], [SRC-202], [SRC-243] · B · v0.48

## K73-04 · Technical moat

**Definition:** Mechanisms involving technology and complements that impede durable replication of economic value.

**Mechanism:** Compare generic baselines, substitution cost, customer outcomes and retention; investigate replication paths.

**Analogy:** Experienced supply chains and reusable tooling.

**Boundary:** Data volume, patents or speed alone do not prove a moat; unlawful lock-in can destroy value.

**Economics:** Affects durability of differentiation and future contribution.

**Risk:** Foundation-model commoditization erodes differentiation.

**Verification:** Compare baselines on equal tasks and verify substitution and actual renewal.

**Common AI failure:** Attributing a provider model's capability to the venture as proprietary advantage.

**K:** K4 · **Prerequisites:** K56-04,K63-04 · **Related:** K73-03,K73-02 · **Sources:** [SRC-012], [SRC-020], [SRC-202] · B · v0.48

## K73-05 · Capital efficiency

**Definition:** Efficiency of converting cash investment into sustainable operating capability and measurable results.

**Mechanism:** Model incremental cash flows, delays, capacity and the option value of staged commitments.

**Analogy:** Validate a pilot production batch before expanding a factory.

**Boundary:** Static runway omits cash timing; cheap development does not guarantee efficiency.

**Economics:** Affects financing needs, runway and expansion timing.

**Risk:** Assuming improvements happen immediately or escalating because of sunk costs.

**Verification:** Check actual accounts and independent milestones; compare delay and failure scenarios.

**Common AI failure:** Treating forecast profit as collected cash.

**K:** K4 · **Prerequisites:** K55-01,K55-04 · **Related:** K73-01,K73-02 · **Sources:** [SRC-200], [SRC-020] · B · v0.48

## K74-01 · AI production system

**Definition:** A durable system of responsibility, decisions, information, execution and acceptance that survives executor replacement.

**Mechanism:** Define value-stream states, artifact versions, acceptance criteria, release ownership and operating feedback.

**Analogy:** Factory production control and quality traceability.

**Boundary:** Software changes and knowledge work differ from repeated assembly; closed items do not establish value.

**Economics:** Reduces repeated coordination and handoff disruption.

**Risk:** Role labels appear separate while authority is concentrated, or work state substitutes for runtime facts.

**Verification:** Cold-start recovery and trace an item from demand to operating outcome.

**Common AI failure:** Treating multiple chats as an organization.

**K:** K4 · **Prerequisites:** K64-01,K65-04,K66-01 · **Related:** K74-04,K74-05 · **Sources:** [SRC-023], [SRC-219], [SRC-244] · B · v0.49

## K74-02 · Resource portfolio

**Definition:** Allocation of models, compute, human time, professional services, environments and reserve capacity.

**Mechanism:** Filter by risk, then compare fully loaded accepted-item costs and constrained capacity.

**Analogy:** Comparing equipment rental, labor and outsourcing costs.

**Boundary:** Opportunity cost is not cash; unlike task difficulty is not comparable; specialist gates remain separate.

**Economics:** Affects runway, throughput and exposure to tail losses.

**Risk:** Cheap calls produce rework or increase review backlogs.

**Verification:** Record retries, failures, review hours, accepted counts and risk tiers.

**Common AI failure:** Selecting a model solely by its price per million tokens.

**K:** K4 · **Prerequisites:** K63-03,K69-05,K69-06 · **Related:** K74-01,K74-03 · **Sources:** [SRC-230], [SRC-244] · B · v0.49

## K74-03 · Governance metric

**Definition:** A measure connecting governance to business consequences with explicit denominator, window, strata and action thresholds.

**Mechanism:** Preserve cohort membership, unresolved states, risk classes and actual business exposure.

**Analogy:** Counting shipment acceptance and warranty defects by cohort.

**Boundary:** Rates are undefined without exposure; association is not causation.

**Economics:** Identifies bottlenecks, rework and exposure before unsafe expansion.

**Risk:** Splitting items, removing tests, hiding escalations or dropping unresolved items.

**Verification:** Reconcile source events, denominators and strata; sample failures.

**Common AI failure:** Reporting a favorable aggregate pass rate while omitting work in progress and risk.

**K:** K4 · **Prerequisites:** K69-01,K69-02,K69-03 · **Related:** K74-02,K74-05 · **Sources:** [SRC-230], [SRC-232] · B · v0.49

## K74-04 · Escalation mechanism

**Definition:** A control mechanism routing out-of-scope, conflicting or under-evidenced matters to competent owners while retaining a safe state.

**Mechanism:** Bind question, policy version, scope and risk; deduplicate, block, verify and revalidate.

**Analogy:** Bank exceptions routed to a specialist review queue.

**Boundary:** Approvals cannot be shared across unlike regions or risk; timeout cannot grant consent.

**Economics:** Saves redundant decision time and limits losses.

**Risk:** Replacing enforcement with a chat notice or counting unknowns as passes.

**Verification:** Test duplicates, conflicts, version changes, missing expertise and exhausted capacity.

**Common AI failure:** Consolidating similar titles into one authorization.

**K:** K4 · **Prerequisites:** K64-03,K68-03,K68-05 · **Related:** K74-01,K74-05 · **Sources:** [SRC-219], [SRC-244] · B · v0.49

## K74-05 · Organizational learning

**Definition:** Converting operating feedback into approved, reproducible capability reusable across execution environments.

**Mechanism:** Collect facts, distinguish causes, approve policy or system changes, regress and follow up.

**Analogy:** Turning a quality incident's remedy into process and acceptance specimens.

**Boundary:** Prompts cannot replace data constraints; unapproved proposals cannot take effect automatically.

**Economics:** Reduces recurring failures, knowledge loss and handoff costs.

**Risk:** Treating all chats as authoritative or letting agents elevate their own permissions.

**Verification:** Recover artifacts in a fresh environment; verify root-cause specimen, policy version and follow-up.

**Common AI failure:** Equating a generated retrospective with actual organizational learning.

**K:** K4 · **Prerequisites:** K65-01,K65-03,K67-05 · **Related:** K74-01,K74-04 · **Sources:** [SRC-023], [SRC-244] · B · v0.49

## K75-01 · Constraint analysis

**Definition:** Separate objectives, hard constraints, adjustable parameters and unknowns to identify feasible choices.

**Mechanism:** Exclude routes that violate cash, authority or risk gates, then compare feasible conditional options.

**Analogy:** Plan freight under budget and route constraints.

**Boundary:** Permission to begin development is not release permission; hard constraints cannot be offset by weights.

**Economics:** Avoid committing costs to routes without delivery prerequisites.

**Risk:** Offset money or authorization risk with predicted growth.

**Verification:** Recompute budget, capacity, release gates and choices under changed assumptions.

**Common AI failure:** Turn all constraints into weights and choose the highest score.

**K:** K4 · **Prerequisites:** K01-04,K73-05,K74-04 · **Related:** K75-02,K75-03 · **Sources:** [SRC-002], [SRC-023] · B · v0.50

## K75-02 · Evidence weighting

**Definition:** Assess evidential scope by relevance, completeness, independence, version and currency.

**Mechanism:** Build a claim–evidence–counterevidence–unknown–next action matrix.

**Analogy:** Trace financial claims to individual supporting records.

**Boundary:** Tests do not establish untested environments; correlated sources are not independent evidence.

**Economics:** Prioritize evidence that can change decisions, reducing unproductive investigation.

**Risk:** Treat polished explanations or copied reports as operating facts.

**Verification:** Inspect original evidence, versions, counterexamples and conclusion limits.

**Common AI failure:** Generate unsupported confidence numbers or fabricated execution records.

**K:** K4 · **Prerequisites:** K01-03,K67-01,K72-04 · **Related:** K75-01,K75-05 · **Sources:** [SRC-002], [SRC-015], [SRC-219] · B · v0.50

## K75-03 · Reversible decision

**Definition:** Limit irreversible exposure and preserve options through staged commitment, isolation and exit preparation.

**Mechanism:** Check code, configuration, data, external effects and customer commitments separately.

**Analogy:** Pilot a small batch while retaining an exit path.

**Boundary:** Disabling a flag cannot reverse a successful refund or retrieve disclosed data.

**Economics:** Reduce sunk and exit costs before new information arrives.

**Risk:** Treat binary rollback as rollback of all system state.

**Verification:** Exercise old readers, isolated recovery, in-flight inquiry and compensation.

**Common AI failure:** Claim a feature flag guarantees complete reversibility.

**K:** K4 · **Prerequisites:** K71-05,K72-04,K55-01 · **Related:** K75-04,K75-05 · **Sources:** [SRC-002], [SRC-015] · B · v0.50

## K75-04 · Stop condition

**Definition:** Translate unacceptable risk or failed value criteria into observable thresholds, actions and ownership.

**Mechanism:** Stop new exposure, preserve evidence, resolve in-flight facts and revalidate the current version.

**Analogy:** Stop a production line on defects and inspect before restart.

**Boundary:** Zero incidents with zero exposure establish no safety; stopping does not undo effects.

**Economics:** Limit incident spread and continuing cost of ineffective pilots.

**Risk:** No owner, no enforceable action, or automatic approval after timeout.

**Verification:** Inject threshold breaches, in-flight success, stale evidence and missing approval.

**Common AI failure:** Specify alerts without stop and restart ownership.

**K:** K4 · **Prerequisites:** K68-01,K72-04,K74-04 · **Related:** K75-03,K75-05 · **Sources:** [SRC-015], [SRC-219] · B · v0.50

## K75-05 · Decision memo

**Definition:** Versioned record answering a defined decision with rationale, constraints, evidence, authority and review.

**Mechanism:** Freeze facts and assumptions, compare alternatives, record objections and reconsideration triggers, link actual artifacts.

**Analogy:** Traceable board resolution and investment workpapers.

**Boundary:** A memo is not an executed release or legal approval.

**Economics:** Reduce repeated discussion and handoff cost while preserving options.

**Risk:** Retroactively rewrite forecasts or approve against unversioned evidence.

**Verification:** Have an absent reviewer recompute and verify evidence, versions and review date.

**Common AI failure:** Generate formal formatting while omitting the decision and unknowns.

**K:** K4 · **Prerequisites:** K67-01,K73-05,K74-05 · **Related:** K75-01,K75-02,K75-03,K75-04 · **Sources:** [SRC-023], [SRC-219] · B · v0.50

