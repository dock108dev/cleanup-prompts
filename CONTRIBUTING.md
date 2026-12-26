# Contributing

Bug reports, practical examples, and focused prompt improvements are welcome. Open an issue for a substantial change in scope or behavior before building it. Small fixes can go straight to a pull request.

Use the [prompt feedback template](.github/ISSUE_TEMPLATE/prompt-feedback.md) for regressions, unclear instructions and behavior worth keeping. Partial reports are welcome. Send sensitive reports privately through the [security policy](.github/SECURITY.md).

## Make a change

1. Fork and clone the repository, then create a topic branch.
2. Keep the coordinator small. Put shared scope and stopping rules in `playbook.md`, domain guidance in the relevant prompt, and user-facing usage in `README.md`.
3. Preserve the distinction between audit and implementation, respect target-repository instructions, and avoid adding unbounded cleanup or implied external authorization.
4. Use repository-relative links and portable examples. Do not include personal paths, credentials, private customer data, or real sensitive reproduction material.
5. Run the checks below and describe the problem, resulting behavior, and verification in your pull request.

```sh
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
git diff --check
```

Python 3.10+ and Git are sufficient; no third-party packages are required. For a behavioral prompt change, describe a realistic request and what the agent should do, skip, and report. When practical, exercise it in a disposable fixture project and state the observed limits. Passing text validation alone does not prove prompt effectiveness.

### Check the proposed distribution

From a trusted clone, review the staged diff and file list. For file additions or removals update the tracked inventory with `git ls-files | LC_ALL=C sort > distribution.txt` after staging the intended paths. Inspect the inventory for private or stray files and stage it. Run the [evaluation tests](evaluations/README.md) and check the applicable exports.

```sh
git diff --cached --check
python3 scripts/bundle.py --staged
python3 scripts/bundle.py --commit HEAD
```

The first bundle command reads only indexed blobs, including staged additions. The second accepts any commit and ignores later edits. Each materializes regular files in an empty temporary directory and runs that snapshot's validator and unit tests with isolated Python imports. Neither updates your index. Resolve conflicts and replace symlinks with portable files before packaging. Only check trusted revisions because the exported code executes locally. Verify the reported fingerprint against the [installed bundle](README.md#verify-the-installed-or-proposed-bundle). Historical commits run their own checks and can legitimately predate new routes.

## Review

The maintainer reviews scope, correctness, portability, and verification. Contributors must use pull requests and pass the required `validate` check. Only the owner account `dock108dev` has a named exception allowing direct pushes to `main` without waiting for validation. Validation still runs on pushes and pull requests. Review validation results and resolve review conversations before merging a pull request. Pull requests are squash-merged. Independent approval is not required while the project has one maintainer.

Be respectful, explain disagreements with evidence, and keep discussion about the work. Harassment, personal attacks, and disclosure of private information are not welcome; maintainers may moderate such contributions.

By submitting a contribution, you agree that it is provided under this repository's [MIT License](LICENSE). Submit only material you have the right to share.
