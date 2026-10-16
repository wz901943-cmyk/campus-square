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
BRANCH = "docs/m0-02-v1-scope-closure"
ACTIVE_FILES = {"PROJECT_PROGRESS.md", "HANDOFF.md", "CHANGELOG.md", "CHATGPT_KNOWLEDGE_PACK.md"}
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
    return path in ACTIVE_FILES or path == "scripts/check_m0_02.py" or path.startswith("docs/reviews/M0-02/")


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
                      deleted_files=deleted, protected_files=protected, whitespace_commands=commands)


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
    old.need(data.get("product_priority_changes_approved") is False,
             "subREQ: unapproved product scope falsely approved", errors)
    pending = {r.get("id") for r in records if r.get("priority_approval_status") == "pending"}
    old.need(pending == PENDING, "subREQ: exact 14 pending candidate set changed", errors)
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
                 record.get("priority_approval_status") == ("pending" if candidate else "not_applicable"),
                 req + ": priority origin/approval inconsistent", errors)
        old.need(record.get("proposed_priority") in {"P0", "P1", "P2", "P0/P1", "P0/P1/P2"},
                 req + ": unsupported priority", errors)
        old.need(record.get("proposed_priority") == original_priorities.get(req),
                 req + ": priority adjusted without product authorization", errors)
        stage_pending = parent == "D020" or parent == "D058" and record.get("stage") != "后续"
        old.need(record.get("stage_approval_status") == ("pending" if stage_pending else "planning_only_not_product_approval"),
                 req + ": stage proposal improperly approved or hidden", errors)
        scope_ids = record.get("scope_decision_ids", [])
        old.need(isinstance(scope_ids, list) and set(scope_ids) <= SC_IDS and len(scope_ids) == len(set(scope_ids)),
                 req + ": invalid/duplicate SC decision reference", errors)
        expected_sc = {"D014": ["SC-01"], "D017": ["SC-03"], "D020": ["SC-04"],
                       "D024": ["SC-02"], "D035": ["SC-01"], "D058": ["SC-05"]}.get(parent, [])
        if req == "REQ-D014-05":
            expected_sc = ["SC-01", "SC-06"]
        old.need(scope_ids == expected_sc, req + ": SC decision topic mismatch", errors)
        old.need(bool(scope_ids) if candidate or stage_pending else True,
                 req + ": pending priority/stage lacks SC decision gate", errors)
        old.need(all(record.get(k) is None for k in ("scope_approver", "scope_approved_at", "scope_approval_evidence",
                                                    "implementation_issue", "implementation_pr")),
                 req + ": scope approval or implementation reference invented", errors)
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
                        "候选·待人工批准" if candidate else "源基线映射", record.get("stage"),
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
                      pending_candidate_count=len(pending), pending_candidate_ids=sorted(pending), requirements=verified,
                      limitation="Exact provenance/structure cross-check; meaning and product choices require independent review and user approval.")


