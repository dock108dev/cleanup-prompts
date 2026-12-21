# Repository cleanup

Apply the [shared scope and preservation rules](playbook.md#scope-and-mode) even when invoked directly. Audits are read-only. Implement only requested work.

Improve maintainability while preserving intended behavior. Reconcile existing cleanup decisions before revisiting completed work.

## Documentation organization
- Keep the root README concise and useful.
- Put supporting documentation in `/docs` when the repo structure supports that convention.
- Write documentation from the current implementation and verified commands.
- Merge overlapping explanations into a single clear source.
- Keep setup, environment, deployment, testing, and operational docs aligned with the implemented repo.
- Create only docs that help an engineer run, test, operate, or modify the project.

## Code quality and readability
- Remove proven unused code, imports, unreachable paths, abandoned experiments and commented-out blocks. For dormant modes, recovery and compatibility, [check support and confirm retirement](ssot.md#classify-removal-candidates) before removal.
- Convert useful TODOs into clear, actionable notes in the right place.
- Improve unclear names when the change is localized and low risk.
- Add concise comments where intent is hard to infer from the code.
- Prefer comments that explain why something exists.
- Normalize formatting, imports, and organization according to existing project standards.

## File size and structure

Use the actual language, framework and file responsibility to judge size. Read existing lint settings and documented structural decisions first. Keep stricter applicable project limits; do not raise them to fit current files. Where no relevant policy exists, use these maintenance defaults. These are cleanup thresholds, not claims of universal industry standards or ideal target sizes.

| Authored file type / role | Review above | Split or justify retention above | Useful extraction boundary |
| --- | ---: | ---: | --- |
| UI components: `.tsx`, `.jsx`, `.vue`, `.svelte`, Angular component `.ts` | 250 lines | 500 lines | Independent component, stateful behavior, data access or domain logic |
| JavaScript / TypeScript modules: `.js`, `.mjs`, `.cjs`, `.ts`, `.mts`, `.cts` | 300 | 600 | Feature, service, validation, transformation or transport |
| Python: `.py`, `.pyw` | 500 | 1,000 | Domain module, storage, provider adapter, orchestration or CLI |
| Swift: `.swift` | 400 | 1,000 | View, model, service or cohesive type responsibility |
| C#, Java, Kotlin: `.cs`, `.java`, `.kt`, `.kts` | 400 | 800 | Primary type or distinct responsibility within a large type |
| Go, Rust, C / C++: `.go`, `.rs`, `.c`, `.h`, `.cc`, `.cpp`, `.hpp` | 400 | 800 | Cohesive package module, subsystem or implementation responsibility |
| Godot scripts: `.gd` | 300 | 600 | Scene controller, gameplay system, UI or resource logic |
| Shell: `.sh`, `.bash`, `.zsh`, extensionless shell launchers | 100 | 200 | Thin entry point plus reusable operations; review whether complex logic belongs in an existing structured-language module |
| PowerShell: `.ps1`, `.psm1` | 200 | 400 | Command, reusable function group or module |
| Styles: `.css`, `.scss`, `.sass`, `.less` | 300 | 600 | Tokens, shared primitives, component or page styles |
| Markup / templates: `.html`, `.htm`, `.jinja`, `.jinja2`, `.j2`, `.hbs`, `.ejs` | 250 | 500 | Reusable partial, page section or layout; separate substantial script/style logic |
| Authored SQL logic: `.sql` | 300 | 600 | Distinct query, procedure or independently deployable operation |

Classify by role before extension: a UI component in `.ts` uses the component row; a Python file embedding a whole web UI needs review of its HTML, CSS and JavaScript responsibilities as well. Use shebangs or build configuration for extensionless files. For unlisted stacks, choose and briefly explain comparable thresholds using project conventions and current official tooling; do not silently apply a blanket 500-line rule.

The reference points differ: [ESLint `max-lines`](https://eslint.org/docs/latest/rules/max-lines) defaults to 300 when the rule is enabled; [Pylint `max-module-lines`](https://pylint.pycqa.org/en/stable/user_guide/configuration/all-options.html) defaults to 1,000; [SwiftLint `file_length`](https://realm.github.io/SwiftLint/file_length.html) defaults to warning at 400 and error at 1,000. [Google's shell guide](https://google.github.io/styleguide/shellguide.html#when-to-use-shell) recommends reconsidering the language beyond 100 lines or with complicated control flow. These references inform the table; the remaining numbers and earlier review triggers are explicit maintenance choices. They do not authorize a language migration. [Angular's guide](https://angular.dev/style-guide#one-concept-per-file) also favors one concept per file, with small related declarations allowed together.

- **At the review threshold:** inspect cohesion, dependency direction, oversized functions/types, nesting, duplicated policy and difficulty testing or changing the file. Split mixed responsibilities now; being below a threshold is not a reason to retain them.
- **At the upper threshold:** perform a coherent extraction within scope, or retain the file only with a concrete explanation of its single responsibility and why extraction would worsen maintainability or violate a real constraint. “Existing,” “working,” and “scripting language” are not sufficient reasons. An unresolved architecture decision becomes a bounded follow-up, not a misleading cleanup-complete claim.
- Split by responsibility, not equal-sized chunks. Use meaningful module names and explicit interfaces; avoid `part1`/`part2`, catch-all utilities, import cycles, hidden shared state and chains of tiny forwarding files. Preserve public imports, entry points, resource paths and side effects; check the affected behavior after extraction.
- Count physical lines under the existing readable formatting, including comments and blanks, unless the configured tool explicitly uses another metric; state that difference when relevant. Do not compress code, delete useful comments or change formatting to pass a count. Inspect dense one-line templates, embedded languages and long functions even when their file count is small.
- Test source uses its language/role thresholds; split by tested feature or behavior while keeping fixtures and shared setup usable. Generated code, vendored files, lockfiles, snapshots, bulk data and generated fixtures are excluded from mechanical splitting. Review their authored generators or surrounding logic instead. Do not rewrite applied migrations or split configs, schemas or notebooks that a consumer requires as one artifact; review their authored logic and supported composition mechanisms.
- Reuse prior retention decisions only while their responsibility, constraints and size assumptions still apply. Renew the review after material growth or added responsibilities. Keep explanations in existing maintenance notes or the short handoff; do not create an inventory of every large file or install a new linter merely to enforce this prompt.

## Consistency and standards
- Align folder names, file names, module names, and helper patterns with the rest of the repo.
- Consolidate duplicate utilities where the replacement is straightforward and low risk.
- Verify examples, sample configs, scaffolding, scripts, and environment templates are current and minimal.
- Keep behavior stable unless cleanup exposes a clear bug.

## Git ignores and tracked artifacts
- Review the current ignore rules and tracked files for generated test evidence, debug screenshots, recordings, logs, caches, build output, temporary files, and redundant source snapshots. Updating `.gitignore` alone does not remove already tracked files.
- Check how candidate files are used before removing them from tracking. Preserve required test/replay fixtures, runtime assets, editable source art, authored build tools, and frozen builds used by supported launchers. Do not blanket-ignore image, data, or build directories that contain authored inputs.
- Update ignore rules to cover disposable output, using narrow exceptions for required inputs and safe environment templates. Keep credentials and local owner state excluded.
- When tracking cleanup is authorized, untrack only proven disposable artifacts in scope while preserving existing local copies and retained evidence. Do not delete local evidence or alter a frozen candidate to tidy the remote tree.
- Keep cleanup changes separate from unrelated staged or unfinished work. Commit and push only with existing authorization; when remote cleanup is requested and authorized, complete the push and verify the remote branch contains the cleanup.
- Normal removal affects the current remote tree, not older commits or historical repository size. Do not rewrite history, force-push, or purge retained artifacts without separate explicit authorization.
- Verify removed files remain locally available, are no longer tracked, and match the intended ignore rules. Check that required source and fixtures remain tracked. Where removal could affect execution, run focused checks from a clean export or checkout so leftover local files cannot hide missing dependencies.
- Keep historical report references truthful: identify evidence that is now local-only and fix active setup or test instructions that would otherwise require untracked files.

## Tests and project health
- Update tests when cleanup changes module boundaries, names, imports, or expected behavior.
- Remove tests for retired behavior only after checking for distinct supported coverage, including recovery.
- Add focused tests if cleanup fixes a real bug or protects an important behavior.

## Verify and report

Apply the [shared verification rules](playbook.md#verification-and-stopping). Check affected entry points against the documented build or startup workflow. Explain consequential extractions, renewed retention decisions and unresolved oversized files. For tracking changes, report local preservation and actual remote status, distinguishing current-tree removal from history cleanup.
