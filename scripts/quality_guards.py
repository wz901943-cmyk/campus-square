"""Fail-closed engineering guards; diagnostics never contain source values."""

from __future__ import annotations

import fnmatch
import hashlib
import importlib.util
import json
import re
import subprocess
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator, FormatChecker


class GateError(ValueError):
    """A safe diagnostic code, without arbitrary source text."""


def need(condition: object, code: str) -> None:
    if not condition:
        raise GateError(code)


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def repository_files(root: Path) -> list[str]:
    data = subprocess.check_output(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"], cwd=root
    )
    return sorted(set(p for p in data.decode("utf-8").split("\0") if p))


def check_trace(root: Path, paths: list[str], manifest: dict[str, Any]) -> dict[str, int]:
    decisions = set(
        re.findall(
            r"\bD\d{3}\b", (root / "docs/requirements/DECISION_MATRIX.md").read_text("utf-8")
        )
    )
    tasks = set(
        re.findall(
            r"\bM0-\d{2}\b",
            (root / "docs/reviews/M0-00/TASK_EXECUTION_ORDER.md").read_text("utf-8"),
        )
    )
    rows = manifest["checks"]
    need(bool(rows), "TRACE_EMPTY")
    ids: set[str] = set()
    for row in rows:
        need(row["id"] not in ids, "TRACE_DUPLICATE")
        ids.add(row["id"])
        need(bool(row["decisions"]) and set(row["decisions"]) <= decisions, "TRACE_DECISION")
        need(row["task"] in tasks and row["task"] == "M0-12", "TRACE_TASK")
        need(bool(row["paths"]), "TRACE_PATHS")
        need(bool(row["evidence"]), "TRACE_EVIDENCE")
    active = [
        p
        for p in paths
        if p.startswith(("services/", "apps/", "tests/"))
        and Path(p).suffix in {".py", ".ts", ".dart"}
        or p in {"scripts/quality.py", "scripts/quality_guards.py"}
    ]
    for path in active:
        need(
            any(fnmatch.fnmatchcase(path, pattern) for row in rows for pattern in row["paths"]),
            "TRACE_UNLINKED_CODE",
        )
    need(len(manifest["test_layers"]) == 6, "TRACE_SIX_LAYERS")
    need(
        {r["layer"] for r in manifest["test_layers"]}
        == {"unit", "interface", "database", "component", "end_to_end", "regression"},
        "TRACE_LAYER_NAMES",
    )
    return {"checks": len(rows), "code_files": len(active), "test_layers": 6}


SECRET_PATTERNS = {
    "PRIVATE_KEY": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    "GITHUB_TOKEN": re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{50,})\b"),
    "AWS_ACCESS_KEY": re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b"),
    "CREDENTIAL_URL": re.compile(
        r"\b(?:https?|postgres(?:ql)?|redis|amqps?)://[^\s/:@]+:[^\s/@${}<>]+@"
    ),
    "ASSIGNED_CREDENTIAL": re.compile(
        r"(?i)\b(?:api[_-]?key|access[_-]?token|client[_-]?secret|password)\s*[=:]\s*[\"']([A-Za-z0-9_+/=-]{24,})[\"']"
    ),
}


def scan_secrets(root: Path, paths: list[str]) -> dict[str, Any]:
    findings = []
    binary_files = 0
    for relative in paths:
        path = root / relative
        need(
            not path.is_symlink() and path.resolve().is_relative_to(root.resolve()),
            "SECRET_PATH_ESCAPE",
        )
        need(path.is_file(), "SECRET_MISSING_FILE")
        if (
            path.name.startswith(".env")
            and path.name != ".env.example"
            or path.suffix.lower()
            in {".key", ".pem", ".p12", ".pfx", ".jks", ".keystore", ".mobileprovision"}
        ):
            findings.append({"path": relative, "line": 0, "rule": "PRIVATE_FILE"})
        raw = path.read_bytes()
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            binary_files += 1
            continue
        for number, line in enumerate(text.splitlines(), 1):
            for rule, pattern in SECRET_PATTERNS.items():
                if pattern.search(line):
                    findings.append({"path": relative, "line": number, "rule": rule})
    # Only locations and rule IDs, never the matching values or excerpts.
    need(not findings, "SECRET_DETECTED:" + json.dumps(findings, ensure_ascii=True))
    return {"files": len(paths), "binary_files_not_content_scanned": binary_files, "findings": 0}


