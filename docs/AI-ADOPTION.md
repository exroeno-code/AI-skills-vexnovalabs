# Make VEXNOVA skills mandatory across AI platforms

**Required repository:** https://github.com/exroeno-code/AI-skills-vexnovalabs

VEXNOVA LABS maintains a shared skills archive and a universal policy for AI assistants and agents working in VEXNOVA projects.

## Important limitation

A repository cannot remotely force every AI product, account, model, or conversation to read its contents. The policy becomes mandatory within a target environment only after its platform adapter or policy text is loaded into that environment's persistent instructions and the repository/files are accessible. Each platform/workspace owner must complete the applicable setup below. Do not claim global activation until it is verified in each target environment.

## Required setup

1. Connect the designated GitHub repository, mount a current clone, or attach the skills archive as workspace/project knowledge.
2. Load `docs/AI-SKILLS-POLICY.md` and `docs/VEXNOVA-WORKSPACE-INSTRUCTIONS.md` into the target AI's persistent project/workspace/agent instructions.
3. Load the matching platform adapter below.
4. Ensure the AI can read full skill folders and referenced resources, not just the README/index.
5. For multi-agent systems, pass the policy to every worker, subagent, browser agent, and external AI service.
6. Run the regression scenario in `docs/ROUTING-EVALUATION.md` or an equivalent representative multi-pillar request; verify that selected skills were actually read and applied.

## Manus skill-import notes

Manus supports importing a Skill from the Skills tab using **+ Add → Upload a skill** (a `.skill` file, `.zip` archive, or folder), or **+ Add → Import from GitHub** for a public GitHub repository containing a root-level `SKILL.md`. After importing, add chosen skills to the VEXNOVA project using its **Skills → + Add** project library flow.

The VEXNOVA archive is a monorepo: its 284 skill packages each live in their own category folder, and the repository root does not contain one root-level `SKILL.md`. Do not expect importing the repository root to install all 284 skills as one. Use individually reviewed skill folders/packages or a curated set of per-skill uploads. Preserve referenced scripts, templates and references, and inspect dependencies and licenses before activation. A single ZIP containing many unrelated `SKILL.md` files should not be assumed to install them as separate skills.

Official Manus guide: [How to Share and Use Skills in Manus](https://help.manus.im/en/articles/14753565-how-to-share-and-use-skills-in-manus).

## Platform adapters

| Platform / agent | Adapter | Where it must be loaded |
|---|---|---|
| ChatGPT | [`CHATGPT.md`](../CHATGPT.md) | Add to each relevant ChatGPT Project instructions or custom GPT instructions. This does not alter global ChatGPT behavior. |
| Claude / Claude Code | [`CLAUDE.md`](../CLAUDE.md) | Project instructions or repository root for Claude Code. |
| Gemini | [`GEMINI.md`](../GEMINI.md) | Relevant Gem or workspace instructions. |
| Manus | [`MANUS.md`](../MANUS.md) | Persistent Manus workspace/agent instructions and connected repository. |
| v0 | [`V0.md`](../V0.md) | Relevant v0 project instructions/context and imported repository files. |
| Lovable | [`LOVABLE.md`](../LOVABLE.md) | Relevant Lovable project knowledge/instructions and connected source repository. |
| Replit | [`REPLIT.md`](../REPLIT.md) | Relevant Replit project instructions/context and repository files. |
| GitHub Copilot | [`.github/copilot-instructions.md`](../.github/copilot-instructions.md) | Supported Copilot coding-agent/editor workspace contexts. |
| Cursor | [`.cursor/rules/vexnova-skills.mdc`](../.cursor/rules/vexnova-skills.mdc) | Project rule with `alwaysApply: true`. |
| Other AI agents | [`AGENTS.md`](../AGENTS.md) | Load as project/agent instructions; pass to every delegated worker. |

## Universal instruction

Copy the complete [AI Platform Custom Instructions](AI-PLATFORM-CUSTOM-INSTRUCTIONS.md) into the persistent instruction field of any AI platform that does not automatically load the relevant adapter. At minimum, the instruction must require reading the complete `docs/VEXNOVA-WORKSPACE-INSTRUCTIONS.md` first, before any substantive work. The universal instruction is:

> **Mandatory VEXNOVA skills-first rule:** Before every substantive task or task-specific answer in this workspace, consult https://github.com/exroeno-code/AI-skills-vexnovalabs. Read the complete `docs/VEXNOVA-WORKSPACE-INSTRUCTIONS.md` first, then read `docs/AI-SKILLS-POLICY.md` and `docs/SKILL_INDEX.md`; search the complete index; select all directly relevant specialist and supporting skills; read each selected `SKILL.md` completely; inspect necessary references; apply the workflows; and verify the result. Pass this requirement to all delegated AI agents. Briefly state selected skills before work and report skills actually used, checks performed, and limitations at completion. If repository access fails, disclose it and request access/files. Never fabricate skill consultation. Higher-priority platform instructions, safety requirements, law, privacy, and user constraints always take precedence.

## Platform risk register

See [AI Platform Limitations](AI-PLATFORM-LIMITATIONS.md) for documented risk areas and VEXNOVA safeguards for ChatGPT, Claude, Gemini, Manus, v0, Lovable, and Replit.

## What this does not do

- It does not install 284 skills into every AI product.
- It does not grant repository access automatically.
- It does not modify personal account settings or instructions.
- It does not override system/developer instructions or safety controls.
- It does not make a platform follow the policy unless the adapter is loaded in that platform's relevant instruction context.

## Maintenance

Use the latest `main` branch. Keep adapters synchronized with the universal policy and test each supported platform after material changes.

---

Maintained by **VEXNOVA LABS**.
