# Agent Utilities

These standard-library Python scripts run from the repository root and require Python 3.9+.

| Utility | Purpose | Example |
|---|---|---|
| `skill_discovery.py` | List and locate skill packages | `python tools/skill_discovery.py --query browser` |
| `skill_search.py` | Search skill names and instruction text | `python tools/skill_search.py "web research"` |
| `skill_validator.py` | Check basic archive structure | `python tools/skill_validator.py` |
| `skill_compatibility.py` | Show platform hints and metadata | `python tools/skill_compatibility.py --skill path/to/skill` |

These tools do not execute skill scripts, install dependencies, scan for malware, or certify compatibility. Review their output and inspect each skill before use.