def check_contract(root: Path) -> dict[str, int]:
    base = root / "docs/reviews/M0-06"
    schemas = read_json(base / "contract_schemas.json")
    spec = importlib.util.spec_from_file_location(
        "m006_contract_shapes", base / "evidence/validate.py"
    )
    need(spec is not None and spec.loader is not None, "CONTRACT_CHECKER_MISSING")
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    try:
        module.check_closed_shapes(schemas)
        # Public identity projections are exact approved whitelists, including nested refs.
        expected = {
            "PublicActor": {"kind", "profile_ref", "display_name", "avatar_file_ref"},
            "AnonymousPostActor": {"kind", "post_ref", "display_name"},
            "ProfileView": {"profile_ref", "nickname", "bio", "avatar_file_ref"},
            "NotificationView": {"notification_ref", "kind", "safe_summary", "resource_ref"},
        }
        for name, fields in expected.items():
            need(set(schemas["$defs"][name]["properties"]) == fields, "CONTRACT_IDENTITY_FIELDS")
        examples = read_json(base / "evidence/synthetic_examples.json")
        negatives = read_json(base / "evidence/negative_schema_examples.json")
        for case in examples["examples"]:
            validator = Draft202012Validator(
                {"$defs": schemas["$defs"], "$ref": "#/$defs/" + case["schema"]},
                format_checker=FormatChecker(),
            )
            need(validator.is_valid(case["value"]), "CONTRACT_POSITIVE")
        for case in negatives["cases"]:
            validator = Draft202012Validator(
                {"$defs": schemas["$defs"], "$ref": "#/$defs/" + case["schema"]},
                format_checker=FormatChecker(),
            )
            need(not validator.is_valid(case["value"]), "CONTRACT_NEGATIVE_ACCEPTED")
    except Exception as error:
        raise GateError("CONTRACT_FAILED") from error
    return {
        "schemas": len(schemas["$defs"]),
        "positive_examples": len(examples["examples"]),
        "negative_examples": len(negatives["cases"]),
    }


def check_workflow(root: Path) -> dict[str, int]:
    data = yaml.safe_load((root / ".github/workflows/quality.yml").read_text("utf-8"))
    # YAML 1.1 treats 'on' as True; quote it in the source to remove ambiguity.
    need(set(data["on"]) == {"pull_request", "push", "workflow_dispatch"}, "CI_EVENTS")
    need(data["permissions"] == {"contents": "read"}, "CI_PERMISSIONS")
    pins = read_json(root / ".quality/toolchain.json")["actions"]
    jobs = data["jobs"]
    need(set(jobs) == {"quality"}, "CI_JOBS")
    job = jobs["quality"]
    need(job["runs-on"] == "ubuntu-24.04" and job["timeout-minutes"] <= 30, "CI_RUNNER")
    need("permissions" not in job and "environment" not in job, "CI_PRIVILEGE_OVERRIDE")
    count = 0
    for step in job["steps"]:
        need(not step.get("continue-on-error"), "CI_IGNORED_FAILURE")
        if "uses" in step:
            action, sha = step["uses"].split("@")
            need(
                action in pins
                and sha == pins[action]["sha"]
                and re.fullmatch(r"[a-f0-9]{40}", sha),
                "CI_ACTION_PIN",
            )
            count += 1
            if action == "actions/checkout":
                need(step["with"]["persist-credentials"] is False, "CI_PERSIST_CREDENTIALS")
    text = (root / ".github/workflows/quality.yml").read_text("utf-8")
    need(
        "secrets." not in text and "pull_request_target" not in text and "|| true" not in text,
        "CI_UNSAFE_EXECUTION",
    )
    return {"jobs": 1, "pinned_actions": count}


def check_knowledge_pack(root: Path) -> dict[str, int]:
    spec = importlib.util.spec_from_file_location(
        "pack_sources", root / "scripts/build_chatgpt_pack.py"
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    # The generator is guarded by __main__; importing must not write artifacts.
    spec.loader.exec_module(module)
    pack = (root / "CHATGPT_KNOWLEDGE_PACK.md").read_text("utf-8")
    sources = module.SOURCES
    for relative in sources:
        source = (root / relative).read_text("utf-8")
        need(source in pack, "KNOWLEDGE_BODY")
        digest = hashlib.sha256(source.encode("utf-8")).hexdigest()[:16]
        need(f"{relative} SHA256 前16位: {digest}" in pack, "KNOWLEDGE_HASH")
    return {"sources": len(sources)}
