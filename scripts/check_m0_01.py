#!/usr/bin/env python3
"""Recompute M0-01 document evidence without business tests or self-approval.

Only --output is written. Original sources, Git objects, product and Word inputs
are read only. Failed checks produce exit 1 and a path/rule-only error report.
"""
from __future__ import annotations

import argparse
import ast
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
import re
import subprocess
import sys
import unicodedata
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = Path("docs/reviews/M0-01/evidence")
BASELINE = "ddd80c01f4442d820593e961e6999f77894e0aad"
IMPORT = "cbf7a45b7017fed9a2fc4710f812fbd2619718be"
ACTIVE_REASONS = {
    "AGENTS.md": "Record later M0-00 acceptance and separate M0-01 authorization; preserve product constraints.",
    "README.md": "Expose M0-01 registers and correct the historical PR/acceptance stopping point.",
    "PROJECT_PROGRESS.md": "Report actual document/check state separately from implementation and acceptance.",
    "HANDOFF.md": "Record this isolated branch, scope, deliverables, evidence and next gate.",
    "CHANGELOG.md": "Append the authorized document change and actual validation limitations.",
    "SYNC_POLICY.md": "Clarify immutable history, current registers and snapshot/version synchronization.",
    "CHATGPT_KNOWLEDGE_PACK.md": "Refresh the existing 18-source snapshot from authorized current documents.",
}
BASE_DIFFERENCES = {"AGENTS.md", "README.md", "PROJECT_PROGRESS.md", "CHANGELOG.md"}
ALLOWED_SCRIPTS = {"scripts/build_m0_01_register.py", "scripts/check_m0_01.py"}
NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def blob_sha(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def read_json(root, path):
    return json.loads((root / path).read_text(encoding="utf-8-sig"))


def lines(root, path):
    return (root / path).read_text(encoding="utf-8-sig").splitlines()


def need(condition, rule, errors):
    if not condition:
        errors.append(rule)


def result(errors, **actual):
    return {"passed": not errors, "errors": errors, **actual}


def git(root, *args, input_bytes=None, check=True):
    return subprocess.run(["git", *args], cwd=root, input=input_bytes, capture_output=True, check=check)


def git_tree(root, commit):
    """Read actual Git blob bytes in one batch rather than 58 subprocesses."""
    entries = []
    for row in git(root, "ls-tree", "-r", "-z", commit).stdout.split(b"\0"):
        if row:
            header, path = row.split(b"\t", 1)
            mode, kind, oid = header.decode("ascii").split()
            if kind != "blob":
                raise ValueError("Non-blob baseline object")
            entries.append((path.decode("utf-8"), mode, oid))
    payload = "".join(oid + "\n" for _, _, oid in entries).encode("ascii")
    stream = git(root, "cat-file", "--batch", input_bytes=payload).stdout
    offset, output = 0, {}
    for path, mode, oid in entries:
        end = stream.index(b"\n", offset)
        got_oid, kind, size = stream[offset:end].decode("ascii").split()
        offset = end + 1
        raw = stream[offset:offset + int(size)]
        offset += int(size) + 1
        if kind != "blob" or got_oid != oid or blob_sha(raw) != oid:
            raise ValueError("Git blob identity mismatch")
        output[path] = {"raw": raw, "blob": oid, "mode": mode}
    return output


def map_source(path):
    if path == "manifest_sha256.txt":
        return "docs/archive/latest_local_source_manifest_sha256.txt"
    for prefix, replacement in (("repository/", ""), ("word/", "docs/original_word/")):
        if path.startswith(prefix):
            return replacement + path[len(prefix):]
    raise ValueError("Unmapped original source")


def manifest(raw):
    parsed = []
    for line in raw.decode("utf-8-sig").splitlines():
        if line.strip():
            match = re.fullmatch(r"([0-9a-fA-F]{64})\s{2}(.+)", line)
            if not match:
                raise ValueError("Malformed immutable manifest")
            parsed.append((match[1].lower(), match[2].strip()))
    return parsed


def expand_d(text):
    found = set()
    for m in re.finditer(r"D(\d{3})(?:\s*(?:至|[–—-])\s*D?(\d{3}))?", text):
        found.update(f"D{n:03d}" for n in range(int(m[1]), int(m[2] or m[1]) + 1))
    return found


def valid_span(root, entry, errors, label):
    # External evidence records deliberately have a URL rather than a local path.
    # Validate URL syntax only; offline validation never claims to fetch it.
    if "url" in entry:
        url = entry.get("url")
        parsed = urlsplit(url) if isinstance(url, str) else None
        need(parsed is not None and parsed.scheme in {"http", "https"} and bool(parsed.netloc) and
             not re.search(r"\s", url), label + ": external evidence URL malformed", errors)
        if "path" not in entry:
            return
    path = entry.get("path")
    if not isinstance(path, str) or not (root / path).is_file():
        errors.append(label + ": source path missing")
        return
    start = entry.get("start_line", entry.get("line_start", entry.get("line")))
    end = entry.get("end_line", entry.get("line_end", start))
    if start is not None:
        need(isinstance(start, int) and isinstance(end, int) and
             1 <= start <= end <= len(lines(root, path)), label + ": source line range invalid", errors)


def check_decisions(root, trace=None):
    """Optional data argument permits in-memory negative probes; never mutates."""
    errors = []
    trace = trace if trace is not None else read_json(root, EVIDENCE / "requirement_traceability.json")
    matrix = lines(root, "docs/requirements/DECISION_MATRIX.md")
    source = lines(root, "docs/requirements/SOURCE_EVIDENCE.md")
    prd = lines(root, "docs/PRD.md")
    ids = [f"D{n:03d}" for n in range(1, 101)]
    rows = [(n, [s.strip() for s in line.split("|")[1:-1]]) for n, line in enumerate(matrix, 1)
            if re.match(r"\| D\d{3} \|", line)]
    heads = [(n, re.match(r"## (D\d{3}) ", line)[1]) for n, line in enumerate(source, 1)
             if re.match(r"## D\d{3} ", line)]
    prd_rows = [(n, line.split("|")[1:]) for n, line in enumerate(prd, 1)
                if re.match(r"\|D\d{3}\|", line)]
    records = trace.get("decisions", [])
    need([r[1][0] for r in rows] == ids, "matrix: 100 contiguous unique D IDs required", errors)
    need([h[1] for h in heads] == ids, "source: 100 contiguous unique sections required", errors)
    need([r[1][0] for r in prd_rows] == ids, "PRD: 100 contiguous unique index rows required", errors)
    need([r.get("decision_id") for r in records] == ids, "trace: 100 contiguous unique D IDs required", errors)
    need(trace.get("baseline_commit") == BASELINE, "trace: baseline changed", errors)
    if any(len(x) != 100 for x in (rows, heads, prd_rows, records)):
        return result(errors, matrix_count=len(rows), source_count=len(heads), trace_count=len(records))
    refs = {did: [] for did in ids}
    for n, line in enumerate(lines(root, "docs/tasks/TASK_BACKLOG.md"), 1):
        if re.match(r"\|M[0-6]-", line):
            c = [s.strip() for s in line.split("|")[1:-1]]
            for did in expand_d(c[4]):
                refs[did].append((c[0], "docs/tasks/TASK_BACKLOG.md", n,
                                  "existing_backlog_explicit_design_reference"))
    task = None
    for n, line in enumerate(lines(root, "docs/reviews/M0-00/TASK_EXECUTION_ORDER.md"), 1):
        m = re.match(r"### (M0-\d{2}) ", line)
        if m:
            task = m[1]
        if task and line.startswith("- 依据/性质："):
            for did in expand_d(line):
                refs[did].append((task, "docs/reviews/M0-00/TASK_EXECUTION_ORDER.md", n,
                                  "m0_00_review_task_design_reference_not_implementation_authorization"))
    for i, record in enumerate(records):
        did, (matrix_line, cells), (prd_line, prd_cells) = ids[i], rows[i], prd_rows[i]
        start, end = heads[i][0], heads[i + 1][0] - 1 if i < 99 else len(source)
        if i == 99:
            supplement = next((n for n in range(start, end + 1) if source[n - 1].startswith("本轮补充确认")), None)
            if supplement:
                end = supplement - 1
        while end >= start and not source[end - 1].strip():
            end -= 1
        section = "\n".join(source[start - 1:end])
        choice, source_choice = cells[2], re.search(r"^选择 ([ABCD])；", section, re.M)
        original = section.split("### 用户原回答", 1)[1].split("### 所选方案", 1)[0].strip()
        original_letters = re.findall(r"(?:我选择|选择)([ABCD])", original)
        uuid_line = next(line for line in section.splitlines() if line.startswith("消息 ID"))
        uuids = re.findall(chr(96) + r"([0-9a-f-]{36})" + chr(96), uuid_line)
        need(source_choice is not None and source_choice[1] == choice == prd_cells[1] == record.get("choice"),
             did + ": source/matrix/PRD choice mismatch", errors)
        need(all(c == choice for c in original_letters) if original_letters else
             did == "D001" and "校园信息广场" in original and choice == "A",
             did + ": unexplained original answer", errors)
        evidence = record.get("source_evidence", {})
        need(evidence.get("path") == "docs/requirements/SOURCE_EVIDENCE.md" and
             evidence.get("start_line") == start and evidence.get("end_line") == end,
             did + ": real source section and recorded span differ", errors)
        need(list(evidence.get("message_ids", {}).values()) == uuids and len(uuids) == 3,
             did + ": question/answer/confirmation UUID differs", errors)
        need(evidence.get("source_message_numbers") == cells[4], did + ": source S IDs differ", errors)
        need(record.get("matrix_line") == matrix_line and record.get("prd_line") == prd_line,
             did + ": matrix/PRD source line differs", errors)
        need(record.get("priority") == cells[5] and record.get("milestone") == cells[8] and
             record.get("first_release_boundary_original") == cells[6], did + ": original P/M/boundary changed", errors)
        comparison = record.get("choice_comparison", {})
        need(comparison.get("original_user_answer") == original and
             all(comparison.get(k) == choice for k in ("matrix_choice", "source_recorded_choice", "prd_index_choice")),
             did + ": stored comparison differs from original", errors)
        actual_refs = [(t.get("task_id"), t.get("path"), t.get("line"), t.get("mapping_nature"))
                       for t in record.get("related_tasks", [])]
        need(actual_refs == refs[did], did + ": explicit task references lost/invented", errors)
        need(all((root / p).is_file() for p in record.get("deliverables", [])), did + ": design document absent", errors)
        need(record.get("implementation_evidence") == record.get("validation_evidence") == [],
             did + ": unauthorized business evidence", errors)
        need(record.get("implementation_status") == "not_started" and record.get("business_validation_status") == "not_run",
             did + ": unperformed implementation/business checks overstated", errors)
        acceptance = record.get("human_acceptance", {}).get("m0_01", {})
        need(acceptance.get("status") == "not_reviewed" and all(acceptance.get(k) is None for k in
             ("reviewer", "reviewed_at", "approval_evidence")), did + ": human acceptance self-approved", errors)
        need(all(record.get(k) is None for k in ("issue_url", "pr_url", "owner")), did + ": fabricated external reference/person", errors)
    children, child_ids = trace.get("child_requirements", []), []
    for child in children:
        req_id, parent = child.get("req_id"), child.get("parent_decision_id")
        need(isinstance(req_id, str) and re.fullmatch(r"REQ-D\d{3}-(?:0[1-9]|[1-9]\d)", req_id) is not None,
             "child REQ: invalid stable name", errors)
        need(parent in ids and isinstance(req_id, str) and req_id[4:8] == parent, "child REQ: parent missing/differs", errors)
        ev = child.get("source_evidence", [])
        for item in ([ev] if isinstance(ev, dict) else ev):
            valid_span(root, item, errors, "child REQ")
        need(bool(ev), "child REQ: original source missing", errors)
        child_ids.append(req_id)
    links = [req for r in records for req in r.get("child_req_ids", [])]
    need(len(child_ids) == len(set(child_ids)) and set(links) == set(child_ids), "child REQ: duplicate/orphan/lost link", errors)
    need(not children and not links, "M0-01 does not authorize new child scope", errors)
    unmapped = [did for did, rr in refs.items() if not any(t[3].startswith("existing_backlog") for t in rr)]
    return result(errors, compared_decisions=100, child_count=len(children), backlog_explicit_coverage=100 - len(unmapped),
                  backlog_unmapped_decisions=unmapped, no_explicit_task_reference=[d for d, rr in refs.items() if not rr],
                  limitation="Choice/context and provenance only; no semantic or business acceptance.")


def check_source_registers(root, source_root, base, imported):
    errors = []
    originals = sorted(p.relative_to(source_root).as_posix() for p in source_root.rglob("*") if p.is_file())
    old = json.loads(base["docs/sync/evidence/pr3_source_comparison.json"]["raw"])
    old_rows = {r["source_path"]: r for r in old["files"]}
    need(len(originals) == 34 and set(originals) == set(old_rows), "original inventory differs from immutable PR3 34 files", errors)
    comparison = read_json(root, EVIDENCE / "source_comparison.json")
    register = read_json(root, EVIDENCE / "baseline_sources.json")
    rows, sources = comparison.get("files", []), register.get("sources", [])
    need(len(rows) == 34 and len({r.get("source_path") for r in rows}) == 34, "comparison: missing/duplicate original rows", errors)
    by_path = {r.get("source_path"): r for r in rows}
    need(len(sources) == 126 and len({r.get("source_id") for r in sources}) == 126, "register: 34+34+58 unique records required", errors)
    need(Counter(r.get("layer") for r in sources) == {"original": 34, "first_git_import": 34, "main_baseline": 58},
         "source layer inventory differs", errors)
    fields = {"source_id", "path", "source_path", "source_type", "version", "git_commit", "git_blob", "sha256",
              "baseline_status", "approval_status", "conflict_status", "evidence", "notes", "layer"}
    original_match, import_match, equal, different = 0, 0, 0, []
    for path in originals:
        target = map_source(path)
        if target not in imported or target not in base or path not in old_rows or path not in by_path:
            errors.append("source mapping absent: " + path)
            continue
        raw, imp, bas = (source_root / path).read_bytes(), imported[target]["raw"], base[target]["raw"]
        original_match += sha(raw) == old_rows[path]["original_sha256"]
        import_match += raw == imp
        equal += raw == bas
        if raw != bas:
            different.append(target)
        need(sha(raw) == old_rows[path]["original_sha256"], "original mutated: " + path, errors)
        need(raw == imp, "first import not byte-equal: " + path, errors)
        row = by_path[path]
        expected = {"repository_path": target, "original_sha256": sha(raw),
                    "historical_original_sha256": old_rows[path]["original_sha256"],
                    "original_matches_historical": sha(raw) == old_rows[path]["original_sha256"],
                    "import_sha256": sha(imp), "import_git_blob": imported[target]["blob"], "import_equals_original": imp == raw,
                    "baseline_sha256": sha(bas), "baseline_git_blob": base[target]["blob"], "baseline_equals_original": bas == raw,
                    "intentional_difference": target in BASE_DIFFERENCES}
        need(all(row.get(k) == v for k, v in expected.items()), "comparison differs from recomputed bytes: " + path, errors)
        for layer, ep, content, commit in (("original", path, raw, None), ("first_git_import", target, imp, IMPORT)):
            matches = [r for r in sources if r.get("layer") == layer and r.get("path") == ep]
            need(len(matches) == 1, "source layer missing/duplicate: " + path + "/" + layer, errors)
            if matches:
                item = matches[0]
                need(fields <= set(item) and item.get("sha256") == sha(content) and item.get("git_commit") == commit and
                     item.get("git_blob") == (blob_sha(content) if commit else None), "source layer fields/hash differ: " + path, errors)
                need(Path(item.get("source_path", "")).resolve() == (source_root / path).resolve(),
                     "original source location differs: " + path, errors)
    main_rows = [r for r in sources if r.get("layer") == "main_baseline"]
    need(len(base) == 58 and len(main_rows) == 58 and {r.get("path") for r in main_rows} == set(base),
         "58-file main baseline coverage differs", errors)
    for row in main_rows:
        path = row.get("path")
        if path in base:
            need(fields <= set(row) and row.get("git_commit") == BASELINE and row.get("sha256") == sha(base[path]["raw"]) and
                 row.get("git_blob") == base[path]["blob"], "main row not equal to real Git blob: " + path, errors)
    summary = {"actual_source_file_count": len(originals), "historical_comparison_count": len(old_rows),
               "originals_matching_historical_hash": original_match, "exact_first_imports": import_match,
               "baseline_equal_source": equal, "baseline_different_source": different, "pinned_main_tracked_files": len(base)}
    need(original_match == import_match == 34 and equal == 30 and set(different) == BASE_DIFFERENCES,
         "actual source counts differ from 34/34/30+4 historical expectation", errors)
    need(register.get("summary") == comparison.get("summary") == summary, "registered summaries differ from actual counts", errors)
    need(register.get("baseline_commit") == comparison.get("baseline_commit") == BASELINE and comparison.get("import_commit") == IMPORT,
         "source register commits differ", errors)
    return result(errors, **summary)


def check_history(root, source_root, base, imported):
    errors, details = [], []
    data = read_json(root, EVIDENCE / "historical_integrity.json")
    registered = data.get("entries", [])
    for name, count in (("docs/archive/original_upload_manifest_sha256.txt", 24),
                        ("docs/reviews/M0-00/evidence/output_manifest_sha256.txt", 9)):
        entries = manifest(base[name]["raw"])
        rows = [r for r in registered if r.get("manifest") == name]
        need(len(entries) == len(rows) == count, "historical manifest/register count differs: " + name, errors)
        for expected, original in entries:
            target = map_source(original) if count == 24 else original
            matches = [r for r in rows if r.get("original_path") == original]
            need(len(matches) == 1, "historical entry missing/duplicate: " + original, errors)
            if not matches:
                continue
            row = matches[0]
            need(row.get("expected_sha256") == expected and row.get("mapped_path") == target,
                 "immutable expected hash/mapping changed: " + original, errors)
            imp_match, base_match = sha(imported[target]["raw"]) == expected, sha(base[target]["raw"]) == expected
            need(row.get("import_matches") == imp_match and row.get("baseline_matches") == base_match,
                 "historical flags differ from actual bytes: " + original, errors)
            if count == 24:
                snapshot = {"PROJECT_PROGRESS.md": "docs/reviews/M0-00/evidence/input_PROJECT_PROGRESS.md",
                            "CHANGELOG.md": "docs/reviews/M0-00/evidence/input_CHANGELOG.md"}.get(target)
                raw = base[snapshot]["raw"] if snapshot else (source_root / original).read_bytes()
                layer = "m0_00_input_snapshot" if snapshot else "local_original"
                expected_path = (root / snapshot).resolve() if snapshot else (source_root / original).resolve()
                supplied = row.get("input_evidence_path")
                need(sha(raw) == expected and row.get("input_evidence_matches") == (sha(raw) == expected) and
                     row.get("input_evidence_layer") == layer, "24-input copy/layer differs: " + original, errors)
                need(isinstance(supplied, str) and (root / supplied).resolve() == expected_path,
                     "24-input evidence path differs: " + original, errors)
            else:
                need(imp_match, "9-output import hash differs: " + target, errors)
                need(base_match or target in {"CHANGELOG.md", "PROJECT_PROGRESS.md"}, "unexpected output divergence: " + target, errors)
            details.append({"manifest": name, "path": target, "expected_sha256": expected,
                            "import_matches": imp_match, "baseline_matches": base_match})
    history = sorted(p for p in base if p.startswith("docs/reviews/M0-00/"))
    rows = data.get("m0_00_files", [])
    need(len(history) == len(rows) == 8 and {r.get("path") for r in rows} == set(history), "eight M0-00 historical records required", errors)
    for path in history:
        raw = (root / path).read_bytes()
        need(raw == base[path]["raw"] == imported[path]["raw"], "M0-00 history modified: " + path, errors)
        row = next((r for r in rows if r.get("path") == path), {})
        need(row.get("import_sha256") == sha(imported[path]["raw"]) and row.get("baseline_sha256") == sha(base[path]["raw"]) and
             row.get("unchanged") is True, "historical registered hash differs: " + path, errors)
    return result(errors, input_copies_checked=24, output_entries_checked_at_import=9, historical_files_checked=len(history), entries=details)


def repository_files(root):
    raw = git(root, "ls-files", "--cached", "--others", "--exclude-standard", "-z").stdout
    return sorted(set(p.decode("utf-8") for p in raw.split(b"\0") if p))


def check_scope(root, base, context):
    errors, protected, differences = [], [], []
    for path, obj in base.items():
        present = (root / path).is_file()
        need(present, "baseline file deleted: " + path, errors)
        if not present:
            continue
        current = (root / path).read_bytes()
        if path in ACTIVE_REASONS:
            if current != obj["raw"]:
                differences.append({"path": path, "baseline_sha256": sha(obj["raw"]),
                                    "current_raw_sha256": sha(current), "reason": ACTIVE_REASONS[path]})
        else:
            need(current == obj["raw"], "protected product/source/history/baseline changed: " + path, errors)
            protected.append({"path": path, "baseline_git_blob": obj["blob"], "baseline_sha256": sha(obj["raw"]),
                              "current_raw_sha256": sha(current), "unchanged": current == obj["raw"]})
    names = repository_files(root)
    changed = sorted(p for p in names if p not in base or ((root / p).is_file() and (root / p).read_bytes() != base[p]["raw"]))
    for path in changed:
        need(path in ACTIVE_REASONS or path in ALLOWED_SCRIPTS or path.startswith("docs/reviews/M0-01/"),
             "change outside M0-01 allowlist: " + path, errors)
    branch = git(root, "branch", "--show-current").stdout.decode().strip()
    head = git(root, "rev-parse", "HEAD").stdout.decode().strip()
    need(context.get("baseline_commit") == BASELINE and context.get("import_commit") == IMPORT, "context pinned commits changed", errors)
    need(branch == "docs/m0-01-baseline-trace", "unexpected execution branch", errors)
    commands = []
    for extra in ([], ["--cached"], [BASELINE]):
        args = ["-c", "core.whitespace=blank-at-eol,space-before-tab,cr-at-eol", "diff", "--check", *extra]
        proc = git(root, *args, check=False)
        commands.append({"command": ["git", *args], "exit_code": proc.returncode,
                         "output_byte_count": len(proc.stdout) + len(proc.stderr)})
        need(proc.returncode == 0, "Git whitespace check failed: " + (" ".join(extra) or "working tree"), errors)
    return result(errors, branch=branch, checked_out_head=head, baseline_commit=BASELINE, changed_files=changed,
                  baseline_files_checked=len(base), protected_files=protected, intentional_active_differences=differences,
                  allowed_active_reasons=ACTIVE_REASONS, deleted_baseline_files=[p for p in base if not (root / p).is_file()],
                  whitespace_commands=commands)


def check_word(root, source_root, base):
    errors, findings = [], []
    mapping = read_json(root, EVIDENCE / "word_markdown_mapping.json")
    pairs = mapping.get("pairs", [])
    names = ["PRD", "TECHNICAL_ARCHITECTURE", "DATABASE_DESIGN", "ENGINEERING_STANDARDS", "CODEX_DEVELOPMENT_PLAN"]
    words = sorted(p for p in base if p.endswith(".docx"))
    need(len(words) == len(pairs) == 5, "five Word/Markdown pairs required", errors)
    for i, word in enumerate(words):
        md = f"docs/{names[i]}.md"
        pair = next((p for p in pairs if p.get("word_path") == word), {})
        with zipfile.ZipFile(root / word) as archive:
            bad = archive.testzip()
            tree = ET.fromstring(archive.read("word/document.xml"))
            paragraphs = ["".join(t.text or "" for t in p.findall(".//w:t", NS)) for p in tree.findall(".//w:p", NS)]
            media = sorted(p for p in archive.namelist() if p.startswith("word/media/") and not p.endswith("/"))
        text = "\n".join(paragraphs)
        md_text = base[md]["raw"].decode("utf-8-sig")
        expected = {"markdown_path": md, "word_sha256": sha(base[word]["raw"]), "markdown_sha256": sha(base[md]["raw"]),
                    "git_commit": BASELINE, "word_heading_excerpt": paragraphs[:4], "markdown_heading_excerpt": md_text.splitlines()[:4],
                    "word_paragraph_count": len(paragraphs), "extracted_word_text_sha256": sha(text.encode("utf-8")),
                    "embedded_media": media, "zip_crc_bad_member": bad}
        need(bad is None and all(pair.get(k) == v for k, v in expected.items()), "Word metadata/CRC differs: " + word, errors)
        need(pair.get("semantic_equivalence") == "not_established" and pair.get("layout_review") == "not_run_existing_archives_unmodified",
             "Word equivalence/layout review overstated: " + word, errors)
        findings.append({"word_path": word, "markdown_path": md, "zip_crc_bad_member": bad,
                         "paragraph_count": len(paragraphs), "embedded_media": media, "extracted_text_sha256": sha(text.encode("utf-8"))})
    suffixes = {".png", ".jpg", ".jpeg", ".svg", ".webp", ".fig", ".gif", ".avif"}
    tracked_images = sorted(p for p in base if Path(p).suffix.lower() in suffixes)
    original_images = sorted(p.relative_to(source_root).as_posix() for p in source_root.rglob("*") if p.is_file() and p.suffix.lower() in suffixes)
    ui, media_count = mapping.get("ui_asset_inventory", {}), sum(len(r["embedded_media"]) for r in findings)
    need(ui.get("tracked_reference_images") == tracked_images and ui.get("original_source_images") == original_images and
         ui.get("word_embedded_media_count") == media_count, "UI/media registered inventory differs", errors)
    need(not tracked_images and not original_images and media_count == 0 and ui.get("ui_word_counterpart") is None,
         "new UI assets need separate provenance/approval", errors)
    need(ui.get("reference_image_provenance") == "not_provided_in_checked_files", "UI missing-source gap erased", errors)
    return result(errors, word_pairs=findings, tracked_reference_images=tracked_images, original_source_images=original_images,
                  embedded_media_count=media_count, semantic_equivalence="not_established", layout_review="not_run")


def check_conflicts(root, data=None):
    errors = []
    data = data if data is not None else read_json(root, EVIDENCE / "conflicts.json")
    records = data.get("conflicts", [])
    ids = [r.get("conflict_id") for r in records]
    historic_f = re.findall(r"^\| (F\d{2}) \|", "\n".join(lines(root, "docs/reviews/M0-00/REVIEW_REPORT.md")), re.M)
    historic_r = re.findall(r"^\| (R\d{2}) \|", "\n".join(lines(root, "docs/reviews/M0-00/RISK_REGISTER.md")), re.M)
    need(set(historic_f) == {f"F{i:02d}" for i in range(1, 14)}, "historical F01-F13 differ", errors)
    need(set(historic_r) == {f"R{i:02d}" for i in range(1, 18)}, "historical R01-R17 differ", errors)
    need(len(ids) == len(set(ids)) and set(historic_f + historic_r) <= set(ids), "historical F/R coverage incomplete/duplicated", errors)
    for record in records:
        cid = record.get("conflict_id", "unknown")
        need(record.get("status") not in {"resolved", "closed", "approved", "cleared"}, cid + ": unresolved scope automatically closed", errors)
        if cid in historic_f + historic_r:
            need(record.get("status") == "open", cid + ": historical finding/risk must remain open", errors)
        need(bool(record.get("required_approval")) and bool(record.get("followup_tasks")), cid + ": approval/follow-up boundary missing", errors)
        for entry in record.get("evidence", []):
            valid_span(root, entry, errors, cid)
    document = "\n".join(lines(root, "docs/reviews/M0-01/CONFLICT_REGISTER.md"))
    need(all(cid in document for cid in ids), "conflict Markdown omits registered IDs", errors)
    return result(errors, finding_ids=historic_f, risk_ids=historic_r, conflict_count=len(records),
                  status_counts=dict(Counter(r.get("status") for r in records)))


def heading_anchors(text):
    anchors, seen = set(), Counter()
    for line in text.splitlines():
        match = re.match(r"^ {0,3}#{1,6}\s+(.+?)(?:\s+#+)?$", line)
        if match:
            title = re.sub(r"<[^>]+>", "", match[1]).replace(chr(96), "").replace("*", "").replace("~", "")
            slug = "".join(ch for ch in title.lower() if ch in "-_ " or
                           not unicodedata.category(ch).startswith(("P", "S"))).replace(" ", "-")
            suffix = seen[slug]
            seen[slug] += 1
            anchors.add(slug + (f"-{suffix}" if suffix else ""))
        anchors.update(re.findall(r"<(?:a|span)\s+[^>]*(?:id|name)=[\"']([^\"']+)[\"']", line, re.I))
    return anchors


def check_destination(root, origin, destination):
    """No remote fetch; line anchors and GFM heading/HTML anchors are local."""
    target = destination.strip()
    if target.startswith("<"):
        target = target[1:target.index(">")]
    else:
        target = re.split(r"\s+[\"']", target, maxsplit=1)[0]
    if re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", target) or target.startswith("//"):
        return "", True, False
    parsed = urlsplit(target)
    part, fragment = unquote(parsed.path), unquote(parsed.fragment)
    path = (root / part.lstrip("/")) if part.startswith("/") else (origin.parent / part if part else origin)
    path = path.resolve()
    if not path.is_relative_to(root.resolve()):
        return "local link escapes repository", False, bool(fragment)
    if not path.exists():
        return "local link target missing", False, bool(fragment)
    if fragment:
        if not path.is_file():
            return "anchor target is not a file", False, True
        text = path.read_text(encoding="utf-8-sig")
        match = re.fullmatch(r"L(\d+)(?:-L?(\d+))?", fragment, re.I)
        if match:
            start, end = int(match[1]), int(match[2] or match[1])
            if not 1 <= start <= end <= len(text.splitlines()):
                return "line anchor out of range", False, True
        elif fragment not in heading_anchors(text):
            return "heading/HTML anchor missing", False, True
    return "", False, bool(fragment)


def check_markdown_links(root, files=None):
    errors, checked, anchors, external = [], 0, 0, 0
    markdowns = [p for p in (files if files is not None else repository_files(root)) if p.endswith(".md") and (root / p).is_file()]
    for rel in markdowns:
        raw = (root / rel).read_text(encoding="utf-8-sig")
        references = {m[1].strip().casefold(): m[2].strip() for m in re.finditer(r"^ {0,3}\[([^\]]+)\]:\s*(\S+)", raw, re.M)}
        origin, fence = root / rel, None
        for number, line in enumerate(raw.splitlines(), 1):
            marker = re.match(r"^\s*(" + chr(96) + r"{3,}|~{3,})", line)
            if marker:
                if fence is None:
                    fence = marker[1][0]
                elif fence == marker[1][0]:
                    fence = None
                continue
            if fence:
                continue
            if rel == "CHATGPT_KNOWLEDGE_PACK.md":
                embedded = re.match(r"^## 来源：(.+)$", line)
                if embedded:
                    origin = root / embedded[1].strip()
                elif line.startswith("## 未内嵌的原始证据"):
                    origin = root / rel
            clean = re.sub(chr(96) + r"+[^" + chr(96) + r"]*" + chr(96) + "+", "", line)
            destinations = [m[1] for m in re.finditer(r"!?\[[^\]\n]*\]\((<[^>]*>|[^)\n]*)\)", clean)]
            for match in re.finditer(r"!?\[([^\]\n]+)\]\[([^\]\n]*)\]", clean):
                ref = (match[2] or match[1]).strip().casefold()
                if ref not in references:
                    errors.append(f"{rel}:{number}: undefined Markdown reference")
                else:
                    destinations.append(references[ref])
            for destination in destinations:
                rule, is_external, has_anchor = check_destination(root, origin, destination)
                external += is_external
                if not is_external:
                    checked += 1
                    anchors += has_anchor
                if rule:
                    errors.append(f"{rel}:{number}: {rule}")
    return result(errors, markdown_files=len(markdowns), local_targets_checked=checked, local_anchors_checked=anchors,
                  external_url_occurrences_not_probed=external,
                  parser_scope="Inline/reference links outside code; GFM headings/HTML IDs/line anchors; snapshot uses original source directories.")


def resolve_json_path(root, source_root, value, local_original=False):
    if Path(value).is_absolute():
        return Path(value)
    if local_original or value.startswith(("repository/", "word/")) or value == "manifest_sha256.txt":
        return source_root / value
    return root / value


def check_json_references(root, source_root, files):
    errors, references, spans, historical_mappings = [], 0, 0, []
    path_keys = {"path", "source_path", "repository_path", "original_path", "mapped_path",
                 "input_evidence_path", "word_path", "markdown_path"}
    json_files = [p for p in files if p.endswith(".json") and (root / p).is_file() and
                  p != (EVIDENCE / "validation_results.json").as_posix()]

    def verify(value, obj, label, key):
        nonlocal references
        if not value or re.match(r"^[a-z]+://", value, re.I):
            return
        if (label == "docs/reviews/M0-00/evidence/input_snapshot.json/original_package_manifest" and
                key == "path" and value == "../manifest_sha256.txt"):
            # M0-00 ran inside the original package's repository/ directory.
            # Preserve the historical JSON; its ../ path means the package root.
            path = source_root / "manifest_sha256.txt"
            matches = path.is_file() and sha(path.read_bytes()) == obj.get("sha256")
            need(matches, label + ": historical package manifest hash differs", errors)
            historical_mappings.append({"historical_json": "docs/reviews/M0-00/evidence/input_snapshot.json",
                                        "pointer": "original_package_manifest/path", "original_relative_path": value,
                                        "resolution_context": "Original source package repository/ working directory",
                                        "resolved_source_path": str(path), "registered_sha256_matches": matches})
        else:
            path = resolve_json_path(root, source_root, value, obj.get("layer") == "original" and key == "path")
        references += 1
        if not path.exists():
            errors.append(label + ": local JSON path missing (" + key + ")")

    def walk(obj, label):
        nonlocal spans
        if isinstance(obj, dict):
            for key, value in obj.items():
                if key in path_keys and isinstance(value, str):
                    verify(value, obj, label, key)
                elif key in {"evidence", "deliverables", "tracked_reference_images", "original_source_images"}:
                    for candidate in (value if isinstance(value, list) else [value]):
                        if isinstance(candidate, str) and re.fullmatch(r"(?:docs/|scripts/|[A-Z_]+\.md)[^\s]*", candidate):
                            verify(candidate, obj, label, key)
            if isinstance(obj.get("path"), str) and any(k in obj for k in ("line", "line_start", "start_line")):
                valid_span(root, obj, errors, label)
                spans += 1
            for key, value in obj.items():
                walk(value, label + "/" + key)
        elif isinstance(obj, list):
            for index, item in enumerate(obj):
                walk(item, label + "/" + str(index))

    for path in json_files:
        walk(read_json(root, path), path)
    return result(errors, json_files=len(json_files), local_paths_checked=references, line_reference_objects_checked=spans,
                  historical_relative_path_mappings=historical_mappings,
                  limitation="Declared path/evidence/span fields checked; free-form historical prose is not a machine path.")


def snapshot_sources(root):
    tree = ast.parse((root / "scripts/build_chatgpt_pack.py").read_text(encoding="utf-8"))
    assignments = [n for n in tree.body if isinstance(n, ast.Assign) and
                   any(isinstance(t, ast.Name) and t.id == "SOURCES" for t in n.targets)]
    return ast.literal_eval(assignments[0].value)


def check_knowledge_pack(root):
    errors, verified = [], []
    sources = snapshot_sources(root)
    pack = (root / "CHATGPT_KNOWLEDGE_PACK.md").read_text(encoding="utf-8")
    index = re.findall(r"^- (.+) SHA256 前16位: ([0-9a-f]{16})$", pack, re.M)
    markers = list(re.finditer(r"^## 来源：([^\n]+)\n\n", pack, re.M))
    need(len(sources) == len(index) == len(markers) == 18 and len(set(sources)) == 18, "18 unique source/index/body blocks required", errors)
    need([p for p, _ in index] == sources and [m[1] for m in markers] == sources, "knowledge index/body order differs", errors)
    for number, path in enumerate(sources):
        body = (root / path).read_text(encoding="utf-8")
        digest = sha(body.encode("utf-8"))
        need(number < len(index) and index[number] == (path, digest[:16]), "normalized snapshot hash differs: " + path, errors)
        if number < len(markers):
            stop = markers[number + 1].start() if number + 1 < len(markers) else len(pack)
            embedded = pack[markers[number].end():stop]
            if number + 1 < len(markers):
                embedded = re.sub(r"\n+---\n*$", "", embedded)
            else:
                embedded = embedded.split("\n## 未内嵌的原始证据", 1)[0]
            need(embedded.strip() == body.strip(), "snapshot body differs: " + path, errors)
        verified.append({"path": path, "normalized_utf8_sha256": digest, "index_hash_prefix": digest[:16]})
    head = re.search(r"^- Git HEAD：([0-9a-f]{40})$", pack, re.M)
    need(head is not None, "snapshot generation HEAD absent", errors)
    if head:
        need(git(root, "cat-file", "-e", head[1] + "^{commit}", check=False).returncode == 0, "snapshot HEAD not a real commit", errors)
    return result(errors, source_count=len(sources), sources=verified, generation_head=head[1] if head else None,
                  hash_convention="Universal-newline text re-encoded UTF-8; distinct from raw byte SHA-256.")


SECRET_PATTERNS = {
    "private_key_header": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    "github_token": re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{30,})\b"),
    "openai_style_token": re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{24,}\b"),
    "aws_access_key": re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b"),
    "credential_url": re.compile(r"\b(?:postgres(?:ql)?|mysql|redis|https?)://[^\s/:<>]+:[^\s/@<>]{8,}@", re.I),
    "mainland_personal_id": re.compile(r"\b[1-9]\d{16}[\dXx]\b"),
    "mainland_mobile_number": re.compile(r"\b1[3-9]\d{9}\b"),
}


