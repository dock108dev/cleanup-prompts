# Cleanup harness

Use this coordinator when asked to “run the cleanup harness for this repo” or “run the relevant cleanup prompts.” The target is the user's current or named project, not the shared cleanup-prompts repository merely because this file lives here.

1. Read [the playbook](playbook.md) and the shared [prompt catalog](README.md).
2. Read the target's applicable repository instructions, requirements, and verification commands. Inspect its current Git state and relevant implementation before choosing work.
   For pilots and full reviews, record the target revision and relevant local changes separately from the [installed prompt identity](README.md#verify-the-installed-or-proposed-bundle). Run `python3 scripts/bundle.py --identity` from the skill directory. Retain a safe snapshot of unpublished inputs or describe the changes and any uncertainty if the tool or revision is unavailable.
3. Establish the requested scope and whether this is cleanup or audit-only. Apply the playbook's sole-customer scope: UI/UX work and design acceptance are excluded unless explicitly requested; relevant functional checks remain. Give a brief scope and routing update, including why prompts apply or are skipped. Proceed with routine decisions.
4. Read each selected prompt in full and apply its relevant sections within the established scope. Combine overlapping work and checks; selecting a prompt does not automatically authorize every task it describes.
5. Verify with the target's required and relevant checks, using the playbook's affected-test selection and result-reuse policy for local runs. Do not default to rerunning full CI after each prompt. Review the final diff against the starting state and preserve unrelated work.
6. Report scope, routing, changes or findings, actual verification, unresolved items, and the completion status defined in the playbook.

The shared repository owns the process. The target owns its product rules, architecture, commands, and acceptance criteria. Do not copy the shared prompts into every target or invent a parallel set of project rules.

For an explicitly requested full SSOT review, use the [full SSOT review playbook](ssot-review.md) to drive scope, evidence collection, and closeout. Select the individual cleanup prompts for repairs in the authorized scope.

For an explicitly requested full documentation review, use the [full documentation review playbook](docs-review.md) to drive scope, reader journeys, and evidence. Use the documentation cleanup prompt for repairs in the authorized scope.
