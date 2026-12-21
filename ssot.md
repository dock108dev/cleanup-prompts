# Single source of truth (SSOT)

Identify where each in-scope decision is made, what authorizes it and which workflows depend on it. A single implementation can enforce the wrong rule consistently.

For a product-wide review of process identity, data lineage, and timing from intake to the screen, start with the [full SSOT review playbook](ssot-review.md).

## Scope and working approach

- Apply the [shared scope and preservation rules](playbook.md#scope-and-mode) even when invoked directly. Audits are read-only. Implement only requested work. A focused review does not require a product-wide inventory.
- Before editing, read the current README, relevant tracker, candidate identity, Git status, and applicable maintenance decisions. Check supported modes and existing work so the pass builds on the current project.
- Preserve unrelated changes, evidence, editable masters, owner data, frozen builds, and prepared review artifacts. Do not reset, discard, commit, push, publish, or release without authorization. If a review candidate must remain fixed, work separately and identify the resulting source changes.
- Existing authorization carries forward. This prompt alone does not authorize live collection, provider spending, owner-data access or migration, signed builds, or external operations.
- Do not ask permission for routine fixes or create an exhaustive change ledger. Summarize routine work briefly; explain complicated changes, their reason, effect, and remaining uncertainty. When a change requires an unresolved product or architecture decision, report a concrete follow-up and continue independent work.

## Objective

Give each supported rule one implementation that serves its intended callers. Preserve supported behavior, including recovery and compatibility. In an audit, report findings and recommendations without edits. In cleanup, resolve demonstrated conflicts, remove proven obsolete paths in scope and verify the affected outcomes.

## Establish authority

Use current behavior as a compatibility baseline. For each consequential decision, keep three kinds of evidence separate in your notes and handoff.

| Question | Evidence to record |
| --- | --- |
| What happens today? | The deciding module and condition, affected callers and workflows, observed outcome and any tests that encode it. Trace a shared rule even when there is only one implementation. |
| What should happen? | Cite the applicable product requirement, owner decision, supported contract or safety constraint. Identify the versions, modes and workflows it covers. Code and a passing test alone cannot establish that a disputed policy is required. |
| What do you recommend? | Explain the consequence for the user. Preserve a required safeguard within its scope. Identify a defect when behavior violates a requirement and target the responsible decision. Distinguish engineering advice from a product commitment. |

When authority is missing or conflicting, mark the policy **unresolved**. State the exact decision needed, affected workflows, consequence and source or owner that can settle it. Leave the disputed behavior intact while continuing independent work. For a dependency between workflows, use the [focused performance check](backend-db-cleanup.md#improve-performance-with-evidence).

## Classify removal candidates

Inventory competing implementations, aliases, adapters, disabled switches, fallbacks and apparently unreachable branches in the requested scope. For each consequential candidate record its location, purpose, callers, evidence and disposition. Ask what data would become unreadable or which supported operation could no longer run if it disappeared.

Check relevant entry points, scripts, retained formats and backups, migrations, restore instructions, opt-in modes, seasonal schedules, supported deployments and regression fixtures. A disabled default, an empty caller search or missing recent telemetry alone cannot establish retirement.

- **Proven obsolete.** Cite positive evidence such as an explicit retirement covering affected versions or a completed migration that accounts for retained data and supported readers. Remove the path only when in scope and its remaining consumers are accounted for.
- **Supported but dormant.** Keep the entry point, switch, reader, instructions and distinct regression coverage. An old format can remain a required input after the writer stops producing it.
- **Unresolved usage.** Preserve the path and its current defaults. Name the concrete risk and smallest check that would resolve it, such as checking the last supported deployment manifest with its owner. Continue with independently justified removals.

## Implement and verify authorized changes

- Route duplicate callers through a shared implementation only where the requirement and scope agree. Preserve intentional differences between workflows. Replace silent fallback with explicit failure only when the supported contract requires rejection.
- Simplify callers and update affected configuration, examples and documentation after confirmed retirement. Retire tests only when their obligation is gone or equivalent protection remains. Keep supported recovery instructions discoverable.
- Test the affected public behavior against an independent expectation. For a proposed change to a reader, restore a retained synthetic sample and compare its decoded values with a known result. Separately round-trip a new record. Check the default and opt-in modes where they differ. In a disposable copy, disabling the old reader should make the restore check fail even if new writes still round-trip.

## Validation Requirements

Keep validation lightweight and proportional to the change:
- Inspect the simplest relevant CI or project commands. For code changes, run the affected component's basic compile/build or type/syntax check and relevant unit tests. Use existing commands and environments; install dependencies only if needed.
- For documentation-only changes, check the edited text, links, referenced paths and commands against the repository. No application build or test suite is required unless executable behavior changed.
- Do not automatically run the full CI matrix, integration or end-to-end suites, browser walkthroughs, live smoke tests, security campaigns, packaging or signing. Add a focused check only when a changed behavior or observed failure makes it necessary.
- Inspect command side effects before execution. Use disposable synthetic state when tests write data; do not touch owner state or trigger external operations through a validation command without existing authorization.
- Use available baseline results; if a check fails, distinguish an existing failure from a regression. Fix regressions from this pass. Once the basic checks pass, stop unless new evidence justifies more testing.
- Report the checks actually run and their results, with material untested limits. Do not claim unrun checks passed or equate technical checks with owner acceptance, artifact qualification, or release approval.

## Closeout

Report the consequential decisions with their evidence, requirements and recommendations. Identify paths consolidated, removed, retained or deferred and why. Summarize checks, changed tests and documentation, unverified outcomes and bounded follow-ups. A completed audit can leave an explicit policy question open. For implementation, verify the authorized repairs and confirm retained supported paths still work before claiming completion.