def credential_findings(text, path):
    """Never return matched data, only rule/path/line."""
    return [{"path": path, "rule": name, "line": text.count("\n", 0, match.start()) + 1}
            for name, pattern in SECRET_PATTERNS.items() for match in pattern.finditer(text)]


def check_sensitive_files(root, files):
    errors, findings, xml_members, scanned = [], [], 0, 0
    forbidden = {".pem", ".key", ".p12", ".pfx", ".sqlite", ".sqlite3", ".db", ".log", ".pkl", ".pickle", ".parquet"}
    for path in files:
        local = root / path
        if not local.is_file():
            continue
        pieces = {p.lower() for p in Path(path).parts}
        if local.suffix.lower() in forbidden or pieces & {"secrets", "private"} or (local.name.startswith(".env") and local.name != ".env.example"):
            findings.append({"path": path, "rule": "private_or_credential_filename"})
        if local.suffix.lower() == ".docx":
            with zipfile.ZipFile(local) as archive:
                for member in archive.namelist():
                    if member.endswith(".xml"):
                        findings.extend(credential_findings(archive.read(member).decode("utf-8"), path + "::" + member))
                        xml_members += 1
            scanned += 1
        else:
            try:
                body = local.read_text(encoding="utf-8-sig")
            except UnicodeDecodeError:
                continue
            findings.extend(credential_findings(body, path))
            scanned += 1
    need(not findings, "sensitive/private filename or credential pattern detected; see path/rule-only findings", errors)
    return result(errors, files_scanned=scanned, word_xml_members_scanned=xml_members, findings=findings,
                  limitation="Pattern scan cannot prove absence of every private fact or secret; no matched content emitted.")


