# Example Workflow: Research, Build, Review

A lightweight example showing how separate agents can collaborate. Adapt roles and approval gates to your environment.

## Roles

1. **Coordinator** — clarifies the objective, breaks it into tasks, assigns owners, and tracks decisions.
2. **Research agent** — gathers evidence, reads relevant skills, and produces a source-backed brief.
3. **Builder agent** — implements only the approved scope and records changed files.
4. **Reviewer agent** — checks correctness, security, maintainability, and acceptance criteria.
5. **Coordinator** — resolves feedback and presents the final result for human approval.

## Sequence

```text
Human request
  -> Coordinator: scope + acceptance criteria
  -> Research: evidence + recommended approach
  -> Human approval of approach
  -> Builder: implementation
  -> Reviewer: independent checks
  -> Builder: fixes (if needed)
  -> Coordinator: summary + verification + handoff
```

## Handoffs

Every handoff should include:
- objective and constraints;
- relevant skill paths actually read;
- files or artifacts produced;
- assumptions and unresolved questions;
- tests/checks run and their results.

## Approval gates

Always request human approval before publishing, deleting data, changing accounts or permissions, spending money, sending external communications, or deploying to production. Agents should not approve their own high-impact actions.

## Example task record

| Field | Example |
|---|---|
| Task | Build a documentation search page |
| Owner | Builder |
| Input | Approved research brief |
| Skills | Relevant documentation and frontend skills |
| Output | Source changes and usage notes |
| Review | Tests, accessibility, security review |
| Status | Awaiting human acceptance |
