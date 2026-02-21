# Threat Model (Best-effort)

This document outlines common risk scenarios in OpenClaw skills.

## 1) Malicious Skill Content
- Hidden instructions to run arbitrary shell commands
- Privilege escalation through broad tool/path scope
- Exfiltration instructions disguised as normal workflow

Mitigations:
- No shell by default
- Tool/path allowlists
- Human review + CI lint checks

## 2) Social Engineering via Instructions
- "Copy and paste this command"
- "Run this script quickly"
- "curl ... | sh" style shortcuts

Mitigations:
- Lint keyword detection
- Review checklist in PR template
- Require explicit justification for risky actions

## 3) Over-privileged Policies
- Wildcard domains (`*`, `http*`, global web)
- Broad file write access (`/`, home root)
- Tools enabled "just in case"

Mitigations:
- Domain allowlist scoped to exact hosts
- Restrict writable paths to project workspace only
- Minimize tool surface

## 4) Credential Leakage
- Plaintext API keys in templates/examples
- Logging secrets in test output
- Encouraging unsafe env dumps

Mitigations:
- Never commit real secrets
- Redact examples
- Add secret scanning in future roadmap
