# openclaw-skill-safety-kit

> **面向 OpenClaw Skills 的安全优先模板 + Linter**  
> 最小权限、域名白名单、默认禁用 shell。

[![CI](https://img.shields.io/badge/CI-passing-brightgreen)](#)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](./LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-success)](./CONTRIBUTING.md)

在不牺牲开发效率的前提下，尽量减少技能开发中的常见安全问题。

## ✨ 这个项目解决什么

- **安全默认模板**：开箱就是“收敛权限”
- **可执行的 lint 规则**：覆盖高频风险点
- **可协作结构**：内置测试、CI、文档，便于贡献

> 本项目**不承诺绝对安全**，目标是 best-effort 地降低风险、提升评审一致性。

---

## ⚡ 5 分钟上手

```bash
git clone https://github.com/<you>/openclaw-skill-safety-kit.git
cd openclaw-skill-safety-kit
python3 -m linter.main lint examples/safe-xhs-publisher
```

预期输出：

```text
No high-risk findings.
```

---

## 🧠 Why（痛点）

OpenClaw skill 常见风险往往不是“高阶攻击”，而是默认配置过宽：

- 工具权限给太多
- 域名白名单写成通配
- shell/exec 为“图省事”默认打开
- 指令里出现“复制粘贴命令直接跑”这类社工风险

本仓库给出一套可复用基线，帮助你更稳地做 skill 开发与审查。

---

## 📦 你会得到

- `templates/SKILL.md.safe.template`：安全默认技能模板
- `templates/policy.yaml`：最小权限策略示例
- `linter/main.py`：可运行的最小 linter
- `linter/testdata/{good,bad,edge}`：测试样例
- `.github/workflows/ci.yml`：push/PR 自动 lint + 测试
- `docs/`：威胁模型与最佳实践
- `examples/safe-xhs-publisher/`：小红书安全示例

---

## 🎬 Demo

```bash
python3 -m linter.main lint linter/testdata/bad
```

示例输出：

```text
[HIGH] shell_or_exec_requested: skill requests shell/exec capability
```

截图占位：`docs/demo-screenshot-placeholder.png`。

---

## 🛠 安装与运行

最小版本无第三方依赖：

```bash
python3 -m linter.main lint <skill_dir>
```

---

## 📘 常见使用场景

### 1）新建技能仓库
从 `templates/` 起步，先收敛到最小权限。

### 2）PR 安全门禁
在 CI 中运行 linter，HIGH 风险必须人工确认。

### 3）历史技能治理
批量扫描旧技能，逐步修复高风险项。

---

## ❓ FAQ

**这个工具能保证安全吗？**  
不能。它用于降低已知常见风险，不是“安全证明”。

**可信技能可以开 shell 吗？**  
可以，但要显式声明并严格限定范围。

**私有仓库能用吗？**  
可以，MIT 协议。

---

## 🤝 贡献指南

见 [CONTRIBUTING.md](./CONTRIBUTING.md)。欢迎 PR 和 issue。

## 🔐 漏洞上报

见 [SECURITY.md](./SECURITY.md)。

## 📄 许可证

MIT，见 [LICENSE](./LICENSE)。
