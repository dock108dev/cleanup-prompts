"""Synthetic GitHub responses and disposable Git histories. Never read real policy."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from scripts import weekly


REPO = {"name": "example/cart", "id": 91, "path": "~/cart", "authority": "merge"}
REVIEW = {"name": "example/mail", "id": 92, "path": "~/mail", "authority": "prepare"}
BASE, HEAD = "1" * 40, "2" * 40


def record(entry=REPO):
    return {"full_name": entry["name"], "id": entry["id"], "default_branch": "stable"}


def pull(entry=REPO):
    return dict(number=12, state="open", draft=False, user=dict(login="dependabot[bot]", type="Bot"),
                base=dict(repo=record(entry), ref="stable", sha=BASE),
                head=dict(repo=record(entry), sha=HEAD))


def run(**overrides):
    return dict(id=10, repository=record(), head_repository=record(), event="push",
                head_sha=HEAD, head_branch="stable", workflow_id=42, status="completed",
                conclusion="success", run_attempt=1) | overrides


class WeeklyEvidenceTests(unittest.TestCase):
    def test_selected_policy_and_pr_ceiling(self):
        policy = {"repositories": [REVIEW, REPO]}
        for name, repo_id in [("example/cart", 92), ("example/other", 91), ("example/other", 99)]:
            with self.assertRaises(ValueError):
                weekly.select(policy, name, repo_id)
        for item in policy["repositories"]:
            selected = weekly.select(policy, item["name"], item["id"])
            result = weekly.pull(selected, "stable", pull(item), 12, BASE, HEAD)
            self.assertIn(item["authority"], result)
            self.assertIn("Review still required", result)
        with self.assertRaisesRegex(ValueError, "outside policy"):
            weekly.sync(REVIEW, "stable", HEAD)

    def test_no_fallback_for_ambiguous_or_malformed_policy(self):
        for change in (dict(id=91), dict(name="example/CART"), dict(path="~/cart"),
                       dict(authority="allow"), dict(id=True), dict(path="relative")):
            with self.subTest(change=change), self.assertRaises(ValueError):
                weekly.select({"repositories": [REPO, REVIEW | change]}, "example/cart", 91)
        with self.assertRaises(ValueError):
            json.loads('{"authority":"prepare","authority":"merge"}',
                       object_pairs_hook=weekly.unique_keys)

    def test_pr_recheck(self):
        for field, value in (("number", 13), ("state", "closed"), ("draft", True),
                             ("user", {"login": "contributor", "type": "User"}),
                             ("base", dict(repo=record(), ref="main", sha=BASE)),
                             ("base", dict(repo=record(), ref="stable", sha=HEAD)),
                             ("head", dict(repo=record(REVIEW), sha=HEAD)),
                             ("head", dict(repo=record(), sha=BASE))):
            with self.subTest(field=field), self.assertRaises(ValueError):
                weekly.pull(REPO, "stable", pull() | {field: value}, 12, BASE, HEAD)

    def check_push(self, *runs):
        count = len({run["id"] for run in runs})
        pages = [{"workflow_runs": [run], "total_count": count} for run in runs]
        return weekly.push(REPO, "stable", pages, 42, HEAD)

    def test_check_exact_combined_tip_and_attempt(self):
        noise = [run(event="pull_request"), run(head_sha=BASE), run(head_branch="other"),
                 run(event="schedule", conclusion="cancelled"), run(workflow_id=9)]
        with self.assertRaisesRegex(ValueError, "no matching"):
            self.check_push(*noise)
        for bad in (run(conclusion="failure"), run(conclusion="cancelled"),
                    run(status="queued", conclusion=None), run(repository=record(REVIEW)),
                    run(head_repository=record(REVIEW))):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                self.check_push(*noise, bad)
        self.assertIn("10 attempt 1", self.check_push(*noise, run()))
        with self.assertRaises(ValueError):
            self.check_push(run(), run(run_attempt=2, conclusion="failure"))
        with self.assertRaises(ValueError):
            self.check_push(run(), run(id=11, conclusion="cancelled"))
        self.assertIn("attempt 2", self.check_push(run(run_attempt=2), run(conclusion="failure")))

    def test_truncated_runs(self):
        pages = [{"workflow_runs": [run()], "total_count": 2}]
        with self.assertRaisesRegex(ValueError, "incomplete"):
            weekly.push(REPO, "stable", pages, 42, HEAD)

    def test_cli_piped_pr(self):
        with tempfile.TemporaryDirectory() as tmp:
            policy = Path(tmp) / "policy.json"
            policy.write_text(json.dumps({"repositories": [REVIEW]}))
            command = [sys.executable, "-I", str(Path(weekly.__file__)), REVIEW["name"], "92",
                       "stable", "--policy", str(policy), "--pr", "12", BASE, HEAD]
            result = subprocess.check_output(command, input=json.dumps(pull(REVIEW)), text=True)
            self.assertIn("prepare", result)


class WeeklySyncTests(unittest.TestCase):
    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, env=self.env,
                                       text=True, stderr=subprocess.PIPE).strip()

    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        isolated = patch.dict(os.environ, {"HOME": str(self.root / ".git/home"),
                                           "XDG_CONFIG_HOME": str(self.root / ".git/config-dir")})
        isolated.start()
        self.addCleanup(isolated.stop)
        self.repo = REPO | {"path": str(self.root)}
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
        self.git("init", "-q", "-b", "stable")
        self.git("config", "user.name", "Example")
        self.git("config", "user.email", "test@example.invalid")
        self.git("remote", "add", "origin", "https://github.com/example/cart.git")
        (self.root / ".gitignore").write_text("private.txt\n")
        self.git("add", ".gitignore")
        self.git("commit", "-qm", "Initial")
        self.start = self.git("rev-parse", "HEAD")
        self.git("switch", "-qc", "simulated-remote")
        (self.root / "manifest").write_text("runtime=2\n")
        self.git("add", "manifest")
        self.git("commit", "-qm", "Update")
        self.tip = self.git("rev-parse", "HEAD")
        self.git("update-ref", "refs/remotes/origin/stable", self.tip)
        self.git("switch", "-q", "stable")
        self.git("branch", "--set-upstream-to=origin/stable")

    def preflight(self):
        return weekly.sync(self.repo, "stable", self.tip)

    def test_local_only_fast_forward(self):
        private = self.root / "private.txt"
        private.write_text("retained")
        self.assertIn("Fast-forward possible", self.preflight())
        self.assertEqual(self.git("rev-parse", "HEAD"), self.start)
        self.git("merge", "--ff-only", "--no-autostash", "--no-overwrite-ignore", self.tip)
        self.assertEqual(self.git("rev-parse", "HEAD"), self.tip)
        self.assertEqual(self.preflight(), "Already current")
        self.assertEqual(private.read_text(), "retained")

    def test_ignored_collision_stops_guarded_merge(self):
        (self.root / ".git/info/exclude").write_text("manifest\n")
        local = self.root / "manifest"
        local.write_text("independent local state")
        with self.assertRaises(subprocess.CalledProcessError):
            self.git("merge", "--ff-only", "--no-autostash", "--no-overwrite-ignore", self.tip)
        self.assertEqual(self.git("rev-parse", "HEAD"), self.start)
        self.assertEqual(local.read_text(), "independent local state")

    def test_preserve_dirty_and_divergent_work(self):
        note = self.root / "note"
        note.write_text("local")
        for step in ("untracked", "staged", "diverged"):
            if step == "staged":
                self.git("add", "note")
            elif step == "diverged":
                self.git("commit", "-qm", "Independent")
            before = self.git("rev-parse", "HEAD"), self.git("ls-files", "-s")
            with self.subTest(step=step), self.assertRaises((ValueError, subprocess.CalledProcessError)):
                self.preflight()
            self.assertEqual(before, (self.git("rev-parse", "HEAD"), self.git("ls-files", "-s")))
            self.assertEqual(note.read_text(), "local")

    def test_reject_stale_fetch_other_branch_and_wrong_origin(self):
        with self.assertRaises(ValueError):
            weekly.sync(self.repo, "stable", self.start)
        self.git("switch", "-q", "simulated-remote")
        with self.assertRaises(ValueError):
            self.preflight()
        self.git("switch", "-q", "stable")
        self.git("remote", "set-url", "origin", "https://github.com/example/mail.git")
        with self.assertRaises(ValueError):
            self.preflight()
