# Predict documentation review pilot

Follow Predict's README and configuration guide to prepare and validate a local acquisition configuration. The reader's task is to keep an existing configuration intact or create one from the disabled sample, then confirm the selected scope before any runtime starts. This is the first exercise of the [full documentation review playbook](docs-review.md).

**Prompt provenance.** The linked checkout inspected during review was based on `8bfc4e3442a5e439edcf34d97a34a69c23e5747b` with local routing, catalog and validator edits plus both unpublished guides and pilots. Published main at that revision lacked those additions. No run-time prompt digest was retained, so the exact historical bytes remain unverified. The target revision below identifies Predict separately.

## Reader path and authority

| Reader step | Document and authority | Observed result |
| --- | --- | --- |
| Find setup and configuration | README **Requirements and quickstart**, then **Configuration and operation → Source configuration**. The README owns setup order and the configuration guide explains settings and file selection. | Predict's checker accepted the shipped local references across all 63 maintained pages. The review followed those sections in repository Markdown. |
| Copy the sample or preserve an existing file | README `cp -n` recipe, `config/current.example.json`, and the installed system copy command. | A fresh copy matched the checked-in sample byte for byte. A repeat copy on the Mac preserved the existing bytes, exited `1`, and printed no diagnostic. |
| Check the selected file and confirm disabled acquisition | Configuration guide `--current-config PATH`. `scripts/opportunity-board` owns CLI output and calls `app/collection/current_policy.py` for file and value validation. | The copied sample exited `0`, reported NFL and the three families, and showed native, aggregate, and in-game acquisition disabled. Focused tests confirmed that validation does not launch runtime subprocesses. |
| Recover when validation fails | The configuration guide documents a missing selected path. The validator also enforces JSON syntax, rejects symbolic links, and bounds file size to 8,192 bytes. | The missing file and malformed JSON produced distinct diagnostics. A symlink to the same valid sample bytes exited `1` with an error pointing to the allowed configuration fields. |

The audit used Predict commit `adc2c4bebf43f2993b329297abfff2cc1d7896f5` from the local checkout on December 8, 2026 Eastern time. Tests used scratch files and the documented explicit-path variant. The selected reader journey ends at the CLI confirmation. App startup, a clean dependency install, and the hosted documentation surface fall outside this pilot.

## A repeatable procedure that the pilot exercised

The existing quickstart explains that `cp -n` preserves a file. On this Mac, putting the documented commands into a script with `set -e` could stop the rerun before validation. Gate the copy on first setup and use an actual JSON file within the validator's size limit. The scratch-directory version of this procedure returned `0` on first setup and on a rerun with an existing configuration. Initial validation reported the sample's NFL scope. The rerun reported the existing file's NBA scope and preserved its bytes.

```sh
config=.local/predict-current-config.json
mkdir -p .local
if [ ! -e "$config" ] && [ ! -L "$config" ]; then
    cp -n config/current.example.json "$config"
fi
.venv/bin/python scripts/opportunity-board check-config --current-config "$config"
```

The valid path took about 52 ms for the CLI invocation. The rejected symlink took about 50 ms. These are local process timings with the dependencies already installed.

## Coverage and follow-through

| Check | Status and next action |
| --- | --- |
| Entry and configuration authority | **Verified in repository Markdown.** Keep the setup sequence in the README and the file constraints and field rules in the configuration guide. Confirm the corresponding rendered surface when publishing is in scope. |
| First setup and selected path | **Verified locally.** The scratch copy matched the shipped sample, and the real CLI reported the expected disabled scope. |
| Existing config and fail-fast rerun | **Defect in the documented sequence for the observed shell case.** The verified procedure above reaches validation and preserves existing values. Apply it to the quickstart during the target's documentation repair. |
| Symlink recovery | **Documentation gap.** Add the regular-file and size requirements next to `--current-config PATH`. The displayed error currently points readers to fields even when their valid file was rejected for its path type. |

The two focused launcher tests passed. This example records a local review and a tested repair proposal. It does not establish that the target quickstart was subsequently updated.
