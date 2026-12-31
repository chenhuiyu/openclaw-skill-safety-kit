# openclaw-skill-safety-kit

> **Security-first templates + linter for OpenClaw skills**  
> Least privilege. Domain allowlists. No shell by default.

[![CI](https://github.com/chenhuiyu/openclaw-skill-safety-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/chenhuiyu/openclaw-skill-safety-kit/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](./LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-success)](./CONTRIBUTING.md)

Review the permissions a skill requests before you run it. The sample publisher gives you a concrete comparison. Which destinations does publishing require? Would the same task need a shell?

| Finding | Review question |
| --- | --- |
| Broad network access | Which exact destination handles the request? |
| Shell access | Can the existing tool interface perform this step? |
| No high-risk findings | Which runtime behavior still needs manual review? |

A clean scan means the configured static checks found no matching high-risk pattern. It cannot establish what a skill will do at runtime.

## ✨ Why this is different

- **Secure-by-default templates** (not just a checklist)
- **Actionable lint rules** for high-frequency skill risks
- **Contributor-ready structure** with tests + CI + docs

> This project does **not guarantee security**. It provides best-effort guardrails to reduce risk early.

---

## ⚡ Quickstart (under 5 minutes)

```bash
git clone https://github.com/chenhuiyu/openclaw-skill-safety-kit.git
cd openclaw-skill-safety-kit
python3 -m linter.main lint examples/safe-xhs-publisher
```

Expected:

```text
No high-risk findings.
```

---

## Verify the scanner locally

| Check | Command | What to look for |
| --- | --- | --- |
| Expected findings | `python3 -m linter.main lint linter/testdata/bad` | Review the reported rule and file for each fixture |
| Regression suite | `python3 -m unittest discover -s linter/tests -p 'test_*.py' -v` | All assertions pass |
| Your own skill | `python3 -m linter.main lint path/to/skill` | Review permissions and external destinations manually as well |

## 🧠 Why

OpenClaw skills are powerful—but risks often come from everyday mistakes:

- broad permissions,
- wildcard network access,
- shell/exec enabled “just in case”,
- social-engineering style instructions like blind copy-paste commands.

This toolkit helps teams set a **clear baseline** for safer skill development and review.

---

## 📦 What you get

- `templates/SKILL.md.safe.template` — safer starter skill
- `templates/policy.yaml` — least-privilege policy example
- `linter/main.py` — minimal runnable linter
- `linter/testdata/{good,bad,edge}` — test fixtures
- `.github/workflows/ci.yml` — lint + unit tests on push/PR
- `docs/` — threat model + best practices
- `examples/safe-xhs-publisher/` — realistic constrained example

---

## 🎬 Demo

```bash
python3 -m linter.main lint linter/testdata/bad
```

Example finding:

```text
[HIGH] shell_or_exec_requested: skill requests shell/exec capability
```

Screenshot placeholder: `docs/demo-screenshot-placeholder.png`.

---

## 🛠 Install

No third-party dependencies required for the minimal version.

```bash
python3 -m linter.main lint <skill_dir>
```

---

## 📘 Usage

### 1) Start a new safe skill
Copy files from `templates/`, then narrow domains/paths to your exact workflow.

### 2) Gate incoming PRs
Run linter in CI and require review for HIGH findings.

### 3) Harden existing skill repos
Batch-scan and fix high-risk policies progressively.

---

## ❓ FAQ

**Does this guarantee security?**  
No. It reduces common risks and improves review consistency.

**Can trusted skills use shell?**  
Yes, but explicitly scope and document why.

**Can I use this in private repos?**  
Yes, MIT licensed.

---

## 🤝 Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md). PRs and issue reports are welcome.

## 🔐 Security

Please report vulnerabilities via [SECURITY.md](./SECURITY.md).

## 📄 License

MIT — see [LICENSE](./LICENSE).

---

## 中文版

如果你更习惯中文，请看：**[README.zh-CN.md](./README.zh-CN.md)**。

---

[Project map · 项目地图](https://github.com/chenhuiyu/chenhuiyu.github.io#项目地图--project-map) · [Build an agent](https://github.com/chenhuiyu/agent-engineering-from-scratch) · [Release checks](https://github.com/chenhuiyu/shipcheck)
