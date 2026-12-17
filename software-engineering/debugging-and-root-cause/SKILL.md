---
name: debugging-and-root-cause
description: Diagnose defects systematically using reproduction, evidence, isolation, hypotheses, and regression prevention.
---

# Debugging And Root Cause

## Purpose

Diagnose defects systematically using reproduction, evidence, isolation, hypotheses, and regression prevention. Use this skill for repeatable, evidence-led engineering work.

## Workflow

1. **Scope and inspect:** identify objective, current platform, versions, constraints, ownership, and acceptance criteria.
2. **Design:** Capture exact error, expected/actual behavior, environment, recent changes, and logs. Reproduce with the smallest case. Form competing hypotheses and run discriminating tests. Inspect boundaries and recent diffs before broad rewrites. Fix the cause, add a regression test, and document evidence and remaining uncertainty.
3. **Implement:** make reviewable changes, preserve compatibility where possible, and document configuration and operational assumptions.
4. **Validate:** run appropriate static checks, tests, deployment smoke tests, security checks, and recovery exercises. Record actual results.
5. **Handoff:** summarize exact changes, verified release/state, operational instructions, risks, and rollback steps.

## Safety requirements

- Use least privilege and environment separation; never commit, print, or embed secrets.
- Treat third-party actions, images, dependencies, and downloaded artifacts as untrusted until reviewed.
- Require approval for destructive infrastructure changes and production-impacting releases.
- Prefer reversible changes; verify backups and recovery paths before risky migrations.
- Do not claim a deployment or health check succeeded without direct evidence.

## Deliverables

- System inventory and assumptions.
- Change plan, dependencies, and approval gates.
- Versioned configuration or implementation.
- Test, scan, deployment, and health evidence.
- Rollback/recovery instructions and remaining risks.

## Completion criteria

The configuration is reproducible and reviewable, security boundaries are explicit, validation results are accurate, and an operator can safely deploy and recover it.
