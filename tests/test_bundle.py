"""Exercise distribution boundaries in disposable checkouts."""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from scripts.bundle import ROOT, identity
from scripts.validate import LINK, REQUIRED, markdown_prose


class DistributionTests(unittest.TestCase):
    def test_review_routes_in_this_distribution(self):
        for domain in ("docs", "ssot"):
            guide = f"{domain}-review.md"
            pilot = f"{domain}-review-predict-pilot.md"
            for source, target in [
                ("SKILL.md", "harness.md"), ("harness.md", "playbook.md"),
                ("harness.md", guide), ("playbook.md", guide), ("README.md", guide),
                (f"{domain}.md", guide), (guide, pilot), ("README.md", pilot),
            ]:
                with self.subTest(source=source, target=target):
                    self.assertIn(target, LINK.findall(markdown_prose((ROOT / source).read_text())))
                    self.assertTrue((ROOT / target).is_file())

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "clone"
        self.root.mkdir()
        self.git("init", "-q")
        (self.root / "SKILL.md").write_text("Initial instructions\n")
        self.git("add", "SKILL.md")
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                 "commit", "-qm", "Initial")

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.root, check=True)

    def test_link_and_copy_reflect_installed_bytes(self):
        link = self.root.parent / "installed"
        try:
            link.symlink_to(self.root, target_is_directory=True)
        except OSError:
            link = self.root
        copy = self.root.parent / "copy"
        shutil.copytree(self.root, copy, ignore=shutil.ignore_patterns(".git"))
        clean = identity(link)
        self.assertIn(" clean ", clean)
        self.assertEqual(clean.split("=")[1], identity(copy).split("=")[1])
        (self.root / "SKILL.md").write_text("Edited\n")
        dirty = identity(link)
        self.assertIn(" modified ", dirty)
        self.assertNotEqual(clean.split("=")[1], dirty.split("=")[1])
        self.assertEqual((self.root / "SKILL.md").read_text(), "Edited\n")

    def test_staged_export_cannot_use_unstaged_guide(self):
        # Run the real validator but avoid recursive discovery of this test.
        for name in (*REQUIRED, "scripts/validate.py", "tests/test_validate.py"):
            dest = self.root / name
            dest.parent.mkdir(exist_ok=True, parents=True)
            shutil.copyfile(ROOT / name, dest)
        self.git("add", ".")
        self.git("restore", "--staged", "docs-review.md")
        index = self.root / ".git/index"
        before = index.read_bytes()
        result = subprocess.run([sys.executable, "scripts/bundle.py", "--staged"],
                                cwd=self.root, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Missing required file: docs-review.md", result.stderr)
        self.assertTrue((self.root / "docs-review.md").is_file())
        self.assertEqual(index.read_bytes(), before)
