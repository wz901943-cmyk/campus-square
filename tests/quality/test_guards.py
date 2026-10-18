"""Mutate temporary materials to prove meaningful regressions block delivery."""

import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml
from quality import LOCKS, Runner, evaluate_osv
from quality_guards import (
    GateError,
    check_contract,
    check_knowledge_pack,
    check_trace,
    check_workflow,
    read_json,
    scan_secrets,
)

ROOT = Path(__file__).resolve().parents[2]


def test_original_contract_and_all_recorded_examples_pass():
    assert check_contract(ROOT)["schemas"] == 68


def copy_files(root, paths):
    for relative in paths:
        target = root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / relative, target)


@pytest.mark.parametrize(
    "change",
    ["missing_decision", "unknown_decision", "unknown_task", "unlinked_code", "missing_layer"],
)
def test_missing_or_unknown_requirement_link_blocks(tmp_path, change):
    copy_files(
        tmp_path,
        ["docs/requirements/DECISION_MATRIX.md", "docs/reviews/M0-00/TASK_EXECUTION_ORDER.md"],
    )
    manifest = read_json(ROOT / ".quality/requirements.json")
    paths = ["services/api/src/campus_api/main.py"]
    if change == "missing_decision":
        manifest["checks"][0]["decisions"] = []
    elif change == "unknown_decision":
        manifest["checks"][0]["decisions"] = ["D999"]
    elif change == "unknown_task":
        manifest["checks"][0]["task"] = "M0-99"
    elif change == "unlinked_code":
        manifest["checks"][0]["paths"] = ["no-matching-code"]
    else:
        manifest["test_layers"].pop()
    with pytest.raises(GateError, match="TRACE_"):
        check_trace(tmp_path, paths, manifest)


@pytest.mark.parametrize(
    "change", ["anonymous_id", "profile_identity", "open_object", "weakened_negative"]
)
def test_identity_contract_regressions_block(tmp_path, change):
    paths = [
        "docs/reviews/M0-06/contract_schemas.json",
        "docs/reviews/M0-06/evidence/validate.py",
        "docs/reviews/M0-06/evidence/synthetic_examples.json",
        "docs/reviews/M0-06/evidence/negative_schema_examples.json",
    ]
    copy_files(tmp_path, paths)
    path = tmp_path / paths[0]
    schemas = read_json(path)
    if change == "anonymous_id":
        schemas["$defs"]["AnonymousPostActor"]["properties"]["user_id"] = {"type": "string"}
    elif change == "profile_identity":
        schemas["$defs"]["ProfileView"]["properties"]["student_number"] = {"type": "string"}
    elif change == "open_object":
        schemas["$defs"]["PostView"]["additionalProperties"] = True
    else:
        negative_path = tmp_path / paths[3]
        negatives = read_json(negative_path)
        negatives["cases"][0]["schema"] = "Empty"
        negatives["cases"][0]["value"] = {}
        negative_path.write_text(json.dumps(negatives), "utf-8")
    path.write_text(json.dumps(schemas), "utf-8")
    with pytest.raises(GateError, match="CONTRACT_FAILED"):
        check_contract(tmp_path)


@pytest.mark.parametrize("kind", ["token", "private_key", "url", "assignment", "private_file"])
def test_secret_diagnostics_never_echo_value(tmp_path, kind):
    values = {
        "token": "gh" + "p_" + "Z" * 36,
        "private_key": "-----BEGIN " + "PRIVATE KEY-----",
        "url": "postgresql://synthetic:" + "fake-only-password@localhost/db",
        "assignment": 'client_secret = "' + "synthetic-only-value-" * 3 + '"',
        "private_file": "synthetic-only-private-file",
    }
    path = ".env" if kind == "private_file" else "input.txt"
    (tmp_path / path).write_text(values[kind], "utf-8")
    with pytest.raises(GateError) as error:
        scan_secrets(tmp_path, [path])
    assert values[kind] not in str(error.value)
    assert "SECRET_DETECTED" in str(error.value)


@pytest.mark.parametrize(
    "response",
    [
        {},
        {"results": []},
        {"results": [{"error": "unavailable"}]},
        {"results": [{"next_page_token": "more"}]},
        {"results": [{"vulns": [{"id": "SYNTHETIC"}]}]},
        {"results": [{"vulns": None}]},
    ],
)
def test_unavailable_partial_or_vulnerable_advisory_is_failure(response):
    with pytest.raises(GateError, match="AUDIT_"):
        evaluate_osv(response, 1)


