"""Read-only cross-checks for an explicitly selected weekly maintenance target."""

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys


POLICY = Path.home() / ".config/dock108-engineering/weekly.json"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_keys(pairs):
    require(len(dict(pairs)) == len(pairs), "duplicate JSON field")
    return dict(pairs)


def select(policy, name, repo_id):
    """Neither a folder name nor an ID alone carries authority."""
    require(set(policy) == {"repositories"}, "invalid policy")
    entries = policy["repositories"]
    require(isinstance(entries, list), "invalid repository list")
    names, ids, paths = set(), set(), set()
    for entry in entries:
        require(set(entry) == {"name", "id", "path", "authority"}, "invalid policy entry")
        key = entry["name"].lower()
        path = Path(entry["path"]).expanduser()
        require(re.fullmatch(r"[a-z0-9-]+/[a-z0-9_.-]+", key)
                and type(entry["id"]) is int and entry["id"] > 0
                and path.is_absolute() and entry["authority"] in ("merge", "prepare"),
                "invalid policy value")
        resolved = str(path.resolve()).casefold()
        require(key not in names and entry["id"] not in ids and resolved not in paths,
                "ambiguous policy")
        names.add(key)
        ids.add(entry["id"])
        paths.add(resolved)
    for entry in entries:
        if entry["name"] == name and entry["id"] == repo_id:
            return entry
    raise ValueError("unlisted or mismatched identity")


def same_repo(repo, entry):
    return repo["id"] == entry["id"] and repo["full_name"] == entry["name"]


def revision(sha):
    require(re.fullmatch("[0-9a-f]{40}", sha), "expected full GitHub commit SHA")
    return sha


def pull(entry, branch, pr, number, base, head):
    """Check the candidate fingerprint. Diff, compatibility and rules still need review."""
    require(pr["number"] == number and pr["state"] == "open" and pr["draft"] is False
            and pr["user"]["login"] == "dependabot[bot]" and pr["user"]["type"] == "Bot",
            "not the expected open, ready Dependabot PR")
    require(same_repo(pr["base"]["repo"], entry) and same_repo(pr["head"]["repo"], entry)
            and pr["base"]["ref"] == branch == pr["base"]["repo"]["default_branch"]
            and pr["base"]["sha"] == revision(base) and pr["head"]["sha"] == revision(head),
            "PR repository, branch or revision changed")
    return f"PR identity matches. Policy ceiling: {entry['authority']}. Review still required."


def push(entry, branch, pages, workflow, tip):
    """Match one expected workflow, preserving separate runs and the latest attempt."""
    revision(tip)
    require(isinstance(pages, list) and pages, "missing run pages")
    total = pages[0]["total_count"]
    received = {r["id"] for p in pages for r in p["workflow_runs"]}
    require(type(total) is int and len(received) == total
            and all(p["total_count"] == total for p in pages),
            "incomplete or changing run list")
    runs = {}
    for page in pages:
        for run in page["workflow_runs"]:
            if (run["event"], run["workflow_id"], run["head_sha"], run["head_branch"]) != (
                    "push", workflow, tip, branch):
                continue
            require(same_repo(run["repository"], entry) and same_repo(run["head_repository"], entry),
                    "unexpected push origin")
            run_id, attempt = run["id"], run["run_attempt"]
            require(all(type(n) is int and n > 0 for n in (run_id, attempt)), "unknown attempt")
            attempts = runs.setdefault(run_id, {})
            result = run["status"], run["conclusion"]
            require(attempts.setdefault(attempt, result) == result, "conflicting run evidence")
    require(runs, "no matching push run")
    results = []
    for run_id, attempts in runs.items():
        attempt = max(attempts)
        status, conclusion = attempts[attempt]
        require((status, conclusion) == ("completed", "success"),
                f"push run {run_id} attempt {attempt} has not succeeded")
        results.append(f"{run_id} attempt {attempt}")
    return f"Successful push for {tip}: {', '.join(results)}. Inspect required jobs."


def sync(entry, branch, tip):
    """Local preflight only. Never fetch, switch branches, stash or update a ref."""
    require(entry["authority"] == "merge", "sync outside policy")
    revision(tip)
    root = Path(entry["path"]).expanduser().resolve()
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")
           or k in ("GIT_CONFIG_GLOBAL", "GIT_CONFIG_NOSYSTEM")}
    env.update(GIT_NO_LAZY_FETCH="1", GIT_TERMINAL_PROMPT="0")

    def git(*args):
        return subprocess.check_output(
            ["git", "--no-optional-locks", "-c", "core.fsmonitor=false", *args],
            cwd=root, env=env, stderr=subprocess.PIPE, text=True,
        ).rstrip("\n")

    require(Path(git("rev-parse", "--show-toplevel")).resolve() == root, "wrong checkout")
    name = entry["name"]
    allowed = {f"{prefix}{name}{suffix}" for prefix in
               ("https://github.com/", "git@github.com:", "ssh://git@github.com/")
               for suffix in ("", ".git")}
    require(git("remote", "get-url", "--all", "origin") in allowed, "unexpected origin")
    remote = f"refs/remotes/origin/{branch}"
    require(git("symbolic-ref", "HEAD") == f"refs/heads/{branch}"
            and git("rev-parse", "--symbolic-full-name", "@{upstream}") == remote
            and git("rev-parse", "--verify", remote) == tip, "branch, upstream or tip mismatch")
    for marker in ("MERGE_HEAD", "REBASE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD",
                   "BISECT_START", "rebase-merge", "rebase-apply", "sequencer", "index.lock"):
        require(not (root / git("rev-parse", "--git-path", marker)).exists(),
                "operation in progress")
    require(not git("status", "--porcelain=v1", "-uall", "--ignore-submodules=none"),
            "local changes")
    require(all(line.startswith("H ") for line in git("ls-files", "-v").splitlines()),
            "check index flags or sparse checkout")
    git("merge-base", "--is-ancestor", "HEAD", tip)
    return "Already current" if git("rev-parse", "HEAD") == tip else (
        "Fast-forward possible. Check ignored paths and recheck live state before sync.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name")
    parser.add_argument("id", type=int)
    parser.add_argument("branch")
    parser.add_argument("--policy", type=Path, default=POLICY)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--pr", nargs=3, metavar=("NUMBER", "BASE", "HEAD"))
    action.add_argument("--push", nargs=2, metavar=("WORKFLOW_ID", "TIP"))
    action.add_argument("--sync", metavar="TIP")
    args = parser.parse_args()
    policy = json.loads(args.policy.read_text(), object_pairs_hook=unique_keys)
    entry = select(policy, args.name, args.id)
    if args.sync:
        return sync(entry, args.branch, args.sync)
    payload = json.load(sys.stdin, object_pairs_hook=unique_keys)
    if args.pr:
        number, base, head = args.pr
        return pull(entry, args.branch, payload, int(number), base, head)
    workflow, tip = args.push
    return push(entry, args.branch, payload, int(workflow), tip)


if __name__ == "__main__":
    try:
        print(main())
    except (ValueError, KeyError, AttributeError, TypeError, RuntimeError,
            OSError, subprocess.CalledProcessError) as error:
        reason = str(error) if type(error) is ValueError else type(error).__name__
        sys.exit(f"Hold and investigate: {reason}")
