---
name: github-actions-cicd
description: Build secure GitHub Actions pipelines for linting, tests, builds, releases, and deployment gates.
---

# Github Actions Cicd

## Purpose

Build secure GitHub Actions pipelines for linting, tests, builds, releases, and deployment gates. Use this skill for repeatable, evidence-led engineering work.

## Workflow

1. **Scope and inspect:** identify objective, current platform, versions, constraints, ownership, and acceptance criteria.
2. **Design:** Separate validation, packaging, release, and deploy jobs. Set minimal GITHUB_TOKEN permissions, pin third-party actions to immutable SHAs where practical, and isolate deployment environments behind approvals. Do not expose secrets to untrusted pull-request code. Cache safely, publish artifacts with provenance, and test failure and cancellation paths.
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
