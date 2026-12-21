# Full SSOT review playbook

For every supported user-facing flow, prove which operation ran, which exact data and rules produced its outcome, and how long each stage took from intake to the screen. Give each logical operation one durable process ID. Account for every product data set, including shared inputs, historical versions, and derived copies.

Use this playbook when asked to run or extend a full SSOT review. The target repository supplies its product behavior, environments, and required checks. Record the candidate, relevant working changes, environment, scope, and whether the assignment includes repairs. Use [SSOT enforcement](ssot.md) when repairing competing owners or implementations.

Apply the [shared scope and preservation rules](playbook.md#scope-and-mode) even when invoked directly. Audits are read-only. Implement only requested work.

Record the [installed prompt revision and fingerprint](README.md#verify-the-installed-or-proposed-bundle) alongside the target revision and relevant local differences in each pilot or evidence record.

## 1. Prove one real workflow first

Choose an existing action or background update that crosses intake, persistence, and the normal UI. Pick one result whose exact version can be identified on the screen. Choose a material change or failure that would expose stale or incorrect behavior. Record its expected final state before running it. The [Predict pilot](ssot-review-predict-pilot.md) shows how to start with an exact price change and withdrawal.

1. **Map authority.** Identify the intake, processor, authoritative data writer and rules, committed record, API or equivalent delivery boundary, and rendering component. Include queues, databases, alternate writers, feature flags, caches, offline data, imports, fallback readers, and direct links that affect the chosen result. Cite code and constraints that establish authority.
2. **Walk forward.** Trigger the operation through a supported entry point. Follow the process ID, attempts, exact inputs, derived versions, and terminal outcome through each boundary. Capture the first relevant screen state and the exact version visible there. Record intermediate visible states when they could mislead the user.
3. **Walk backward independently.** Start from the screen's record and result version. Find the exact response or local state, the committed version, the data versions and rule/configuration versions used, and the producing process. Both walks must agree. Compare the rendered value and status with the committed record, accounting for intended formatting and scope.
4. **Exercise the branches that can change the evidence.** Run a useful success and the applicable zero, empty, partial, invalid, denied, stale, and unavailable outcomes. Exercise cache or last-known display, retries, duplicate delivery, restart/replay, overlapping operations with out-of-order completion, and Stop/cancel where supported. Use one case for multiple branches only when the evidence actually exercises each branch.
5. **Record gaps and repeat.** Name each missing join, invisible boundary, conflicting writer, or timing gap and the claim it prevents. When repairs are in scope, fix the responsible boundary, rerun the same case and affected consumers, and retain both sets of evidence. Use the completed pilot to calibrate the evidence template and effort for subsequent flows.

Use a safe fixture, retained replay, or ordinary running product according to the claim. A fixture can qualify the app and storage path with controlled inputs. Live provider latency requires observations from that operating environment. Label scope, candidate, evidence class, and clock source for each run.

## 2. Prove identity and lineage

| What to prove | Required evidence |
| --- | --- |
| Logical operation | Create or resolve one stable `process_id` at acceptance. Cover a user prompt or action, scheduled dispatch, provider push, or import as applicable. Define the logical unit for long-running subscriptions and batches so an individual result can be investigated. Link explicit re-runs or child operations to their parent when they represent separate work. |
| Execution attempts | A retry, queue redelivery, or recovery of the same accepted work preserves `process_id`. Give retries distinct attempt IDs and record whose execution committed. Retain submission idempotency separately and test duplicate and overlapping work. |
| Record provenance | Every durable product record version resolves to one producing process, directly or through a durable proof such as an immutable batch manifest or commit table. Record the authoritative writer, stable entity key, immutable version, and commit outcome. Preserve the producer of shared, cached, copied, and historical records. |
| Exact dependencies | Record versioned input references and the transformation or rule version needed to explain the output. Keep every contributing version for joins and aggregations, or a reproducible immutable manifest. Record source event time, acquisition time, and freshness policy when they shape the result. |
| Consuming operation | A screen open, reload, or read can have its own process. Link it to the exact result version and original producer it used. For a screen combining producers, trace each material result to its own producer through the consuming operation. |
| Version selection and terminal state | Prove which version won and why in cache, fallback, supersession, concurrent publication, and replay. Record successful zero results, errors, cancellation, or supersession, with the applicable screen state and any partial writes. |

Reuse the target's existing identifiers when durable joins prove these relationships. A source key, receipt digest, offer ID, worker/PID, database row ID, or trace ID can be evidence in a join. Test its scope and lifetime before using it as the operation identity. Use transactionally consistent recording for the committed output and its lineage, plus deduplication and reconciliation for events written asynchronously.

Keep only the data required for the proof. Prefer versioned prompt/input references, digests, and sanitized summaries with access-controlled links to any retained originals. Store the minimum lineage and terminal record for each operation. Use sampled diagnostics for extra detail when useful. Apply the target's access, retention, and deletion policies. Track permitted lineage loss explicitly, including redacted, expired, and legacy unknown-origin records. Reconstruct legacy lineage only from verifiable evidence.

## 3. Measure each stage through the screen

Capture the start, finish, duration, outcome, process/attempt, and boundary evidence for each material stage. Use the following stage list to set up the trace. Every relevant stage needs a measure or an open evidence gap. Record why omitted stages do not apply.

| Boundary | Capture |
| --- | --- |
| Trigger and acceptance | Browser action, request or prompt acceptance, scheduled due time and actual dispatch, or inbound provider event receipt. Label the starting clock used in the headline metric. |
| Queue and claim | Enqueued time, eligible time, worker start, dependency or lock waits, and recovery or retry backoff. Preserve the initial queue clock when coalescing. |
| Acquisition and transformation | Provider dispatch, response and receipt, then decoding, validation, retention, normalization, matching, and calculation where they occur. Distinguish source age from time spent processing. |
| Commit and publication | Write/transaction start, durable commit, when readers could retrieve the version, and any notification or propagation delay. Measure transaction or lock wait separately when it is material. |
| Delivery and screen | Request start, API response or push receipt, chosen version and status, UI state application, and the first visible relevant frame. Distinguish a DOM mutation from a visible result. Observe each material screen or record a different explicit delivery endpoint for an output such as a download. |
| Failure and cancellation | Time of failure or stop request, acknowledgment, actual cleanup completion, retry or timeout, and the final user-visible state. Validate any write or publish that can race cleanup. |

Use monotonic elapsed time within a component and timestamped handoffs across components. Record clock source and uncertainty where clocks differ. Use the browser's own elapsed clock for an action-to-screen measurement when both endpoints are observable there. Derive end-to-end timing from its two endpoints and show overlapping stages on the same timeline. Report the blocking path, polling or refresh wait, and gaps separately. An uncertain interval stays uncertain. Report raw observations and sample conditions before drawing a percentile or service-level conclusion. Use the product's actual latency target where one exists.

## 4. Build and reconcile both inventories

Maintain one target-owned coverage register and an evidence index that can be updated across passes. Reuse the target's tracker or review artifacts. Pin the baseline so that new or changed paths can be identified later.

**Start from product entry points.** Walk the product and reconcile what is visible against route and screen definitions, buttons and menus, deep links, requests and prompts, account and feature modes, imports and exports, notifications, read-only opens, and background work that changes something the user sees. Give each distinct trigger and outcome path a flow row. Group routes only when they share authority, timing boundaries, and outcome behavior, and verify that each surface consumes the expected version.

| Flow | Trigger and visible result | Distinct branches and surfaces | Data and producer references | Identity | Lineage | Timing | Evidence or open action |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Stable flow key | Entry point → exact outcome | Branches, roles, modes, and screens | Data keys and upstream producers | Status | Status | Status | Candidate, run, links, and remaining gap |

**Walk data from both ends.** Inventory source feeds, durable tables and objects, derived outputs, indexes, caches and replicas, exports, and retained records. Reconcile schema/migrations, model and store registrations, writer call sites, background jobs, and UI/API consumers. Include system data that affects product behavior, such as permissions, limits, feature settings, and control latches. Trace each data set from writer to all material consumers and back from each consumer to the exact producer and input versions. Account for internal-only and legacy data with a named lifecycle and owner.

| Data set or record family | Authority and all writers | Producer and version join | Inputs or parent versions | Readers and consuming flows | Lifecycle and reconciliation | Evidence or open action |
| --- | --- | --- | --- | --- | --- | --- |
| Stable data key | Owner, canonical store, copies | Durable process-to-version link | Source facts or derived dependencies | Flow keys, internal jobs, or history | Current, replay, retention, delete, orphan disposition | Coverage and evidence |

Reconcile route/action definitions with the flow register and write paths with the data register. Use full-scope integrity checks on data sets wherever practical to find missing producer links, version collisions, conflicting authorities, orphan dependencies, and invalid current pointers. Where a scan is bounded, record its denominator, sampled population, and uncovered bounds. Sampled runs prove the observed cases. A structural invariant needs a constraint, current call-path proof, or checks that cover the scoped population. Each unexplained route, writer, reader, or record family remains open.

## 5. Run in waves and retain the proof

After the pilot, review flows with the same dependencies together. Prioritize decisions users act on, high-volume paths, shared data owners, then infrequent routes and historical/recovery paths. Reuse evidence for a shared upstream boundary only when the candidate, input/version, behavior, timing boundary, and environment match the claim. Prove each consumer's version selection and screen independently.

For each exercised branch retain one evidence record in the target's existing evidence location. Include the following in a form a reviewer can retrieve after the run:

- **Setup:** flow and branch, candidate and dirty inputs, environment, timestamp, trigger, expected outcome, and repro command or steps.
- **Identity:** accepted process ID, attempt IDs and commit result, and any separate producer or consumer process references.
- **Lineage:** exact input references, rule version, output entity and immutable version, commit/writer witness, reader response, and matching visible value/status.
- **Timeline:** stage start and finish, clock source, elapsed times, visible-frame witness, and any gaps or uncertainty.
- **Outcome:** observed behavior, discrepancies, applicable authorizing requirement, evidence links, and the repair or next action with its owner.

Mark each proof dimension for each required branch as `proven`, `defect`, `unverified`, `blocked`, or `not applicable` with a reason. A detected defect needs evidence of the incorrect behavior. An unverified item names the missing evidence. A blocked item identifies the dependency that prevents collecting it. Summarize denominators separately for flows, branch cases, and data sets, with open rows linked to the evidence or action. A reviewed flow can have findings. Full proof requires the inventories to reconcile, all applicable branches and data lineages to carry evidence at the claimed level, and no unexplained gaps in identity, lineage, or timing. State the result per environment and candidate.

At closeout, identify the first missing or incorrect handoff in each open flow and its effect on the user. If repairs were requested, finish and verify the supported work, then carry unresolved dependencies into the tracker. On later passes, reopen affected rows when intake, producers, rules, schema, cache policy, job scheduling, delivery, or rendering changes. Add newly discovered flows and data sets, retain equivalent evidence where justified, rerun the changed journeys, and reconcile the inventories again.
