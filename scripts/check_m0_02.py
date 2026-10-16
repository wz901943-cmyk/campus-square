#!/usr/bin/env python3
"""Validate M0-02 document evidence; does not approve scope or run business tests.

Historical M0-01 checks are imported unchanged. Their source/history/Word and
100-D checks remain pinned to the historical baseline. This task's allowlist is
separately checked against main at M0-02 start. Only derived --output and optional
legacy/negative-probe evidence under M0-02 are written; originals stay read only.
"""
from __future__ import annotations

import argparse
from collections import Counter
from copy import deepcopy
from datetime import datetime, timezone
from functools import lru_cache
import json
from pathlib import Path
import platform
import re
import subprocess
import sys

import check_m0_01 as old

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = Path("docs/reviews/M0-02/evidence")
BASELINE = "9d58836f5fc08e9040b6cb9fa86cccec72de55bc"
START_HEAD = "a7c69f9cc56c6b6442c4fd31b584a5ed43a22c4d"
APPROVAL_HEAD = "06775ecc02c9fd3b8a26d3b8e6f1b9daa8eb52df"
BRANCH = "docs/m0-02-v1-scope-closure"
ACTIVE_FILES = {"PROJECT_PROGRESS.md", "HANDOFF.md", "CHANGELOG.md", "CHATGPT_KNOWLEDGE_PACK.md"}
APPEND_ONLY_APPROVAL_FILES = {"docs/PRD.md", "docs/requirements/PRIORITY_SCOPE.md", "DECISION_LOG.md",
                              "docs/decisions/CHANGE_CONTROL.md"}
APPROVAL_RECORD = (EVIDENCE / "scope_approval_record.json").as_posix()
SCOPE_DECISIONS = (EVIDENCE / "scope_decisions.json").as_posix()
MUTABLE_OLD_EVIDENCE = {(EVIDENCE / "subrequirements.json").as_posix(), (EVIDENCE / "task_record.json").as_posix()}
PENDING = {
    "REQ-D014-02", "REQ-D014-03", "REQ-D014-04", "REQ-D014-05", "REQ-D014-07",
    "REQ-D017-05", "REQ-D024-01", "REQ-D024-02", "REQ-D024-03", "REQ-D024-04",
    "REQ-D024-06", "REQ-D024-07", "REQ-D035-01", "REQ-D058-02",
}
PARENT_COUNTS = {"D011": 1, "D014": 7, "D017": 6, "D020": 3, "D024": 8,
                 "D035": 1, "D045": 2, "D058": 4, "D059": 1, "D098": 1, "D100": 1}
SC_IDS = {f"SC-{n:02d}" for n in range(1, 7)}


def now():
    return datetime.now(timezone.utc).isoformat()


def allowed(path):
    return path in ACTIVE_FILES | APPEND_ONLY_APPROVAL_FILES or path == "scripts/check_m0_02.py" or path.startswith("docs/reviews/M0-02/")


def check_scope(root, base):
    errors, protected, changes, deleted = [], [], [], []
    names = old.repository_files(root)
    for path, obj in base.items():
        local = root / path
        if not local.is_file():
            deleted.append(path)
            errors.append("baseline file deleted: " + path)
            continue
        raw = local.read_bytes()
        if raw != obj["raw"]:
            changes.append(path)
            old.need(allowed(path), "change outside M0-02 allowlist: " + path, errors)
        if not allowed(path):
            protected.append({"path": path, "baseline_git_blob": obj["blob"],
                              "baseline_sha256": old.sha(obj["raw"]), "current_sha256": old.sha(raw),
                              "unchanged": raw == obj["raw"]})
    added = sorted(set(names) - set(base))
    for path in added:
        old.need(allowed(path), "new file outside M0-02 allowlist: " + path, errors)
    approval_base = old.git_tree(root, APPROVAL_HEAD)
    approval_protection = []
    for path, obj in approval_base.items():
        old.need((root / path).is_file(), "approval continuation file deleted: " + path, errors)
        if path.startswith(EVIDENCE.as_posix() + "/") and path not in MUTABLE_OLD_EVIDENCE:
            current = (root / path).read_bytes() if (root / path).is_file() else None
            unchanged = current == obj["raw"]
            old.need(unchanged, "pre-approval historical evidence altered/deleted: " + path, errors)
            approval_protection.append({"path": path, "sha256": old.sha(obj["raw"]), "unchanged": unchanged})
    append_preservation = []
    for path in sorted(APPEND_ONLY_APPROVAL_FILES):
        previous = approval_base[path]["raw"]
        current = (root / path).read_bytes() if (root / path).is_file() else b""
        unchanged_prefix = current.startswith(previous)
        old.need(unchanged_prefix, "approved layer must preserve every prior byte as a prefix: " + path, errors)
        old.need(len(current) > len(previous), "approved scope layer absent: " + path, errors)
        append_preservation.append({"path": path, "prior_sha256": old.sha(previous),
                                    "prior_byte_count": len(previous), "prior_prefix_unchanged": unchanged_prefix,
                                    "appended_byte_count": len(current) - len(previous)})
    branch = old.git(root, "branch", "--show-current").stdout.decode().strip()
    head = old.git(root, "rev-parse", "HEAD").stdout.decode().strip()
    old.need(branch == BRANCH, "unexpected execution branch", errors)
    old.need(old.git(root, "merge-base", "--is-ancestor", BASELINE, "HEAD", check=False).returncode == 0,
             "M0-02 main baseline is not HEAD ancestor", errors)
    commands = []
    for extra in ([], ["--cached"], [BASELINE]):
        argv = ["git", "-c", "core.whitespace=blank-at-eol,space-before-tab,cr-at-eol", "diff", "--check", *extra]
        begin = now()
        proc = subprocess.run(argv, cwd=root, capture_output=True)
        commands.append({"command": argv, "cwd": str(root), "started_at_utc": begin, "finished_at_utc": now(),
                         "expected": "exit 0; no whitespace errors under the existing CRLF convention",
                         "exit_code": proc.returncode, "stdout": proc.stdout.decode("utf-8", "replace"),
                         "stderr": proc.stderr.decode("utf-8", "replace")})
        old.need(proc.returncode == 0, "Git whitespace check failed: " + (" ".join(extra) or "worktree"), errors)
    return old.result(errors, branch=branch, checked_out_head=head, baseline_commit=BASELINE,
                      baseline_files_checked=len(base), changed_existing_files=sorted(changes), added_files=added,
                      deleted_files=deleted, protected_files=protected, whitespace_commands=commands,
                      approval_continuation_head=APPROVAL_HEAD, preapproval_evidence=approval_protection,
                      append_only_approved_layers=append_preservation)