def check_task_status(root):
    errors = []
    path = root / EVIDENCE / "task_record.json"
    need(path.is_file(), "M0-01 task_record.json missing", errors)
    if path.is_file():
        record = read_json(root, EVIDENCE / "task_record.json")
        need(record.get("human_acceptance_status") == "not_reviewed", "M0-01 human acceptance self-approved", errors)
        need(record.get("implementation_status") == "not_applicable" and record.get("deployment_status") == "not_run",
             "M0-01 implementation/deployment overstated", errors)
        for key in ("reviewer", "accepted_by", "accepted_at", "acceptance_evidence", "human_reviewer",
                    "human_accepted_at", "human_acceptance_evidence"):
            need(record.get(key) is None, "M0-01 nonexistent acceptance field filled: " + key, errors)
    approval = read_json(root, EVIDENCE / "approval_record.json")
    need(approval.get("comment_id") == 6194460372 and approval.get("author") == "wz901943-cmyk" and
         approval.get("created_at_utc") == "2026-10-15T14:26:51Z", "prerequisite comment identity differs", errors)
    need(bool(approval.get("accepted_scope")) and bool(approval.get("authorized_scope")) and bool(approval.get("not_approved")),
         "recorded prerequisite scope/boundaries absent", errors)
    return result(errors, m0_01_human_acceptance="not_reviewed",
                  provenance="Saved comment checked offline against recorded event; no independent GitHub refetch by this script.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=EVIDENCE / "validation_results.json")
    args = parser.parse_args()
    started = datetime.now(timezone.utc)
    source_root = args.source_root.resolve(strict=True)
    output = args.output if args.output.is_absolute() else ROOT / args.output
    checks = []

    def run(name, function):
        begin = datetime.now(timezone.utc)
        try:
            outcome = function()
        except Exception as exc:
            outcome = result([name + ": check could not complete (" + type(exc).__name__ + ")"])
        checks.append({"check": name, "started_at_utc": begin.isoformat(),
                       "finished_at_utc": datetime.now(timezone.utc).isoformat(), **outcome})

    try:
        base, imported = git_tree(ROOT, BASELINE), git_tree(ROOT, IMPORT)
        context, files = read_json(ROOT, EVIDENCE / "baseline_context.json"), repository_files(ROOT)
    except Exception as exc:
        checks.append({"check": "read_pinned_inputs", "passed": False,
                       "errors": ["Pinned input unavailable (" + type(exc).__name__ + ")"]})
    else:
        run("decision_source_and_requirement_traceability", lambda: check_decisions(ROOT))
        run("source_inventory_and_58_baseline_objects", lambda: check_source_registers(ROOT, source_root, base, imported))
        run("historical_24_inputs_9_outputs_8_unchanged_files", lambda: check_history(ROOT, source_root, base, imported))
        run("working_tree_protection_allowlist_and_whitespace", lambda: check_scope(ROOT, base, context))
        run("five_word_archives_and_ui_source_gaps", lambda: check_word(ROOT, source_root, base))
        run("historical_13_findings_and_17_risks", lambda: check_conflicts(ROOT))
        run("all_repository_markdown_links_and_anchors", lambda: check_markdown_links(ROOT, files))
        run("all_json_local_paths_and_source_lines", lambda: check_json_references(ROOT, source_root, files))
        run("18_knowledge_snapshot_bodies_and_normalized_hashes", lambda: check_knowledge_pack(ROOT))
        run("credential_private_patterns_including_word_xml", lambda: check_sensitive_files(ROOT, files))
        run("separate_task_start_and_human_acceptance_states", lambda: check_task_status(ROOT))
    passed = all(c.get("passed") is True for c in checks)
    report = {"schema_version": "1.0", "task_id": "M0-01", "baseline_commit": BASELINE, "import_commit": IMPORT,
              "scope": "M0-01 document/provenance/structural validation only", "status": "passed" if passed else "failed",
              "started_at_utc": started.isoformat(), "finished_at_utc": datetime.now(timezone.utc).isoformat(),
              "command": [sys.executable, *sys.argv], "cwd": str(ROOT), "source_root": str(source_root),
              "environment": {"python": sys.version, "executable": sys.executable, "platform": platform.platform(),
                              "git": git(ROOT, "--version").stdout.decode().strip()},
              "checks": checks, "failed_checks": [c["check"] for c in checks if not c.get("passed")],
              "business_tests": "not_applicable", "build": "not_applicable", "database_migrations": "not_applicable",
              "ui_device_preview": "not_applicable", "wechat_platform_integration": "not_applicable",
              "deployment": "not_run", "human_acceptance": "not_reviewed", "reviewer": None, "accepted_at": None,
              "limitations": [
                  "No semantic equivalence, business correctness, legal qualification or release approval established.",
                  "External URLs not probed; saved approval metadata checked offline against the recorded event.",
                  "Word CRC/XML/media inspection is not rendering or layout review; original archives remain unchanged.",
                  "M0-02+ and unresolved scope/security/authorization risks remain open; a pass authorizes no downstream work.",
                  "Output excludes its own hash; current hashes describe this checked worktree, not a future commit.",
              ]}
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"status": report["status"], "check_count": len(checks),
                      "failed_checks": report["failed_checks"], "output": str(output)}, ensure_ascii=False))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
