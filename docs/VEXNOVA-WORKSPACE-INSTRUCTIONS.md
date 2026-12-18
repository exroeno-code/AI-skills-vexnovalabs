# VEXNOVA LABS Workspace Instructions

**Maintained by VEXNOVA LABS.** This file is the repository-accessible operating reference derived from the VEXNOVA LABS Workspace Instructions document supplied to the project. When working in a VEXNOVA workspace, read this file before any substantive task, then read the universal skills policy and complete skill index.

## 1. Workspace identity and repository

- Project: **VEXNOVA LABS**.
- Skills repository: https://github.com/exroeno-code/AI-skills-vexnovalabs
- Canonical branch: `main`.
- The imported skills archive is the default knowledge source for substantive work in this workspace.
- The archive contains 284 indexed skill packages/entries at the time of this document's source review. Verify the live index before repeating counts.


## Three-pillar routing and resource checks

Every substantive request must be classified across all three VEXNOVA pillars:
- **AI & intelligent systems:** AI/ML models, agents, orchestration, retrieval, memory, evaluation, automation, and AI safety.
- **Trading & fintech:** market-data research, trading technology, strategy research, simulation/backtesting, paper trading, portfolio/risk systems, and financial integrations. Keep research, simulation, paper trading, and live activity distinct; no model or strategy output authorizes a real trade.
- **Software & systems engineering:** products, applications, APIs, databases, infrastructure, cybersecurity, CI/CD, monitoring, developer tools, and reliability.

Cross-pillar work requires separate specialist skill routing for each affected subsystem, combined with relevant planning, security, testing, observability, and verification skills. Inspect all relevant project files and resources before acting.

When quoting archive size, count `SKILL.md` links in `docs/SKILL_INDEX.md`, compare with the README total, and verify the recursive Git tree count where supported. Check for truncation and report mismatches; never rely on a stale count.

## 2. Mandatory skill workflow

Before substantive work or a task-specific answer:

1. Read this workspace instruction document.
2. Read `README.md`, `docs/AI-SKILLS-POLICY.md`, and `docs/SKILL_INDEX.md`, plus the applicable platform adapter (`MANUS.md`, `CHATGPT.md`, `CLAUDE.md`, `GEMINI.md`, `AGENTS.md`, or the relevant coding-agent rule).
3. Search the complete skill index for every relevant skill, including general workflow and specialist skills.
4. Read each selected `SKILL.md` completely.
5. Inspect referenced scripts, templates, examples, checklists, licenses, and supporting resources as needed.
6. Apply the selected skills throughout the task.
7. Run a task-appropriate preview, test, or verification pass.
8. Report the exact skills used, verification performed, errors, and limitations before claiming completion.

For coding, use applicable engineering, framework, testing, API, database, security, performance, accessibility, and deployment skills. For design, use relevant design, brand, UI, media, document, slide, and accessibility skills. For research and analysis, use appropriate domain and source-verification skills. For automation or integrations, use relevant automation and connector skills.

The reusable routing skill is:
`ai-agent-engineering/vexnova-skill-routing-and-verification/SKILL.md`.

Every substantive response should include a concise **Skills used** section.

## 3. User design and template rules

Before design work:

- Open the user's template files and state which template is being used.
- Work on a copy of the template.
- Replace only the requested content.
- Preserve the template's fonts, colors, layout, spacing, logo, and styling exactly.
- Do not use a generic theme or invent a new design when a template exists.
- If the template cannot be found or opened, ask the user before proceeding.
- Use only colors and fonts from the template or the user's stated style.
- Keep designs clean. Do not use gradients, glowing effects, or emoji icons unless the template already uses them.
- For websites, keep all pages and sections consistent with the master design: shared header, footer, typography, colors, spacing, buttons, cards, content width, and reusable components. Do not create a separate visual system for each page.

## 4. User communication and scope rules

Before starting a new substantive task:

