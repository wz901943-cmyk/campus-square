"""One local/CI entrypoint. Nonzero/timeout/missing tools all block the gate."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from uuid import uuid4

import httpx
import yaml
from quality_guards import (
    GateError,
    check_contract,
    check_knowledge_pack,
    check_trace,
    check_workflow,
    need,
    read_json,
    repository_files,
    scan_secrets,
)

ROOT = Path(__file__).resolve().parents[1]
LOCKS = [
    "uv.lock",
    "package-lock.json",
    "apps/admin/package-lock.json",
    "apps/mobile/pubspec.lock",
    "apps/mobile/android/app/gradle.lockfile",
]


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def engineering_inputs(root: Path) -> dict[str, str]:
    return {
        p: digest(root / p)
        for p in repository_files(root)
        if p.startswith(("services/", "apps/", "tests/", ".quality/", ".github/workflows/"))
        or p
        in {
            "scripts/quality.py",
            "scripts/quality_guards.py",
            "pyproject.toml",
            "package.json",
            ".prettierrc.json",
        }
    }


def evaluate_osv(response: Any, count: int) -> dict[str, int]:
    need(isinstance(response, dict) and isinstance(response.get("results"), list), "AUDIT_RESPONSE")
    results = response["results"]
    need(len(results) == count, "AUDIT_INCOMPLETE")
    for result in results:
        need(
            isinstance(result, dict) and not set(result) - {"vulns", "next_page_token"},
            "AUDIT_RESULT",
        )
        need(not result.get("next_page_token"), "AUDIT_PAGINATION_REQUIRES_REVIEW")
        need(isinstance(result.get("vulns", []), list), "AUDIT_VULNS_TYPE")
        need(not result.get("vulns"), "AUDIT_VULNERABILITY")
    return {"packages": count, "known_vulnerabilities": 0}


def pub_audit(root: Path) -> dict[str, int]:
    packages = yaml.safe_load((root / "apps/mobile/pubspec.lock").read_text("utf-8"))["packages"]
    queries = []
    sdk_count = 0
    for name, item in packages.items():
        if item["source"] == "sdk":
            sdk_count += 1
            continue
        need(
            item["source"] == "hosted" and item["description"]["url"] == "https://pub.dev",
            "AUDIT_UNSUPPORTED_SOURCE",
        )
        queries.append({"version": item["version"], "package": {"name": name, "ecosystem": "Pub"}})
    need(bool(queries), "AUDIT_EMPTY_PUB")
    # Sends only public package names/versions, never source, env or credentials.
    with httpx.Client(timeout=45) as client:
        response = client.post("https://api.osv.dev/v1/querybatch", json={"queries": queries})
        response.raise_for_status()
        result = evaluate_osv(response.json(), len(queries))
    return {**result, "sdk_packages_outside_advisory_scan": sdk_count}


class Runner:
    def __init__(self, root: Path, output: Path) -> None:
        self.root = root
        self.output = output
        self.records: list[dict[str, Any]] = []
        self.private = root / ".quality-private"
        self.private.mkdir(exist_ok=True)
        output.mkdir(parents=True, exist_ok=True)

    def command(self, name: str, args: list[str], cwd: str = ".", timeout: int = 300) -> None:
        program = shutil.which(args[0])
        need(program is not None, "TOOL_MISSING:" + args[0])
        assert program is not None
        started = time.monotonic()
        task_temp = self.private / "tmp"
        task_temp.mkdir(exist_ok=True)
        process_env = dict(
            os.environ, TEMP=str(task_temp), TMP=str(task_temp), TMPDIR=str(task_temp)
        )
        try:
            result = subprocess.run(
                [program, *args[1:]],
                cwd=self.root / cwd,
                capture_output=True,
                timeout=timeout,
                env=process_env,
            )
        except subprocess.TimeoutExpired as error:
            (self.private / (name + ".txt")).write_bytes(
                (error.stdout or b"") + (error.stderr or b"")
            )
            self.records.append(
                {
                    "check": name,
                    "argv": args,
                    "cwd": cwd,
                    "exit_code": None,
                    "status": "failed",
                    "code": "COMMAND_TIMEOUT",
                }
            )
            raise GateError("COMMAND_TIMEOUT:" + name) from error
        raw = result.stdout + result.stderr
        # Raw child diagnostics can include source excerpts. Keep private and never upload.
        (self.private / (name + ".txt")).write_bytes(raw)
        record = {
            "check": name,
            "argv": args,
            "cwd": cwd,
            "exit_code": result.returncode,
            "seconds": round(time.monotonic() - started, 3),
            "output_sha256": hashlib.sha256(raw).hexdigest(),
            "output_bytes": len(raw),
            "status": "passed" if result.returncode == 0 else "failed",
        }
        self.records.append(record)
        print(f"{name}: {record['status']}", flush=True)
        need(result.returncode == 0, "COMMAND_FAILED:" + name)

    def check(self, name: str, callback: Any) -> None:
        started = time.monotonic()
        details = callback()
        self.records.append(
            {
                "check": name,
                "status": "passed",
                "seconds": round(time.monotonic() - started, 3),
                "details": details,
            }
        )
        print(f"{name}: passed", flush=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--group", choices=["guards", "python", "admin", "mobile", "security", "all"], default="all"
    )
    parser.add_argument("--output", type=Path, default=ROOT / ".quality-results")
    args = parser.parse_args()
    runner = Runner(ROOT, args.output.resolve())
    before = {path: digest(ROOT / path) for path in LOCKS}
    source_inputs = engineering_inputs(ROOT)
    status = "failed"
    failure = None
    try:
        # Always scan before any tool that might print a source excerpt.
        runner.check("secrets", lambda: scan_secrets(ROOT, repository_files(ROOT)))
        if args.group in {"guards", "all"}:
            runner.check(
                "requirement_links",
                lambda: check_trace(
                    ROOT, repository_files(ROOT), read_json(ROOT / ".quality/requirements.json")
                ),
            )
            runner.check("design_contract", lambda: check_contract(ROOT))
            runner.check("workflow_policy", lambda: check_workflow(ROOT))
            runner.check("knowledge_sources", lambda: check_knowledge_pack(ROOT))
            runner.command("knowledge_structure", [sys.executable, "scripts/check_knowledge.py"])
        if args.group in {"python", "all"}:
            runner.command(
                "python_format",
                [
                    "ruff",
                    "format",
                    "--check",
                    "services",
                    "tests",
                    "scripts/quality.py",
                    "scripts/quality_guards.py",
                ],
            )
            runner.command(
                "python_static",
                [
                    "ruff",
                    "check",
                    "services",
                    "tests",
                    "scripts/quality.py",
                    "scripts/quality_guards.py",
                ],
            )
            runner.command("python_types", ["mypy"])
            runner.command(
                "python_tests",
                [
                    sys.executable,
                    "-m",
                    "pytest",
                    "--basetemp=" + str(runner.private / ("pytest-" + uuid4().hex)),
                    "--junitxml=.quality-private/python-tests.xml",
                ],
            )
        if args.group in {"admin", "all"}:
            runner.command("admin_format", ["npm", "run", "format:check"])
            runner.command("admin_types_build", ["npm", "run", "build:admin"])
        if args.group in {"mobile", "all"}:
            runner.command(
                "dart_format",
                [
                    "dart",
                    "--suppress-analytics",
                    "format",
                    "--output=none",
                    "--set-exit-if-changed",
                    "lib",
                    "test",
                ],
                "apps/mobile",
            )
            runner.command(
                "flutter_static_types",
                ["flutter", "analyze", "--no-pub", "--fatal-infos"],
                "apps/mobile",
            )
            runner.command(
                "flutter_component",
                ["flutter", "--suppress-analytics", "test", "--no-pub", "--reporter=expanded"],
                "apps/mobile",
            )
        if args.group in {"security", "all"}:
            # Scan the shared lock for both target platforms, including dev groups.
            for platform in ["windows", "linux"]:
                runner.command(
                    "python_audit_" + platform,
                    [
                        "uv",
                        "audit",
                        "--locked",
                        "--python-platform",
                        platform,
                        "--output-format",
                        "json",
                    ],
                )
            runner.command("root_npm_audit", ["npm", "audit", "--json"])
            runner.command("admin_npm_audit", ["npm", "audit", "--json"], "apps/admin")
            runner.check("pub_advisories", lambda: pub_audit(ROOT))
        need(before == {path: digest(ROOT / path) for path in LOCKS}, "LOCK_CHANGED_BY_CHECK")
        need(source_inputs == engineering_inputs(ROOT), "SOURCE_CHANGED_DURING_CHECK")
        status = "passed"
    except (Exception, KeyboardInterrupt) as error:
        # Do not serialize arbitrary exception text: it may contain input/source values.
        failure = (
            str(error) if isinstance(error, GateError) else "CHECK_ERROR:" + type(error).__name__
        )
        runner.records.append({"check": "gate", "status": "failed", "code": failure})
        print(f"quality: failed ({failure})", flush=True)
    finally:
        commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT).decode().strip()
        report = {
            "schema_version": 1,
            "recorded_at_utc": datetime.now(UTC).isoformat(),
            "checkout_head": commit,
            "working_tree_dirty": bool(
                subprocess.check_output(["git", "status", "--porcelain"], cwd=ROOT)
            ),
            "engineering_input_sha256": source_inputs,
            "github_sha": os.environ.get("GITHUB_SHA"),
            "github_run_id": os.environ.get("GITHUB_RUN_ID"),
            "group": args.group,
            "status": status,
            "failure": failure,
            "locks_before": before,
            "records": runner.records,
            "business_cases": {"total": 241, "status": "not_run"},
            "independent_human_review": "not_reviewed",
            "limits": [
                "foundation_and_synthetic_checks_only",
                "no_native_device_build_or_production",
                "secret_recognizers_not_complete_history_or_PII_audit",
                "advisory_results_depend_on_service_snapshot",
            ],
        }
        (runner.output / (args.group + ".json")).write_text(
            json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
    return 0 if status == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
