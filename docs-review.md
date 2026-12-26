# Full documentation review playbook

Prove that readers can find the current instructions, follow them in the supported environment, and recognize the expected outcome. Start with one real reader task. Use that task to calibrate the review, then cover the supported journeys and the maintained documentation that explains them.

Use this playbook for a requested full documentation review. Record the target revision, relevant local changes, supported versions and environments, publication surfaces, and whether repairs are in scope. Use [documentation cleanup](docs.md) for focused edits.

Apply the [shared scope and preservation rules](playbook.md#scope-and-mode) even when invoked directly. Audits are read-only. Implement only requested work.

Include both identities from the [starting state](playbook.md#establish-the-starting-state) in each pilot or evidence record.

## 1. Follow one documented task from entry to outcome

Choose a task readers rely on, such as first setup, verifying configuration, running a migration, or recovering from a failed operation. Pick an entry point a reader would actually use, such as the README, a navigation menu, a help link in an error, or a search result. Set the reader's starting state, prerequisites, permissions, version, and expected outcome. See the [Predict configuration pilot](docs-review-predict-pilot.md).

1. **Follow the published path in order.** Record the entry page, links and headings, instructions reached, and any missing context. Use the actual rendered surface where it matters. When using local Markdown or a preview, record which publication surface still needs confirmation.
2. **Execute the instructions as written.** Use the target's real CLI, UI, API, or equivalent entry point in an appropriate environment. Start with disposable state when the task writes files, changes settings, or makes calls with material effects. Capture exact actions, exit status or screen result, and side effects. Record any unstated workaround separately and retry with clarified steps when supported.
3. **Run the branch a real reader will hit.** Use relevant cases such as a fresh setup, existing state, repeat invocation, denied capability, failure, or recovery. Verify displayed command names, flags, paths, default values, permissions, UI labels, and expected outcomes against the implementation and its supported versions.
4. **Trace the claim back and the revision forward.** For each material instruction or assertion, find its authoritative owner and evidence. Then follow the authored document, example or generated reference through its build or publication path to the revision reached by the reader. A source fix becomes usable when the reader's destination delivers it.
5. **Record friction and timing.** When timing informs the task, retain time to locate the instructions, execution time, and time to expected confirmation. Keep the human walkthrough and machine timings distinguishable. For a publication delay, record revision, build, deployment and first observed availability separately. A single walkthrough establishes the observed case and environment.

## 2. Determine who owns each claim

| Claim | Authority and evidence |
| --- | --- |
| Supported feature, platform, audience, or published commitment | Current product or release contract and the owner of that commitment. Check the applicable release and version. |
| Command, default, input, error, or side effect | Actual entry point, source, config, supported toolchain, and an observed run of the documented case. |
| API, protocol, schema, or generated reference | Versioned contract and canonical source. Verify the generation or packaging path and sample a real request or consumer when behavior is at issue. |
| Screen, setting, or in-product help | Current UI path and visible labels under the relevant role, state, and version. Check that the linked instructions match the place the user lands. |
| Operational prerequisite, destructive action, or recovery | Current runbook owner, controls, and verified operating conditions. Use exercising or authorized rehearsal appropriate to the effect. Record the evidence level when a real operation is outside scope. |
| Policy or externally governed requirement | The maintained primary source and its owner, applicable scope, and effective date. Verify current information when the assertion depends on it. |

Give each material claim one canonical source. Link or generate copies used in other surfaces and identify legitimate differences in audience, product version, or environment. Pin versioned and historical docs to the version they describe. When implementation, docs, and an approved product rule disagree, record all three witnesses and the reader impact. Repair the layer with the defect. Preserve an unresolved product decision as an open item with its authority and owner.

## 3. Reconcile reader journeys with the document inventory

Build the journey list from product entry points, the UI and CLI surface, release artifacts, operator workflows, support and troubleshooting paths, and developer tasks. Include install and upgrade, first useful outcome, normal use, setup and permissions, recovery and removal, and migration of existing state where applicable. Record variations that change instructions or outcomes, including platform, role, edition, deployment mode, version, and language. Equivalent variants can share evidence when their entry, instruction, authority, and expected result are equivalent.

| Reader journey | Entry, audience, and starting state | Instruction and outcome | Required variants | Canonical claims and actual result | Evidence, status, and owner |
| --- | --- | --- | --- | --- | --- |
| Stable task key | Surface, role, release, prerequisites | Page or help path → confirmation | Applicable modes, errors, and retries | Source anchors, observed result, friction and elapsed time where material | Evidence and next action |

Build the document inventory from tracked files, navigation and route manifests, generated reference inputs, published versions, search/index settings, redirects, CLI help, and in-product help. Include READMEs, onboarding guides, examples, API and configuration reference, release notes, runbooks, architecture docs, and maintained comments that communicate a contract. Identify canonical pages, derived copies, handoffs or internal notes, intentionally frozen history, and candidates for retirement. Trace authored sources to every maintained rendered surface and trace reader-visible instructions back to their source and owner.

| Document or section | Readers and journeys | Canonical claims or source | Published location and revision | Lifecycle and disposition | Evidence and open item |
| --- | --- | --- | --- | --- | --- |
| Stable document key and anchor | Task keys and audience | Authority or generation source | Navigation, redirect, help entry, output or release | Current, generated, versioned, historical, or retire | Reachability, semantic check, ownership |

Reconcile both inventories. Every supported reader task needs an accessible path or an approved disposition. Every maintained artifact needs a reader purpose or lifecycle owner. Surface orphaned pages, duplicated authority, conflicting versions, broken anchors, stale screenshots, dead examples, and help text that strands the reader. When publishing an update, check inbound links, navigation/indexing, old bookmarks, and the revision reached by any redirects that matter.

## 4. Verify the outcome behind the words

- **Check structural coverage across the corpus.** Use the repository's validators for links, fragments, example paths, generated drift, and maintained-page registration. Compare their input sets with the inventory. Record anything skipped or unreachable, how publishing excludes it, and which links or destinations require a rendered check.
- **Verify material claims with the matching evidence.** Run copyable procedures, exercise examples against their supported release, follow product help, and check rendered tables or code when layout can change meaning. For high-impact defaults, prerequisites, migrations, recovery and limits, require direct evidence. Exercise existing-state and failure branches where users could lose data or stop at a misleading success. State the boundaries of sampled prose or duplicated variants.
- **Show the first discrepancy.** Retain the starting page and actual instruction, the authoritative behavior, and where the reader first encounters a different result. Distinguish what the tool reports from what the user can confirm. When repairs are authorized, fix that consequence and repeat the same path. Check downstream copies and links when adjusting canonical material.

## 5. Track coverage and repeat

Use the [audit safeguards](playbook.md#protect-audit-inputs). When recording evidence is authorized, reuse the target's tracker and evidence location. For each exercised journey keep the target/document revision, entry and audience, tested variant, exact claim or instruction, authoritative source, actual result and timing where material, and runtime or rendered evidence. For each document keep its owner, purpose, canonical source, publication path, and disposition. Keep credentials, private source material, and raw production records out of reusable review artifacts.

Mark each row `verified`, `defect`, `unverified`, `blocked`, or `not applicable` with a reason. Report separate denominators for journeys, applicable variants, and maintained documents. Structural coverage and observed behavior are separate evidence. A full review can report findings after the scope has been inspected. Full verification requires applicable evidence for material claims, reachable instructions, and observed outcomes at the claimed release and surface. Open gaps carry the missing evidence, practical effect, and next action.

Continue in waves by audience or domain. If a flag, default, route, prerequisite, example, build input, published version, or redirect changes, reopen its journey and document rows, and find dependent copies. Reuse evidence that applies to the same claim and environment. Repeat the affected reader paths, reconcile the inventories again, and use the target's publishing checkpoint when a release is in scope.