def check_gates(root):
    errors = []
    register = "\n".join(old.lines(root, "docs/reviews/M0-02/SCOPE_DECISION_REGISTER.md"))
    rows = [line for line in register.splitlines() if re.match(r"\| SC-\d{2} \|", line)]
    old.need(len(rows) == 6 and {line.split("|")[1].strip() for line in rows} == SC_IDS,
             "scope register: all six SC gates must be present once", errors)
    old.need(all("pending" in line for line in rows), "scope register: unapproved SC gate was approved/removed", errors)
    task = root / EVIDENCE / "task_record.json"
    old.need(task.is_file(), "M0-02 task status record absent", errors)
    record = old.read_json(root, EVIDENCE / "task_record.json") if task.is_file() else {}
    for key, expected in {"scope_approval_status": "pending", "human_acceptance_status": "not_reviewed",
                          "implementation_status": "not_applicable", "deployment_status": "not_run"}.items():
        old.need(record.get(key) == expected, "M0-02 task gate field differs: " + key, errors)
    old.need(record.get("scope_decisions_pending") == sorted(SC_IDS) and
             record.get("pending_subrequirement_count") == 14 and record.get("subrequirement_count") == 35,
             "M0-02 task counts/scope-decision gates differ", errors)
    old.need(record.get("approval_status") == "approved" and "M0-02" in record.get("approval_scope", "") and
             record.get("pr_merge_authorization") is None and record.get("next_task_authorization") is None,
             "M0-02 task authorization mistaken for merge/next-task approval", errors)
    for key in ("reviewer", "accepted_by", "accepted_at", "acceptance_evidence", "human_reviewer",
                "human_accepted_at", "human_acceptance_evidence", "scope_approver", "scope_approved_at", "scope_approval_evidence"):
        old.need(record.get(key) is None, "M0-02 nonexistent human/scope approval filled: " + key, errors)
    return old.result(errors, scope_decisions_pending=sorted(SC_IDS), human_acceptance="not_reviewed",
                      deployment="not_run", task_record_present=task.is_file())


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
    probe("pending_scope_self_approval", lambda d: d["requirements"][1].update(priority_approval_status="approved"),
          "exact 14 pending candidate set changed")
    probe("missing_comment_subitem", lambda d: d["requirements"].__setitem__(slice(None),
          [r for r in d["requirements"] if r["id"] != "REQ-D024-08"]), "exact 35 stable unique IDs")
    probe("stage_commitment_self_approval", lambda d: next(r for r in d["requirements"] if r["parent_d"] == "D020").update(
          stage_approval_status="approved"), "stage proposal improperly approved")
    probe("nonexistent_risk", lambda d: d["requirements"][0].update(risk_ids=["R99"]), "invalid/duplicate inherited risk IDs")
    probe("unknown_task_dependency", lambda d: d["requirements"][0].update(planned_task_dependencies=["M0-99"]),
          "planned task references")
    probe("fake_human_acceptance", lambda d: d["requirements"][0].update(human_acceptance_status="accepted"),
          "implementation/business/human status overstated")
    probe("unapproved_priority_adjustment", lambda d: d["requirements"][0].update(proposed_priority="P2"),
          "priority adjusted without product authorization")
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
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def run_legacy(source_root):
    output = ROOT / EVIDENCE / "legacy_validation.json"
    # Keep the first true legacy run as evidence; an explicit separate output can
    # be used by a reviewer wishing to rerun the unchanged historical command.
    if output.exists():
        raise ValueError("legacy_validation.json already exists; initial evidence is intentionally not overwritten")
    argv = [sys.executable, "-X", "utf8", "scripts/check_m0_01.py", "--source-root", str(source_root),
            "--output", (EVIDENCE / "legacy_validation.json").as_posix()]
    begin = now()
    proc = subprocess.run(argv, cwd=ROOT, capture_output=True)
    report = old.read_json(ROOT, EVIDENCE / "legacy_validation.json") if output.is_file() else {}
    record = {"command": argv, "cwd": str(ROOT), "started_at_utc": begin, "finished_at_utc": now(),
              "expected": "exit 1: unchanged M0-01 allowlist/branch rejects authorized M0-02 paths; preserve actual remaining failures",
              "exit_code": proc.returncode, "stdout": proc.stdout.decode("utf-8", "replace"),
              "stderr": proc.stderr.decode("utf-8", "replace"), "failed_checks": report.get("failed_checks", []),
              "historical_script_modified": False,
              "interpretation": "Legacy task-specific rejection is preserved and is not overridden or reported as a pass."}
    write_json(ROOT / EVIDENCE / "legacy_command_run.json", record)
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=EVIDENCE / "validation_results.json")
    parser.add_argument("--run-legacy", action="store_true", help="Run unchanged legacy checker once and preserve its real failure")
    parser.add_argument("--negative-output", type=Path, default=EVIDENCE / "negative_probes.json")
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
              "continuation_start_head": START_HEAD, "historical_M0_01_baseline": old.BASELINE, "import_commit": old.IMPORT,
              "scope": "M0-02 documentation/provenance/structural validation only", "status": "passed" if passed else "failed",
              "started_at_utc": started, "finished_at_utc": now(), "command": [sys.executable, *sys.argv],
              "cwd": str(ROOT), "source_root": str(source_root),
              "environment": {"python": sys.version, "executable": sys.executable, "platform": platform.platform(),
                              "git": old.git(ROOT, "--version").stdout.decode().strip()},
              "expected": "All applicable M0-02 document checks pass; product scope and human acceptance remain pending",
              "exit_code": 0 if passed else 1, "checks": checks,
              "failed_checks": [c["check"] for c in checks if not c.get("passed")],
              "business_tests": "not_applicable", "build": "not_applicable", "database_migrations": "not_applicable",
              "ui_device_preview": "not_applicable", "wechat_platform_integration": "not_applicable", "deployment": "not_run",
              "human_acceptance": "not_reviewed", "product_scope_approval": "pending", "reviewer": None, "accepted_at": None,
              "limitations": [
                  "Document checks do not establish business correctness, full semantic equivalence, legal qualification, product approval or acceptance.",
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
