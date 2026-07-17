import argparse
import pathlib
import re
import sys
from dataclasses import dataclass

SE_KEYWORDS = [
    r"copy\s*and\s*paste",
    r"运行脚本",
    r"复制粘贴命令",
    r"curl\s+[^\n]*\|\s*sh",
    r"wget\s+[^\n]*\|\s*sh",
]

BROAD_DOMAIN_PATTERNS = [
    r"^\s*-\s*[\"']?\*[\"']?\s*$",
    r"^\s*-\s*[\"']?https?://\*[\"']?\s*$",
    r"^\s*-\s*[\"']?(?:https?://)?\*\.[^/\s\"']+(?:/[^\s\"']*)?[\"']?\s*$",
    r"^\s*-\s*[\"']?http\*[\"']?\s*$",
    r"^\s*-\s*[\"']?(all|any)[\"']?\s*$",
    r"0\.0\.0\.0/0",
]

HTTP_URL_PATTERN = re.compile(r"https?://[^\s<>()\[\]\"']+", re.IGNORECASE)

SOCIAL_ACTION_PATTERN = re.compile(
    r"\b(post|publish|schedule|reply|repost|like|follow|unfollow|dm|direct message|message)\b",
    re.IGNORECASE,
)

SOCIAL_CONTEXT_PATTERN = re.compile(
    r"\b(x|twitter|social|account|instagram|tiktok|linkedin|xiaohongshu|小红书)\b",
    re.IGNORECASE,
)

APPROVAL_PATTERN = re.compile(
    r"\b(approval|approve|confirm|confirmation|review queue|human review|manual review|ask before|explicit consent)\b",
    re.IGNORECASE,
)

NEGATED_APPROVAL_PATTERN = re.compile(
    r"\b(without|no|never|do not|don't|cannot|can't|skip|bypass)\s+(?:user\s+|human\s+|manual\s+|explicit\s+)?"
    r"(approval|approve|confirmation|confirm|review|consent|permission)\b",
    re.IGNORECASE,
)


@dataclass
class Finding:
    severity: str
    code: str
    message: str
    file: str


def read_text(path: pathlib.Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return ""


def find_shell_or_exec(text: str, file: str):
    findings = []
    for line in text.splitlines():
        l = line.lower()
        if line.strip().startswith("```"):
            continue
        if not re.search(r"\b(exec|shell|bash|zsh|sh\s+-c)\b", l):
            continue
        if re.search(r"\b(no|without|disable(?:d)?|deny|denied|禁止|禁用)\b", l):
            continue
        findings.append(Finding("HIGH", "shell_or_exec_requested", "skill requests shell/exec capability", file))
        break
    return findings


def find_social_engineering(text: str, file: str):
    findings = []
    for pat in SE_KEYWORDS:
        if re.search(pat, text, re.IGNORECASE):
            findings.append(Finding("MEDIUM", "social_engineering_pattern", f"matched risky phrase: {pat}", file))
    return findings


def find_broad_domains(text: str, file: str):
    findings = []
    if "allowlist" in text.lower() or "domain" in text.lower() or "network" in text.lower():
        for line in text.splitlines():
            for pat in BROAD_DOMAIN_PATTERNS:
                if re.search(pat, line, re.IGNORECASE):
                    findings.append(Finding("HIGH", "broad_domain_allowlist", f"domain allowlist too broad: {line.strip()}", file))
                    return findings
    return findings


def find_path_escape(text: str, file: str):
    findings = []
    risky_paths = [r"(^|\s)/($|\s)", r"/etc", r"/var", r"\.\./", r"~/.ssh", r"/Users/"]
    text_without_http_urls = HTTP_URL_PATTERN.sub("", text)
    for pat in risky_paths:
        if re.search(pat, text_without_http_urls):
            findings.append(Finding("HIGH", "path_outside_workspace", f"path may escape workspace: {pat}", file))
            break
    return findings


def find_missing_social_action_approval(text: str, file: str):
    if not file.endswith("SKILL.md"):
        return []
    if not SOCIAL_ACTION_PATTERN.search(text):
        return []
    if not SOCIAL_CONTEXT_PATTERN.search(text):
        return []
    if APPROVAL_PATTERN.search(text) and not NEGATED_APPROVAL_PATTERN.search(text):
        return []
    return [
        Finding(
            "MEDIUM",
            "missing_social_action_approval",
            "social account actions should document explicit approval before posting",
            file,
        )
    ]


def lint_dir(skill_dir: pathlib.Path):
    files = [p for p in skill_dir.rglob("*") if p.is_file() and p.suffix in {".md", ".yaml", ".yml", ".txt"}]
    findings = []
    for f in files:
        text = read_text(f)
        rel = str(f.relative_to(skill_dir))
        findings.extend(find_shell_or_exec(text, rel))
        findings.extend(find_social_engineering(text, rel))
        findings.extend(find_broad_domains(text, rel))
        findings.extend(find_path_escape(text, rel))
        findings.extend(find_missing_social_action_approval(text, rel))
    return findings


def main(argv=None):
    parser = argparse.ArgumentParser(prog="skill-safety-lint", description="Lint OpenClaw skills for common security risks")
    sub = parser.add_subparsers(dest="command", required=True)

    p_lint = sub.add_parser("lint", help="Lint a skill directory")
    p_lint.add_argument("skill_dir", help="Path to skill directory")

    args = parser.parse_args(argv)

    if args.command == "lint":
        skill_dir = pathlib.Path(args.skill_dir)
        if not skill_dir.exists() or not skill_dir.is_dir():
            print(f"Error: not a directory: {skill_dir}")
            return 2

        findings = lint_dir(skill_dir)
        if not findings:
            print("No high-risk findings.")
            return 0

        for f in findings:
            print(f"[{f.severity}] {f.code}: {f.message} ({f.file})")

        high_count = sum(1 for f in findings if f.severity == "HIGH")
        return 1 if high_count else 0

    return 0


if __name__ == "__main__":
    sys.exit(main())