def source_records(root):
    trace = old.read_json(root, old.EVIDENCE / "requirement_traceability.json")
    return {r["decision_id"]: r for r in trace["decisions"]}


def table_rows(root, column_count=7):
    rows = []
    for line in old.lines(root, "docs/reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md"):
        if line.startswith("| REQ-"):
            cells = [c.strip() for c in line.split("|")[1:-1]]
            if len(cells) == column_count:
                rows.append(cells)
    return rows


@lru_cache(maxsize=1)
def initial_priorities(root):
    raw = old.git(root, "show", START_HEAD + ":" + (EVIDENCE / "subrequirements.json").as_posix()).stdout
    return {r["id"]: r["proposed_priority"] for r in json.loads(raw)["requirements"]}


def check_requirements(root, data=None, check_table=True):
    errors, verified = [], []
    data = data if data is not None else old.read_json(root, EVIDENCE / "subrequirements.json")
    records = data.get("requirements", [])
    ids = [r.get("id") for r in records]
    expected_ids = {f"REQ-{parent}-{n:02d}" for parent, count in PARENT_COUNTS.items() for n in range(1, count + 1)}
    old.need(len(records) == len(set(ids)) == 35 and set(ids) == expected_ids,
             "subREQ: exact 35 stable unique IDs required", errors)
    old.need(Counter(r.get("parent_d") for r in records) == PARENT_COUNTS,
             "subREQ: parent coverage differs (including eight comments and three sharing products)", errors)
    old.need(data.get("baseline_commit") == BASELINE and data.get("task_id") == "M0-02",
             "subREQ: pinned baseline/task differs", errors)
    old.need(data.get("product_priority_changes_approved") is True,
             "subREQ: user-approved product scope not recorded", errors)
    pending = {r.get("id") for r in records if r.get("priority_approval_status") == "pending"}
    approved = {r.get("id") for r in records if r.get("priority_approval_status") == "approved"}
    old.need(not pending and approved == PENDING, "subREQ: exact 14 formerly pending candidates must now be approved", errors)
    trace = source_records(root)
    risks = {r["conflict_id"] for r in old.read_json(root, old.EVIDENCE / "conflicts.json")["conflicts"]}
    task_text = "\n".join(old.lines(root, "docs/reviews/M0-00/TASK_EXECUTION_ORDER.md"))
    task_ids = set(re.findall(r"^### (M0-\d{2}) ", task_text, re.M)) | {f"M{i}" for i in range(7)}
    md_rows = table_rows(root)
    by_id = {r[0]: r for r in md_rows}
    source_rows = table_rows(root, 5)
    sources_by_id = {r[0]: r for r in source_rows}
    original_priorities = initial_priorities(root)
    if check_table:
        old.need(len(md_rows) == 35 and set(by_id) == expected_ids,
                 "matrix: 35 capability rows required without duplicate or missing IDs", errors)
        old.need(len(source_rows) == 35 and set(sources_by_id) == expected_ids,
                 "matrix: 35 source/risk/SC/stage rows required", errors)
    for record in records:
        req, parent = record.get("id", "unknown"), record.get("parent_d")
        old.need(parent in trace and isinstance(req, str) and req.startswith("REQ-" + str(parent) + "-"),
                 req + ": REQ ID and actual parent D differ", errors)
        source = record.get("source", {})
        original = trace.get(parent, {}).get("source_evidence", {})
        expected_range = f"{original.get('start_line')}-{original.get('end_line')}"
        old.need(source.get("matrix_path") == "docs/requirements/DECISION_MATRIX.md" and
                 source.get("evidence_path") == "docs/requirements/SOURCE_EVIDENCE.md" and
                 source.get("evidence_line_range") == expected_range and source.get("baseline_commit") == BASELINE,
                 req + ": parent source span must match exact original D section, not neighbouring D", errors)
        old.need(source.get("message_ids") == original.get("message_ids"),
                 req + ": original question/answer/confirmation UUIDs differ or absent", errors)
        related = record.get("related_d", [])
        old.need(len(related) == len(set(related)) and all(d in trace for d in related),
                 req + ": related D invalid or duplicated", errors)
        supporting = record.get("supporting_sources", [])
        support_ids = [s.get("decision_id") for s in supporting]
        old.need(len(support_ids) == len(set(support_ids)) and set(support_ids) == set(related) - {parent},
                 req + ": related D and supporting-source sets differ", errors)
        for supplement in supporting:
            other = trace.get(supplement.get("decision_id"), {}).get("source_evidence", {})
            old.need(supplement.get("path") == other.get("path") and
                     supplement.get("start_line") == other.get("start_line") and
                     supplement.get("end_line") == other.get("end_line") and bool(supplement.get("nature")),
                     req + ": supporting D source interval/nature differs", errors)
        candidate = req in PENDING
        old.need(record.get("priority_origin") == ("candidate_requires_user_scope_approval" if candidate else "existing_baseline_mapping") and
                 record.get("priority_approval_status") == ("approved" if candidate else "not_applicable"),
                 req + ": priority origin/approval inconsistent", errors)
        old.need(record.get("proposed_priority") in {"P0", "P1", "P2", "P0/P1", "P0/P1/P2"},
                 req + ": unsupported priority", errors)
        old.need(record.get("proposed_priority") == original_priorities.get(req),
                 req + ": priority adjusted without product authorization", errors)
        stage_approved = parent == "D020" or parent == "D058" and record.get("stage") != "后续"
        old.need(record.get("stage_approval_status") == ("approved" if stage_approved else "planning_only_not_product_approval"),
                 req + ": approved stage mapping missing or unrelated stage was upgraded", errors)
        scope_ids = record.get("scope_decision_ids", [])
        old.need(isinstance(scope_ids, list) and set(scope_ids) <= SC_IDS and len(scope_ids) == len(set(scope_ids)),
                 req + ": invalid/duplicate SC decision reference", errors)
        expected_sc = {"D014": ["SC-01"], "D017": ["SC-03"], "D020": ["SC-04"],
                       "D024": ["SC-02"], "D035": ["SC-01"], "D058": ["SC-05"]}.get(parent, [])
        if req == "REQ-D014-05":
            expected_sc = ["SC-01", "SC-06"]
        old.need(scope_ids == expected_sc, req + ": SC decision topic mismatch", errors)
        if scope_ids:
            old.need(record.get("scope_approval_status") == "approved" and
                     record.get("scope_approver") == "current_user" and
                     record.get("scope_approval_evidence") == APPROVAL_RECORD and record.get("scope_approved_at") is None,
                     req + ": approved scope lacks actual user record or invents approval precision", errors)
        else:
            old.need(record.get("scope_approval_status") == "not_applicable" and all(record.get(k) is None for k in
                     ("scope_approver", "scope_approved_at", "scope_approval_evidence")),
                     req + ": inherited-only scope was falsely assigned new user approval", errors)
        old.need(all(record.get(k) is None for k in ("implementation_issue", "implementation_pr")),
                 req + ": implementation reference invented", errors)
        if req == "REQ-D014-05":
            old.need(record.get("rating_policy_ref") == "SC-06" and record.get("rating_policy_path") == SCOPE_DECISIONS,
                     req + ": good-review-rate policy not linked to approved SC-06", errors)
        old.need(record.get("implementation_status") == "not_started" and
                 record.get("business_validation_status") == "not_run" and
                 record.get("human_acceptance_status") == "not_reviewed",
                 req + ": implementation/business/human status overstated", errors)
        old.need(record.get("risk_ids") and len(record["risk_ids"]) == len(set(record["risk_ids"])) and
                 set(record["risk_ids"]) <= risks, req + ": missing/invalid/duplicate inherited risk IDs", errors)
        tasks = record.get("planned_task_dependencies", [])
        old.need(bool(tasks) and len(tasks) == len(set(tasks)) and set(tasks) <= task_ids and
                 record.get("task_mapping_status") == "planning_reference_not_task_start_authorization",
                 req + ": invalid or authorized-as-start planned task references", errors)
        old.need(all(isinstance(record.get(k), str) and bool(record[k].strip()) for k in
                     ("title", "stage", "dependencies", "acceptance_criteria", "source_interpretation")),
                 req + ": empty scope/dependency/acceptance/source interpretation", errors)
        if check_table and req in by_id:
            expected = [req, record.get("title"), record.get("proposed_priority"),
                        "原候选·已批准" if candidate else "源基线映射", record.get("stage"),
                        record.get("dependencies"), record.get("acceptance_criteria")]
            old.need(by_id[req] == expected, req + ": capability Markdown/JSON row differs", errors)
        if check_table and req in sources_by_id:
            expected = [req, f"[{parent} L{expected_range}](../../requirements/SOURCE_EVIDENCE.md#L{original.get('start_line')})",
                        ", ".join(record.get("risk_ids", [])), ", ".join(scope_ids) or "既有冻结/工程约束",
                        record.get("stage_approval_status")]
            old.need(sources_by_id[req] == expected, req + ": source/risk/SC/stage Markdown/JSON row differs", errors)
        verified.append({"req_id": req, "parent_d": parent, "exact_source_span": source.get("evidence_line_range"),
                         "supporting_d_count": len(supporting), "priority": record.get("proposed_priority"),
                         "priority_approval_status": record.get("priority_approval_status"),
                         "stage_approval_status": record.get("stage_approval_status"), "scope_decision_ids": scope_ids,
                         "planned_task_dependencies": tasks})
    return old.result(errors, subrequirement_count=len(records), parent_counts=dict(Counter(r.get("parent_d") for r in records)),
                      approved_former_candidate_count=len(approved), approved_former_candidate_ids=sorted(approved),
                      pending_candidate_count=len(pending), pending_candidate_ids=sorted(pending), requirements=verified,
                      limitation="Exact provenance/structure cross-check of the recorded user approval; does not establish business implementation or human acceptance.")


