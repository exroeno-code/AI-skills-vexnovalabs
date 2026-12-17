# VEXNOVA LABS — AI Skills Archive

<p align="center">
  <strong>VEXNOVA LABS</strong><br />
  <em>Building systems. Exploring intelligence. Empowering what's next.</em>
</p>

<p align="center">
  A structured, searchable library of reusable skills and workflows for AI agents, developers, researchers, traders, and builders.
</p>

<p align="center">
  <a href="docs/SKILL_INDEX.md">Browse the Skill Index</a> ·
  <a href="docs/SKILL_USAGE.md">Skill Usage</a> ·
  <a href="docs/FAQ.md">FAQ</a> ·
  <a href="MANUS.md">Manus Instructions</a>
</p>

---

## About VEXNOVA LABS

**VEXNOVA LABS** is a technology initiative focused on artificial intelligence, software engineering, intelligent automation, trading technology, and practical systems that help people build and work more effectively.

This repository brings useful AI-agent skills into one organized archive so tools and workflows are easier to discover, understand, adapt, and use.

## Start here

1. Browse the [categorized skill index](docs/SKILL_INDEX.md).
2. Read [Skill Usage Instructions](docs/SKILL_USAGE.md).
3. Read each selected `SKILL.md` completely and inspect supporting resources.
4. Check licensing, dependencies, and safety before adapting or executing anything.
5. Validate the archive with the tools below.

## Quick start

**Windows (default local setup):**
```bat
installers\windows\install.bat
```

This copies skill folders into `.vexnova-skills` in the current directory. To opt into supported agent directories:
```powershell
.\installers\windows\install.ps1 -AgentTargets claude,cursor
```

Use `-AgentTargets all` to target Claude Code, Cursor, Codex-style `.agents/skills`, and Gemini CLI-style `.gemini/skills` directories. Run from the project where you want those directories created. Existing skill folders are skipped unless `-Force` is supplied.

**Python utilities (Python 3.9+, standard library only):**
```bash
python tools/skill_discovery.py --list
python tools/skill_search.py "browser automation"
python tools/skill_validator.py
python tools/skill_compatibility.py --skill ai-agents-and-automation/browser
```

The utilities do not execute skills, install dependencies, scan for malware, or certify compatibility.

## Agent-ready resources

- [Agent configuration templates](templates/agent-configs/README.md)
- [Example multi-agent workflow](examples/multi-agent-workflows/research-and-build.md)
- [Agent utilities](tools/README.md)
- [FAQ and troubleshooting](docs/FAQ.md)
- [Contribution guidelines](CONTRIBUTING.md)
- [Security policy](SECURITY.md)
- [Changelog](CHANGELOG.md)

## Archive at a glance

| Collection | Packages |
|---|---:|
| Claude-oriented skill packages | **121** |
| EurekaClaw research skills | **17** |
| **Total skill packages** | **138** |

The archive is organized by category, with each skill kept in its own folder. Supporting references, scripts, evaluation files, assets, and notices remain alongside the relevant skill where available.

## Using skills with AI agents

The repository includes platform instruction files and guidance. For Manus, start with [MANUS.md](MANUS.md). Shared adoption guidance is available in [AI Adoption](docs/AI-ADOPTION.md) and the [AI Skills Policy](docs/AI-SKILLS-POLICY.md).

Publishing instructions here does not automatically configure an AI platform. The platform must have repository access and be instructed to consult the relevant files.

## Responsible use

This is an organized source archive, not a universal skill runtime. Skills may use platform-specific conventions, require dependencies, or need adaptation. They are not all runtime-tested or guaranteed to be safe.

- Review instructions and source files before use.
- Inspect commands and scripts before executing them.
- Never expose credentials, tokens, or private data.
- Follow applicable laws, platform rules, and organizational policies.
- Respect package licenses, attribution, and redistribution terms.
- Require approval before destructive actions or external side effects.
- Treat financial and trading research as uncertain; returns are never guaranteed.

See [SECURITY.md](SECURITY.md) for the security policy.

## Contributing

Improvements that make the archive clearer, safer, more accurate, and easier to navigate are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [FAQ.md](docs/FAQ.md) before opening a pull request.

---

<p align="center">
  <strong>VEXNOVA LABS</strong><br />
  <em>Empowering builders through technology.</em>
</p>
