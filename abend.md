# Error handling and recovery

Apply the [shared scope and preservation rules](playbook.md#scope-and-mode) even when invoked directly. Audits are read-only. Implement only requested work.

Trace failures through the affected paths. Preserve deliberate resilience and make unexpected failures visible to operators. Follow project conventions for logging, telemetry and tests.

## Exception and error handling
- broad catches
- catches that log and continue
- catches that return empty, falsey, default, or cached values
- catches that convert errors into warning/status objects
- catches that suppress known failure modes
- catches with comments like expected, ignore, best effort, non-fatal, fallback, safe to continue, or optional
- API handlers that return generic success or generic failure wrappers
- background jobs, schedulers, and workers that consume failures without escalation

## Logging and observability
- logs downgraded from error to warning/info/debug
- logs emitted only in certain runtime modes
- hidden stack traces
- rate-limited, deduplicated, or disabled logs
- warning and log filters
- telemetry, metrics, or alert suppression
- places where repeated failures are hard to distinguish from success

## Runtime suppression
- warning filters
- lint, type, or static-analysis suppressions
- deprecation suppression
- third-party warning suppression
- no-op behavior
- optional dependency guards

## Resilience and fallback behavior
- retries
- fallback values
- degraded mode paths
- partial success flows
- continue-on-failure paths
- queue/task failure handling
- timeout handling
- circuit breakers
- health checks that treat failures as soft failures

## Cancellation, shutdown and recovery
- cancellation propagation and bounded task/process shutdown
- resource ownership and cleanup failures that can mask the original error
- partial writes, transaction boundaries, crash recovery and duplicate retries
- accurate durable/partial/unknown status after storage failures
- safe error details: preserve useful diagnostics without exposing credentials, private payloads or sensitive subprocess output

Review broad catches in context, including ownership boundaries and existing recovery behavior. Narrow them when that fixes a demonstrated problem; do not remove deliberate handling merely because a catch is broad.

## Environment-specific strictness
- production and non-production behavior differences
- debug-mode checks
- test-mode strictness
- production-mode suppression
- environment flags that change exception handling, validation, observability, or fail-open/fail-closed behavior

## Implementation Requirements

For each meaningful issue, choose the appropriate response.

1. Keep healthy resilience
   - Preserve the behavior.
   - Make intent clear with concise comments where helpful.
   - Ensure logs, metrics, or status surfaces make failures visible enough.
   - Add or update tests if behavior is important.

2. Tighten risky handling
   - Narrow broad catches.
   - Re-raise unexpected errors.
   - Fail closed where appropriate.
   - Preserve stack traces in appropriate private diagnostics; redact sensitive content and keep public errors safe.
   - Avoid returning misleading success.
   - Replace silent defaults with explicit errors or typed fallback results.

3. Improve observability
   - Add actionable logging while protecting secrets and private data.
   - Add metrics, counters, status flags, or structured error information where the codebase has a pattern for it.
   - Make repeated failures diagnosable.

4. Remove unused fallback behavior
   - Confirm [retirement](ssot.md#classify-removal-candidates) before deleting apparently unused recovery paths.
   - Remove no-op code that hides real behavior.
   - Correct comments that describe behavior inaccurately.

5. Document current behavior
   - Write or update README/docs content where this behavior affects setup, operations, production behavior, known limitations, or incident response.
   - Keep documentation factual and tied to implemented behavior.

## Risk Model

Assess each case through these lenses:
- Reliability: can this hide broken behavior or unstable execution?
- Data integrity: can this create bad, partial, duplicated, or missing data without visibility?
- Security: can this hide auth, permission, validation, secret, or audit failures?
- Observability: can this make debugging, alerting, or incident response materially harder?
- Operations: can this create silent degradation, recurring noise, or hard-to-diagnose incidents?

Severity guidance:
- Critical: likely to hide serious production failure, security exposure, or data corruption.
- High: meaningful production risk that should be fixed promptly.
- Medium: acceptable temporarily but should be improved.
- Low: minor blind spot or maintainability issue.
- Note: intentional, low-risk behavior that is clear and acceptable.

## Search Heuristics

Search for patterns and keywords such as:
- try
- except
- catch
- pass
- continue
- return None
- return []
- return {}
- logger
- warning
- suppressed
- ignore
- fallback
- best effort
- non-fatal
- safe to continue
- optional
- timeout
- retry
- default
- noop
- no-op
- silent
- filterwarnings
- ts-ignore
- eslint-disable
- noqa
- pylint disable
- type ignore

Also inspect:
- middleware
- API handlers
- frontend fetch and render flows
- background jobs and workers
- queue consumers
- schedulers
- cron-style tasks
- health checks
- integration clients

## Verify and report

Exercise the relevant failure and recovery paths under the [shared verification rules](playbook.md#verification-and-stopping). Check the caller’s result and operator diagnostics, including redaction. Explain the important failures and why each retained suppression is safe.
