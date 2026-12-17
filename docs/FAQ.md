# FAQ and Troubleshooting

## What is this repository?

A categorized archive of reusable AI-agent skills, workflows, examples, and supporting resources maintained by VEXNOVA LABS. It is not itself an AI model or agent runtime.

## Does adding a skill automatically activate it?

No. Your AI platform must be able to access the skill and be configured to load or consult it. See [AI-ADOPTION.md](AI-ADOPTION.md).

## How do I find a skill?

Browse [SKILL_INDEX.md](SKILL_INDEX.md), or run:
`python tools/skill_search.py "your search terms"`

## How do I validate the archive?

From the repository root:
`python tools/skill_validator.py`

The validator reports missing/empty SKILL.md files and basic metadata issues. It does not prove that instructions are safe, accurate, or compatible.

## How do I install skills on Windows?

Run `install.bat` from the repository root, or use PowerShell:
`powershell -ExecutionPolicy Bypass -File .\installers\windows\install.ps1`

By default, skills are copied into `.vexnova-skills` under the current directory. To install into an agent directory, pass an explicit target, for example:
`powershell -ExecutionPolicy Bypass -File .\installers\windows\install.ps1 -AgentTargets claude,cursor`

Use `-Force` only when you intend to overwrite existing skill folders. The installer does not install packages or dependencies.

## The installer says no skills were found

Run it from the repository root, or pass `-SourcePath` with the path to the cloned archive. Confirm that the archive contains category folders with a `SKILL.md` in each skill folder.

## The Python tools do not run

Use Python 3.9 or newer and run commands from the repository root. The utilities use only Python's standard library; no pip installation is required.

## A skill does not work with my agent

Skills may use different conventions, frontmatter, tools, or capabilities. Run `skill_compatibility.py`, inspect the skill's requirements, and adapt it for your agent. The compatibility report is advisory only.

## Can I redistribute a skill?

Only when its source license and terms permit it. Preserve required notices, attribution, and license files. See [CONTRIBUTING.md](../CONTRIBUTING.md).

## Where do I report a security issue?

Do not publish exploitable details in a public issue. Follow the private reporting guidance in [SECURITY.md](../SECURITY.md).
