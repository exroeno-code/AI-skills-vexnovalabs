#!/usr/bin/env python3
"""Report heuristic platform hints for a skill; this is not a compatibility guarantee."""
from pathlib import Path
import argparse
import re

ROOT = Path(__file__).resolve().parents[1]
HINTS = {
    "Claude Code": (r"claude", r"\bMCP\b", r"allowed-tools"),
    "Cursor": (r"cursor", r"\.cursor", r"\bComposer\b"),
    "Codex": (r"codex", r"AGENTS\.md", r"\bOpenAI\b"),
    "Gemini CLI": (r"gemini", r"\bGEMINI\.md\b"),
    "Manus": (r"manus", r"\bMANUS\.md\b"),
}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skill", required=True, type=Path, help="Skill folder or SKILL.md path")
    args = parser.parse_args()
    path = args.skill if args.skill.is_absolute() else (ROOT / args.skill)
    marker = path / "SKILL.md" if path.is_dir() else path
    if not marker.is_file():
        parser.error(f"SKILL.md not found: {marker}")
    text = marker.read_text(encoding="utf-8", errors="replace")
    print(f"Skill: {marker.parent}")
    print(f"Frontmatter: {'present' if text.startswith('---') else 'not detected'}")
    print("Platform hints (keyword-based; verify manually):")
    any_match = False
    for platform, patterns in HINTS.items():
        matches = [pattern for pattern in patterns if re.search(pattern, text, re.IGNORECASE)]
        if matches:
            any_match = True
            print(f"  - {platform}: possible references ({', '.join(matches)})")
    if not any_match:
        print("  - No platform-specific hints detected.")
    print("This report does not test runtime behavior or prove platform compatibility.")

if __name__ == "__main__":
    main()
