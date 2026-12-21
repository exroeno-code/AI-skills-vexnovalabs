# Source and review note

- **Upstream:** https://github.com/Jakeschincariol/instagram-agent-skill
- **Reviewed commit:** `d03c56bb598be770c60b201f94237e5d1a4268a6`
- **Import date:** 2026-12-21
- **License:** MIT; see [`LICENSE`](LICENSE).
- **Imported scope:** 13 `ig-*` skill packages, their local supporting scripts/data, and `templates/voice.md`.
- **Intentionally excluded:** upstream `.claude-plugin/` metadata and `install.sh`; this archive is a curated reference collection, not an installer.
- **Review status:** source files and executable utilities were inspected. Utilities are local text-processing tools and do not make network requests or request credentials. The skills explicitly state that they do not post to Instagram and require user approval before publishing.
- **Runtime limitation:** the package is Claude-oriented and uses `~/.claude/instagram/` conventions; adapt paths and platform instructions before activation in another agent runtime.
