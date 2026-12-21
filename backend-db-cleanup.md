# Backend and database cleanup

Apply the [shared scope and preservation rules](playbook.md#scope-and-mode) even when invoked directly. Audits are read-only. Implement only requested work.

Use three perspectives together: a backend engineer following requests and jobs, a database engineer checking integrity and access patterns, and an operator diagnosing failures and recovering service. Work from the actual implementation and product requirements. Apply only the sections relevant to this system; a local SQLite application does not need a distributed-service architecture.

## Establish the current system and scope

Review runtime and storage contracts and migration history. Identify supported database engines and versions, entry points, background workers, external integrations, and validation commands. Distinguish source, installed applications, active databases, and frozen review builds.

For a focused request, trace the affected operation and its dependencies. For a broad review, trace two or three representative paths, including a critical write and an important read or background job where present. Follow input validation, authorization, domain rules, storage, external effects, and the result exposed to callers. Include a failure or retry path. Review sprint changes and their shared dependencies without limiting the review to changed lines.

Keep source-level migration repairs and disposable synthetic database tests within the requested scope. Flag incompatible contract changes for a decision. Avoid introducing infrastructure, frameworks or abstractions solely to satisfy this prompt.

## Preserve data meaning and integrity

- Check that types, nullability, defaults, keys, uniqueness, foreign keys, and check constraints express the actual domain rules. Validate at system boundaries and enforce invariants in storage where supported. Account for existing records before tightening constraints.
- Preserve distinctions such as unknown versus zero, absent versus empty, stale versus current, requested versus applied, and observed versus inferred. Check units, precision, rounding, timestamps, time zones, identifiers, provenance, and serialization across boundaries. Use exact representations where the domain requires them.
- Identify the authoritative source for each important value. Remove localized duplicated rules and conflicting derived state. Verify that aggregates, caches, summaries, and materialized views stay consistent with their inputs and can be rebuilt where required.
- Check ownership and tenant scoping through reads, writes, joins, bulk operations, and background jobs. Preserve authorization checks across service and storage boundaries. Keep SQL parameterized and dynamic identifiers explicitly constrained.
- Review deletion, cascading effects, archival, and retention against documented requirements. Identify orphaned records, unbounded growth, and incomplete cleanup logic using synthetic cases or already authorized evidence. Do not invent retention periods, discard audit/accounting history, or delete real records as housekeeping.

## Make writes, jobs, and external effects reliable

- Put each atomic business operation inside the appropriate transaction. Check commit/rollback behavior, connection lifecycle, exception paths, and partial writes. Keep transactions short and avoid unnecessary network calls while holding locks.
- Inspect concurrent updates, duplicate submissions, worker overlap, and read-modify-write sequences. Use existing constraints, conditional updates, locking, or version checks to enforce the required behavior. Do not rely solely on an application pre-check for uniqueness.
- Make retryable operations idempotent where required. Check deduplication keys, their scope and lifetime, acknowledgement ordering, checkpoints, and crash recovery. A timed-out external request may have succeeded; preserve uncertain outcomes and reconcile them before retrying a consequential effect. Do not claim exactly-once execution without evidence.
- Bound retries, timeouts, concurrency, and queue growth. Retry only appropriate failures and use the project's backoff conventions. Check cancellation, graceful shutdown, abandoned work, lease expiry, and resumption after interruption. Preserve Stop choices and held/uncertain operations.
- Handle database contention, unavailable dependencies, malformed responses, and partially available data explicitly. Avoid swallowed errors, success responses after failed persistence, and fallback values that conceal missing or invalid data.

## Keep schema changes safe and repeatable

Compare models, schema definitions, migration files, and startup behavior. Verify that a fresh database and upgrades from relevant supported prior schemas reach the intended state. Check migration ordering, version bookkeeping, and concurrent-start behavior where applicable.

Do not rewrite migrations already applied to supported installations. Prefer an additive corrective migration. For changes involving data transformation, constraints, or large tables, consider compatibility during rollout, backfill batching, lock duration, interruption, restart behavior, and validation of the resulting records. Use expand/contract steps when the supported deployment model requires mixed-version compatibility.

Exercise affected migrations with representative synthetic prior data, including nulls, duplicates, and boundary values when relevant. Check that legitimate data survives and invalid data receives an explicit, supported disposition. Do not silently coerce or drop records to make an upgrade pass.

Verify the documented recovery approach for the affected change. A rollback may be a forward repair or restoration from backup; do not add a destructive downgrade just to claim reversibility. Distinguish a tested migration on disposable data from a migration applied to an installed or production database.

## Improve performance with evidence

When another workflow can affect the operation under review, check admission before attributing a delay to query execution.

1. Follow one ready input through the admission condition, early returns, queue or suppressed wakeups, retry schedule and first user-observable result. Identify whose state the guard reads and which caller it blocks. Check the [authority for that scope](ssot.md#establish-authority), including any required global stop.
2. Hold the primary input, starting state and clock fixed in a disposable comparison. Vary only the optional work across absent, active, stalled and recovered states where relevant. Include an unrelated tenant or resource when isolation matters. Distinguish an independent recovered sample from observing pending work resume.
3. Count attempts, starts and refusals over the same window. Include attempts that never started in the denominator. Account separately for due work that received no wakeup. Report the visible revision or status, elapsed time and any unfinished wait. If no query ran, query duration is unavailable. A stale result at the end of the window gives only a lower bound on delay.

For work that reaches the database, use the relevant checks below.

- Inspect important query shapes for unnecessary scans, N+1 access, repeated computation, excessive round trips, unbounded results, and avoidable loading of large fields. Check stable ordering and pagination, including ties and concurrent changes where the contract requires it.
- Match indexes to actual filters, joins, ordering, and uniqueness requirements. Consider write cost and redundant indexes. Do not add indexes to every column or remove one without checking its role in constraints and supported workloads.
- Use query plans and representative synthetic data to investigate suspected bottlenecks. Prefer nonexecuting plan inspection first; execution-based analysis can run writes, acquire locks, or impose significant load. Run such analysis only on a suitable disposable or explicitly authorized target.
- Measure before and after under matched conditions for a performance fix. Record enough context to interpret the result: engine/version, data size and distribution, query or operation, and relevant timing or plan change. Small fixtures establish correctness, not production-scale performance.
- Review connection pool limits, transaction duration, lock contention, batch size, memory use, and database-specific behavior. Scope settings to the operation or transaction when appropriate. Do not apply global tuning, extend timeouts, or disable safeguards merely to conceal an inefficient path.
- Check cache keys, invalidation, expiry, freshness, and behavior when the cache is unavailable. Introduce caching only for a demonstrated need with a clear consistency contract.

## Tighten backend contracts and structure

Keep transport, orchestration, domain policy, and persistence responsibilities understandable. Reuse established boundaries and shared rules. Extract mixed responsibilities when useful; avoid broad rewrites, generic repository layers, or new service boundaries without a demonstrated need.

Check request/response schemas, validation, error semantics, pagination, and compatibility with existing callers. Make configuration defaults explicit and validate required settings at an appropriate boundary. Ensure startup, readiness, shutdown, and resource cleanup reflect actual dependency and lifecycle requirements.

Before removing a storage adapter, fallback or configuration, [check support and confirm retirement](ssot.md#classify-removal-candidates). Keep credentials and personal data out of logs and error responses. Apply localized security fixes supported by evidence; use the dedicated security prompt for a broader security review.

## Make failures diagnosable and recovery credible

Review the signals an engineer needs to distinguish a slow query, blocked transaction, failed migration, retry loop, stale worker, and unavailable dependency. Improve existing logs and metrics where a concrete gap prevents diagnosis. Include useful operation context and correlation identifiers without recording secrets, full sensitive payloads, or high-cardinality metric labels. Avoid noisy logging on every successful row or retry.

Check that existing backup and restore instructions cover the authoritative data and supported engine. Where relevant and feasible, exercise recovery using a disposable synthetic database and verify recovered data, not merely command exit status. Do not copy private databases or schedule new backup infrastructure through this prompt. State clearly when restore capability remains untested.

For recurring maintenance such as pruning, compaction, vacuuming, reindexing, or refreshing derived data, verify the need, target, locking/load implications, and failure behavior. Improve existing scripts and documentation where warranted; do not execute maintenance against active databases simply because it appears on a checklist.

## Verify the affected behavior

Use existing project checks and a disposable synthetic environment. Confirm that database tests cannot resolve to an owner or production target, and that external integrations use fakes unless live use is already authorized. Use the actual supported engine for engine-specific SQL, constraints, transaction behavior, and migrations; an in-memory substitute does not establish those properties.

Run focused checks for changed behavior: successful reads/writes, rejected invalid data, rollback after failure, duplicates/retries, concurrency, migration from supported prior state, or cancellation/restart as applicable. Add regression tests for demonstrated bugs and important invariants. Prefer observable outcomes over tests that merely mirror implementation details.

Follow the [shared verification rules](playbook.md#verification-and-stopping). Include relevant formatting and static checks. Broaden for shared contracts and migration risk. Never weaken assertions, disable constraints or increase timeouts solely for a passing result. Identify engine-specific gaps. Passing unit tests alone cannot establish performance, recovery or production readiness.

## Leave a maintainable result

Update existing storage/runtime contracts, migration guidance, configuration examples, and operating instructions only where the implementation or findings require it. Keep one current explanation of each rule. When tracker updates are in scope, use the existing tracker with a concrete outcome and verification step.

In the [handoff](playbook.md#final-report), identify the database engine, disposable environment, matched performance evidence and schema compatibility or recovery implications. State whether any real database was accessed or changed and whether migrations ran.