def check_gates(root):
    """Current M0-02 task acceptance event, distinct from the historic scope approval."""
    errors = []
    register = "\n".join(old.lines(root, "docs/reviews/M0-02/SCOPE_DECISION_REGISTER.md"))
    rows = [line for line in register.splitlines() if re.match(r"\| SC-\d{2} \|", line)]
    old.need(len(rows) == 6 and {line.split("|")[1].strip() for line in rows} == SC_IDS,
             "scope register: all six SC gates must be present once", errors)
    old.need(all("approved" in line for line in rows), "scope register: six SC product approvals missing", errors)
    task_path = EVIDENCE / "task_record.json"
    task_file = root / task_path
    old.need(task_file.is_file(), "M0-02 task status record missing", errors)
    record = old.read_json(root, task_path) if task_file.is_file() else {}
    expected = {"scope_approval_status": "approved", "human_acceptance_status": "accepted",
                "implementation_status": "not_applicable", "deployment_status": "not_run"}
    for key, value in expected.items():
        old.need(record.get(key) == value, "M0-02 task state unexpected: " + key, errors)
    old.need(record.get("scope_decisions_pending") == [] and
             record.get("scope_decisions_approved") == sorted(SC_IDS) and
             record.get("pending_subrequirement_count") == 0 and
             record.get("approved_former_candidate_count") == 14 and
             record.get("subrequirement_count") == 35,
             "M0-02 approved counts altered", errors)
    old.need(record.get("task_id") == "M0-02" and record.get("approval_status") == "approved" and
             record.get("approval_target") == "register_approved_m0_02_scope_validate_and_update_existing_pr" and
             record.get("pr_merge_authorization") is None and record.get("next_task_authorization") is None,
             "M0-02 human acceptance incorrectly authorizes merge or later task", errors)
    acceptance_path = EVIDENCE / "human_acceptance_20261016.json"
    acceptance = root / acceptance_path
    old.need(acceptance.is_file(), "M0-02 explicit human acceptance evidence missing", errors)
    human = old.read_json(root, acceptance_path) if acceptance.is_file() else {}
    old.need(human.get("task_id") == "M0-02" and
             human.get("human_acceptance_status") == "accepted" and
             human.get("accepted_by") == "current_user" and
             human.get("confirmation_quote", "").startswith("我确认 M0-02 最终人工验收通过") and
             human.get("original_message_exact_timestamp") is None,
             "M0-02 final human acceptance proof mismatch or fabricated precision", errors)
    old.need(human.get("merger_authorized") is False and human.get("next_task_authorized") is False,
             "M0-02 acceptance cannot imply merge or M0-03 authorization", errors)
    for k in ("reviewer", "accepted_by", "human_reviewer"):
        old.need(record.get(k) == "current_user", "M0-02 human acceptance actor missing: " + k, errors)
    for k in ("accepted_at", "human_accepted_at"):
        old.need(record.get(k) is None, "M0-02 user confirmation time invented: " + k, errors)
    for k in ("acceptance_evidence", "human_acceptance_evidence"):
        old.need(record.get(k) == acceptance_path.as_posix(),
                 "M0-02 acceptance evidence link missing: " + k, errors)
    old.need(record.get("scope_approver") == "current_user" and
             record.get("scope_approved_at") is None and
             record.get("scope_approval_evidence") == APPROVAL_RECORD,
             "M0-02 scope approval provenance altered", errors)
    return old.result(errors, scope_decisions_pending=[], scope_decisions_approved=sorted(SC_IDS),
                      human_acceptance="accepted", deployment="not_run",
                      task_record_present=task_file.is_file())


