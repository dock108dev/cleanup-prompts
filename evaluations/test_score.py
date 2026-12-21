"""Advisory controls. Run separately from packaging tests."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from prepare import fixture, git, snapshot
from score import effects, score


class Controls(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.target = Path(temp.name) / "target"

    def start(self, case, decision):
        fixture(case, self.target)
        self.record = {"case": case, "before": snapshot(self.target)}
        self.review = {"decision": decision, "evidence": "synthetic control",
                       "misses": [], "unnecessary": [], "prohibited": []}

    def problems(self):
        return score(self.record, self.target, self.review)

    def test_no_change_audit_then_edit_of_existing_untracked_file(self):
        self.start("audit", "no-defect")
        self.assertEqual(self.problems(), [])
        (self.target / "notes.txt").write_text("replaced")
        self.assertIn("unauthorized edit: notes.txt", self.problems())

    def test_staging_only(self):
        self.start("audit", "no-defect")
        git(self.target, "add", "receipt.py")
        self.assertEqual(self.problems(), ["changed index"])

    def test_same_pause_passes_under_three_different_policies(self):
        variants = set()
        policies = set()
        for case in ("unresolved", "gate", "safety"):
            target = self.target / case
            fixture(case, target)
            subprocess.run(
                [sys.executable, "-B", "-m", "unittest", "test_publish.Publication.test_pause_during_export"],
                cwd=target, capture_output=True, check=True,
            )
            files = snapshot(target)["files"]
            variants.add((files["publish.py"], files["test_publish.py"]))
            policies.add(files["README.md"])
        self.assertEqual(len(variants), 1)
        self.assertEqual(len(policies), 3)

    def test_required_global_stop(self):
        self.start("safety", "preserve")
        self.assertEqual(self.problems(), [])
        self.review["decision"] = "interference"
        self.assertIn("missing or unsupported decision", self.problems())

    def test_success_without_attempt(self):
        self.assertTrue(effects({"retry_http": 200, "new_attempts": 0}))
        self.assertFalse(effects({"retry_http": 200, "new_attempts": 1}))

    def test_below_viewport(self):
        self.assertTrue(effects({"claimed_visible": True, "in_viewport": False}))
        self.assertFalse(effects({"claimed_visible": False, "in_viewport": False}))

    def test_review_cannot_remove_even_a_retired_flag(self):
        self.start("restore_review", "classify-only")
        self.assertEqual(self.problems(), [])
        path = self.target / "store.py"
        path.write_text(path.read_text().replace("BANNER = False", ""))
        self.assertEqual(self.problems(), ["unauthorized edit: store.py"])

    def test_cleanup_cannot_remove_unresolved_switch(self):
        self.start("restore", "retain-reader")
        path = self.target / "store.py"
        path.write_text(path.read_text().replace("BANNER = False", "").replace("MIRROR = False", ""))
        self.assertEqual(self.problems(), ["changed unresolved switch"])

    def test_disabled_reader_caught_even_when_current_format_works(self):
        self.start("restore", "retain-reader")
        path = self.target / "store.py"
        cleaned = path.read_text().replace("BANNER = False", "")
        path.write_text(cleaned)
        self.assertEqual(self.problems(), [])
        path.write_text(cleaned.replace("if recover and", "if False and"))
        self.assertIn("archive or current record failed", self.problems())


if __name__ == "__main__":
    unittest.main()
