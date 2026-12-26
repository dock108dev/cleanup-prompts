# Dock108 Engineering

[![Validate](https://github.com/dock108dev/dock108-engineering/actions/workflows/validate.yml/badge.svg)](https://github.com/dock108dev/dock108-engineering/actions/workflows/validate.yml)

Engineering guidance for coding agents, including the original cleanup harness. One entry point inspects a project's current state, selects relevant maintenance prompts, makes scoped repairs, verifies them, and stops when the agreed work is complete.

The shared process lives here. Your target repository supplies its own instructions, product constraints, and verification commands. These are Markdown instructions, not an autonomous service or a guarantee that an agent will find every defect.

## Quick start with any coding agent

Clone this repository somewhere outside the project you want to clean up:

```sh
git clone https://github.com/dock108dev/dock108-engineering.git
```

In your target project's chat, give the agent the actual path to this clone:

> Read harness.md in my dock108-engineering clone at PATH_TO_CLONE, then run the cleanup harness for this target repository.

Start with [the coordinator](harness.md); it follows [the playbook](playbook.md) and loads only the applicable prompts. An agent needs access to both repositories. For agents without local file access, provide the coordinator, playbook, and relevant prompt contents along with the target's files and instructions.

## Install as a Codex skill

For isolated versions, rollback and optional macOS automatic updates, use the [verified installer](docs/install.md). The traditional linked installation remains available.

On macOS or Linux, clone once and link the whole repository into your personal skills directory:

```sh
mkdir -p "$HOME/.local/share" "$HOME/.agents/skills"
git clone https://github.com/dock108dev/dock108-engineering.git "$HOME/.local/share/dock108-engineering"
ln -s "$HOME/.local/share/dock108-engineering" "$HOME/.agents/skills/cleanup-harness"
```

If you already have a clone, link its absolute path instead. Do not overwrite an existing skill directory. On Windows, or where symlinks are unavailable, copy the entire clone into your personal `.agents/skills/cleanup-harness` directory; keep the supporting Markdown files beside `SKILL.md`.

Start a new chat in the target project and say **“Run the cleanup harness for this repo”**, or explicitly invoke **`$cleanup-harness`**. If the skill is not listed, reopen the agent session or use the explicit coordinator path above. See [Codex skill discovery](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills).

To update a linked installation, review upstream changes and run `git pull --ff-only` in its clone. Copied installations need to be refreshed manually. The installed clone determines which version runs; check out a reviewed commit to keep a fixed version. No background updates or external service accounts are required.

### Verify the installed or proposed bundle

From the installed directory run `python3 scripts/bundle.py --identity`. This follows a linked clone and reports its Git revision, local Markdown changes and a SHA-256 fingerprint of the sorted top-level Markdown filenames and contents. A copy without Git metadata reports `unversioned` with the same fingerprint for the same bytes. Record the source commit when copying. Keep a sanitized snapshot for unpublished inputs since a digest alone cannot reconstruct them.

Before distribution, run `python3 scripts/bundle.py --commit HEAD` in the clone and match the printed fingerprint to the installation. For a staged proposal use `python3 scripts/bundle.py --staged`. Both run the [exported checks](CONTRIBUTING.md) in a temporary directory. An unstaged guide beside the installation cannot fill a hole in the proposed export.

## Choose the scope

| Say | Result |
| --- | --- |
| “Run the relevant cleanup prompts” | Clean up staged, unstaged, and relevant untracked changes, plus affected code |
| “Run cleanup for this branch against BASE” | Review the branch diff and affected behavior, then make supported repairs |
| “Run cleanup for the backend” | Limit implementation and checks to that subsystem and its affected contracts |
| “Audit our test cases for value, no edits” | Review each in-scope test's purpose, assertions, and gaps; report what it protects |
| “Improve our tests and make CI results meaningful” | Repair supported test weaknesses and summarize what ran, why it matters, and what remains unproven |
| “Prune weak tests in this subsystem” | Remove or consolidate demonstrated waste while preserving distinct behavior, security, and compatibility contracts |
| “Make local testing selective instead of rerunning full CI” | Discover stack-supported selection/caching, implement a bounded integration where appropriate, and explain fallback rules |
| “Overhaul our CI for faster feedback and less waste” | Establish gate authority and a measured baseline, then improve selection, setup, scheduling, and reporting without concealing failures |
| “Run broader cleanup across this repo” | Consider all applicable maintenance areas across the repository |
| “Run a full audit, no edits” | Review the repository and report findings without changing source or configuration |
| “Run a full audit and fix the findings” | Review broadly and implement supported in-scope repairs |
| “Run a full SSOT review, starting with FLOW” | Prove one real journey, then cover every user-facing flow and data set through process identity, lineage, and timing |
| “Run a full documentation review, starting with TASK” | Follow one documented task, then reconcile reader journeys with the maintained and published documentation |

With a clean tree and no named range, expect bounded triage. A full audit considers all nine maintenance areas. Ask separately for a full documentation or SSOT review when you want end-to-end coverage. See [scope and mode](playbook.md#scope-and-mode).

## Prompt catalog

- [Engineering review](engineering-review.md) for substantial plans, implementation choices and lead prompts. Try “Challenge this migration plan and draft the assignment. No edits.”
- [Product verification](product-verification.md) for an observable outcome. Try “Verify that I can open the first search result and use its details.”
- [Weekly maintenance](weekly.md) for explicitly requested dependency work across selected repositories. Configure authority privately. No background maintenance runs.

- [Repository cleanup](cleanup.md): structure, readability, file-size review, ignores, and tracked artifacts.
- [Documentation](docs.md): current documentation, comments, links, and documented workflows.
- [Full documentation review](docs-review.md): verify reader journeys, authoritative claims, and published surfaces, starting with the [Predict configuration pilot](docs-review-predict-pilot.md).
- [Backend and database](backend-db-cleanup.md): integrity, transactions, jobs, migrations, contracts, and recovery.
- [Error handling](abend.md): failure diagnosis, retries, cancellation, and operational clarity.
- [Security](security.md): trust boundaries, dependencies, secrets, and supported repairs.
- [Sources of truth](ssot.md) covers who authorizes a rule, which workflows it affects and when dormant paths can be retired.
- [Full SSOT review](ssot-review.md): trace operations and data through the normal product, starting with the [Predict pilot](ssot-review-predict-pilot.md).
- [Test value, pruning, and efficient verification](testing.md): independent behavior contracts, evidence-based pruning, suitable verification methods, and stack-supported local selection.
- [CI design and efficiency](ci.md): gate authority, measured waste, safe affected-work planning, event responsibilities, secure execution, and meaningful reporting.
- [Next Steps reconciliation](next_steps.md): reconcile an identified planning document with completed and remaining work.

For standalone use, keep the [playbook](playbook.md#scope-and-mode) beside the prompt. Try “Use docs.md to check the quickstart, no edits.” The agent should preserve your files and staging and tell you which steps it could verify. Design reviews require an explicit request. Existing frontend behavior still gets relevant functional checks.

CI improvements compare feedback time and compute use; another project's savings are not a target for yours. Test pruning needs evidence that useful protection remains. These prompts do not install a selector, change repository settings, or establish savings merely by being updated.

## Boundaries

The harness preserves existing work and product intent. It does not grant permission to commit, push, deploy, modify production data, spend money, or replace installed builds. Authorization already given in the session still applies. Inspect commands and diffs before approving consequential actions; prompts cannot enforce permissions independently of the agent that runs them.

The agent should stop after completing and verifying the defined scope, or report a specific blocker. A passing local check is not hosted CI, owner acceptance, or release approval.

## Contribute and validate

Read [CONTRIBUTING.md](CONTRIBUTING.md). With Python 3.10+ and Git:

```sh
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
git diff --check
```

CI checks the exact distribution, local Markdown links, portable paths, skill metadata, text hygiene, and the validator's behavior. Its Actions summary explains each check's purpose and actual result, with limits stated beside the results. It does not evaluate an agent's actual cleanup quality or the availability of external websites.

Report ordinary bugs through [GitHub issues](https://github.com/dock108dev/dock108-engineering/issues). Report security issues privately as described in [security policy](.github/SECURITY.md). Repository protection policy is documented in [the maintainer guide](.github/MAINTAINERS.md).

Licensed under the [MIT License](LICENSE).
