# Verified installation on macOS

Use a reviewed, trusted clone with Python 3.10+ and Git. Start in the clone. The local install is an explicit decision to trust that bootstrap and commit. Inspect both before running it. Check the working diff, including the bootstrap itself. Install reads the committed Git blobs, ignoring working changes.

```sh
git status --short
python3 scripts/bundle.py --commit HEAD
python3 -I -B scripts/release.py install
root="$HOME/.local/share/dock108-releases"
python3 -I -B "$root/update.py" status
python3 -I -B "$root/update.py" enable
```

The default entry is `~/.agents/skills/cleanup-harness`. An existing symlink is remembered for restoration. A real directory is never replaced. If this entry already points through `~/.codex/skills/cleanup-harness`, preserve that chain by adding `--link "$HOME/.codex/skills/cleanup-harness"` to install. Do not install two copies. To retain an existing linked, clean Git checkout as the initial rollback version, add `--previous /absolute/path/to/checkout`. This snapshots its HEAD. Keep any local changes separately. For an explicitly trusted local review build also pass `--review-pr NUMBER` so older upstream releases cannot replace it before that PR lands. A normal install expects a main commit.

Start a fresh session. Confirm one cleanup-harness entry and resolve its physical path once for the assignment. Installed versions under `versions/COMMIT` are read-only. Keep older versions while assignments use them. The skill link follows `current/bundle`. Status verifies all installed files and displays the active and previous revision and SHA-256, hold state, original entry and scheduler registration. Compare the digest with the exported distribution.

## Operation and recovery

Run `python3 -I -B "$HOME/.local/share/dock108-releases/update.py" ACTION` with one action.

| Action | Effect |
| --- | --- |
| status | Inspect identity, integrity and scheduler. Check `update.log` beside the bootstrap for recent automatic results. |
| enable / disable | Load or remove the per-user macOS LaunchAgent. It checks on load and every six hours while available in the login session. No engineering tasks are scheduled. |
| check | Try one qualified update now. A hold applies here too. Offline, busy or missing evidence leaves the previous version in place. |
| pause or pin | Hold the current version. |
| rollback | Verify the retained previous version, switch back and pause atomically. |
| resume | Lift the hold. Use check for an immediate retry. Enable separately if disabled. |
| uninstall | Remove the agent and restore the former link or remove the managed entry. Retain version directories for in-flight work. |

Inspect launchd with `launchctl print "gui/$(id -u)/dev.dock108.engineering.update"`. After moving Python, disable and re-enable with a working interpreter. If a check was interrupted, inspect status and retry. Staging remnants cannot become active on their own. If status identifies damage, roll back to an intact version or uninstall and re-install from a trusted clone after moving the old state directory aside. Preserve any original checkout needed for restoration. Update the trusted bootstrap itself only by reviewing and reinstalling it explicitly.

## Trust and distribution

The separate bootstrap reads public GitHub metadata without credentials. It checks the pinned repository, owner and main, the unique exact squash result of a PR merged by the owner, effective required check, Validate workflow ID and file, push event and latest successful validate job for that SHA. It rejects PR test merges, direct pushes, older commits, ambiguous records and changed requirements. A changed trust contract needs a reviewed bootstrap. It fetches the main Git objects into an isolated bare repository, checks the SHA again and reads raw regular blobs. It never unpacks archives, follows checkout links or runs downloaded helpers to authorize an update.

[distribution.txt](../distribution.txt) lists the complete exported Git file set. File paths, bytes and executable bits determine identity. A nonblocking exclusive lock covers staging, verification and atomic selection of a version with its rollback and hold state. Updates cannot edit personal instructions, private policy, hooks or the bootstrap. Filesystem permissions protect against accidental editing by ordinary tools. The scheme trusts the local user, operating system, Git, Python and GitHub. It cannot protect against a compromised account or host.
