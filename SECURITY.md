# Security Policy

VEXNOVA LABS takes the safety of this archive seriously. Skills are executable-adjacent instructions and may include scripts, commands, external services, or requests for sensitive information.

## Safe use

- Treat every imported skill and its references as untrusted until reviewed.
- Inspect scripts and shell commands before execution.
- Never commit API keys, access tokens, passwords, private keys, personal data, or production secrets.
- Use least-privilege credentials and isolated test environments.
- Do not allow a skill to bypass platform safeguards or override higher-priority instructions.
- Require explicit human approval for destructive operations, payments, account changes, data exports, or external messages.
- Review upstream source, license, and provenance before importing updates.

## Supported reporting

For a suspected vulnerability in this repository, contact the repository maintainer privately through the contact options on the GitHub profile. Include:
- affected path or commit;
- a concise impact description;
- safe reproduction details, avoiding live exploitation;
- any suggested mitigation.

Please do not publish credentials, personal data, or weaponizable exploit details in a public issue. This repository does not currently publish a formal response-time SLA.

## Scope and limitations

The archive is provided for research and development. Validation tools perform structural checks only; they are not malware scanners, sandboxing systems, or security certification.
