# VEXNOVA LABS | AI Skills Archive

> **A curated library of reusable AI-agent skills, preserved and organized by VEXNOVA LABS.**

This repository is a structured archive of skill packages collected for research, reference, evaluation, and future adaptation across AI-agent workflows.

[Browse the skill index](docs/SKILL_INDEX.md) · [Read the archive guide](docs/ARCHIVE_GUIDE.md) · [Contributing](CONTRIBUTING.md)

---

## Archive overview

| Metric | Current archive |
|---|---:|
| Skill packages | **121** |
| Extracted archive files | **1,649** |
| Main instruction file | `SKILL.md` |
| Original archive location | `claude-skills-backup/` |

The original extracted packages are preserved under [`claude-skills-backup/`](claude-skills-backup/). Supporting references, scripts, evaluation files, assets, and notices remain inside their respective skill folders.

## Repository structure

```text
.
├── README.md
├── CONTRIBUTING.md
├── docs/
│   ├── ARCHIVE_GUIDE.md
│   ├── SKILL_INDEX.md
│   └── sources/
├── licenses/
│   └── EurekaClaw-seed-skills/
├── mathematical-foundations/
├── proof-methods/
├── research-and-writing/
├── bandit-theory/
├── stochastic-processes/
└── claude-skills-backup/
    ├── ab-testing/
    ├── academy-guide/
    ├── accelerated-computing-cudf/
    └── ...  (121 skill packages)
```

See the [full repository guide](docs/ARCHIVE_GUIDE.md) for preservation rules and navigation details.

## EurekaClaw seed skills

The **17 research-focused EurekaClaw skills** are organized directly into five top-level categories instead of being nested in one collection folder: `mathematical-foundations/`, `proof-methods/`, `research-and-writing/`, `bandit-theory/`, and `stochastic-processes/`. Each skill has its own folder inside its category. The upstream Apache-2.0 license is preserved in [licenses/EurekaClaw-seed-skills/](licenses/EurekaClaw-seed-skills/), and the original README is retained in [docs/sources/](docs/sources/EurekaClaw-seed-skills-README.md).

Browse the [categorized skill index](docs/SKILL_INDEX.md) or inspect the [upstream repository](https://github.com/EurekaClaw/seed_skills). These are preserved source skills, not represented as adapted or runtime-tested for every agent platform.

## How to browse

1. Open the [alphabetical skill index](docs/SKILL_INDEX.md).
2. Select a skill to open its `SKILL.md`.
3. Review any bundled `references/`, `scripts/`, `assets/`, or evaluation files in that same folder.
4. Check the package's license and notices before reuse or redistribution.

## Compatibility and safety

This repository preserves source packages; it is **not a universal skill installer**.

- The archived packages use Claude-oriented skill conventions.
- They have not all been converted to Manus or another platform's skill format.
- No claim is made that every package is compatible, secure, or runtime-tested.
- Review tool instructions, dependencies, and scripts before using a package.
- Treat executable content as untrusted until inspected.
- Never place API keys, tokens, passwords, or private data in skill files.

## Source integrity and attribution

VEXNOVA LABS does not claim authorship of every archived skill. Original license files, notices, and attribution are retained where they were included in the source material. Check the individual package before reuse; the presence of a file in this archive does not grant additional redistribution rights.

## About VEXNOVA LABS

**VEXNOVA LABS** is an independent technology initiative exploring practical software, AI systems, and intelligent automation.

This archive supports that work by keeping useful agent-skill resources organized and accessible.

---

<p align="center">
  <strong>VEXNOVA LABS</strong><br />
  <em>Building systems. Exploring intelligence. Empowering what's next.</em>
</p>
