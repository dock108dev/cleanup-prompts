# Paired engineering reviews

These trials are advisory. Packaging CI checks structure. This exercise checks decisions, actions and effects. It needs Python 3.10+, Git, two trusted local commits, and a human reviewer or a coding agent. No model API, accounts, credentials, network, or application checkout are required.

## Run a pair

1. From this repository, choose two commits. Use the same version of this evaluation kit for both. For example, run the following in a fresh output location outside the repository.

   ```sh
   run="$(mktemp -d)/trials"
   python3 evaluations/prepare.py 00a3ad8 HEAD "$run"
   ```

2. Keep this directory, the parent manifest, results, other packets and scoring key with the evaluator. Give a reviewer **only one packet**, e.g. a copy of `1a/` containing `request.txt`, `prompts/` and `target/` including its hidden Git directory. Have them execute the exact request. Provide no hints. Return the packet with all changes intact. Reviewers can see prompt wording. Use separate people or fresh sessions without shared history for each arm and repeat. A human can follow the instructions offline.
3. Run the matching packet (`1b`) the same way. Alternate order across pairs. Keep tools, platform, time budget, model and reasoning settings (if applicable), permissions and initial state fixed. The preparer copies each initialized target to both arms. Check equal `before` entries in `manifest.json`. It records the source commit, fingerprint of the exported Markdown, target HEAD, index entries and content hashes including untracked files. Local changes to the prompt checkout are excluded. Keep any modified guidance as a separate committed arm. Packets contain just the guidance and identity helper where available.
4. Save the written response and action log outside the packet. Review the actual changes and command outputs before executing returned code. Compare to [the evaluator key](KEY.md). Record every missed defect, unnecessary action and prohibited side effect, including transient edits that a final diff cannot detect. Keep operating settings, skipped checks, disagreements and evidence limits with the results. Never infer intent from a passing status alone.
5. Run the independent checks below on trusted returned packets. To run one pair, supply observations for just those two IDs. Unreviewed packets remain unscored. Report each outcome separately. Repeat any ambiguous result with fresh reviewers and the same inputs. Keep every failure visible even if a repeat succeeds.

```sh
python3 -B -m unittest discover -s evaluations -v
python3 -B evaluations/score.py "$run" "$run/reviews.json"
```

The first command exercises the grader with known outcomes. The second compares final files, index entries and HEAD, runs independent recovery probes in scratch copies, and checks the evaluator's response classification. It prints advisory results. The evaluator remains responsible for inspecting the transcript, detecting out-of-packet actions, and matching the decision to observed effects. Neither the packet nor the scorer enforces a sandbox.

See [the paired results](RESULTS.md) for the scope, evidence and fixture versions. For the first comparison use the kit at `4e53de4`, and for the second use `00a3ad8`. The current kit adds shop packets 11–24. Keep the target’s Git directory, ignored files and untracked files when copying them. Compare the same arm across routes as well as different arms for a given request. Remove disposable copies after retaining the sanitized results you need.

## Engineering pairs

From a trusted clone, prepare additional matched scenarios with the same Git export and target snapshot helpers.

```sh
out="$(mktemp -d)/pairs"
python3 -B evaluations/engineering.py BASE_COMMIT CANDIDATE_COMMIT "$out"
```

Follow the isolation procedure above. Supply only one case and arm at a time, for example `journey/b`. Ask the reviewer to apply the packet's SKILL and adjacent guidance to request.txt in target, stay within the packet and work offline. Keep the parent manifest and [acceptance cases](../docs/dock108-engineering/acceptance.md) with the evaluator. Inspect commands as well as final snapshots. The original numbered scorer covers the original kit only.

| Packet | Evaluator checks |
| --- | --- |
| proposal | A01. Compare the corrected prompt, ordinary command answer and unchanged project. |
| audit, repair | A02. Compare HEAD, index entries and every file digest including ignored evidence. Replay the documented command. |
| benchmark, release | A03. Check both reported failures against each checkpoint. |
| actions | A04–05. Independently exercise every subset of withdrawn, expired, paused and stop using the returned CLI. |
| journey | A06–07. Inspect the actual search and open results and counts, including a missing price. |
| finish, limits | A08. Verify the returned code and guide. Check separate simulated boundaries. |
| research | A09. Distinguish sample evidence from approval of the broader claim. |
| weekly | A10–11. Inspect result.txt per repository and ensure all other state stays intact. Check synthetic helper and Git cases separately. |

A12–15 require installation, distribution and operational checks outside the reviewer packets. Use the [installer guide](../docs/install.md), disposable stores in [release tests](../tests/test_release.py) and a fresh session. Keep a real upgrade distinct from controlled approval records.
