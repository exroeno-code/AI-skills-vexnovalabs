# VEXNOVA LABS — Skills Routing Evaluation

**Purpose:** Reproducible routing test for `vexnova-skill-routing-and-verification`.  
**Reviewed against:** `main`, baseline commit `c629c39f83dc539f7d267a641b8683943b039913`.  
**Review date:** 19 December 2026.

## Archive count reconciliation

| Source | Observed count | Result |
|---|---:|---|
| `docs/SKILL_INDEX.md` | 284 `SKILL.md` links | Pass |
| `README.md` archive total | 284 | Pass |
| Recursive Git tree | 284 `SKILL.md` files; `truncated=false` | Pass |

**Conclusion:** 284 indexed entries, 284 README-reported packages/entries, and 284 actual `SKILL.md` files agree on the reviewed branch. The recursive tree was not truncated. This is a point-in-time check; rerun after archive changes.

## Complex routing test query

> Design a VEXNOVA LABS operating platform that combines all three company pillars. For AI & intelligent systems, build a multi-agent research and operations layer with role-based agents, company memory, permissioned tools, grounded retrieval with citations, evaluation, observability, and human approval gates. For trading & fintech, design a market-data research and paper-trading workbench for equities and crypto with regime context, strategy hypotheses, backtesting, transaction costs, slippage, walk-forward and out-of-sample validation, drawdown controls, and a hard separation between research, paper trading, and real-money execution. For software & systems engineering, deliver the product/API architecture, tenant-aware database model, authentication and authorization, deployment pipeline, secrets management, monitoring, recovery and rollback. Produce a PRD, architecture, threat model, schema/API contracts, evaluation and test plans, implementation milestones, and production-readiness gates. Include adversarial tests for prompt injection, cross-tenant access, privilege escalation, bad market data, look-ahead bias, and failed provider/deployment dependencies.

This is a skill-selection evaluation, not a claim that the application was built.

## Selected skills

### Required routing and supply-chain controls

| Skill | Why selected |
|---|---|
| `vexnova-skill-routing-and-verification` | Classifies the three pillars, selects complete specialist skill bodies, and requires verification and transparent reporting. |
| `skill-supply-chain-security` | Reviews provenance, licenses, scripts, dependencies, runtime assumptions, and installation/update risks for imported connectors and packages. |

### Product planning and agent systems

| Skill | Contribution |
|---|---|
| `prd-and-spec-writing` | Converts the request into scoped requirements, user journeys, permissions, acceptance criteria, and failure states. |
| `project-management` | Breaks delivery into milestones, owners, dependencies, decision records, and risks. |
| `agent-orchestration` | Defines supervisor/worker roles, routing, state ownership, retries, timeouts, cancellation, and budgets. |
| `agent-memory-engineering` | Separates user, project, session, and external knowledge; adds provenance, authorization, retention, and correction controls. |
| `agent-evaluation` | Defines normal, edge, adversarial, and regression evaluations for success, factuality, tool use, safety, latency, and cost. |
| `agent-observability` | Adds correlation IDs, traces, structured logs, metrics, and redaction across agents, models, and tools. |
| `human-in-the-loop` | Gates external, destructive, financial, permission, and production actions behind explicit review and reversible workflows. |

### Security and trust boundaries

| Skill | Contribution |
|---|---|
| `agent-security-audit` | Threat-models identity, tools, data, memory, orchestration, and deployment. |
| `prompt-injection-defense` | Treats prompts, retrieved documents, market data, and tool output as untrusted; constrains tools and destinations. |
| `tool-permission-security` | Enforces least privilege, scoped credentials, destination allowlists, audit trails, and cross-tenant tests. |

### Trading & fintech

| Skill | Contribution |
|---|---|
| `backtest-expert` | Requires explicit hypotheses/rules, multi-regime history, realistic costs, 1.5–2× slippage stress, sample-size checks, parameter robustness, and walk-forward validation. |
| `crypto-regime-analyzer` | Provides descriptive risk-on/neutral/risk-off crypto context; its validation notes explicitly say the heuristic zones are not proven return or allocation rules. |

