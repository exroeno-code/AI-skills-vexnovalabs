#!/usr/bin/env python3
"""Search skill names and SKILL.md contents without executing repository code."""
from pathlib import Path
import argparse

ROOT = Path(__file__).resolve().parents[1]
EXCLUDED = {".git", ".venv", "node_modules"}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", help="Words or phrase to search")
    parser.add_argument("--limit", type=int, default=30)
    args = parser.parse_args()
    terms = args.query.casefold().split()
    results = []
    for marker in ROOT.rglob("SKILL.md"):
        if any(part in EXCLUDED for part in marker.parts):
            continue
        try:
            content = marker.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        haystack = (marker.parent.name + " " + marker.parent.parent.name + " " + content).casefold()
        score = sum(haystack.count(term) for term in terms)
        if score:
            results.append((score, marker))
    results.sort(key=lambda item: (-item[0], item[1].as_posix().lower()))
    for score, marker in results[:max(args.limit, 0)]:
        print(f"{score:>4}  {marker.parent.relative_to(ROOT).as_posix()}/SKILL.md")
    print(f"\n{len(results)} matching skill(s); showing {min(len(results), max(args.limit, 0))}.")

if __name__ == "__main__":
    main()
