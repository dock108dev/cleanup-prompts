"""Trusted local bootstrap for Dock108 Engineering. Standard library and Git only."""

import argparse
import contextlib
import datetime
import fcntl
import hashlib
import json
import os
from pathlib import Path
import plistlib
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.request import urlopen

REPO = "dock108dev/dock108-engineering"
REPO_ID = 1328215511
WORKFLOW = 402443074
WORKFLOW_PATH = ".github/workflows/validate.yml"
LABEL = "dev.dock108.engineering.update"
ROOT = Path.home() / ".local/share/dock108-releases"
AGENT = Path.home() / "Library/LaunchAgents" / (LABEL + ".plist")
DOMAIN = f"gui/{os.getuid()}"


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def api(path):
    with urlopen(f"https://api.github.com/repos/{REPO}{path}", timeout=20) as response:
        return json.load(response)


def revision(value):
    require(re.fullmatch("[0-9a-f]{40}", value), "invalid commit identity")
    return value


def main_head(get):
    repo = get("")
    require((repo["id"], repo["full_name"], repo["owner"]["id"], repo["default_branch"])
            == (REPO_ID, REPO, 20605366, "main"), "repository or owner changed")
    return revision(get("/branches/main")["commit"]["sha"])


def merged(get, number):
    pr = get(f"/pulls/{int(number)}")
    require(pr["number"] == number and pr["merged"] is True and pr["merged_at"]
            and pr["base"]["repo"]["id"] == REPO_ID and pr["base"]["ref"] == "main"
            and pr["merged_by"]["id"] == 20605366, "waiting for owner merge")
    return revision(pr["merge_commit_sha"])


def qualify(get, sha):
    """Check the exact squash result, effective gate and latest push attempt."""
    matches = [p for p in get(f"/commits/{sha}/pulls")
               if p["merge_commit_sha"] == sha and p["merged_at"]]
    require(len(matches) == 1 and merged(get, matches[0]["number"]) == sha,
            "no unique owner-merged PR for main")
    rules = get("/rules/branches/main")
    require(not any(rule["type"] == "workflows" for rule in rules),
            "required workflows changed")
    checks = {(c["context"], c["integration_id"])
              for r in rules if r["type"] == "required_status_checks"
              for c in r["parameters"]["required_status_checks"]}
    require(checks == {("validate", 15368)}, "required checks changed or unavailable")
    runs = get(f"/actions/workflows/{WORKFLOW}/runs?event=push&branch=main&head_sha={sha}")
    require(runs["total_count"] == 1 and len(runs["workflow_runs"]) == 1,
            "missing or ambiguous push validation")
    run = runs["workflow_runs"][0]
    require(run["repository"]["id"] == run["head_repository"]["id"] == REPO_ID
            and run["workflow_id"] == WORKFLOW and run["path"] == WORKFLOW_PATH
            and run["event"] == "push" and run["head_branch"] == "main"
            and run["head_sha"] == sha and run["status"] == "completed"
            and run["conclusion"] == "success", "main validation not successful")
    jobs = get(f"/actions/runs/{int(run['id'])}/jobs?filter=latest")
    valid = [j for j in jobs["jobs"] if j["name"] == "validate"]
    require(len(valid) == 1 and jobs["total_count"] == len(jobs["jobs"]),
            "incomplete validation job evidence")
    job = valid[0]
    require(job["run_id"] == run["id"] and job["run_attempt"] == run["run_attempt"]
            and job["head_sha"] == sha and job["status"] == "completed"
            and job["conclusion"] == "success", "required job not successful")


def git(repo, *args):
    env = dict(PATH=os.environ["PATH"], GIT_CONFIG_GLOBAL=os.devnull,
               GIT_CONFIG_NOSYSTEM="1", GIT_TERMINAL_PROMPT="0", GIT_ALLOW_PROTOCOL="https")
    return subprocess.check_output(["git", "--no-replace-objects", *args], cwd=repo,
                                   env=env, stderr=subprocess.DEVNULL, timeout=60)


