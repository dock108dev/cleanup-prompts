---
name: Prompt feedback
about: Report a regression, clarify an instruction or share behavior worth keeping.
---

Use synthetic examples. Leave gaps blank or write “unknown”. Omit private links, credentials, transcripts and real data. For sensitive reports, follow the [security policy](https://github.com/dock108dev/dock108-engineering/security/policy) privately.

## Request and setup

- What failed, was ambiguous or worked well? Include the sanitized request, prompt or route and mode (audit or cleanup).
- Which bundle revision or fingerprint, local changes, environment and starting state mattered?

## Expected and observed

- What should happen and which instruction or requirement says so?
- What did the agent do or skip? What effect did you observe?

## Safe reproduction

Give the smallest synthetic steps and observations someone else can check. Distinguish initial runs from reruns where relevant.

## Optional improvement

Suggest wording or a regression check that would catch the problem or preserve the result.
