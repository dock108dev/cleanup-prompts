# Shared engineering playbook

## Scope and mode

The request defines scope and authority for coordinated and direct work. Carry forward current authorization and corrections. Selecting a guide adds expertise without widening permission. The target supplies its own requirements, instructions and commands. If required guidance is unavailable, preserve the affected work and report the gap.

- Keep discussion, investigation, planning and prompt drafting read-only unless changes are requested. Provide the requested answer or artifact. Use [engineering review](engineering-review.md) for consequential decisions and [product verification](product-verification.md) for user-facing claims. These routes do not trigger cleanup.
- For repository work, check the relevant [starting state](#establish-the-starting-state), preserve [audit inputs](#protect-audit-inputs) and [existing work](#make-authorized-repairs). During implementation or remediation carry authorized work through [verification](#verification-and-stopping) and [handoff](#final-report). Consult other domains only for affected dependencies.
- **Stop** ends the assignment immediately. Respect the agreed endpoint. Deployment alone grants no ongoing monitoring authority. For requested monitoring, honor the specified window and limits.

### Cleanup requests

| Request | Breadth | Action |
| --- | --- | --- |
| “Run the cleanup harness” or “run the relevant cleanup prompts” | Local staged, unstaged, and relevant untracked changes, plus affected callers, contracts, tests, and docs | Implement supported cleanup and verify it |
| “Run cleanup for this branch” | Branch changes against the identified base, plus local changes and affected paths | Implement supported cleanup and verify it |
| “Run broader cleanup” or “clean up the whole repo” | Named subsystem or entire repository, as requested | Implement supported cleanup and verify it |
| “Full audit,” “review only,” or “no edits” | Entire repository for a full audit; otherwise the requested scope | Inspect and report without changing target files or the Git index |
| “Full audit and fix the findings” | Entire repository | Review applicable areas and implement supported in-scope fixes |
| “Full SSOT review” | Every supported user-facing flow and product data set in the requested target | Follow the [SSOT review playbook](ssot-review.md). Apply supported repairs when requested |
| “Full documentation review” | Supported reader tasks and maintained documentation in the requested target | Follow the [documentation review playbook](docs-review.md). Apply supported repairs when requested |

An explicitly named prompt, directory, issue, or subsystem narrows the work unless the user says otherwise. A larger scope expands coverage, not permission to change product behavior or perform external actions.

Verify functional behavior, security and recovery where affected, including frontend behavior. Redesign, visual polish, usability studies and design acceptance require their own scope. Preserve future tasks and leave archived plans out of current gates.

For an ordinary cleanup request with a clean working tree and no named scope or range, perform a bounded read-only triage of repository instructions, manifests, workflows, documented checks, and obvious inconsistencies. Report that there is no local diff. Do not silently audit the whole repository, select an arbitrary previous commit, or manufacture edits. In cleanup mode, explain and fix concrete routine issues found during triage. Stop after checking those fixes. Defer unrelated findings instead of launching a broader review.

## Establish the starting state

- Resolve the target directory from the request and current workspace. Ask only if the target is genuinely ambiguous. Read applicable `AGENTS.md` files, including nested instructions before touching those paths.
- Inspect branch, status, staged and unstaged diffs, relevant untracked files, and any existing merge/rebase state. Deleted and renamed files count. Record enough of the starting state to distinguish existing work from this pass; do not dump sensitive file contents.
- Identify relevant ignored or local evidence and document-shaped inputs as well as tracked files. Check consumers and retention rules before changing contents, tracking or ignore rules. For relevant dirty files and byte-sensitive inputs, compare the original file hashes and index entries with the final state, including staged and unstaged versions of the same file. Keep sensitive contents local.
- For branch scope, identify the requested or repository-configured base and merge base. State the exact comparison. Do not assume `HEAD~1`, a branch named `main`, or that the tracking branch is the review base. If no reliable base exists, ask for it while doing independent inspection.
- Check the current README, active tracker, supported modes, relevant maintenance decisions and candidate identity. For pilots and full reviews, record the target revision and relevant local changes separately from the [installed prompt identity](README.md#verify-the-installed-or-proposed-bundle). Retain a safe snapshot of unpublished inputs or describe the differences and uncertainty if unavailable.
- Read the target's requirements, relevant plan, manifests, scripts, workflows, and available validation evidence. Derive commands from those sources, not from a universal language checklist. Inspect command side effects and runtime targets before running them.
- Identify impacted behavior beyond changed lines without widening the pass to unrelated subsystems. If Git or required evidence is unavailable, describe the limit and use the available files; never present a fabricated diff-based review.

## Route the prompts

When coordinating maintenance, consider all nine areas below and read only the selected prompts. A full audit considers every applicable area, including unchanged implementation. A clean tree does not narrow that request.

A full audit can check documentation accuracy and decision ownership without tracing every reader journey or data set. Reserve the two end-to-end reviews above for explicit requests. Report the depth actually covered and any skipped inspection. A command check or a single traced flow cannot establish full review coverage.

| Prompt | Select when the scope includes |
| --- | --- |
| [Repository cleanup](cleanup.md) | Structure, readability, oversized files, ignore rules, tracked artifacts, or general code hygiene |
| [Documentation](docs.md) | Changed behavior or commands needing documentation, stale instructions, broken references, or doc organization |
| [Backend and database](backend-db-cleanup.md) | APIs, persistence, transactions, migrations, jobs, data meaning, or backend performance |
| [Error handling](abend.md) | Failure, retry, timeout, cancellation, logging, fallback, or recovery paths |
| [Security](security.md) | Trust boundaries, permissions, input handling, secrets, dependency changes, browser/native boundaries, or security review |
| [Sources of truth](ssot.md) | Duplicated rules or configuration, conflicting ownership, parallel implementations, or a single decision that can gate another workflow. Also select for proposed removal of compatibility, recovery or apparently dormant paths |
| [Test value, pruning, and selection](testing.md) | Tests or tested behavior affected by the scope, requested pruning, wasteful local execution, test-quality/tooling review, or a full audit; inspect independent contracts, assertion value, and available selection tools |
| [CI design and efficiency](ci.md) | Workflows, build/test tooling, dependency/runtime changes affecting gates, requested CI review, or a full audit with an existing selector. Probe the planner even if unchanged |
| [Next Steps](next_steps.md) | An identified Next Steps document whose status or remaining plan needs reconciliation within the request |

Do not route exclusively by filename: follow affected behavior and shared dependencies. Use concrete reasons for skips, such as no persistent store or no identified Next Steps document. Distinguish not applicable from applicable but blocked/unverified.

When an in-scope workflow can delay or suppress another, trace that decision through one affected caller. Use the [backend performance check](backend-db-cleanup.md#improve-performance-with-evidence) for admission and retry effects. Keep the check local to the dependency. Unrelated edits need no cross-workflow investigation or full SSOT review.

Choose ordering from dependencies: resolve correctness and shared-contract issues before dependent changes; reconcile docs with the final behavior. Combine duplicate findings and run shared checks once when they cover the same final state.

## Execute a bounded pass

Identify concrete issues and observable completion checks for the selected scope. Apply the [audit safeguards](#protect-audit-inputs) for read-only requests.

### Protect audit inputs

For read-only work, give findings and any requested evidence or proposed fixes in chat. Instructions to maintain trackers or save reports apply only where writing is authorized. Leave all target contents, tracking and index entries untouched, including plans, fixtures, ignored evidence and generated reports. Run checks that could write in a disposable copy reflecting the relevant working inputs. If that is infeasible, report the unverified behavior. Do not edit and then restore the target.

### Make authorized repairs

When repairs are authorized, make routine evidence-backed fixes directly. Preserve product intent, user data, unrelated edits, staged work, retained evidence, editable masters, installed builds and prepared review artifacts. Keep frozen builds intact. For a fixed candidate, work separately and identify the resulting source changes. Keep unrelated work in place, including future tasks. Change staging or tracking only where authorized. Do not reset, automatically stash, reformat unrelated files or stage all changes as preparation.

Shared prompt language about implementation remains bounded by this run's selected scope and audit-only setting. Do not turn a targeted CI change into a new integrations project or a structure review into an architecture rewrite. Record consequential out-of-scope discoveries as bounded follow-ups.

A guide alone grants no authority for commits, pushes, signing, publication, release, deployment, access to private or production data, live collection, real migrations, spending, external operations or replacing installed builds. Respect authentication, spending ceilings and other permission boundaries. Reuse existing authorization within its limits.

## Verification and stopping

Before treating a requirement as a blocker, identify its source, affected behavior and checkpoint. Distinguish explicit instructions, product rules, external contracts, security and data integrity obligations, and enforced repository checks from current implementation, existing tests and advice. Preserve active requirements until an authorized change. Report failed benchmarks. Advisory checks alone cannot block a milestone. Explain whether it affects review, merge, release or another milestone. For disputed rules use the [authority check](ssot.md#establish-authority).

Before a costly run or new threshold, establish why it applies, what new evidence matters and the earliest sufficient stopping condition. For user-facing changes [verify the task](product-verification.md) at the level claimed.

Use mandatory target checks at their required checkpoint and apply the selected prompts' specific checks.

- For code changes, use the affected component’s existing build, compile, type or syntax check and relevant unit tests. Install dependencies only as needed. Use disposable synthetic state for writes and verify destinations before execution.
- For docs alone, check text, links, paths and commands against the repository and run `git diff --check` where available. Expand for executable changes, demonstrated risk or an explicit requirement.
- Add costly integration, browser, live, packaging or release checks only when justified and authorized.

For local iteration, discover and prefer supported affected-test/incremental commands using the [test-selection policy](testing.md). Include working-tree changes and transitive dependencies; explain selection and any broader fallback. Do not reproduce full CI locally by default, use changed-file counts as a risk threshold, or treat hosted merge gates as an instruction to rerun them after every edit. Honor explicit local requirements; run consolidated final checks once when required.

Reuse trustworthy results for matching relevant inputs across prompts and agents; distinguish cached/reused evidence from newly run checks. Expand to the affected subsystem when selection is uncertain, and to the full suite only for a specific risk, explicit requirement, or necessary selector qualification. Do not weaken gates, claim unselected tests passed, or repeatedly rerun passing suites without changed inputs or new evidence. A broad audit requires broad inspection, not automatically the full runtime CI matrix on the local machine.

Distinguish existing failures, regressions introduced here, and failures of unknown origin. Use available baselines or safe isolated comparisons; do not reset the working tree to establish one. Fix regressions from this pass. Inspect the final diff, including newly created files, for unintended changes and incomplete fixes.

Before handoff, compare what remains with the agreed outcome. An intermediate fix is progress. Finish feasible authorized implementation, integration and checks, including independent work around blockers. If a necessary input, permission, environment or product decision is missing, identify the blocked action, effect and what would resolve it. Avoid repeating an unchanged request.

Claim implementation complete only when the agreed work is finished, required checks for this milestone pass and no in-scope blocker remains. Preserve failed results and state unmet requirements. A verified no-change result is valid. An audit can finish with findings. Describe inspected scope, sampling and gaps. Leave optional polish for review.

## Final report

Summarize routine work briefly. Explain consequential decisions, their effects and remaining uncertainty. Include the following as applicable.

- **Scope and status:** target, mode, comparison/range if any, and `complete`, `blocked`, or `unverified`. Limit completion to the agreed outcome. Unmet required inspection stays blocked or unverified.
- **Routing:** selected prompts and reasons; concise reasons for skipped prompts. Group skips when the same reason applies.
- **Result:** concrete changes, or prioritized audit findings with file/evidence references and practical impact. State explicitly when no changes were warranted.
- **Verification:** lead with the behaviors actually checked, why they matter, actual outcomes, and important evidence limits; then commands/counts as useful detail. Include failures, skipped required checks, and uncertainty about pre-existing failures. For a test audit, report [discovery, mapping, assertion review, selection and execution](testing.md#reconcile-audit-coverage) separately, with gaps and sampling limits.
- **Remaining work:** consequential unresolved items, why each remains, and its next action. Distinguish source changes, commit and push status, local checks, hosted CI, installation, deployment, artifact qualification, owner acceptance and release approval.

Report in chat. Write a durable report only when authorized and in scope. Avoid introducing a new tracker or report directory for every run.