def check_approved_scope(root, decisions=None, approval=None):
    """Compare recorded policies with this user's explicit six-group approval.

    Optional dictionaries support isolated negative controls. The checker only
    inspects documentation; it does not implement or test rating business logic.
    """
    errors = []
    decisions = decisions if decisions is not None else old.read_json(root, SCOPE_DECISIONS)
    approval = approval if approval is not None else old.read_json(root, APPROVAL_RECORD)
    rows = decisions.get("decisions", [])
    ids = [d.get("id") for d in rows]
    old.need(len(ids) == 6 and len(set(ids)) == 6 and set(ids) == SC_IDS,
             "approved scope: all six unique SC decisions required", errors)
    old.need(decisions.get("baseline_commit") == BASELINE and decisions.get("continuation_start_head") == APPROVAL_HEAD and
             decisions.get("approval_record") == APPROVAL_RECORD,
             "approved scope: decision provenance/head differs", errors)
    for key, expected in {"approved_decision_count": 6, "previous_pending_candidate_count": 14,
                          "approved_former_candidate_count": 14, "pending_former_candidate_count": 0}.items():
        old.need(decisions.get(key) == expected, "approved scope: count differs: " + key, errors)
    old.need(approval.get("approval_status") == "approved" and approval.get("approved_by") == "current_user" and
             approval.get("confirmation_quote") == "全部同意" and approval.get("approved_decision_ids") == sorted(SC_IDS) and
             set(approval.get("original_candidate_ids", [])) == PENDING and len(approval.get("original_candidate_ids", [])) == 14,
             "approved scope: explicit current-user approval/quote/candidate set missing", errors)
    old.need(approval.get("source_type") == "current_user_instruction_reporting_and_reaffirming_chatgpt_confirmation" and
             approval.get("original_chatgpt_messages_independently_accessed") is False and
             approval.get("continuation_start_head") == APPROVAL_HEAD and bool(approval.get("current_instruction_quote")),
             "approved scope: user instruction provenance overstated or absent", errors)
    old.need(all(approval.get(k) is None for k in ("approved_at", "original_approval_date", "evidence_url", "github_approval_url")),
             "approved scope: original approval timestamp or external URL invented", errors)
    try:
        datetime.fromisoformat(approval.get("recorded_at_utc", ""))
        datetime.strptime(approval.get("recorded_on", ""), "%Y-%m-%d")
    except (ValueError, TypeError):
        errors.append("approved scope: actual recording date/time missing or malformed")
    exclusions = approval.get("not_approved", [])
    old.need({"M0-02 final human acceptance", "PR merge", "M0-03 or later task start", "Business code",
              "Database migration", "Production deployment"} <= set(exclusions),
             "approved scope: approval boundary exclusions missing", errors)
    old.need(approval.get("human_acceptance_status") == "not_reviewed" and all(approval.get(k) is None for k in
             ("human_reviewer", "human_accepted_at", "human_acceptance_evidence")),
             "approved scope: product approval confused with human acceptance", errors)
    requirements = old.read_json(root, EVIDENCE / "subrequirements.json")["requirements"]
    expected_links = {sid: {r["id"] for r in requirements if sid in r.get("scope_decision_ids", [])} for sid in SC_IDS}
    former_union = set()
    by_id = {r.get("id"): r for r in rows}
    for row in rows:
        sid = row.get("id", "unknown")
        affected, former = row.get("affected_req_ids", []), row.get("formerly_pending_req_ids", [])
        old.need(len(affected) == len(set(affected)) and set(affected) == expected_links.get(sid, set()) and
                 len(former) == len(set(former)) and set(former) == set(affected) & PENDING,
                 sid + ": approved decision/REQ/former-candidate links differ", errors)
        former_union.update(former)
        old.need(row.get("status") == "approved" and row.get("approved_by") == "current_user" and
                 row.get("approval_record") == APPROVAL_RECORD and row.get("approved_at") is None and row.get("evidence_url") is None,
                 sid + ": decision approval record or precision differs", errors)
        old.need(row.get("implementation_status") == "not_started" and row.get("business_validation_status") == "not_run" and
                 row.get("human_acceptance_status") == "not_reviewed", sid + ": scope approval overstated as implementation/testing/acceptance", errors)
    old.need(former_union == PENDING, "approved scope: former 14 candidate coverage incomplete", errors)
    policies = {sid: by_id.get(sid, {}).get("policy", {}) for sid in SC_IDS}
    expected_policy_lists = {
        "SC-01": {"p1": ["真实完成次数", "双方有效评价资格", "最小评价提交与展示", "评价记录", "我的页面评价入口"],
                  "p0": ["评价匿名隔离"], "p2": ["增强信用档案展示"], "excluded_additions": ["信用分", "复杂权重", "排行榜"]},
        "SC-02": {"p1": ["楼中楼文本评论", "点赞与取消", "作者标识及匿名作者保护", "至少一种稳定排序", "本人及授权管理员删除", "举报与必要审核"],
                  "p0": ["匿名作者保护", "权限", "必要审核"], "p2": ["@用户", "图片评论", "未另行批准的高级排序"]},
        "SC-03": {"p1": ["私信图片发送", "私信图片接收"],
                  "required_dependencies": ["授权会话访问", "图片真实类型校验", "安全检测", "隔离审核", "EXIF/GPS清理", "私有存储", "文件生命周期", "离线补拉", "幂等可靠性"],
                  "non_deferred_basics": ["基础文本私信", "匿名会话隔离", "拉黑举报", "消息可靠性"]},
        "SC-04": {"p1": ["分享卡片", "小程序码", "分享海报"],
                  "future_real_checks": ["真实微信接口资格", "匿名分享", "资源可见性", "素材许可", "真机条件"]},
        "SC-05": {"p1": ["基础反馈提交", "存储", "后台受理", "回复"], "p2": ["公开功能建议广场", "投票"]},
        "SC-06": {"forbidden_extensions": ["信用分", "复杂权重", "排行榜", "擅改好评统计口径"]},
    }
    for sid, fields in expected_policy_lists.items():
        for key, expected in fields.items():
            old.need(policies[sid].get(key) == expected, sid + ": approved policy list differs: " + key, errors)
    eligibility = policies["SC-01"].get("completion_eligibility", "")
    old.need("双方分别确认同一完成事实" in eligibility and "D007/D013" in eligibility,
             "SC-01: mutual completion or ordinary-post boundary lost", errors)
    old.need(policies["SC-02"].get("original_capabilities_retained") == 8,
             "SC-02: original eight comment capabilities lost", errors)
    for sid, assignments in {
        "SC-04": {"M2": "实现主要分享能力", "M3": "完成所需社交联动", "M6": "实际平台与传播验证"},
        "SC-05": {"M4": "实现基础反馈提交、存储、后台受理及回复", "M6": "真实运营收集、处理和跟进"},
    }.items():
        old.need(policies[sid].get("stage_assignments") == assignments, sid + ": approved stage assignments differ", errors)
    old.need(policies["SC-04"].get("platform_validation_status") == "not_run",
             "SC-04: future platform verification overstated", errors)
    privacy = policies["SC-05"].get("privacy_rule", "")
    old.need(all(word in privacy for word in ("敏感反馈不得公开", "授权访问", "审计")),
             "SC-05: sensitive-feedback nonpublic/access/audit protection lost", errors)
    rating = policies["SC-06"].get("rating_policy", {})
    for key, expected in {
        "star_scale": [1, 2, 3, 4, 5], "positive_stars": [4, 5], "numerator": "有效好评数量",
        "denominator": "有效评价总数量", "formula": "有效好评数量 ÷ 有效评价总数量 × 100%",
        "zero_valid_reviews_display": "暂无评价", "zero_valid_reviews_show_percentage": False,
        "max_valid_reviews_per_participant_per_completion_record": 1,
        "excluded_reviews": ["被正式判定无效的争议评价", "被正式判定无效的撤销评价"],
        "dispute_workflow_status": "future_contract_and_data_design", "anonymity_priority": "P0",
    }.items():
        old.need(rating.get(key) == expected and type(rating.get(key)) is type(expected),
                 "SC-06: approved rating policy differs: " + key, errors)
    old.need(all(type(value) is int for value in rating.get("star_scale", [])) and
             all(type(value) is int for value in rating.get("positive_stars", [])),
             "SC-06: rating star lists must contain integers, not booleans", errors)
    old.need("不能暴露匿名发布者真实身份" in rating.get("anonymity_rule", ""),
             "SC-06: rating anonymity requirement lost", errors)
    return old.result(errors, approved_decision_ids=sorted(set(ids)), approved_former_candidate_count=len(former_union),
                      human_acceptance="not_reviewed", approval_source="Current explicit user instruction; original external ChatGPT messages not independently fetched",
                      original_approval_timestamp=None, original_approval_URL=None,
                      rating_policy_structurally_checked=True, business_rating_tests="not_applicable")


