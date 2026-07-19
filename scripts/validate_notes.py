from __future__ import annotations

import re
import sys
from pathlib import Path


REQUIRED_CASE_SECTIONS = {
    "## Scenario",
    "## Evidence Reviewed",
    "## Analyst Decision",
    "## False-Positive Review",
    "## Communication Example",
    "## Lessons",
}
LINK_RE = re.compile(r"\[[^]]+\]\(([^)]+)\)")


def validate_repository(root: Path) -> list[str]:
    errors: list[str] = []
    markdown_files = sorted((root / "notes").glob("*.md")) + sorted((root / "case-studies").glob("*.md"))
    if len(markdown_files) < 10:
        errors.append(f"Expected at least 10 note/case-study files; found {len(markdown_files)}")

    for path in markdown_files:
        text = path.read_text(encoding="utf-8")
        relative = path.relative_to(root)
        if not text.startswith("# "):
            errors.append(f"{relative}: missing H1 title")
        if len(text.splitlines()) < 25:
            errors.append(f"{relative}: too short to provide useful analyst evidence")
        if path.parent.name == "case-studies":
            headings = {line.strip() for line in text.splitlines() if line.startswith("## ")}
            missing = REQUIRED_CASE_SECTIONS - headings
            if missing:
                errors.append(f"{relative}: missing sections {sorted(missing)}")

    readme = (root / "README.md").read_text(encoding="utf-8")
    for target in LINK_RE.findall(readme):
        if target.startswith(("http://", "https://", "#")):
            continue
        clean_target = target.split("#", 1)[0]
        if clean_target and not (root / clean_target).exists():
            errors.append(f"README.md: broken local link {target}")
    return errors


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    errors = validate_repository(root)
    if errors:
        print("\n".join(f"ERROR: {error}" for error in errors))
        return 1
    print("Validated 10 defensive notes/case studies and README links.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
