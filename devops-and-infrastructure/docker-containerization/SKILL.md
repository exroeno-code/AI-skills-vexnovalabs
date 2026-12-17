---
name: docker-containerization
description: Package applications into secure, reproducible containers with efficient images, health checks, and local workflows.
---

# Docker Containerization

## Purpose

Package applications into secure, reproducible containers with efficient images, health checks, and local workflows. Use this skill for repeatable, evidence-led engineering work.

## Workflow

1. **Scope and inspect:** identify objective, current platform, versions, constraints, ownership, and acceptance criteria.
2. **Design:** Choose trusted base images and pin versions. Use multi-stage builds, minimal runtime dependencies, non-root users, .dockerignore, health checks, and explicit resource limits. Keep secrets out of build args and image layers. Scan the final image and test startup, shutdown, persistence, networking, and local compose workflows.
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
