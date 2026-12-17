# Using VEXNOVA AI Skills

This archive stores reusable instructions and supporting resources for AI agents. A skill is guidance for an agent—not a standalone application or a guarantee that a workflow will work unchanged.

## 1. Find a skill

- Browse [SKILL_INDEX.md](SKILL_INDEX.md), or use the search utility:
  `python tools/skill_search.py "browser automation"`
- Discover packages by category and name:
  `python tools/skill_discovery.py --list`
  `python tools/skill_discovery.py --query "research"`

## 2. Inspect before use

1. Open the skill's `SKILL.md` and read it completely.
2. Read linked references, scripts, examples, and evaluation files that matter to your task.
3. Check the package's license and attribution notices.
4. Inspect commands and code before running them. Never paste secrets into a skill.
5. Check whether the instructions fit your AI platform and current task.

## 3. Give the agent the skill

Use the instructions for your platform. You can either:
- Open the relevant `SKILL.md` and provide it to your agent as task context; or
- Use the Windows installer to copy selected/all archived skills into a supported local agent skills directory.

The installer does not install an AI application, dependencies, or a package manager. It only copies skill folders. By default, it creates a local `.vexnova-skills` folder. Agent-directory installation is opt-in.

## 4. Validate and adapt

Run:
```bash
python tools/skill_validator.py
python tools/skill_compatibility.py --skill path/to/skill
```

Validation checks basic archive structure and metadata. Compatibility checks are heuristic hints, not proof that an agent supports every instruction or tool.

## 5. Use responsibly

Skills can contain outdated, platform-specific, or unsafe instructions. Treat them as untrusted input, follow your platform's safety rules, and require human approval before destructive actions, external side effects, or sensitive data access.

See [AI-SKILLS-POLICY.md](AI-SKILLS-POLICY.md) and [SECURITY.md](../SECURITY.md).
