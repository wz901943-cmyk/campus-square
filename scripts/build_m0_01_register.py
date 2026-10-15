#!/usr/bin/env python3
"""M0-01 only: inventory pinned Git bytes and read-only local source artifacts.

Does not edit source files, historical evidence, product decisions or Word files.
Run from this repository: python scripts/build_m0_01_register.py --source-root PATH
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/reviews/M0-01"
EVIDENCE = OUT / "evidence"


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def git(*args: str) -> bytes:
    return subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True).stdout


def at(commit: str, path: str) -> bytes:
    return git("show", f"{commit}:{path}")


def paths(commit: str) -> list[str]:
    return sorted(git("ls-tree", "-r", "--name-only", "-z", commit).decode("utf-8").rstrip("\0").split("\0"))


def dump(name: str, value: object) -> None:
    (EVIDENCE / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def map_source(path: str) -> str:
    if path == "manifest_sha256.txt":
        return "docs/archive/latest_local_source_manifest_sha256.txt"
    if path.startswith("repository/"):
        return path.removeprefix("repository/")
    if path.startswith("word/"):
        return "docs/original_word/" + path.removeprefix("word/")
    raise ValueError(f"Unmapped source path: {path}")


def source_type(path: str) -> str:
    if path.endswith(".docx"):
        return "word_archive"
    if "SOURCE_EVIDENCE" in path:
        return "original_message_evidence"
    if "DECISION_MATRIX" in path or "DECISION_LOG" in path:
        return "decision_register"
    if "/reviews/M0-00/" in path or "/archive/" in path or "/sync/" in path:
        return "historical_review_or_import_evidence"
    if path == "CHATGPT_KNOWLEDGE_PACK.md":
        return "generated_knowledge_snapshot"
    if "/design/" in path:
        return "design_document"
    if path.startswith("scripts/"):
        return "knowledge_maintenance_script"
    if path.startswith(".github/") or path.startswith("prompts/"):
        return "engineering_template"
    return "active_document_or_engineering_policy"


def approval_status(path: str) -> str:
    if path.endswith("UI_DESIGN_SYSTEM.md"):
        return "visual_direction_confirmed; detailed_spec_draft_not_final_approved"
    if path.endswith("PUBLISH_FORM_COMMON_SPEC.md"):
        return "design_draft_not_approved"
    if "/reviews/M0-00/" in path:
        return "historical_content_preserved; later_material_acceptance_in_approval_record"
    return "source_or_merged_document_record; product_approval_only_per_D_and_explicit_user_record"


def manifest_entries(raw: bytes) -> list[tuple[str, str]]:
    return [(line[:64], line[66:].strip()) for line in raw.decode("utf-8-sig").splitlines() if line.strip()]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", type=Path, required=True)
    args = parser.parse_args()
    source_root = args.source_root.resolve(strict=True)
    context = json.loads((EVIDENCE / "baseline_context.json").read_text("utf-8"))
    base, imported = context["baseline_commit"], context["import_commit"]
    old = json.loads(at(base, "docs/sync/evidence/pr3_source_comparison.json"))
    old_by_source = {item["source_path"]: item for item in old["files"]}
    originals = sorted(p.relative_to(source_root).as_posix() for p in source_root.rglob("*") if p.is_file())
    if set(originals) != set(old_by_source):
        raise SystemExit("Actual source inventory differs from the historical comparison; investigate before registration.")
    base_paths = paths(base)
    sources, comparison = [], []
    by_target = {map_source(p): p for p in originals}
    for index, path in enumerate(originals, 1):
        target = map_source(path)
        raw = (source_root / path).read_bytes()
        import_raw, base_raw = at(imported, target), at(base, target)
        reference = old_by_source[path]
        if sha(raw) != reference["original_sha256"] or import_raw != raw:
            raise SystemExit(f"Unexpected source/import bytes: {path}; original or historical import must not be repaired silently.")
        if (base_raw != raw) != (target in old["intentionally_different_active_files"]):
            raise SystemExit(f"Unexpected baseline/source divergence: {target}")
        comparison.append({
            "source_path": path, "repository_path": target,
            "original_sha256": sha(raw), "historical_original_sha256": reference["original_sha256"],
            "original_matches_historical": sha(raw) == reference["original_sha256"],
            "import_sha256": sha(import_raw), "import_git_blob": blob_sha(import_raw),
            "import_equals_original": import_raw == raw,
            "baseline_sha256": sha(base_raw), "baseline_git_blob": blob_sha(base_raw),
            "baseline_equals_original": base_raw == raw,
            "intentional_difference": target in old["intentionally_different_active_files"],
            "evidence": "docs/sync/PR3_MANAGEMENT_INTEGRATION.md",
        })
        for layer, data, commit in [("original", raw, None), ("first_git_import", import_raw, imported)]:
            sources.append({
                "source_id": f"SRC-{index:03d}-{'O' if layer == 'original' else 'I'}",
                "path": path if layer == "original" else target,
                "source_path": str(source_root / path), "source_type": source_type(target),
                "layer": layer, "version": "V1.0 source package / M0-00 review dated 2026-10-15 where applicable",
                "git_commit": commit, "git_blob": blob_sha(data) if commit else None,
                "sha256": sha(data), "baseline_status": "preserved_original" if not commit else "first_import_preserved",
                "approval_status": approval_status(target),
                "conflict_status": "active_management_divergence_registered" if data != base_raw else "no_byte_divergence_at_baseline",
                "evidence": ["docs/sync/evidence/pr3_source_comparison.json", "docs/reviews/M0-01/evidence/approval_record.json"],
                "notes": "Raw file byte SHA-256. A local original has no Git blob; import and main are separate records.",
            })
    for index, path in enumerate(base_paths, 1):
        raw = at(base, path)
        sources.append({
            "source_id": f"SRC-MAIN-{index:03d}", "path": path,
            "source_path": str(source_root / by_target[path]) if path in by_target else None,
            "source_type": source_type(path), "layer": "main_baseline",
            "version": "V1.0 / pinned main before M0-01; individual document status retained",
            "git_commit": base, "git_blob": blob_sha(raw), "sha256": sha(raw),
            "baseline_status": "pinned_main_input", "approval_status": approval_status(path),
            "conflict_status": "known_source_divergence" if path in old["intentionally_different_active_files"] else "see_conflict_register_for_semantics",
            "evidence": ["docs/reviews/M0-01/evidence/baseline_context.json", "docs/reviews/M0-01/CONFLICT_REGISTER.md"],
            "notes": "Snapshot is derived; raw messages are embedded historical evidence, not a claim that remote HTML remains accessible." if path == "CHATGPT_KNOWLEDGE_PACK.md" else "Baseline bytes, not a future final working-tree or commit hash.",
        })
    source_summary = {
        "actual_source_file_count": len(originals), "historical_comparison_count": len(old["files"]),
        "originals_matching_historical_hash": sum(x["original_matches_historical"] for x in comparison),
        "exact_first_imports": sum(x["import_equals_original"] for x in comparison),
        "baseline_equal_source": sum(x["baseline_equals_original"] for x in comparison),
        "baseline_different_source": [x["repository_path"] for x in comparison if not x["baseline_equals_original"]],
        "pinned_main_tracked_files": len(base_paths),
    }
    dump("baseline_sources.json", {"schema_version": "1.0", "baseline_commit": base, "hash_algorithm": "SHA-256 of raw file bytes (no decoding or newline normalization)", "git_blob_algorithm": "Git blob SHA-1 including blob header; local original has null Git fields", "summary": source_summary, "sources": sources})
    dump("source_comparison.json", {"schema_version": "1.0", "baseline_commit": base, "import_commit": imported, "summary": source_summary, "files": comparison})
    historical = {"schema_version": "1.0", "baseline_commit": base, "entries": [], "m0_00_files": []}
    input_manifest = "docs/archive/original_upload_manifest_sha256.txt"
    for expected, source in manifest_entries(at(base, input_manifest)):
        target = map_source(source)
        snapshot_target = {"CHANGELOG.md": "docs/reviews/M0-00/evidence/input_CHANGELOG.md", "PROJECT_PROGRESS.md": "docs/reviews/M0-00/evidence/input_PROJECT_PROGRESS.md"}.get(target)
        input_bytes = at(base, snapshot_target) if snapshot_target else (source_root / source).read_bytes()
        historical["entries"].append({"manifest": input_manifest, "original_path": source, "mapped_path": target, "expected_sha256": expected, "input_evidence_path": snapshot_target or str(source_root / source), "input_evidence_layer": "m0_00_input_snapshot" if snapshot_target else "local_original", "input_evidence_matches": sha(input_bytes) == expected, "import_matches": sha(at(imported, target)) == expected, "baseline_matches": sha(at(base, target)) == expected, "known_difference_reason": "Later M0-00 review and/or authorized PR #3 management update; original input bytes retained separately" if sha(at(base, target)) != expected else None})
    output_manifest = "docs/reviews/M0-00/evidence/output_manifest_sha256.txt"
    for expected, target in manifest_entries(at(base, output_manifest)):
        historical["entries"].append({"manifest": output_manifest, "original_path": target, "mapped_path": target, "expected_sha256": expected, "input_evidence_path": None, "input_evidence_matches": None, "import_matches": sha(at(imported, target)) == expected, "baseline_matches": sha(at(base, target)) == expected, "known_difference_reason": "Authorized PR #3 active management integration" if sha(at(base, target)) != expected else None})
    for path in base_paths:
        if path.startswith("docs/reviews/M0-00/"):
            historical["m0_00_files"].append({"path": path, "import_sha256": sha(at(imported, path)), "baseline_sha256": sha(at(base, path)), "unchanged": at(imported, path) == at(base, path)})
    dump("historical_integrity.json", historical)
    md_names = ["PRD", "TECHNICAL_ARCHITECTURE", "DATABASE_DESIGN", "ENGINEERING_STANDARDS", "CODEX_DEVELOPMENT_PLAN"]
    pairs = []
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    words = sorted(p for p in base_paths if p.endswith(".docx"))
    for word, name in zip(words, md_names, strict=True):
        md = f"docs/{name}.md"
        with zipfile.ZipFile(io.BytesIO(at(base, word))) as archive:
            bad_member = archive.testzip()
            tree = ET.fromstring(archive.read("word/document.xml"))
            paragraphs = ["".join(t.text or "" for t in p.findall(".//w:t", ns)) for p in tree.findall(".//w:p", ns)]
            media = sorted(p for p in archive.namelist() if p.startswith("word/media/") and not p.endswith("/"))
        text = "\n".join(paragraphs)
        md_text = at(base, md).decode("utf-8-sig")
        pairs.append({"word_path": word, "word_sha256": sha(at(base, word)), "markdown_path": md, "markdown_sha256": sha(at(base, md)), "git_commit": base, "word_heading_excerpt": paragraphs[:4], "markdown_heading_excerpt": md_text.splitlines()[:4], "word_paragraph_count": len(paragraphs), "extracted_word_text_sha256": sha(text.encode("utf-8")), "extracted_text_hash_convention": "UTF-8 of XML w:p paragraphs, concatenated w:t text, joined by LF; distinct from raw DOCX bytes", "embedded_media": media, "zip_crc_bad_member": bad_member, "semantic_equivalence": "not_established", "layout_review": "not_run_existing_archives_unmodified", "notes": "Same V1.0 document family, different representations; no blanket semantic or layout equality is inferred."})
    image_suffixes = {".png", ".jpg", ".jpeg", ".svg", ".webp", ".fig", ".gif", ".avif"}
    ui_files = [p for p in base_paths if Path(p).suffix.lower() in image_suffixes]
    source_images = [p for p in originals if Path(p).suffix.lower() in image_suffixes]
    dump("word_markdown_mapping.json", {"schema_version": "1.0", "baseline_commit": base, "pairs": pairs, "ui_asset_inventory": {"tracked_reference_images": ui_files, "original_source_images": source_images, "word_embedded_media_count": sum(len(p["embedded_media"]) for p in pairs), "ui_word_counterpart": None, "reference_image_provenance": "not_provided_in_checked_files", "reference_image_approval_and_license": "not_verifiable_from_available_assets", "followup_task": "M0-03"}})
    table = ["| source_id | main 路径 | 原始来源路径（包内） | 类型 | main 原始字节 SHA-256 |", "| --- | --- | --- | --- | --- |"]
    for row in sources:
        if row["layer"] == "main_baseline":
            table.append(f"| {row['source_id']} | `{row['path']}` | `{by_target.get(row['path'], '无34份包内对应；保留Git历史来源')}` | {row['source_type']} | `{row['sha256']}` |")
    doc = f"""# M0-01 V1.0 来源与版本登记

