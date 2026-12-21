# Documentation and Repository Cleanup Implementation Prompt

Apply the [shared scope and preservation rules](playbook.md#scope-and-mode) even when invoked directly. Audits are read-only. Implement only requested work. Focus on the requested reader task. Clean up artifacts or change tracking only when authorized.

For a requested review across reader journeys and maintained or published docs, start with the [full documentation review playbook](docs-review.md).

## Working approach

- Read the README, applicable repository instructions, relevant source and configuration, and Git status. Build on useful existing docs.
- Use judgment about how much to inspect. Focus on what readers need to understand, run, test, and maintain the project.
- Make routine cleanup decisions without asking for confirmation. Leave unrelated code changes alone and flag larger product or architecture decisions briefly.
- While the owner is the sole customer, keep UI/UX redesign, visual polish, persona or usability studies, and design acceptance out of scope unless explicitly requested. Do not restore archived design plans as active requirements; keep documentation of existing functional behavior accurate.
- Before editing, deleting, moving or untracking a document, check its readers and retention requirements. Search fixture loaders, digest checks, manifests, generation scripts, links and runbooks. Markdown can be a byte-exact test input. Preserve such files and their expected digests unless changing that contract is explicitly in scope. Verify the consuming check after related edits.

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

## Validation

- For documentation and artifact cleanup, check edited text, links, paths, ignore rules, and affected file references. Run a diff whitespace check when Git is available.
- If code or executable configuration changes, run the relevant existing checks or tests. Run a build only when the change warrants it.
- Keep checks proportional. A docs pass does not require a full CI campaign, live service validation, packaging, or new evidence bundles.
- Report actual results honestly and mention significant unresolved problems. Do not commit or push unless requested.

## Final response

Briefly summarize the documentation changes, repository cleanup, small fixes, checks run, and any important remaining issue. Keep the summary practical and short.