def negative_probes(root):
    original = old.read_json(root, EVIDENCE / "subrequirements.json")
    outcomes = []

    def probe(name, mutate, expected_rule):
        data = deepcopy(original)
        mutate(data)
        outcome = check_requirements(root, data, check_table=False)
        detected = not outcome["passed"] and any(expected_rule in error for error in outcome["errors"])
        outcomes.append({"case": name, "isolation": "deep copy in memory; no input files changed",
                         "expected": "reject with " + expected_rule, "passed": detected,
                         "detected_rules": outcome["errors"]})

    probe("mismatched_parent", lambda d: d["requirements"][0].update(parent_d="D015"), "REQ ID and actual parent D differ")
    def extend_source(data):
        source = data["requirements"][0]["source"]
        start, end = map(int, source["evidence_line_range"].split("-"))
        source["evidence_line_range"] = f"{start}-{end + 5}"

    probe("neighbouring_source_interval", extend_source,
          "parent source span must match exact")
    probe("approved_candidate_regressed_to_pending", lambda d: d["requirements"][1].update(priority_approval_status="pending"),
          "exact 14 formerly pending candidates must now be approved")
    probe("missing_comment_subitem", lambda d: d["requirements"].__setitem__(slice(None),
          [r for r in d["requirements"] if r["id"] != "REQ-D024-08"]), "exact 35 stable unique IDs")
    probe("approved_stage_regressed_to_pending", lambda d: next(r for r in d["requirements"] if r["parent_d"] == "D020").update(
          stage_approval_status="pending"), "approved stage mapping missing")
    probe("nonexistent_risk", lambda d: d["requirements"][0].update(risk_ids=["R99"]), "invalid/duplicate inherited risk IDs")
    probe("unknown_task_dependency", lambda d: d["requirements"][0].update(planned_task_dependencies=["M0-99"]),
          "planned task references")
    probe("fake_human_acceptance", lambda d: d["requirements"][0].update(human_acceptance_status="accepted"),
          "implementation/business/human status overstated")
    probe("unapproved_priority_adjustment", lambda d: d["requirements"][0].update(proposed_priority="P2"),
          "priority adjusted without product authorization")
    probe("approval_evidence_removed", lambda d: d["requirements"][1].update(scope_approval_evidence=None),
          "approved scope lacks actual user record")

    def approved_probe(name, mutate, expected_rule, mutate_record=False):
        decisions = deepcopy(old.read_json(root, SCOPE_DECISIONS))
        approval = deepcopy(old.read_json(root, APPROVAL_RECORD))
        mutate(approval if mutate_record else decisions)
        outcome = check_approved_scope(root, decisions, approval)
        outcomes.append({"case": name, "isolation": "deep copy in memory; no approval/source files changed",
                         "expected": "reject with " + expected_rule,
                         "passed": not outcome["passed"] and any(expected_rule in error for error in outcome["errors"]),
                         "detected_rules": outcome["errors"]})

    def mutate_rating(data, **fields):
        next(d for d in data["decisions"] if d["id"] == "SC-06")["policy"]["rating_policy"].update(fields)

    approved_probe("approval_record_missing_user_confirmation", lambda d: d.update(confirmation_quote=None),
                   "explicit current-user approval", mutate_record=True)
    approved_probe("invented_external_approval_time", lambda d: d.update(approved_at="2026-10-16T00:00:00Z"),
                   "original approval timestamp or external URL invented", mutate_record=True)
    approved_probe("rating_wrong_positive_stars", lambda d: mutate_rating(d, positive_stars=[3, 4, 5]),
                   "approved rating policy differs: positive_stars")
    approved_probe("rating_invalid_denominator", lambda d: mutate_rating(d, denominator="全部提交评价数量"),
                   "approved rating policy differs: denominator")
    approved_probe("rating_zero_sample_percentage", lambda d: mutate_rating(d, zero_valid_reviews_show_percentage=True),
                   "approved rating policy differs: zero_valid_reviews_show_percentage")
    approved_probe("rating_duplicate_valid_review", lambda d: mutate_rating(d, max_valid_reviews_per_participant_per_completion_record=2),
                   "approved rating policy differs: max_valid_reviews_per_participant_per_completion_record")
    approved_probe("rating_blank_invalid_exclusions", lambda d: mutate_rating(d, excluded_reviews=[]),
                   "approved rating policy differs: excluded_reviews")
    approved_probe("rating_anonymity_downgraded", lambda d: mutate_rating(d, anonymity_priority="P1"),
                   "approved rating policy differs: anonymity_priority")
    approved_probe("approval_misreported_as_human_acceptance", lambda d: d.update(human_acceptance_status="accepted"),
                   "product approval confused with human acceptance", mutate_record=True)
    rule, *_ = old.check_destination(root, root / "README.md", "docs/__missing_m0_02_negative_probe__.md")
    outcomes.append({"case": "missing_local_link", "isolation": "resolve nonexistent path without writing",
                     "expected": "local link target missing", "passed": rule == "local link target missing", "detected_rule": rule})
    synthetic = "ghp_" + "A" * 25
    findings = old.credential_findings(synthetic, "synthetic_memory_only")
    outcomes.append({"case": "synthetic_credential", "isolation": "constructed in memory; matched content never emitted",
                     "expected": "github_token rule", "passed": any(f["rule"] == "github_token" for f in findings),
                     "detected_rules": [f["rule"] for f in findings]})
    outcomes.append({"case": "business_code_outside_allowlist", "isolation": "path classifier only; no file created",
                     "expected": "reject apps/miniprogram/pages/index.js", "passed": not allowed("apps/miniprogram/pages/index.js")})
    return {"schema_version": "1.0", "task_id": "M0-02", "generated_at_utc": now(),
            "passed": all(r["passed"] for r in outcomes), "probe_count": len(outcomes), "probes": outcomes,
            "scope": "Document-validator negative controls, not business tests; no protected/source file mutation."}