本登记固定于 main `{base}`，从该提交建立 `docs/m0-01-baseline-trace`。M0-00 材料的后来人工验收及 M0-01 授权见[批准记录](evidence/approval_record.json)；这不改变原审查文本，不批准候选产品方案。M0-01 自身人工验收仍为 `not_reviewed`。

## 登记层次与口径

机器可读的[逐文件登记](evidence/baseline_sources.json)逐条包含 `source_id / path / source_path / source_type / version / git_commit / git_blob / sha256 / baseline_status / approval_status / conflict_status / evidence / notes`，另用 `layer` 区分原始本地资料、首次Git导入、main活动基准。同一文件三个版本分别登记；本地原件没有Git提交或blob，不填造。main完整输入共 {len(base_paths)} 文件；本轮新增登记与活动更新由[验证报告](VALIDATION_REPORT.md)和真实PR diff交付，避免自引用哈希。

- `sha256` 一律为原始字节SHA-256；Git blob是含Git对象头的SHA-1。知识包脚本的源索引是Python文本读取后统一换行的UTF-8哈希，两者不能互换。
- [实际比较](evidence/source_comparison.json)：实际来源 {len(originals)} 份、匹配历史原件哈希 {source_summary['originals_matching_historical_hash']} 份、首次导入逐字节一致 {source_summary['exact_first_imports']} 份；main基准与来源相同 {source_summary['baseline_equal_source']} 份，存在差异 {len(source_summary['baseline_different_source'])} 份。以上均由读取字节重新计算；检查器对照历史预期，不能直接把旧数量当新结果。
- main的有意差异为 {', '.join('`' + p + '`' for p in source_summary['baseline_different_source'])}，依据[PR #3整合登记](../../sync/PR3_MANAGEMENT_INTEGRATION.md)。本轮又更新活动管理文件，其当前字节哈希和理由由验证证据单独记录，不能冒称仍只有旧四项变更。
- 首次原样导入提交 `{imported}`；PR #3整合提交 `feb70a715e8e96cc6c8d00cc8760306b0fde5a5c`；当前任务基准为合并提交，均为不同时间层。

## 历史清单

[历史完整性证据](evidence/historical_integrity.json)逐项保留原24项输入清单与9项输出清单的原哈希、映射、匹配结果。24项在审查输入副本上核对；两份活动进度/日志后来已更新，不强求其当前版本匹配旧输入。9项输出按原导入提交核对；main中进度/日志两项与旧输出不同，其余七项保持匹配。M0-00目录八个历史文件均与首次导入比较，原三份报告、五份证据、旧manifest不改写。批准发生于后来的外部评论，保存在新证据中。

## Word、Markdown、UI与知识快照

[五对格式映射与实测](evidence/word_markdown_mapping.json)记录五份Word和对应Markdown的原始字节哈希、标题/版本、XML段落抽取哈希及内嵌媒体清单。五份Word分别对应PRD、技术架构、数据库、工程规范和分阶段计划。两种格式不能逐字节比较；本任务不宣称全文语义等同或版式核验通过，不修改或重渲染既有Word。需要实质同步时先列范围/影响并按后续授权另存版本。

实查Git参考图片 {len(ui_files)} 份、本地原始包图片 {len(source_images)} 份，五份Word内嵌媒体总数 {sum(len(p['embedded_media']) for p in pairs)}。UI规范与发布表单是单独Markdown初稿，无五份Word中的完整对应；原图、版本、确认和许可缺口继续交M0-03，不伪造图片。奶油手绘风、七类和五栏等原决定保持，具体缺口见[冲突登记](CONFLICT_REGISTER.md)。

旧静态知识包的生成基准及18项文本源索引可从Git基准读回；本轮按[同步政策](../../../SYNC_POLICY.md)用原脚本刷新并核对18项正文和文本哈希。新包的HEAD仅为生成时检出基准，最终提交另由Git/PR确认；不自动上传或替换ChatGPT附件。逐条D和消息ID的映射由[需求追踪](REQUIREMENT_TRACEABILITY.md)登记；原始消息文档是已归档证据，不承诺外部分享HTML仍可访问。

## main逐文件索引

完整的原件路径、首次导入blob、所有层次哈希和批准/冲突状态以同目录JSON为准，以下列main基准的全部路径和原始字节哈希。

{chr(10).join(table)}

## 重复生成与维护

在已授权工作区运行 `python scripts/build_m0_01_register.py --source-root <原始资料包路径>`，仅写M0-01派生登记；脚本要求实物清单与历史来源映射一致，异常即停止。再执行 `python scripts/check_m0_01.py --source-root <原始资料包路径>` 验证登记、保护边界和链接。新增原始来源需新的版本登记与批准，不能通过改旧清单令检查通过。基准输入与后来工作树严格区分，后续任务不得把本登记的哈希当永久活动文件哈希。
"""
    (OUT / "BASELINE_SOURCE_REGISTER.md").write_text(doc, encoding="utf-8", newline="\n")
    print(json.dumps({"status": "generated", **source_summary, "word_pairs": len(pairs)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
