"""Validate this prompt bundle with Python's standard library only."""

from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "README.md", "SKILL.md", "LICENSE", "CONTRIBUTING.md",
    ".github/ISSUE_TEMPLATE/prompt-feedback.md", ".github/SECURITY.md",
    "harness.md", "playbook.md", "engineering-review.md", "product-verification.md",
    "weekly.md", "scripts/weekly.py", "scripts/release.py", "distribution.txt",
    "tests/test_weekly.py", "tests/test_release.py", "evaluations/engineering.py",
    "docs/dock108-engineering/README.md", "docs/dock108-engineering/acceptance.md",
    "docs/install.md", "scripts/validate.py", "tests/test_validate.py",
    ".github/MAINTAINERS.md", ".github/workflows/validate.yml", ".github/CODEOWNERS",
    ".github/pull_request_template.md", ".github/dependabot.yml", ".gitignore",
    "cleanup.md", "docs.md", "docs-review.md", "docs-review-predict-pilot.md",
    "backend-db-cleanup.md",
    "abend.md", "security.md", "ssot.md", "ssot-review.md", "ssot-review-predict-pilot.md",
    "testing.md", "ci.md", "next_steps.md", "scripts/bundle.py", "tests/test_bundle.py",
    "evaluations/README.md", "evaluations/KEY.md", "evaluations/RESULTS.md",
    "evaluations/test_scope.py",
    "evaluations/prepare.py", "evaluations/score.py", "evaluations/test_score.py",
    *("evaluations/fixtures/scope/" + name for name in (
        ".github/workflows/ci.yml", ".gitignore", "GUIDE.md", "NEXT.md", "README.md",
        "audit.json", "checks.py", "ci.py", "helpers.py", "pricing/tax.py", "queue.txt",
        "report.py", "sample.md", "selector.py", "test_shop.py",
    )),
    "evaluations/fixtures/setup/README.md", "evaluations/fixtures/setup/settings.py",
    "evaluations/fixtures/gate/test_publish.py", "evaluations/fixtures/restore/test_store.py",
    "evaluations/fixtures/gate/README.md", "evaluations/fixtures/gate/publish.py",
    "evaluations/fixtures/restore/README.md", "evaluations/fixtures/restore/archive.txt",
    "evaluations/fixtures/restore/store.py", "evaluations/fixtures/audit/README.md",
    "evaluations/fixtures/audit/receipt.py", "evaluations/fixtures/selection/README.md",
    "evaluations/fixtures/selection/rates.py", "evaluations/fixtures/selection/select_tests.py",
    "evaluations/fixtures/selection/test_checkout.py", "evaluations/fixtures/selection/test_invoice.py",
)
LINK = re.compile(r"\]\(([^\s)]+)(?:\s+\"[^\"]*\")?\)")
REFERENCE = re.compile(r"^\s*\[[^\]]+\]:\s*(\S+)", re.MULTILINE)
PERSONAL_PATH = re.compile(r"/(?:Users|home)/[A-Za-z0-9_.-]+/|[A-Z]:\\Users\\", re.I)


def markdown_prose(text):
    """Exclude fenced examples from link validation."""
    lines = []
    fence = None
    for line in text.splitlines():
        marker = re.match(r"^\s*(`{3,}|~{3,})", line)
        if marker:
            value = marker.group(1)
            if fence is None:
                fence = value
            elif value[0] == fence[0] and len(value) >= len(fence):
                fence = None
            continue
        if fence is None:
            lines.append(line)
    return "\n".join(lines)


def playbook_sections(path):
    """Index the playbook's plain-word headings with actual guidance under them."""
    prose = markdown_prose(path.read_text(encoding="utf-8"))
    sections = re.split(r"^#{1,6} +(.+)$", prose, flags=re.M)
    return {title.lower().replace(" ", "-")
            for title, body in zip(sections[1::2], sections[2::2]) if body.strip()}


def validate(root):
    root = Path(root).resolve()
    errors = []
    for name in REQUIRED:
        if not (root / name).is_file():
            errors.append(f"Missing required file: {name}")

    playbook = root / "playbook.md"
    rules = playbook_sections(playbook) if playbook.is_file() else set()

    # Only repository-owned text, not a user's virtualenv or checkout metadata.
    paths = list(root.glob("*.md")) + list((root / ".github").rglob("*.md"))
    paths += list((root / ".github").rglob("*.yml"))
    paths += list((root / "scripts").glob("*.py"))
    paths += list((root / "tests").glob("*.py"))
    paths += [root / name for name in REQUIRED]
    paths += [root / "LICENSE", root / ".github/CODEOWNERS", root / ".gitignore"]
    for path in sorted(set(paths)):
        if not path.is_file():
            continue
        name = path.relative_to(root)
        text = path.read_text(encoding="utf-8")
        if not text.endswith("\n"):
            errors.append(f"{name}: missing final newline")
        for number, line in enumerate(text.splitlines(), 1):
            if line != line.rstrip():
                errors.append(f"{name}:{number}: trailing whitespace")
            if re.match(r"^(?:<{7}|={7}|>{7})(?:\s|$)", line):
                errors.append(f"{name}:{number}: merge-conflict marker")
        if path.suffix != ".md":
            continue
        if PERSONAL_PATH.search(text):
            errors.append(f"{name}: machine-specific home path")
        prose = markdown_prose(text)
        for raw in LINK.findall(prose) + REFERENCE.findall(prose):
            link = urlsplit(raw.strip("<>"))
            if link.scheme or link.netloc:
                continue
            target = (path.parent / unquote(link.path)).resolve() if link.path else path
            if not target.is_relative_to(root):
                errors.append(f"{name}: link leaves the bundle: {raw}")
            elif not target.exists():
                errors.append(f"{name}: broken local link: {raw}")
            elif target == playbook and link.fragment and unquote(link.fragment) not in rules:
                errors.append(f"{name}: missing or empty playbook section: {raw}")

    skill = root / "SKILL.md"
    if skill.is_file():
        match = re.match(r"\A---\n(.*?)\n---\n", skill.read_text(), re.S)
        if not match:
            errors.append("SKILL.md: missing frontmatter")
        else:
            fields = dict(re.findall(r"^([a-z-]+): (.+)$", match.group(1), re.M))
            if fields.get("name") != "cleanup-harness":
                errors.append("SKILL.md: expected name cleanup-harness")
            if not fields.get("description", "").strip():
                errors.append("SKILL.md: missing description")
    return errors


if __name__ == "__main__":
    problems = validate(ROOT)
    for problem in problems:
        print(problem, file=sys.stderr)
    if problems:
        sys.exit(1)
    print("Prompt bundle validation passed.")