def write_json(path, value):
    if not path.resolve().is_relative_to((ROOT / EVIDENCE).resolve()):
        raise ValueError("Derived validation outputs must stay inside M0-02 evidence")
    relative = path.resolve().relative_to(ROOT.resolve()).as_posix()
    if old.git(ROOT, "cat-file", "-e", APPROVAL_HEAD + ":" + relative, check=False).returncode == 0:
        raise ValueError("Refusing to overwrite evidence already present at the approval continuation baseline")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def run_legacy(source_root):
    output = ROOT / EVIDENCE / "scope_approval_legacy_validation.json"
    # Keep the first true legacy run as evidence; an explicit separate output can
    # be used by a reviewer wishing to rerun the unchanged historical command.
    if output.exists():
        raise ValueError("scope_approval_legacy_validation.json already exists; first result is intentionally not overwritten")
    argv = [sys.executable, "-X", "utf8", "scripts/check_m0_01.py", "--source-root", str(source_root),
            "--output", (EVIDENCE / "scope_approval_legacy_validation.json").as_posix()]
    begin = now()
    proc = subprocess.run(argv, cwd=ROOT, capture_output=True)
    report = old.read_json(ROOT, EVIDENCE / "scope_approval_legacy_validation.json") if output.is_file() else {}
    record = {"command": argv, "cwd": str(ROOT), "started_at_utc": begin, "finished_at_utc": now(),
              "expected": "exit 1: unchanged M0-01 allowlist/branch rejects authorized M0-02 paths; preserve actual remaining failures",
              "exit_code": proc.returncode, "stdout": proc.stdout.decode("utf-8", "replace"),
              "stderr": proc.stderr.decode("utf-8", "replace"), "failed_checks": report.get("failed_checks", []),
              "historical_script_modified": False,
              "interpretation": "Legacy task-specific rejection is preserved and is not overridden or reported as a pass."}
    write_json(ROOT / EVIDENCE / "scope_approval_legacy_command_run.json", record)
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=EVIDENCE / "scope_approval_validation.json")
    parser.add_argument("--run-legacy", action="store_true", help="Run unchanged legacy checker once and preserve its real failure")
    parser.add_argument("--negative-output", type=Path, default=EVIDENCE / "scope_approval_negative_probes.json")
    args = parser.parse_args()
    started, checks = now(), []
    source_root = args.source_root.resolve(strict=True)
    output = args.output if args.output.is_absolute() else ROOT / args.output
    negative_output = args.negative_output if args.negative_output.is_absolute() else ROOT / args.negative_output

    def run(name, fn):
        begin = now()
        try:
            value = fn()
        except Exception as exc:
            value = old.result([name + ": check could not complete (" + type(exc).__name__ + ")"])
        checks.append({"check": name, "started_at_utc": begin, "finished_at_utc": now(), **value})

    if args.run_legacy:
        run_legacy(source_root)
    try:
        historical, imported = old.git_tree(ROOT, old.BASELINE), old.git_tree(ROOT, old.IMPORT)
        base, files = old.git_tree(ROOT, BASELINE), old.repository_files(ROOT)
    except Exception as exc:
        checks.append({"check": "read_pinned_git_objects", "passed": False,
                       "errors": ["Pinned Git input unavailable (" + type(exc).__name__ + ")"]})
    else:
        run("historical_100_D_source_matrix_PRD_traceability", lambda: old.check_decisions(ROOT))
        run("original_34_import_34_historical_baseline_58_objects", lambda: old.check_source_registers(ROOT, source_root, historical, imported))
        run("historical_24_inputs_9_outputs_8_unchanged_records", lambda: old.check_history(ROOT, source_root, historical, imported))
        run("M0_02_main_baseline_protection_allowlist_and_whitespace", lambda: check_scope(ROOT, base))
        run("five_Word_bytes_CRC_XML_and_preserved_UI_source_gaps", lambda: old.check_word(ROOT, source_root, historical))
        run("inherited_13_findings_17_risks_still_unresolved", lambda: old.check_conflicts(ROOT))
        run("35_subREQ_exact_sources_priorities_risks_dependencies_and_matrix", lambda: check_requirements(ROOT))
        run("six_approved_scope_decisions_and_rating_privacy_policy", lambda: check_approved_scope(ROOT))
        run("product_scope_task_authorization_and_human_gates_separate", lambda: check_gates(ROOT))
        run("all_repository_Markdown_links_and_anchors", lambda: old.check_markdown_links(ROOT, files))
        run("all_JSON_local_references_and_source_lines", lambda: old.check_json_references(ROOT, source_root, files))
        run("18_knowledge_index_body_hashes", lambda: old.check_knowledge_pack(ROOT))
        run("credential_private_patterns_including_Word_XML", lambda: old.check_sensitive_files(ROOT, files))
        probe_report = negative_probes(ROOT)
        write_json(negative_output, probe_report)
        run("isolated_document_validator_negative_controls", lambda: old.result(
            [] if probe_report["passed"] else ["negative probe did not detect its intended invalid input"],
            probe_count=probe_report["probe_count"], evidence=negative_output.relative_to(ROOT).as_posix()))
    passed = bool(checks) and all(c.get("passed") is True for c in checks)
    report = {"schema_version": "1.0", "task_id": "M0-02", "baseline_commit": BASELINE,
              "continuation_start_head": APPROVAL_HEAD, "initial_M0_02_head": START_HEAD,
              "historical_M0_01_baseline": old.BASELINE, "import_commit": old.IMPORT,
              "scope": "M0-02 documentation/provenance/structural validation only", "status": "passed" if passed else "failed",
              "started_at_utc": started, "finished_at_utc": now(), "command": [sys.executable, *sys.argv],
              "cwd": str(ROOT), "source_root": str(source_root),
              "environment": {"python": sys.version, "executable": sys.executable, "platform": platform.platform(),
                              "git": old.git(ROOT, "--version").stdout.decode().strip()},
              "expected": "Applicable document checks and the explicit final human acceptance evidence agree; merge and downstream remain unauthorized",
              "exit_code": 0 if passed else 1, "checks": checks,
              "failed_checks": [c["check"] for c in checks if not c.get("passed")],
              "business_tests": "not_applicable", "build": "not_applicable", "database_migrations": "not_applicable",
              "ui_device_preview": "not_applicable", "wechat_platform_integration": "not_applicable", "deployment": "not_run",
              "human_acceptance": "accepted", "product_scope_approval": "approved", "reviewer": "current_user", "accepted_at": None,
              "limitations": [
                  "Document checks do not establish business correctness, full semantic equivalence, legal qualification or human acceptance; product approval is based only on the explicit user instruction.",
                  "Original Word files are unchanged; CRC/XML checks are not page rendering or layout review.",
                  "External links are syntax-only here; separately recorded GitHub reads establish only their stated live facts.",
                  "Historical M0-01 evidence remains unchanged; task-specific legacy failure is retained separately.",
                  "Planned task references are not an implementation dependency DAG or authorization to start M0-03+.",
                  "Pattern scans do not prove absence of every private fact or secret; no matched content is emitted.",
                  "Output excludes its own hash; generation HEAD is a real checked-out commit, not a claim about a future final commit.",
              ]}
    write_json(output, report)
    print(json.dumps({"status": report["status"], "checks": len(checks), "failed_checks": report["failed_checks"],
                      "output": str(output)}, ensure_ascii=False))
    return report["exit_code"]


if __name__ == "__main__":
    raise SystemExit(main())
