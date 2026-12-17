# Repository guide

## Purpose

This repository is a preservation and research archive maintained by **VEXNOVA LABS**. It keeps skill packages in their extracted form so they can be inspected, referenced, and evaluated for future use.

## Top-level layout

```text
.
├── README.md                 # Repository overview and starting point
├── CONTRIBUTING.md           # Rules for adding and maintaining archive content
├── docs/
│   ├── ARCHIVE_GUIDE.md      # How the archive is organized and how to use it safely
│   └── SKILL_INDEX.md        # Alphabetical index of archived skills
└── claude-skills-backup/
    └── <skill-name>/
        ├── SKILL.md          # Main skill instructions
        ├── references/       # Supporting documentation, when included
        ├── scripts/          # Supporting scripts, when included
        └── assets/           # Supporting assets, when included
```

The contents of individual skill folders vary. Not every package includes every optional folder.

## Preservation rules

- Keep each skill's supporting files beside its original `SKILL.md`.
- Preserve upstream filenames, directory names, license files, notices, and attribution.
- Do not silently rewrite an upstream skill and present it as the original.
- Put VEXNOVA-authored adaptations in a clearly named, separate location.
- Update [the skill index](SKILL_INDEX.md) whenever skills are added or removed.
- Record the upstream source and retrieval date when importing new material.

## Compatibility status

This repository is an archive, not a universal installer. A package's presence here does not mean it is compatible with Manus, Claude, or another agent platform. Review platform-specific instructions and dependencies before adapting it.

## Security

Treat scripts, shell commands, prompts, and external references as untrusted until reviewed. Inspect code before running it, use least-privilege credentials, and never expose secrets in skill files or commits.
