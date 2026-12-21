Clean up the specified Next Steps document for this project

Apply the [shared scope and preservation rules](playbook.md#scope-and-mode) even when invoked directly. Audits are read-only. Implement only requested work. Limit associated documentation changes to those needed and authorized for this request.

The intended structure is:
- **Repository docs explain what exists:** completed work, decisions, operating instructions, limitations, and verification evidence.
- **Next Steps explains what remains:** every slice needed to reach the defined completion goal and the engineer type responsible for executing it.

Read the project’s repository instructions, current requirements, active plan, implementation status, and relevant evidence before editing. Establish the completion goal from those sources and preserve the agreed scope.

Keep unrelated entries, order, IDs, dependencies and owner edits intact. Excluding design work from the present assignment leaves approved future design tasks in place. Do not promote archived ideas into current gates.

Remove an in-scope entry only with evidence of completion (including required verification), explicit retirement or supersession by an identified replacement carrying its outstanding obligations. Cite the evidence and replacement where applicable. Preserve uncertain entries and explain the specific status question. A targeted reconciliation ends after the authorized entries are resolved and checked.

**1. Move completed work into repository docs**

For each completed slice, move its useful information into the appropriate existing repository documentation. Create a document only when no suitable destination exists.

Preserve relevant decisions, usage instructions, and limitations. Once that information is properly documented, remove the completed slice from Next Steps.

Use the same evidence rule for apparently stale or duplicate entries.

If implementation is finished but required verification remains, document the completed implementation in the repo and keep only the outstanding verification work in Next Steps.

**2. Rebuild the remaining plan only when requested**

Include:
- The defined completion goal.
- A brief, evidence-backed current status.
- Every remaining slice required to reach that goal, in dependency order.
- The first executable slice and any actual blocker.

For each remaining slice, specify:
- **Slice ID and name**
- **Outcome:** the concrete result it delivers.
- **Engineer type:** the specialty responsible for execution, such as frontend, backend, native macOS, integration, QA, security, or release engineering.
- **Scope:** the work required.
- **Dependencies or blockers**
- **Completion checks:** observable conditions that establish the slice is finished.
- **Deliverables:** code, documentation, or evidence required at closeout.

Preserve existing slice IDs where practical. Include all required implementation, integration, verification, and delivery work through the defined goal. Move future ideas only when backlog reorganization is requested. Assign owner feedback and acceptance actions to the owner.

**3. Handle a project with no remaining engineering work**

When the entire plan is in scope and evidence accounts for every entry, summarize completed engineering without dropping future or unrelated tasks. State exactly which implementation and verification milestones are complete.

Link to the relevant requirements, verification, and review instructions. If a specific owner acceptance or release decision remains, state that action precisely.

Use completion language supported by the evidence. Record unresolved discrepancies explicitly.

**4. Finish the cleanup**

Check document links, consistency, and any existing documentation validation. Keep this pass focused on documentation.

Report the applicable outcomes.
- Which documents changed.
- Where completed material now lives.
- Remaining slices and their assigned engineer types.
- Whether the project is awaiting only owner feedback or decisions.
- Any unresolved discrepancy.

The cleaned Next Steps document should answer: “What remains to reach the agreed goal, who executes it, and how do we know it is finished?”
