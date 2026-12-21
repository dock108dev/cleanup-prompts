# Documentation and Repository Cleanup Implementation Prompt

Apply the [shared scope and preservation rules](playbook.md#scope-and-mode) even when invoked directly. Audits are read-only. Implement only requested work. Focus on the requested reader task. Clean up artifacts or change tracking only when authorized.

For a requested review across reader journeys and maintained or published docs, start with the [full documentation review playbook](docs-review.md).

## Check document consumers

Before editing, deleting, moving or untracking a document, check its readers and retention requirements. Search fixture loaders, digest checks, manifests, generation scripts, links and runbooks. Markdown can be a byte-exact test input. Preserve such files and their expected digests unless changing that contract is explicitly in scope. Verify the consuming check after related edits.

## Documentation

- Keep the README concise: purpose, main capabilities, requirements, quickstart, basic testing, and links to useful supporting docs.
- Add or update supporting docs only when the project needs them. Consolidate duplicates and delete obsolete or unnecessary documentation.
- Describe what the software does today using the source, configuration, and existing commands. Correct stale claims and mention meaningful limitations plainly.
- Use portable paths and repository-owned instructions. Remove personal Desktop paths, private tracker references, internal prompts, and unrelated workspace routines.
- Remove task, slice, phase, milestone, and handoff narration from lasting docs and source comments. Rewrite useful explanations around current behavior and design rationale. Keep meaningful domain terms and real API or schema versions.
- Keep useful comments that explain behavior or a non-obvious decision. Remove stale TODOs, coding diaries, and redundant narration.
- Do not create evidence inventories, candidate identity records, acceptance ledgers, or historical archives for this cleanup. Ordinary documentation accuracy does not require proving every sentence through a separate validation exercise.

## Keep GitHub focused on the project

- Keep source, required configuration, dependency manifests and lockfiles, useful tests and fixtures, licenses, and documentation that helps someone use or contribute to the project.
- Preserve owner notes, active plans and retained evidence, including ignored and untracked files. A name, extension or ignore rule cannot establish that a file is disposable. Leave uncertain items in place and report the missing evidence.
- For authorized artifact cleanup, remove only proven disposable items. If untracking is requested, retain the local copy and verify the intended index change and any narrow ignore rule.
- Fix documentation links and script references affected by cleanup. Avoid broad ignore patterns that hide necessary project files.

## Small repository fixes

Fix straightforward problems within the requested task, such as incorrect paths, broken package commands, invalid examples, missing sample environment settings, references to removed files, and minor defects in the documented workflow. Keep larger refactors and new features out of scope.

## Verification

Follow the [shared verification and stopping rules](playbook.md#verification-and-stopping). Check affected file references, consumers and ignore rules. In the [handoff](playbook.md#final-report), distinguish commands you ran from instructions you only read.