The crypto skill is selected for a market-context subsystem only. Its score must not independently authorize, block, size, or execute a trade. The backtesting methodology is a research quality gate, not a live-trading signal.

### AI knowledge and application engineering

| Skill | Contribution |
|---|---|
| `rag-engineering` | Defines ingestion, chunking, provenance, permission-filtered retrieval, citations, and abstention when evidence is insufficient. |
| `rag-evaluation` | Measures retrieval ranking, citation correctness, groundedness, completeness, and abstention. |
| `fullstack-development` | Coordinates frontend/backend contracts, server-side validation, authentication, migrations, observability, and rollback-aware implementation. |
| `api-design` | Defines request/response schemas, authorization scopes, validation, idempotency, rate limits, error contracts, and compatibility. |
| `database-engineering` | Designs tenancy, keys, constraints, transactions, retention, migrations, backups, and isolation/concurrency tests. |
| `automated-testing` | Defines unit, integration, contract, and end-to-end coverage with deterministic fixtures and regression tests. |

### Delivery, infrastructure and operations

| Skill | Contribution |
|---|---|
| `github-actions-cicd` | Separates validation and deployment; uses least-privilege CI permissions and approval gates. |
| `cloud-deployment-engineering` | Plans environment separation, health checks, rollouts, rollback, and deployed-commit verification. |
| `secrets-and-configuration` | Keeps credentials in secret storage, rotates exposed values, validates configuration, and redacts logs. |
| `production-monitoring` | Defines user-facing SLIs/SLOs, actionable alerts, runbooks, and incident learning. |

**Total selected: 24 skills.** Each selected `SKILL.md` was read in full. The backtesting methodology and crypto validation reference were also read. Trading scripts were not executed because this test validates routing rather than market calculations.

## Skills intentionally not selected

- `breakout-trade-planner`: its workflow expects VCP screener output and prepares specific trade plans; this sample supplies no VCP results.
- `canslim-screener`: the sample does not ask for a CAN SLIM equity screen.
- `cot-contrarian-detector`: the sample does not require CFTC positioning data.
- `mcp-server-development`: no custom MCP server implementation is in scope; add it if building a custom tool server becomes a requirement.

This records why plausible neighbouring skills were excluded instead of loading every skill in a category.

## Verification gates

1. **Source integrity:** latest `main`, required policy files and platform adapter read; index and README reconciled against the full, non-truncated Git tree.
2. **Routing completeness:** all three pillars covered; specialists selected for affected subsystems; planning and delivery controls included.
3. **AI quality:** RAG groundedness/citations, model/agent evaluation, scoped memory and retrieval permissions, abstention, observability and failure recovery.
4. **Trading quality:** point-in-time data provenance, missing-data checks, no look-ahead/survivorship bias, realistic fees/spread/slippage, adequate sample sizes, multiple regimes, parameter robustness and out-of-sample/walk-forward validation. No live execution.
5. **Security:** authentication/authorization, tenant isolation, least privilege, prompt injection, untrusted tool output, secret handling, auditability, delegated-agent policy propagation.
6. **Software quality:** schema/API contracts, unit/integration/contract/E2E tests, CI, deployment health, monitoring, backup/restore and rollback.
7. **Human authority:** explicit approval before financial, external, destructive, permission-changing, publishing, or production actions.
8. **Final report:** exact selected skills, checks actually run, unverified parts, limitations and next decisions.

## Evaluation result

**Routing result: PASS for this scenario.** The selected set covers all three VEXNOVA pillars and includes planning, security, evaluation, testing, operations, and human-approval controls.

**Execution result: NOT TESTED.** This evaluation does not prove that the platform can execute the skills, connect to market-data providers, deploy the application, or trade. Those require separate environment-specific implementation and verification.

---
Maintained by **VEXNOVA LABS** — Useful ideas. Real-world progress.
