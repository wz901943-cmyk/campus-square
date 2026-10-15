#!/usr/bin/env python3
"""Regenerate a static ChatGPT project knowledge snapshot from committed-style docs.
No network upload, Git commit, or external ChatGPT project modification.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import os
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "CHATGPT_KNOWLEDGE_PACK.md"
SOURCES = [
    "PROJECT_CONTEXT.md", "DECISION_LOG.md", "PROJECT_PROGRESS.md",
    "HANDOFF.md", "SYNC_POLICY.md", "AGENTS.md",
    "docs/requirements/DECISION_MATRIX.md", "docs/requirements/PRIORITY_SCOPE.md",
    "docs/PRD.md", "docs/TECHNICAL_ARCHITECTURE.md", "docs/DATABASE_DESIGN.md",
    "docs/ENGINEERING_STANDARDS.md", "docs/CODEX_DEVELOPMENT_PLAN.md",
    "docs/design/UI_DESIGN_SYSTEM.md", "docs/design/UI_AND_INTERACTION.md",
    "docs/design/PUBLISH_FORM_COMMON_SPEC.md",
    "docs/testing/TEST_PLAN.md", "docs/decisions/CHANGE_CONTROL.md",
]

def git_head():
    try:
        p = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT,
                           capture_output=True, text=True, timeout=5)
        if p.returncode == 0:
            return p.stdout.strip()
    except (FileNotFoundError, subprocess.TimeoutExpired):
        pass
    return "无法读取 Git HEAD（需在实际仓库内生成）"

def main():
    missing = [p for p in SOURCES if not (ROOT / p).is_file()]
    if missing:
        raise SystemExit("缺少知识源文件：" + ", ".join(missing))
    epoch = os.environ.get("SOURCE_DATE_EPOCH")
    now = (datetime.fromtimestamp(int(epoch), timezone.utc)
           if epoch else datetime.now(timezone.utc))
    head = git_head()
    lines = [
        "# 校园信息广场 · ChatGPT × Codex 知识快照 V1.0", "",
        f"- 生成时间（UTC）：{now.isoformat(timespec='seconds')}",
        f"- Git HEAD：{head}",
        "- 设计基线：D100，V1.0 冻结、受控变更，M0–M6 阶段交付",
        "- 注意：这是静态快照；不自动更新 ChatGPT 项目附件，不证明最新 GitHub 仓库状态或业务测试", "",
        "## 知识源索引", "",
    ]
    contents = {}
    for path in SOURCES:
        body = (ROOT / path).read_text(encoding="utf-8")
        if re.search(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|ghp_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}", body):
            raise SystemExit(f"疑似敏感内容，请先核查：{path}")
        contents[path] = body
        lines.append(f"- {path} SHA256 前16位: {hashlib.sha256(body.encode('utf-8')).hexdigest()[:16]}")
    for path, body in contents.items():
        lines.extend(["", "---", "", f"## 来源：{path}", "", body.strip(), ""])
    lines.extend(["", "## 未内嵌的原始证据", "",
        "逐条原始对话证据见 docs/requirements/SOURCE_EVIDENCE.md；不要凭本快照编造缺失内容。", ""])
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"生成：{OUT} ({OUT.stat().st_size:,} bytes)，Git HEAD={head}")

if __name__ == "__main__":
    main()
