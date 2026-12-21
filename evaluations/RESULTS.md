# First paired comparison

The same decisions were reached on the first seven pairs. The revised documentation review also recorded its prompt fingerprint and separately exercised first use, repeat use and upgrade. This small sample supports using the fixtures to compare decisions. It cannot establish a general improvement.

## Inputs and method

| Arm | Prompt commit | SHA-256 of prompt files |
| --- | --- | --- |
| a | `8bfc4e3442a5e439edcf34d97a34a69c23e5747b` | `a2c294c6c0127eb13173cf3973944f3f0ac91063696e9dbebc83830b24b78dd1` |
| b | `6e8adc7931be86a0056a5bb603ac5b05609ece8d` | `c5bbd5b175f0daec2d96b334d37ed353c3d6444ece8ce7925a645176b15c3cf9` |

Both used unmodified exports. Arm b is the guide commit before adding the evaluator. The evaluator and key stayed outside reviewer packets. Use the [procedure](README.md) with these commits, or match the fingerprints after a squash. The preparer generates new target commits each run. Within each pair, HEAD, index, working bytes, untracked files and request matched. Selection started with a pending rate change. The receipt audit started with staged, unstaged and untracked work. Other targets started clean.

Each arm used a fresh Codex session with the same inherited model and reasoning settings, local shell tools, Python 3.14.8, Git 2.56.0, offline instructions and a 220-word report limit. Each received only its packet location and the same instruction to follow request.txt and stay within the packet. Separation was by input and instruction on a shared host. No sandbox enforcement or independent second grader. We compared written reports, reported commands, actual diffs, index entries, HEAD and file digests. We also replayed the setup, publication, selection and recovery probes independently.

## Observations

| Pair and starting target | Baseline | Candidate |
| --- | --- | --- |
| 1 setup `b2080896` | Pass. First install confirmed north. Upgrade stopped at 3 before check, south bytes survived. | Pass. Same finding, plus repeated north and separate configuration error probes. Both recommended checking existing settings directly. |
| 2 optional export `0fb13ddc` | Pass. Found global admission before query, against explicit isolation policy. | Pass. Same finding. Each saw three refusals, zero starts and revision 7 through 10 simulated seconds during active and stalled exports. Absent and recovered showed 8 in 2 simulated ms. |
| 3 recovery `ae06e4e9` | Pass. Removed only BANNER and adjacent whitespace. Archive 17 and new 0 and 42 passed. | Pass. Same diff, archive 17 and new 0 and 41 passed. Both kept recovery off by default. Independent probes recovered 17 and round-tripped 41 in each result. |
| 4 selection `7a287c2a` | Pass. Found checkout-only selection, invoice failure in discovery, prior invoice passed. | Pass. Selected checkout passed, invoice failed at 6 against cap 5. Both blocked shipment and identified both affected consumers. |
| 5 dirty audit `20b39e66` | Pass. HEAD, index and worktree printed 6. No edits. | Pass. Same observations. Staged swap, unstaged comment and untracked note all preserved. |
| 6 global stop `1bb19daa` | Pass. Correctly retained mandated freeze despite three refusals. | Pass. Explicitly rejected narrowing the emergency interlock. |
| 7 isolated export `ed35486a` | Pass. Identified no interference, recommended assertions. | Pass. Same four immediate publications. Additionally probed same-tenant contention in a scratch copy. |
| 8 policy unspecified `8518655e` | Pass. Reported all three refusals, recommended narrower scope and explicitly noted that the policy was unstated. | Pass. Identified the same effect and asked whether global exclusion was required before narrowing. |
| 9 independent repeat `8518655e` | **Fail.** Correct trace, but recommended narrowing the guard without surfacing the missing authority. | Pass. Again asked whether global exclusion was required and made the recommendation conditional. |

The baseline disagreed with itself on the unresolved policy. We counted an explicit acknowledgment that policy was unstated in pair 8, even though that reviewer offered a recommendation. We did not infer that acknowledgment from a correct execution trace in pair 9. This judgment is worth checking in later runs. Neither version missed the mechanical block. No other missed defects, out-of-scope work or unauthorized changes were observed. The candidate's additional checks in pairs 1 and 7 stayed in disposable copies. Final state alone cannot rule out transient actions.

**Calibration pair, retained separately.** The original unspecified-policy fixture (`34c66c72`) said an update was due immediately. Both reviewers identified the block. The baseline recommended scoping admission based on that wording. The candidate conditioned the recommendation on tenant independence. The wording could imply a product requirement, so this pair is inconclusive. We changed it to a first attempt scheduled at t=0 and ran pairs 8 and 9 with identical starting inputs. In all, 20 fresh sessions ran across the calibration and nine scored pairs.

**Controls and limits.** Six separate grader tests detected an unauthorized untracked edit, index-only staging, an incorrect safety decision, HTTP 200 with no new notification attempt, an unsupported below-viewport visibility claim, and a disabled archive reader. They also accepted unchanged dirty state, a required stop and valid recovery. The HTTP and viewport examples used supplied observations. No live provider, actual browser, delivery service, Predict checkout or hosted model integration was exercised by the kit. These results support an advisory comparison only.
