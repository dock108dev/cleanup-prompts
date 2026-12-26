# Product verification

Follow the [shared scope and preservation rules](playbook.md#scope-and-mode). Choose the smallest representative task that could expose a failure in the claimed outcome. Functional verification can include a frontend without starting a design review. For a component-only claim use [focused checks](testing.md) as appropriate.

## Follow the task through the next action

1. Confirm the candidate actually in use. Check the launcher, installed path or served revision, running process, environment, permissions and relevant data source as applicable. A source commit alone cannot identify a running instance. Use disposable state for writes and stay within authorized access.
2. Set the expected result from the contract or an independent input. Start where a user starts, with the supported app, command or API. Follow the normal steps through the first useful outcome and the action that relies on it. After a successful import, for example, find a record through ordinary search, open it and compare its details with the input. Record any workaround.
3. Inspect what the user actually sees. Can they tell what happened, what remains uncertain and what they can do next without an engineer interpreting logs? Check persistence after reopening when relevant. For consequential actions stop before an unauthorized effect and identify the untested boundary.

## Probe likely failures

- **Availability.** For variable data, state the population, time and filters. Count usable inputs over that population and qualifying results over usable inputs. Inspect a missing or unusable example and a valid exclusion. Distinguish an empty result from missing evidence. Identify unknown denominators and sampling limits.
- **Recovery.** Exercise a relevant failure, interruption or cancellation in safe state. Check visible status and actual effects, including partial writes. Verify retry or restart reaches the intended result without duplicate effects. Respect product Stop and held states.
- **Time.** When latency matters, measure from the user's trigger to the visible, usable result. Include waiting before work starts. Distinguish this from internal processing time. If the event never occurred, report what was observed and leave its latency unknown.

Identify the earliest mismatch and its effect. For authorized repairs, fix the responsible layer and repeat the affected task on the final candidate. Follow [verification and stopping](playbook.md#verification-and-stopping). Report what someone can actually do, the evidence and remaining limits. Keep synthetic results, local app use, installed behavior, hosted checks, live operation and owner acceptance distinct.