def fetch(repo, sha):
    git(repo, "init", "--bare", "--template=", "-q")
    git(repo, "-c", "fetch.fsckObjects=true", "fetch", "--no-tags", "--depth=1",
        f"https://github.com/{REPO}.git", "refs/heads/main")
    require(git(repo, "rev-parse", "FETCH_HEAD").decode().strip() == sha,
            "main moved during download")


def safe_name(name):
    require(all(re.fullmatch(r"[.A-Za-z0-9_-]+", part) and
                part.lower() not in (".", "..", ".git", ".local", ".env")
                for part in name.split("/")), "unsafe distribution path")


def entries(root):
    for path in sorted(root.rglob("*")):
        if path.relative_to(root).parts[0] != ".git":
            yield path


def digest(root, frozen=False):
    """Bind every path, executable bit and byte, independent of Git metadata."""
    if frozen:
        require(not os.path.lexists(root / ".git"), "unexpected installed metadata")
    h = hashlib.sha256()
    for path in entries(root):
        require(not path.is_symlink(), "unexpected link")
        if frozen:
            require(not path.stat().st_mode & 0o222, "writable release entry")
        if path.is_dir():
            continue
        require(path.is_file(), "unexpected file type")
        name = path.relative_to(root).as_posix()
        safe_name(name)
        h.update(name.encode() + b"\0" + bytes([bool(path.stat().st_mode & 0o111)]))
        h.update(hashlib.sha256(path.read_bytes()).digest())
    return h.hexdigest()


def inventory(root):
    names = (root / "distribution.txt").read_text().splitlines()
    actual = sorted(p.relative_to(root).as_posix() for p in entries(root) if p.is_file())
    require(names == actual, "unexpected or missing distribution file")
    require(len(set(n.casefold() for n in names)) == len(names), "ambiguous paths")
    require({"SKILL.md", "harness.md", "playbook.md", "engineering-review.md",
             "product-verification.md", "weekly.md", "scripts/weekly.py",
             "scripts/release.py", "scripts/bundle.py", "scripts/validate.py"} <= set(names),
            "missing engineering capability")
    for name in names:
        require(re.fullmatch(
            r"(?:[a-zA-Z0-9_-]+[.]md|LICENSE|distribution[.]txt|[.]gitignore"
            r"|docs/[a-zA-Z0-9_/-]+[.]md|(?:scripts|tests)/[a-z_]+[.]py"
            r"|[.]github/(?:CODEOWNERS|[a-zA-Z0-9_/-]+[.](?:md|yml))"
            r"|evaluations/[a-zA-Z0-9_./-]+)", name)
            and Path(name).name.lower() not in {"owner.md", "agents.md", "weekly.json"},
            "unexpected distribution path")
    return digest(root)


def export(repo, sha, out, legacy=False):
    # Raw blobs only. No archive parser, checkout filters, submodules or downloaded code.
    for record in git(repo, "ls-tree", "-rz", revision(sha)).split(b"\0"):
        if not record:
            continue
        meta, raw = record.split(b"\t", 1)
        mode, kind, oid = meta.split()
        require(kind == b"blob" and mode in (b"100644", b"100755"), "unsafe Git entry")
        name = raw.decode()
        safe_name(name)
        path = out / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as stream:
            stream.write(git(repo, "cat-file", "blob", oid.decode()))
        path.chmod(0o755 if mode == b"100755" else 0o644)
    require((out / "SKILL.md").is_file(), "missing skill")
    return digest(out) if legacy else inventory(out)


