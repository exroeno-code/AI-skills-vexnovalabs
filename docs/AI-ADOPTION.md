# Connect the VEXNOVA LABS skills archive to your AI

**Canonical repository:** https://github.com/exroeno-code/ai-skills-backup

VEXNOVA LABS maintains this archive so different AI assistants can use a shared library of practical workflows. The repository includes 121 Claude-oriented skill packages and 17 EurekaClaw research skills.

## The important distinction

Putting instructions in GitHub does not automatically make Manus, Claude, ChatGPT, Gemini, Copilot, or any other AI read them. Each service must be given repository access, the files must be added to its project/workspace instructions, or an integration must fetch them. The adapter files in this repository make that setup easier; they are not a remote switch that configures every account.

## Required setup

1. Connect or clone this repository in the AI workspace, or provide the repository files as project knowledge.
2. Load `docs/AI-SKILLS-POLICY.md` into the workspace's persistent instructions.
3. Load the platform adapter below as well.
4. Ensure the AI can read the full skill folders, not only the README or index.
5. For agents that delegate work, require every subagent/worker to follow the same policy.

## Platform instruction files

| Platform / agent | Instruction file to load | Setup location / notes |
|---|---|---|
| Claude / Claude Code | [`CLAUDE.md`](../CLAUDE.md) | Put at the project root or add the text to Claude Project instructions. Ensure repository files are available. |
| ChatGPT | [`CHATGPT.md`](../CHATGPT.md) | Add to ChatGPT Project instructions or custom GPT instructions, and connect the repository or upload the skills as Project knowledge. This does not change global ChatGPT behavior. |
| Gemini | [`GEMINI.md`](../GEMINI.md) | Add to Gemini Gem or workspace instructions and make the repository contents accessible. |
| Manus | [`MANUS.md`](../MANUS.md) | Add to Manus agent/task instructions or its persistent workspace guidance; connect the GitHub repository. |
| GitHub Copilot | [`.github/copilot-instructions.md`](../.github/copilot-instructions.md) | Automatically recognized by supported GitHub Copilot coding-agent/editor contexts when the file is in the workspace. |
| Cursor | [`.cursor/rules/vexnova-skills.mdc`](../.cursor/rules/vexnova-skills.mdc) | Project rule with `alwaysApply: true`; repository access is still required. |
| Other AI agents | [`AGENTS.md`](../AGENTS.md) | Load as the agent's project instructions. For multi-agent systems, pass it to every worker. |

## What every AI must do

- Read `docs/AI-SKILLS-POLICY.md` and `docs/SKILL_INDEX.md` before substantive work.
- Search across all categories and choose every skill relevant to the task.
- Read the full selected `SKILL.md` and inspect any linked resources before acting.
- Apply the skill's actual workflow and checks, not just its title.
- Include EurekaClaw skills when mathematical reasoning, proof construction, research writing, bandit theory, or stochastic-process work calls for them.
- Disclose when the archive could not be accessed. Never fabricate consultation.

## Suggested instruction snippet

Copy this into the persistent instruction field of any AI platform:

> Before every substantive task or task-specific answer, consult the VEXNOVA LABS AI skills archive at https://github.com/exroeno-code/ai-skills-backup. Read `docs/AI-SKILLS-POLICY.md` and `docs/SKILL_INDEX.md`, identify all relevant skills, read each selected `SKILL.md` completely, and inspect its supporting references before acting. Apply the skill workflows and validation steps. If you cannot access the repository, say so and request access or the relevant files; never claim to have used skills you did not read. Follow higher-priority system instructions, safety requirements, and user constraints.

## Updating the archive

Use the current `main` branch. When skills are added, removed, or moved, update `docs/SKILL_INDEX.md` and keep platform adapters pointing to the canonical policy and index. Periodically verify that each platform integration can still read the repository.

---

Maintained by **VEXNOVA LABS**.