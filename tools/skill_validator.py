#!/usr/bin/env python3
"""Perform basic structural checks on archived skill packages."""
from pathlib import Path
import argparse
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
EXCLUDED = {".git", ".venv", "node_modules"}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="Archive root (defaults to repository root)")
    args = parser.parse_args()
    root = args.root.resolve()
    markers = [p for p in root.rglob("SKILL.md") if not any(x in EXCLUDED for x in p.parts)]
    errors, warnings = [], []
    if not markers:
        errors.append("No SKILL.md files found.")
    for marker in markers:
        try:
            text = marker.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"{marker}: cannot read ({exc})")
            continue
        if not text.strip():
            errors.append(f"{marker}: file is empty")
            continue
        if len(text.strip()) < 40:
            warnings.append(f"{marker}: unusually short instructions")
        if text.startswith("---"):
            parts = text.split("---", 2)
            if len(parts) < 3:
                warnings.append(f"{marker}: frontmatter opening delimiter has no closing delimiter")
            else:
                header = parts[1]
                if not re.search(r"(?m)^\s*name\s*:", header):
                    warnings.append(f"{marker}: frontmatter has no name field")
                if not re.search(r"(?m)^\s*description\s*:", header):
                    warnings.append(f"{marker}: frontmatter has no description field")
    for item in errors:
        print(f"ERROR: {item}")
    for item in warnings:
        print(f"WARNING: {item}")
    print(f"Checked {len(markers)} skill package(s): {len(errors)} error(s), {len(warnings)} warning(s).")
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
