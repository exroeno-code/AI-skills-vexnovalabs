#!/usr/bin/env python3
"""Validate the VEXNOVA LABS skill archive and its agent-facing registry."""
from pathlib import Path
import argparse
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
EXCLUDED = {".git", ".venv", "node_modules", "__pycache__"}
LINK_RE = re.compile(r"\[[^\]]*\]\((\.\./[^)]+/SKILL\.md)\)")
COUNT_RE = re.compile(r"\*\*(\d+) skills\*\*")
README_TOTAL_RE = re.compile(
    r"\|\s*\*\*Total skill packages and entries\*\*\s*\|\s*\*\*(\d+)\*\*\s*\|"
)


def discover(root):
    return sorted(
        p.relative_to(root).as_posix()
        for p in root.rglob("SKILL.md")
        if not any(part in EXCLUDED for part in p.relative_to(root).parts)
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT,
                        help="Archive root (defaults to repository root)")
    args = parser.parse_args()
    root = args.root.resolve()
    errors, warnings = [], []
    markers = discover(root)
    if not markers:
        errors.append("No SKILL.md files found.")

    for rel in markers:
        marker = root / rel
        try:
            content = marker.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"{rel}: cannot read ({exc})")
            continue
        if not content.strip():
            errors.append(f"{rel}: file is empty")
            continue
        if len(content.strip()) < 40:
            warnings.append(f"{rel}: unusually short instructions")
        if content.startswith("---"):
            parts = content.split("---", 2)
            if len(parts) < 3:
                warnings.append(f"{rel}: frontmatter opening delimiter has no closing delimiter")
            else:
                header = parts[1]
                if not re.search(r"(?m)^\s*name\s*:", header):
                    warnings.append(f"{rel}: frontmatter has no name field")
                if not re.search(r"(?m)^\s*description\s*:", header):
                    warnings.append(f"{rel}: frontmatter has no description field")

    index_path = root / "docs" / "SKILL_INDEX.md"
    readme_path = root / "README.md"
    indexed = []
    if not index_path.is_file():
        errors.append("docs/SKILL_INDEX.md is missing.")
    else:
        index = index_path.read_text(encoding="utf-8")
        for target in LINK_RE.findall(index):
            resolved = (index_path.parent / target).resolve()
            try:
                rel = resolved.relative_to(root).as_posix()
            except ValueError:
                errors.append(f"Index link escapes repository: {target}")
                continue
            indexed.append(rel)
            if not resolved.is_file():
                errors.append(f"Broken index link: {target}")
            elif resolved.name != "SKILL.md":
                errors.append(f"Index target is not SKILL.md: {target}")

        duplicates = sorted({p for p in indexed if indexed.count(p) > 1})
        for path in duplicates:
            errors.append(f"Duplicate index entry: {path}")

        discovered = set(markers)
        indexed_set = set(indexed)
        for path in sorted(discovered - indexed_set):
            errors.append(f"Skill missing from index: {path}")
        for path in sorted(indexed_set - discovered):
            errors.append(f"Index entry is not a discovered skill: {path}")

        declared = COUNT_RE.search(index)
        if not declared:
            errors.append("Skill index has no '**N skills**' declared count.")
        elif int(declared.group(1)) != len(markers):
            errors.append(
                f"Skill index declares {declared.group(1)} packages; discovered {len(markers)}."
            )

    if not readme_path.is_file():
        errors.append("README.md is missing.")
    else:
        readme = readme_path.read_text(encoding="utf-8")
        declared = README_TOTAL_RE.search(readme)
        if not declared:
            errors.append("README archive table has no parseable total row.")
        elif int(declared.group(1)) != len(markers):
            errors.append(
                f"README declares {declared.group(1)} packages; discovered {len(markers)}."
            )

    license_files = [
        p for p in root.rglob("*")
        if p.is_file()
        and p.name.upper().startswith(("LICENSE", "NOTICE", "COPYING"))
        and not any(part in EXCLUDED for part in p.relative_to(root).parts)
    ]
    # External imports must carry a license/notice at the skill or source-collection
    # level. The Claude-Skills import uses its explicitly documented central license.
    missing_license_metadata = []
    for rel in markers:
        parts = Path(rel).parts
        if "external" not in parts:
            continue
        external_at = parts.index("external")
        collection_root = root.joinpath(*parts[:external_at + 2])
        package_dir = (root / rel).parent
        candidates = [package_dir, *package_dir.parents]
        has_notice = False
        for directory in candidates:
            if directory == root.parent:
                break
            if directory == root or directory == collection_root.parent:
                break
            if directory.is_dir() and any(
                item.is_file()
                and item.name.upper().startswith(("LICENSE", "NOTICE", "COPYING"))
                for item in directory.iterdir()
            ):
                has_notice = True
                break
        if not has_notice and "claude-skills" in parts:
            has_notice = (root / "licenses" / "Claude-Skills-LICENSE").is_file()
        if not has_notice:
            missing_license_metadata.append(rel)
    for rel in missing_license_metadata:
        warnings.append(f"{rel}: no license/notice found at package or source-collection level")
    if not license_files:
        warnings.append("No LICENSE/NOTICE/COPYING files found anywhere in the archive.")

    for item in errors:
        print(f"ERROR: {item}")
    for item in warnings:
        print(f"WARNING: {item}")
    print(
        f"Checked {len(markers)} skill package(s), {len(indexed)} index link(s), "
        f"and {len(license_files)} license/notice file(s): "
        f"{len(errors)} error(s), {len(warnings)} warning(s)."
    )
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