- Repeat the task back to the user in three lines or fewer.
- Ask about anything unclear instead of guessing.
- If the task contains multiple pages, slides, or screens, complete only the first one and show it before continuing with the rest.
- Do not invent facts, numbers, names, links, reviews, clients, or placeholder content.
- Ask the user when required information is missing.
- Change only what the user requested.
- Save a version before major changes so the work can be restored.
- Do not publish without the user's approval.
- If the same fix fails twice, stop and explain the problem rather than consuming more resources.

## 5. Website and application verification

Before declaring a website or application complete:

- Compare the result against the selected template or master page.
- Check spelling and content accuracy.
- Test desktop and mobile layouts.
- Check for clipping, overlap, layout shifts, and horizontal scrolling.
- Inspect console errors where possible.
- Test every menu link, button, and form.
- Report honestly what could not be tested or completed.

## 6. Meta-inspired design and video-background rules

When the user requests a Meta-inspired design:

- Use Meta only as inspiration for layout and feel, not as a source to copy.
- Build from scratch using the user's brand, logo, text, colors, and assets.
- Do not copy source code, CSS, JavaScript, class names, SVGs, logos, or protected brand symbols.
- Do not use Meta, Facebook, Instagram, or WhatsApp in titles, headings, or branding, except in an ordinary social link when appropriate.
- Use free fonts such as Inter, DM Sans, or Plus Jakarta Sans only when they are allowed by the user's style or template.
- Use open-source icons such as Lucide or Heroicons.

For video backgrounds:

- Use only the user's own video or properly licensed stock footage.
- Host the video inside the project; do not hotlink it.
- Prefer a lightweight 10–15 second loop, 720p–1080p, muted, and optimized for mobile.
- Use MP4/H.264 and WebM sources where appropriate.
- Include a poster image.
- Use autoplay muted loop playsinline preload="metadata".
- Include a dark overlay for text readability.
- Respect reduced-motion and data-saver preferences by showing the poster instead of autoplaying where appropriate.
- Record every external asset and its source/license.

## 7. GitHub and repository operations

- Use the authenticated GitHub integration or configured CLI.
- Do not run `gh auth login` or change the user's global Git configuration.
- Check repository status and the latest remote branch before changes.
- Inspect repository instructions such as `AGENTS.md`, `CONTRIBUTING.md`, and relevant package licenses.
- Run validation, tests, linting, formatting, and build checks appropriate to the change.
- Review the complete diff for unintended changes.
- Use focused commits with clear messages.
- Push only when the user has authorized the push.
- Verify the remote commit after pushing.

## 8. Skill creation and installation

For new or updated Manus skills:

- Prepare the skill in a draft directory outside managed skill roots.
- Preserve the intended scope and original skill content.
- Validate with:
  `python3 /home/ubuntu/skills/skill-creator/scripts/quick_validate.py --path <skill-directory>`
- Package with:
  `python3 /home/ubuntu/skills/skill-creator/scripts/package_skill.py <skill-directory> <output-directory>/<skill-name>.skill`
- Inspect the package for secrets, private data, and unrelated files.
- Do not overwrite managed installations in place.
- For a first My Skills save, use Manus's Add to my skills flow. For an existing skill, use the appropriate Update flow.
- Do not claim account-wide installation until the save/update action has succeeded.

## 9. Skills repository status

The supplied source document recorded 284 `SKILL.md` packages, a successful validator run, and the routing skill listed above. These are historical source-document facts, not a guarantee about the current live branch. Verify the current repository and CI before making present-tense claims.

## 10. Required final response format

For every substantive task, finish with:

### Skills used
List the exact platform/personalization skills and VEXNOVA repository skills actually read and applied.

### Verification
List the checks performed and whether they passed.

### Errors or limitations
State any unresolved issue, skipped check, unavailable capability, or required user action.

---

**VEXNOVA LABS — Useful ideas. Real-world progress.**