def test_empty_advisory_result_is_valid_only_with_matching_denominator():
    assert evaluate_osv({"results": [{}]}, 1) == {"packages": 1, "known_vulnerabilities": 0}


@pytest.mark.parametrize(
    "change", ["write_permission", "mutable_action", "ignored_failure", "persistent_token"]
)
def test_workflow_privilege_or_bypass_regression_blocks(tmp_path, change):
    copy_files(tmp_path, [".github/workflows/quality.yml", ".quality/toolchain.json"])
    path = tmp_path / ".github/workflows/quality.yml"
    workflow = yaml.safe_load(path.read_text("utf-8"))
    if change == "write_permission":
        workflow["permissions"]["contents"] = "write"
    elif change == "mutable_action":
        workflow["jobs"]["quality"]["steps"][0]["uses"] = "actions/checkout@main"
    elif change == "ignored_failure":
        workflow["jobs"]["quality"]["steps"][3]["continue-on-error"] = True
    else:
        workflow["jobs"]["quality"]["steps"][0]["with"]["persist-credentials"] = True
    path.write_text(yaml.safe_dump(workflow), "utf-8")
    with pytest.raises(GateError, match="CI_"):
        check_workflow(tmp_path)


def test_nonzero_child_blocks_and_keeps_only_private_diagnostics(tmp_path):
    runner = Runner(tmp_path, tmp_path / "results")
    with pytest.raises(GateError, match="COMMAND_FAILED"):
        runner.command("reject", [sys.executable, "-c", "raise SystemExit(7)"])
    assert runner.records[-1]["exit_code"] == 7
    assert runner.records[-1]["status"] == "failed"


def test_missing_tool_is_not_skipped(tmp_path):
    runner = Runner(tmp_path, tmp_path / "results")
    with pytest.raises(GateError, match="TOOL_MISSING"):
        runner.command("missing", ["campus-synthetic-nonexistent-tool"])


def test_timed_out_child_records_failure(tmp_path, monkeypatch):
    def timed_out(*args, **kwargs):
        raise subprocess.TimeoutExpired("synthetic", 1)

    runner = Runner(tmp_path, tmp_path / "results")
    monkeypatch.setattr(subprocess, "run", timed_out)
    with pytest.raises(GateError, match="COMMAND_TIMEOUT"):
        runner.command("timeout", [sys.executable, "-c", "pass"])
    assert runner.records[-1]["status"] == "failed"
    assert runner.records[-1]["exit_code"] is None


def test_secret_failure_propagates_to_cli_exit_and_safe_artifact(tmp_path):
    copy_files(tmp_path, ["scripts/quality.py", "scripts/quality_guards.py", ".gitignore", *LOCKS])
    subprocess.run(["git", "init", "--quiet", str(tmp_path)], check=True)
    subprocess.run(
        [
            "git",
            "-C",
            str(tmp_path),
            "-c",
            "user.name=Synthetic",
            "-c",
            "user.email=synthetic@example.invalid",
            "commit",
            "--quiet",
            "--allow-empty",
            "-m",
            "synthetic gate probe",
        ],
        check=True,
    )
    value = "gh" + "p_" + "Z" * 36
    (tmp_path / "synthetic.txt").write_text(value, "utf-8")
    result = subprocess.run(
        [sys.executable, str(tmp_path / "scripts/quality.py"), "--group", "guards"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 1
    report = read_json(tmp_path / ".quality-results/guards.json")
    assert report["status"] == "failed"
    assert value not in json.dumps(report) + result.stdout + result.stderr
    assert "SECRET_DETECTED" in report["failure"]


def test_knowledge_pack_changed_source_blocks(tmp_path):
    copy_files(tmp_path, ["scripts/build_chatgpt_pack.py", "CHATGPT_KNOWLEDGE_PACK.md"])
    # All 18 source paths come from the original, guarded generator.
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "source_list", ROOT / "scripts/build_chatgpt_pack.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    copy_files(tmp_path, module.SOURCES)
    source = tmp_path / "PROJECT_PROGRESS.md"
    source.write_text(source.read_text("utf-8") + "\nsynthetic stale snapshot probe\n", "utf-8")
    with pytest.raises(GateError, match="KNOWLEDGE_"):
        check_knowledge_pack(tmp_path)
