"""Fail CI if the generated-blog publishing gate regresses.

This dependency-free structural guard verifies the existing publishing entry
points. It is not a substitute for GitHub repository permissions or clinical
review, and should be updated when the publishing workflow is redesigned.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def noncomment(path):
    return "\n".join(
        line for line in (ROOT / path).read_text().splitlines()
        if not line.lstrip().startswith("#")
    )

def check():
    checks = noncomment(".github/workflows/site-checks.yml")
    generator = noncomment(".github/workflows/generate-blog-draft.yml")
    script = noncomment("scripts/generate_blog.py")
    errors = []

    def require(condition, message):
        if not condition:
            errors.append(message)

    # Checks must remain read-only, even when dispatched on a blog-draft branch.
    require(re.search(r"(?m)^permissions:\s*\n  contents: read\s*$", checks),
            "Site Checks must have read-only contents permissions.")
    require(not re.search(r"(?m)^\s*(?:contents|pull-requests|actions):\s*write", checks),
            "Site Checks must not grant merge-capable permissions.")
    require(not re.search(r"(?im)^\s*automerge[-_\w]*:|\bgh\s+(?:pr\s+merge|api)\b", checks),
            "Site Checks must not contain a GitHub merge path.")

    # Scheduled generation creates a draft PR and starts read-only checks, never
    # marks it ready, merges, approves or pushes to main.
    require('gh pr create --draft --base main --head "$BRANCH"' in generator,
            "Generated posts must open as draft pull requests.")
    require('git switch -c "$BRANCH"' in generator and
            re.search(r'(?m)^\s*BRANCH="blog-draft/', generator) and
            [line.strip() for line in re.findall(r"(?m)^[ \t]*git push[^\n]*", generator)] == [
                'git push -u origin "$BRANCH"'],
            "Generator must only push its isolated draft branch.")
    require(not re.search(r"\bgh\s+(?:pr\s+(?:merge|ready|review)|api)\b", generator),
            "Generator must not automatically approve, ready or merge a PR.")
    require('gh workflow run site-checks.yml --ref "$BRANCH"' in generator,
            "Generated drafts must still run Site Checks.")
    require("Human review required" in generator and "emergency warning signs" in generator
            and "FAQ structured data" in generator and "Send it manually only after" in generator,
            "Review instructions must include safety, FAQ and newsletter checks.")

    # The only Buttondown path in the generator creates a draft, not a send.
    require(re.findall(r"https://api\.buttondown\.com/v1/[^\s\"']+", script) == ["https://api.buttondown.com/v1/emails"]
            and re.search(r'["\']status["\']\s*:\s*["\']draft["\']', script),
            "Buttondown operation must remain draft-only.")
    if errors:
        raise SystemExit("\n".join(errors))
    print("Generated blog publishing gate: human merge and manual newsletter send required.")

if __name__ == "__main__":
    check()
