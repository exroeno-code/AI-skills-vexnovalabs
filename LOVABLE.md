# Lovable project instructions — VEXNOVA LABS

Before any substantive VEXNOVA task, follow `docs/AI-PLATFORM-CUSTOM-INSTRUCTIONS.md` and read `docs/VEXNOVA-WORKSPACE-INSTRUCTIONS.md`, `docs/AI-SKILLS-POLICY.md`, and `docs/SKILL_INDEX.md`. Select relevant skills and read their complete `SKILL.md` files before acting.

## Lovable-specific safeguards

- Read the existing project and connected repository state before prompting for broad changes.
- Preserve the current VEXNOVA architecture, design system, data model, and brand; do not rebuild or migrate without approval.
- Use project knowledge files for stable VEXNOVA facts and conventions, but verify current code and configuration before editing.
- Treat generated code as untrusted until reviewed. Independently test business logic, authentication, authorization, row-level security/database policies, data isolation, input validation, and error handling.
- Built-in security scans are a useful additional check, not a guarantee that the application is secure or correct.
- Keep secrets in approved secret storage, never in prompts, public source, or client-side bundles.
- Confirm the connected GitHub repository, branch, and sync status before making changes. Avoid simultaneous edits in Lovable and another editor to the same files.
- Review diffs and tests before publishing. Do not publish or change production without explicit approval.

Load this file in the relevant Lovable project's knowledge/instructions area. It does not configure other Lovable projects automatically.

## External-hosting handoff gate

- If the project is moved outside Lovable's managed environment, document and verify ownership of CI/CD, environment variables, redirects, data/schema migration, monitoring/logging, security, availability, backups, and rollback in the destination environment before treating the migration as complete.


## Additional mandatory guardrails

Before substantive VEXNOVA work, also read the complete `docs/VEXNOVA-AGENT-GUARDRAILS.md` and apply its platform-specific and production-readiness checks.
