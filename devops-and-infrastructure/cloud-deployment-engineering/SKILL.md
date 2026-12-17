---
name: cloud-deployment-engineering
description: Plan and execute reliable deployments across cloud platforms with environment separation, rollback, and health verification.
---

# Cloud Deployment Engineering

## Purpose

Plan and execute reliable deployments across cloud platforms with environment separation, rollback, and health verification. Use this skill for repeatable, evidence-led engineering work.

## Workflow

1. **Scope and inspect:** identify objective, current platform, versions, constraints, ownership, and acceptance criteria.
2. **Design:** Map services, regions, data stores, domains, secrets, dependencies, and current deployment source. Separate dev/staging/prod. Plan migrations with expand/contract, staged rollout, readiness and smoke tests, rollback criteria, and data recovery. Verify deployed commit, logs, health endpoints, and user journeys after release.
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
