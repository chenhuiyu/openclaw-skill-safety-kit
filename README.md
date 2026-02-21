# openclaw-skill-safety-kit

Security-first templates + linter for OpenClaw skills (min-permission, domain allowlist, no shell by default).

**Why people use this**
- 🔒 Safer defaults for new skills (least privilege first)
- ⚡ 5-minute quickstart for teams and solo builders
- 🤝 Contribution-ready structure (tests + CI + docs)

## Quickstart (<= 5 minutes)

```bash
git clone https://github.com/<you>/openclaw-skill-safety-kit.git
cd openclaw-skill-safety-kit
python3 -m linter.main lint examples/safe-xhs-publisher
```

Expected output:

```text
No high-risk findings.
```

> 中文提示：本项目不“保证安全”，但可在技能开发早期显著降低常见风险。

---

## Why

OpenClaw skills can become risky when permissions are broad, shell execution is enabled by default, or instructions include social-engineering patterns (for example, blind copy-paste of scripts). Most incidents are not “advanced attacks”; they come from unsafe defaults and unclear review standards.

This kit aims to **reduce risk** with practical guardrails:
- secure templates,
- a lightweight linter,
- and contribution-friendly docs/CI.

## What you get

- **Templates**: `templates/SKILL.md.safe.template`, `templates/policy.yaml`
- **Linter**: checks for shell/exec requests, social-engineering keywords, broad domain allowlists, and path escapes
- **Examples**: safe sample skill for Xiaohongshu publisher flow
- **CI**: lint + unit tests on push/PR

## Demo

```bash
python3 -m linter.main lint linter/testdata/bad
```

Example finding:

```text
[HIGH] shell_or_exec_requested: skill requests shell/exec capability
```

Screenshot placeholder: `docs/demo-screenshot-placeholder.png` (add screenshot after first release).

## Install

No dependency install required for the minimal linter.

```bash
python3 -m linter.main lint <skill_dir>
```

## Usage

### 1) Bootstrap a new safe skill
Copy from `templates/` and start with deny-by-default policy.

### 2) Review incoming community skill PRs
Run linter in CI and block merges on HIGH findings.

### 3) Harden existing internal skill catalog
Batch-run linter over all skills and fix risky policies progressively.

## FAQ

**Does this guarantee security?**
No. It provides best-effort checks and safer defaults to reduce risk.

**Can I allow shell for trusted skills?**
Yes, but do it explicitly and scope paths/domains tightly.

**Do I need external services?**
No, the minimal linter runs locally with Python 3.

## Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md). Issues and PRs are welcome.

## License

MIT — see [LICENSE](./LICENSE).

## Security

Please report vulnerabilities via [SECURITY.md](./SECURITY.md).
