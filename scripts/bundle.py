"""Identify installed prompts or check an exact Git snapshot using its own tools."""

import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def git(root, *args):
    env = os.environ.copy()
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR", "GIT_INDEX_FILE"):
        env.pop(key, None)
    return subprocess.check_output(["git", "--no-optional-locks", *args], cwd=root, env=env)


def identity(root):
    """Hash the instruction surface even in a copy with no Git metadata."""
    root = root.resolve()
    digest = hashlib.sha256()
    for path in sorted(root.glob("*.md")):
        if path.is_file():
            digest.update(path.name.encode() + b"\0")
            digest.update(hashlib.sha256(path.read_bytes()).digest())
    revision = "unversioned"
    if (root / ".git").exists():
        revision = git(root, "rev-parse", "HEAD").decode().strip()
        changes = git(root, "status", "--porcelain", "--untracked-files=all",
                      "--", ":(top,glob)*.md")
        revision += " modified" if changes else " clean"
    return f"{revision} prompts-sha256={digest.hexdigest()}"


def export(root, destination, commit=None):
    """Read raw blobs. No checkout filters, working copies, or index writes."""
    if commit is None:
        records = git(root, "ls-files", "--stage", "-z")
    else:
        revision = git(root, "rev-parse", "--verify", "--end-of-options",
                       commit + "^{commit}").decode().strip()
        records = git(root, "ls-tree", "-rz", revision)
    for record in records.split(b"\0"):
        if not record:
            continue
        header, name = record.split(b"\t", 1)
        mode, second, third = header.split()
        if commit is None and third != b"0":
            raise ValueError(f"Unmerged index entry: {os.fsdecode(name)}")
        if mode not in (b"100644", b"100755"):
            raise ValueError(f"Expected regular file: {os.fsdecode(name)}")
        path = destination / os.fsdecode(name)
        path.parent.mkdir(parents=True, exist_ok=True)
        oid = second if commit is None else third
        with path.open("xb") as stream:
            stream.write(git(root, "cat-file", "blob", oid.decode()))
        if mode == b"100755":
            path.chmod(0o755)


def check_export(root, commit=None):
    with tempfile.TemporaryDirectory() as directory:
        out = Path(directory)
        export(root, out, commit)
        for name in ("scripts/validate.py", "tests/test_validate.py"):
            if not (out / name).is_file():
                raise ValueError(f"Missing exported check: {name}")
        subprocess.run([sys.executable, "-I", "scripts/validate.py"], cwd=out, check=True)
        if (out / "distribution.txt").is_file():
            from release import inventory
            print("Distribution sha256=" + inventory(out), flush=True)
        # Isolated Python excludes both PYTHONPATH and the current directory.
        subprocess.run([sys.executable, "-I", "-c",
                        "import sys, unittest; sys.path.insert(0, '.'); unittest.main(module=None)",
                        "discover", "-s", "tests", "-v"], cwd=out, check=True)
        print("Export passed:", identity(out))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group(required=True)
    choice.add_argument("--identity", action="store_true", help="fingerprint installed guidance")
    choice.add_argument("--staged", action="store_true", help="test the current index")
    choice.add_argument("--commit", metavar="REV", help="test a committed revision")
    args = parser.parse_args()
    if args.identity:
        print(identity(ROOT))
    else:
        check_export(ROOT, args.commit)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