def sync_path(path):
    fd = os.open(path, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def atomic_link(path, target):
    with tempfile.TemporaryDirectory(dir=path.parent) as temp:
        link = Path(temp) / "link"
        link.symlink_to(target)
        os.replace(link, path)
        sync_path(path.parent)


class Store:
    def __init__(self, root):
        self.root = root.resolve()
        self.current = self.root / "current"
        self.skill = self.current / "bundle"

    @contextlib.contextmanager
    def lock(self):
        self.root.mkdir(exist_ok=True, parents=True, mode=0o700)
        with (self.root / "lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            yield

    def stage(self, repo, sha, legacy=False):
        versions = self.root / "versions"
        versions.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=versions) as tmp:
            out = Path(tmp) / "bundle"
            out.mkdir()
            fingerprint = export(repo, sha, out, legacy)
            dest = versions / sha
            if not dest.exists():
                for path in out.rglob("*"):
                    path.chmod(path.stat().st_mode & ~0o222)
                for path in reversed(list(entries(out))):
                    sync_path(path)
                sync_path(out)
                out.rename(dest)
            # macOS needs write permission to move a directory across parents.
            require(not dest.is_symlink(), "unexpected version link")
            dest.chmod(0o555)
            sync_path(versions)
            entry = dict(sha=sha, digest=fingerprint)
            self.verify(entry)
            return entry

    def verify(self, entry):
        path = self.root / "versions" / revision(entry["sha"])
        require(path.is_dir() and not path.is_symlink() and not path.stat().st_mode & 0o222
                and digest(path, frozen=True) == entry["digest"], "damaged installed version")
        return path

    def read(self):
        return json.loads((self.current / "state.json").read_text())

    def switch(self, state):
        path = self.verify(state["active"])
        generation = Path(tempfile.mkdtemp(dir=self.root, prefix="state-"))
        (generation / "bundle").symlink_to(path)
        (generation / "state.json").write_text(json.dumps(state, indent=2) + "\n")
        sync_path(generation / "state.json")
        sync_path(generation)
        sync_path(self.root)
        # The active version, history and hold flag commit together.
        atomic_link(self.current, generation)

    def install(self, repo, link, review=None, previous=None):
        if self.current.exists():
            state = self.read()
            require(state["link"] == str(link) and
                    state["active"]["sha"] == git(repo, "rev-parse", "HEAD").decode().strip()
                    and state["review"] == review and
                    (os.readlink(link) if link.is_symlink() else None) == state["original"]
                    and (link.is_symlink() or not link.exists()), "already installed")
            self.verify(state["active"])
            atomic_link(link, self.skill)
            return
        require(link.is_symlink() or not link.exists(), "refusing to replace a directory")
        link.parent.mkdir(exist_ok=True, parents=True)
        sha = git(repo, "rev-parse", "HEAD").decode().strip()
        prior = None
        if previous:
            require(link.resolve() == previous.resolve(), "previous checkout mismatch")
            old = git(previous, "rev-parse", "HEAD").decode().strip()
            prior = self.stage(previous, old, legacy=True)
        active = self.stage(repo, sha)
        shutil.copyfile(Path(__file__), self.root / "update.py")
        self.switch(dict(active=active, previous=prior, paused=False, review=review,
                         floor=None if review else sha, link=str(link),
                         original=os.readlink(link) if link.is_symlink() else None))
        atomic_link(link, self.skill)

    def check(self, get=api, download=fetch):
        state = self.read()
        if state["paused"]:
            return "paused"
        self.verify(state["active"])
        sha = main_head(get)
        floor = merged(get, state["review"]) if state["review"] else state["floor"]
        if floor != sha:
            compare = get(f"/compare/{revision(floor)}...{sha}")
            require(compare["status"] == "ahead" and compare["merge_base_commit"]["sha"] == floor,
                    "main is not a successor")
        if sha == state["active"]["sha"]:
            return "current"
        qualify(get, sha)
        with tempfile.TemporaryDirectory() as temp:
            download(Path(temp), sha)
            entry = self.stage(Path(temp), sha)
        qualify(get, sha)
        require(main_head(get) == sha, "main moved before promotion")
        self.switch(dict(state, previous=state["active"], active=entry, review=None, floor=sha))
        return "promoted " + sha

    def control(self, action):
        state = self.read()
        if action == "rollback":
            require(state["previous"], "no previous release")
            state["active"], state["previous"] = state["previous"], state["active"]
        state["paused"] = action != "resume"
        self.switch(state)

    def restore(self):
        state = self.read()
        link = Path(state["link"])
        require(link.is_symlink() and os.readlink(link) == str(self.skill),
                "skill link changed externally")
        if state["original"] is None:
            link.unlink()
        else:
            atomic_link(link, state["original"])
        self.current.unlink()


def launch_spec(root, label=LABEL):
    return dict(Label=label, ProgramArguments=[sys.executable, "-I", "-B",
                str(root / "update.py"), "check"], RunAtLoad=True, StartInterval=21600,
                EnvironmentVariables={"PATH": "/usr/bin:/bin:/usr/sbin:/sbin"},
                StandardOutPath=str(root / "update.log"), StandardErrorPath=str(root / "update.log"))


def scheduled():
    return sys.platform == "darwin" and subprocess.run(
        ["launchctl", "print", f"{DOMAIN}/{LABEL}"], stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL).returncode == 0


def schedule(enable):
    require(sys.platform == "darwin", "LaunchAgents require macOS")
    spec = launch_spec(ROOT)
    if AGENT.exists():
        require(plistlib.loads(AGENT.read_bytes())["ProgramArguments"][1:]
                == spec["ProgramArguments"][1:], "unrelated LaunchAgent")
    else:
        require(not scheduled(), "unmanaged LaunchAgent")
    if enable:
        if scheduled():
            return
        AGENT.parent.mkdir(exist_ok=True, parents=True)
        with tempfile.NamedTemporaryFile(dir=AGENT.parent, delete=False) as tmp:
            plistlib.dump(spec, tmp)
        os.replace(tmp.name, AGENT)
        subprocess.run(["launchctl", "bootstrap", DOMAIN, AGENT], check=True)
    else:
        if scheduled():
            subprocess.run(["launchctl", "bootout", f"{DOMAIN}/{LABEL}"], check=True)
        AGENT.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("install", "check", "status", "rollback",
                        "pause", "pin", "resume", "enable", "disable", "uninstall"))
    parser.add_argument("--review-pr", type=int)
    parser.add_argument("--previous", type=Path)
    parser.add_argument("--link", type=Path, default=Path.home() / ".agents/skills/cleanup-harness")
    args = parser.parse_args()
    store = Store(ROOT)
    action = args.action
    if action == "enable":
        store.read()
        schedule(True)
        return "enable complete"
    with store.lock():
        if action == "install":
            for folder in (".codex", ".agents"):
                other = Path.home() / folder / "skills/cleanup-harness"
                if other != args.link.absolute() and (other.is_symlink() or other.exists()):
                    require(other.is_symlink() and other.readlink() == args.link.absolute(),
                            "select the existing skill entry")
            source = Path(__file__).resolve()
            repo = source.parents[1]
            require(source.read_bytes() == git(repo, "show", "HEAD:scripts/release.py"),
                    "bootstrap differs from committed source")
            if args.review_pr is None:
                head = main_head(api)
                require(head == git(Path(__file__).resolve().parents[1], "rev-parse",
                                    "HEAD").decode().strip(), "expected upstream main")
                qualify(api, head)
            require(args.link.absolute() in [Path.home() / d / "skills/cleanup-harness"
                                           for d in (".codex", ".agents")], "unexpected skill path")
            store.install(Path(__file__).resolve().parents[1], args.link.absolute(),
                          args.review_pr, args.previous)
        elif action == "check":
            return store.check()
        elif action in ("rollback", "pause", "pin", "resume"):
            store.control(action)
        elif action == "status":
            state = store.read()
            print(json.dumps(state, indent=2))
            require(store.verify(state["active"]) == Path(state["link"]).resolve(),
                    "skill does not point to verified release")
            return f"verified, automatic checks loaded={scheduled()}"
        elif action == "uninstall":
            if sys.platform == "darwin":
                schedule(False)
            store.restore()
        else:
            store.read()
            schedule(False)
    return action + " complete"


if __name__ == "__main__":
    os.umask(0o077)
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    try:
        print(now, main())
    except Exception as error:
        # Never copy response bodies, URLs, command output or credentials into logs.
        reason = str(error) if type(error) is ValueError else type(error).__name__
        sys.exit(f"{now} held: {reason}")
