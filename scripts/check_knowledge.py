#!/usr/bin/env python3
"""Structural checks only; not implementation tests or release approval."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
required = [
    "AGENTS.md", "README.md", "PROJECT_CONTEXT.md", "DECISION_LOG.md",
    "PROJECT_PROGRESS.md", "HANDOFF.md", "CHATGPT_PROJECT_INSTRUCTIONS.md",
    "CHATGPT_KNOWLEDGE_PACK.md", "SYNC_POLICY.md",
    "docs/PRD.md", "docs/requirements/DECISION_MATRIX.md",
    "docs/requirements/SOURCE_EVIDENCE.md", "docs/design/UI_DESIGN_SYSTEM.md",
    "scripts/build_chatgpt_pack.py",
]
missing = [x for x in required if not (ROOT/x).is_file()]
if missing:
    raise SystemExit("缺失文件: " + ", ".join(missing))
ctx = (ROOT/"PROJECT_CONTEXT.md").read_text("utf-8")
for x in ("校园跑腿","闲置交易","拼车出行","代购拼单","搭子组队","其他求助","校园生活","第100项","M0–M6","失物招领"):
    if x not in ctx:
        raise SystemExit(f"缺失冻结基线字段：{x}")
word = sorted((ROOT/"docs/original_word").glob("*.docx"))
if len(word) != 5:
    raise SystemExit(f"Word 数量非5：{len(word)}")
pack = (ROOT/"CHATGPT_KNOWLEDGE_PACK.md").read_text("utf-8")
if "Git HEAD" not in pack or "静态快照" not in pack:
    raise SystemExit("知识快照缺乏版本/局限说明")
print("知识文件结构通过；未检查功能代码、测试或上线资格。")
