# Contributing

This repository is curated by **VEXNOVA LABS** as an AI skill archive. Contributions should improve usefulness, accuracy, safety, discoverability, and maintainability.

## Adding a skill

1. Confirm that redistribution is permitted by the source license or terms.
2. Preserve the original skill directory and supporting files.
3. Keep upstream `LICENSE`, `NOTICE`, and attribution files with the relevant package.
4. Record the original source URL and import date in a package-level source note or pull request.
5. Add the skill to `docs/SKILL_INDEX.md`.
6. Check that no credentials, API keys, personal data, or private files are included.
7. Review scripts and executable content; do not run untrusted code as part of the import.
8. Run `python tools/skill_validator.py` and review all reported warnings.

## Modifying a skill

Do not overwrite an upstream package with an adapted version. Keep the original intact and place adaptations in a separate, clearly labelled directory. Explain the target platform, changes, and testing status in a short README.

## Documentation and tools

- Keep documentation links relative and verify that they resolve.
- Keep utilities dependency-free where practical; document any new dependency.
- Do not make tools execute skill code as part of discovery or validation.
- Clearly label heuristic checks; never claim they prove security or runtime compatibility.
- Update `CHANGELOG.md` when a user-visible capability or repository convention changes.

## Pull requests

Use focused pull requests with a clear summary of:
- what was added or changed;
- where the material came from;
- license and attribution status;
- whether scripts were reviewed or tested;
- validation commands run and their results.

## Important

A successful archive import is not proof that a skill is safe, compatible, or production-ready. State clearly what has and has not been tested. See [SECURITY.md](SECURITY.md) and [docs/SKILL_USAGE.md](docs/SKILL_USAGE.md).
