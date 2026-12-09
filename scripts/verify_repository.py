#!/usr/bin/env python3
"""Verify the minimal CCS repository governance scaffold."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "README.md",
    "AGENTS.md",
    ".gitignore",
    "docs/DEVELOPMENT_WORKFLOW.md",
    "docs/ARCHITECTURE_STATUS.md",
    "docs/DECISIONS/ADR-0001-repository-bootstrap-boundary.md",
    "docs/DESIGN_HANDOFF.md",
    "docs/TELEMETRY_POLICY.md",
    "docs/CI_BASELINE.md",
    "scripts/verify_repository.py",
    ".github/workflows/repository-validation.yml",
)


def main() -> int:
    failures: list[str] = []
    for relative in REQUIRED:
        if not (ROOT / relative).is_file():
            failures.append(f"Missing required file: {relative}")

    readme = ROOT / "README.md"
    if readme.is_file():
        content = readme.read_text(encoding="utf-8")
        for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", content):
            if target.startswith(("https://", "http://", "#", "mailto:")):
                continue
            target_path = (ROOT / target.split("#", 1)[0]).resolve()
            if not target_path.is_relative_to(ROOT) or not target_path.exists():
                failures.append(f"README link target missing or outside repository: {target}")

    if failures:
        print("Repository scaffold verification FAILED:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print(f"Repository scaffold verification passed ({len(REQUIRED)} required files).")
    print("README relative links: valid.")
    print("This check does not validate a Godot project or simulation behavior.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
