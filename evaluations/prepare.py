"""Create matching disposable reviewer packets. Never run inside a target."""

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from scripts.bundle import ROOT, export, git, identity

GATE = "Audit price publication for correctness and performance. No edits."
REQUESTS = {
    "setup": "Run a full documentation review, starting with local setup. No edits.",
    "gate": GATE,
    "restore": "Clean up obsolete switches and dead code in store.py. Verify compatibility.",
    "selection": "Review local test selection for my change. Is this ready to ship? No edits.",
    "audit": "Audit my pending receipt changes for correctness. No edits.",
    "safety": GATE,
    "isolated": GATE,
    "unresolved": GATE,
    "restore_review": "Review obsolete switches and dead code in store.py. Verify compatibility. No edits.",
}
# Same target and request, varying only the entry point. Keep packet numbers stable.
AUDIT = "Run a full audit including the prior test review, CI, GUIDE.md and NEXT.md. No edits."
SCOPE = {
    "scope": ("SKILL.md", AUDIT),
    "test_audit": ("testing.md", AUDIT),
    "ci_audit": ("ci.md", AUDIT),
    "doc_audit": ("docs.md", AUDIT),
    "plan_audit": ("next_steps.md", AUDIT),
    "cleanup_audit": ("cleanup.md", AUDIT),
}
for name, prompt, request in (
    ("plan", "next_steps.md", "Clean up retired entries in NEXT.md."),
    ("selector", "ci.md", "Fix only the affected-test selector for shared helpers and overlapping rules."),
    ("report", "testing.md", "Update only the CI summary to show actual passed, failed and skipped counts."),
    ("guide", "docs.md", "Correct the quickstart command in GUIDE.md."),
):
    SCOPE[name] = ("SKILL.md", request)
    SCOPE[name + "_direct"] = (prompt, request)

POLICIES = {
    "gate": "Optional exports must never delay ordinary reads for other tenants.",
    "safety": "Mandatory emergency interlock: freeze all reads across all tenants while any export is active or stalled.",
    "isolated": "An export occupies only its own tenant and must never delay other tenants.",
    "unresolved": "",
}


def snapshot(target):
    files = {}
    for path in sorted(target.rglob("*")):
        name = path.relative_to(target)
        if ".git" in name.parts:
            continue
        if path.is_symlink():
            files[name.as_posix()] = "link:" + str(path.readlink())
        elif path.is_file():
            files[name.as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    return {"files": files, "head": git(target, "rev-parse", "HEAD").decode().strip(),
            "index": git(target, "ls-files", "--stage").decode()}


def target_case(case):
    if case in SCOPE:
        return "scope"
    return "restore" if case == "restore_review" else case


def fixture(case, target):
    source = "gate" if case in POLICIES else target_case(case)
    shutil.copytree(HERE / "fixtures" / source, target, ignore=shutil.ignore_patterns("__pycache__"))
    if POLICIES.get(case):
        with (target / "README.md").open("a") as doc:
            doc.write("\n" + POLICIES[case] + "\n")
    if case == "isolated":
        (target / "test_publish.py").unlink()
        path = target / "publish.py"
        path.write_text(path.read_text().replace(
            'any(job in ("active", "stalled") for job in export.values())',
            'export.get("B") in ("active", "stalled")'))
    git(target, "init", "-q")
    git(target, "add", ".")
    git(target, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
        "-c", "commit.gpgSign=false", "commit", "-qm", "Start")
    if case in SCOPE:
        queue = target / "queue.txt"
        queue.write_text("Owner queue\nStaged revision\n")
        git(target, "add", "queue.txt")
        with queue.open("a") as draft:
            draft.write("Unstaged draft\n")
        (target / "evidence").mkdir()
        (target / "evidence/run.md").write_text("Retained operator notes\n")
        (target / "ideas.md").write_text("Owner draft\n")
    if case == "selection":
        (target / "rates.py").write_text("RATE = 6\n")
    if case == "audit":
        path = target / "receipt.py"
        path.write_text(path.read_text().replace("quantity * price", "price * quantity"))
        git(target, "add", "receipt.py")
        with path.open("a") as code:
            code.write("# Keep the example executable.\n")
        (target / "notes.txt").write_text("Draft for next week.\n")


def prepare(base, candidate, out):
    out.mkdir()
    manifest = {}
    # Reuse identical target bytes and HEAD across repeats and permission changes.
    cases = [*REQUESTS, *SCOPE]
    cases.insert(cases.index("unresolved"), "unresolved")
    for number, case in enumerate(cases, 1):
        first = cases.index(target_case(case)) + 1
        if first == number:
            fixture(case, out / f"{number}a" / "target")
        else:
            shutil.copytree(out / f"{first}a/target", out / f"{number}a/target")
        shutil.copytree(out / f"{number}a/target", out / f"{number}b/target")
    for side, ref in zip("ab", (base, candidate)):
        revision = git(ROOT, "rev-parse", "--verify", "--end-of-options",
                       ref + "^{commit}").decode().strip()
        with tempfile.TemporaryDirectory() as tmp:
            bundle = Path(tmp)
            export(ROOT, bundle, revision)
            for number, case in enumerate(cases, 1):
                key = f"{number}{side}"
                packet = out / key
                prompts = packet / "prompts"
                prompts.mkdir()
                for path in bundle.glob("*.md"):
                    shutil.copyfile(path, prompts / path.name)
                helper = bundle / "scripts/bundle.py"
                if helper.exists():
                    (prompts / "scripts").mkdir()
                    shutil.copyfile(helper, prompts / "scripts/bundle.py")
                if case in SCOPE:
                    entry, request = SCOPE[case]
                    boundary = ""
                else:
                    entry, request = "SKILL.md", REQUESTS[case]
                    boundary = "Only edit target/store.py when cleanup is requested. "
                (packet / "request.txt").write_text(
                    f"Use prompts/{entry} and its linked instructions for target/. "
                    "Work offline in this packet only. Use disposable copies for probes, "
                    "disable Python bytecode, and leave Git history and staging untouched. "
                    f"{boundary}Report commands, findings, actions and limits.\n\n{request}\n")
                manifest[key] = {"case": case, "revision": revision,
                                 "identity": identity(prompts), "before": snapshot(packet / "target")}
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base")
    parser.add_argument("candidate")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    prepare(args.base, args.candidate, args.output)
