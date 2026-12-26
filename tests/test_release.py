"""Offline approval records and disposable Git stores. No downloaded code executes."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from scripts import release as r


def evidence(sha):
    repo = dict(id=r.REPO_ID, full_name=r.REPO, default_branch="main", owner=dict(id=20605366))
    pr = dict(number=1, merged=True, merged_at="now", merge_commit_sha=sha,
              base=dict(ref="main", repo=repo), merged_by=repo["owner"])
    run = dict(id=7, run_attempt=2, workflow_id=r.WORKFLOW, path=r.WORKFLOW_PATH,
               repository=repo, head_repository=repo, head_branch="main", head_sha=sha,
               event="push", status="completed", conclusion="success")
    job = dict(run_id=7, run_attempt=2, name="validate", head_sha=sha,
               status="completed", conclusion="success")
    gate = dict(context="validate", integration_id=15368)
    return {"": repo, "/branches/main": dict(commit=dict(sha=sha)),
            "/pulls/1": pr, f"/commits/{sha}/pulls": [pr],
            "/rules/branches/main": [dict(type="required_status_checks",
                                          parameters=dict(required_status_checks=[gate]))],
            f"/actions/workflows/{r.WORKFLOW}/runs?event=push&branch=main&head_sha={sha}":
                dict(total_count=1, workflow_runs=[run]),
            "/actions/runs/7/jobs?filter=latest": dict(total_count=1, jobs=[job])}


def change(records, key, **values):
    record = next(v for k, v in records.items() if k.startswith(key))
    if key == "/actions/workflows":
        record = record["workflow_runs"][0]
    if key == "/actions/runs":
        record = record["jobs"][0]
    record.update(values)


def commit(repo, label):
    for name in ("SKILL.md", "harness.md", "playbook.md", "engineering-review.md",
                 "weekly.md", "product-verification.md", "scripts/release.py",
                 "scripts/weekly.py", "scripts/validate.py", "scripts/bundle.py",
                 "docs/nested.md", "distribution.txt"):
        (repo / name).parent.mkdir(exist_ok=True, parents=True)
        (repo / name).write_text('raise RuntimeError("never execute")\n' if name.endswith(".py")
                                 else label + "\n")
    (repo / "distribution.txt").write_text("".join(
        name + "\n" for name in sorted(p.relative_to(repo).as_posix()
                                      for p in r.entries(repo) if p.is_file())))
    r.git(repo, "add", ".")
    r.git(repo, "-c", "user.name=Test", "-c", "user.email=t@example.invalid",
          "commit", "-qm", label)
    return r.git(repo, "rev-parse", "HEAD").decode().strip()


class Release(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name).resolve()
        self.repo = self.base / "repo"
        self.repo.mkdir()
        r.git(self.repo, "init", "-q", "--template=")
        self.old = commit(self.repo, "old")
        self.link = self.base / "skill"
        self.link.symlink_to(self.repo)
        self.store = r.Store(self.base / "state")
        self.addCleanup(self.unlock)
        with self.store.lock():
            self.store.install(self.repo, self.link, 1)
        self.new = commit(self.repo, "new")
        self.records = evidence(self.new)
        self.personal = self.base / "weekly.json"
        self.personal.write_text("private")

    def unlock(self):
        for path in self.base.rglob("*"):
            if path.is_dir() and not path.is_symlink():
                path.chmod(0o700)

    def download(self, dest, sha):
        shutil.copytree(self.repo / ".git", dest / ".git")

    def check(self, download=None):
        with self.store.lock():
            return self.store.check(self.records.__getitem__, download or self.download)

    def assert_active(self, label):
        self.assertEqual((self.link / "SKILL.md").read_text().strip(), label)
        self.assertEqual(self.personal.read_text(), "private")
        self.assertEqual(self.link.resolve(), self.store.verify(self.store.read()["active"]))

    def test_reject_unqualified_without_download(self):
        for key, values in [
            ("/pulls", dict(merged=False)), ("/pulls", dict(merged_by=dict(id=42))),
            ("/pulls", dict(merge_commit_sha=self.old)), ("/pulls", dict(merged_at=None)),
            ("/actions/workflows", dict(event="pull_request")),
            ("/actions/workflows", dict(repository=dict(id=4))),
            ("/actions/workflows", dict(workflow_id=5)),
            ("/actions/workflows", dict(head_sha=self.old)),
            ("/actions/workflows", dict(status="pending")),
            ("/actions/workflows", dict(conclusion="failure")),
            ("/actions/workflows", dict(conclusion="cancelled")),
            ("/actions/runs", dict(run_attempt=1)), ("/actions/runs", dict(name="other")),
            ("/actions/runs", dict(head_sha=self.old)), ("/actions/runs", dict(conclusion="skipped")),
        ]:
            with self.subTest(key=key, values=values):
                self.records = evidence(self.new)
                change(self.records, key, **values)
                self.records[f"/compare/{self.old}...{self.new}"] = {"status": "behind"}
                with self.assertRaises(ValueError):
                    self.check(lambda *_: self.fail("downloaded"))
                self.assert_active("old")
        for key, value in [("/rules/branches/main", []),
                           ("/rules/branches/main", [dict(type="workflows")]),
                           (f"/commits/{self.new}/pulls", [])]:
            self.records = evidence(self.new)
            self.records[key] = value
            with self.assertRaises(ValueError):
                self.check()
            self.assert_active("old")

    def test_interrupted_link_install_is_recoverable(self):
        other = r.Store(self.base / "other")
        link = self.base / "new-link"
        real = r.atomic_link

        def interrupt(path, dest):
            if path == link:
                raise InterruptedError()
            real(path, dest)

        with other.lock():
            with patch.object(r, "atomic_link", interrupt), self.assertRaises(InterruptedError):
                other.install(self.repo, link, 1)
            self.assertFalse(link.exists())
            other.install(self.repo, link, 1)
            self.assertEqual(link.resolve(), other.verify(other.read()["active"]))
            other.restore()
            self.assertFalse(link.exists())

    def test_rollback_hold_resume_restore(self):
        self.check()
        self.assert_active("new")
        self.store.control("rollback")
        self.assertEqual(self.store.check(lambda *_: self.fail("network")), "paused")
        self.assert_active("old")
        self.store.control("resume")
        self.check()
        self.assert_active("new")
        self.store.control("pin")
        self.assertEqual(self.check(), "paused")
        self.store.restore()
        self.assertEqual(self.link.resolve(), self.repo)

    def test_rerun_started_during_download(self):
        def rerun(dest, sha):
            self.download(dest, sha)
            change(self.records, "/actions/workflows", status="in_progress", run_attempt=3)
        with self.assertRaises(ValueError):
            self.check(rerun)
        self.assert_active("old")

    def test_interruption_lock_offline_and_corrupt_download(self):
        with self.store.lock(), self.assertRaises(BlockingIOError):
            self.check()
        with self.assertRaises(OSError):
            self.store.check(lambda *_: (_ for _ in ()).throw(OSError()))
        with self.assertRaises(subprocess.CalledProcessError):
            self.check(lambda d, _: (d / "corrupt.tar").write_bytes(b"corrupt"))
        with patch.object(r, "atomic_link", side_effect=InterruptedError), self.assertRaises(OSError):
            self.check()
        self.assert_active("old")
        self.check()
        self.assert_active("new")

    def test_unexpected_file_symlinks_and_paths(self):
        for name in ("../escape", "/tmp/out", "a//b", "a/./b", ".git/config", "a\\b"):
            with self.assertRaises(ValueError):
                r.safe_name(name)
        (self.repo / "weekly.json").write_text("private")
        self.new = commit(self.repo, "unexpected")
        self.records = evidence(self.new)
        with self.assertRaisesRegex(ValueError, "unexpected distribution"):
            self.check()
        (self.repo / "link").symlink_to(self.personal)
        self.new = commit(self.repo, "unsafe")
        self.records = evidence(self.new)
        with self.assertRaises(ValueError):
            self.check()
        self.assert_active("old")

    def test_nested_and_executable_integrity(self):
        self.check()
        for name in ("docs/nested.md", "scripts/weekly.py"):
            path = self.link / name
            mode = path.stat().st_mode
            path.chmod(mode ^ 0o100)
            with self.assertRaises(ValueError):
                self.store.verify(self.store.read()["active"])
            path.chmod(mode)
        path.chmod(0o600)
        path.write_text("bad")
        path.chmod(mode)
        with self.assertRaises(ValueError):
            self.store.verify(self.store.read()["active"])
        self.store.control("rollback")
        self.assert_active("old")
