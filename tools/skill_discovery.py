#!/usr/bin/env python3
"""List skill packages (directories containing SKILL.md) and optionally filter them."""
from pathlib import Path
import argparse

ROOT = Path(__file__).resolve().parents[1]
EXCLUDED = {".git", ".venv", "node_modules"}

def packages():
    for marker in ROOT.rglob("SKILL.md"):
        if any(part in EXCLUDED for part in marker.parts):
            continue
        yield marker.parent

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--query", help="Filter by skill name or category")
    parser.add_argument("--list", action="store_true", help="List all discovered skills")
    args = parser.parse_args()
    found = sorted(packages(), key=lambda p: p.as_posix().lower())
    query = (args.query or "").casefold()
    if query:
        found = [p for p in found if query in p.name.casefold() or query in p.parent.name.casefold()]
    for path in found:
        print(path.relative_to(ROOT).as_posix())
    print(f"\n{len(found)} skill package(s) found.")

if __name__ == "__main__":
    main()
