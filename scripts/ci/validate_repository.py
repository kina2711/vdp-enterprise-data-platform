"""Validate the bounded WP-011 repository and configuration contract."""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator

from vdp_common.config import ConfigError, load_config

REQUIRED_PATHS = (
    ".editorconfig",
    ".env.example",
    ".gitattributes",
    ".python-version",
    "README.md",
    "Taskfile.yml",
    "config/default.yml",
    "config/environments/ci.yml",
    "config/environments/local.yml",
    "config/environments/production-reference.yml",
    "config/logging.yml",
    "config/schemas/platform-config.schema.json",
    "docs/development/local-quickstart.md",
    "pyproject.toml",
    "src/vdp_common/__init__.py",
    "src/vdp_common/config.py",
    "uv.lock",
)

SCAN_PATHS = (
    ".env.example",
    "Taskfile.yml",
    "config",
    "pyproject.toml",
    "scripts/bootstrap",
    "scripts/ci",
    "src",
    "tests/unit/common",
    "tests/unit/scripts",
)


@dataclass(frozen=True)
class CheckResult:
    check_id: str
    passed: bool
    detail: str


def _repository_root() -> Path:
    return Path(__file__).resolve().parents[2]


def check_required_paths(root: Path) -> CheckResult:
    missing = [path for path in REQUIRED_PATHS if not (root / path).is_file()]
    return CheckResult(
        "required_paths",
        not missing,
        "all required files present" if not missing else f"missing: {', '.join(missing)}",
    )


def check_json_schema(root: Path) -> CheckResult:
    path = root / "config" / "schemas" / "platform-config.schema.json"
    try:
        schema = json.loads(path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
    except (OSError, UnicodeError, json.JSONDecodeError, TypeError) as exc:
        return CheckResult("json_schema", False, f"invalid schema: {type(exc).__name__}")
    return CheckResult("json_schema", True, "Draft 2020-12 schema valid")


def check_environment_configs(root: Path) -> CheckResult:
    failures: list[str] = []
    for environment in ("local", "ci", "production-reference"):
        try:
            load_config(project_root=root, environment=environment, environ={})
        except ConfigError as exc:
            failures.append(f"{environment}: {exc}")
    return CheckResult(
        "environment_configs",
        not failures,
        "all environment overlays valid" if not failures else " | ".join(failures),
    )


def check_logging_config(root: Path) -> CheckResult:
    path = root / "config" / "logging.yml"
    try:
        value = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, yaml.YAMLError) as exc:
        return CheckResult("logging_config", False, f"invalid YAML: {type(exc).__name__}")
    required = {"version", "formatters", "handlers", "root"}
    missing = sorted(required - set(value if isinstance(value, dict) else {}))
    return CheckResult(
        "logging_config",
        not missing,
        "logging config valid" if not missing else f"missing keys: {', '.join(missing)}",
    )


def _iter_scannable_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for raw_path in SCAN_PATHS:
        path = root / raw_path
        if path.is_file():
            files.append(path)
        elif path.is_dir():
            files.extend(
                candidate
                for candidate in path.rglob("*")
                if candidate.is_file()
                and candidate.suffix in {".json", ".py", ".toml", ".yml", ".yaml"}
            )
    return sorted(set(files))


def check_forbidden_runtime_references(root: Path) -> CheckResult:
    forbidden = (
        "VDP_" + "Base/" + "dataset",
        "VDP_" + "Base\\" + "dataset",
        "C:" + "\\PROJECT\\VDP_data_pipeline\\VDP_Base",
    )
    matches: list[str] = []
    for path in _iter_scannable_files(root):
        try:
            content = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            matches.append(f"unreadable:{path.relative_to(root).as_posix()}")
            continue
        if any(token.casefold() in content.casefold() for token in forbidden):
            matches.append(path.relative_to(root).as_posix())
    return CheckResult(
        "forbidden_runtime_references",
        not matches,
        "no forbidden reference path" if not matches else f"matches: {', '.join(matches)}",
    )


def check_module_boundary(root: Path) -> CheckResult:
    package_files = sorted((root / "src" / "vdp_common").glob("*.py"))
    allowed = {"__init__.py", "config.py"}
    unexpected = [path.name for path in package_files if path.name not in allowed]
    return CheckResult(
        "vdp_common_boundary",
        not unexpected,
        "config-only bounded package" if not unexpected else f"unexpected modules: {unexpected}",
    )


def run_checks(root: Path) -> list[CheckResult]:
    return [
        check_required_paths(root),
        check_json_schema(root),
        check_environment_configs(root),
        check_logging_config(root),
        check_forbidden_runtime_references(root),
        check_module_boundary(root),
    ]


def write_report(path: Path, results: list[CheckResult]) -> None:
    report: dict[str, Any] = {
        "schema_version": "1.0.0",
        "work_package": "WP-011",
        "test_id": "TST-001",
        "generated_at_utc": datetime.now(UTC).isoformat(),
        "passed": all(result.passed for result in results),
        "checks": [asdict(result) for result in results],
        "data_attestation": "synthetic-only; reference dataset not accessed",
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def parse_args(arguments: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Optional machine-readable JSON report path")
    return parser.parse_args(arguments)


def main(arguments: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if arguments is None else arguments)
    root = _repository_root()
    results = run_checks(root)
    for result in results:
        label = "PASS" if result.passed else "FAIL"
        print(f"[{label}] {result.check_id}: {result.detail}")
    if args.output is not None:
        output = args.output if args.output.is_absolute() else root / args.output
        write_report(output, results)
        print(f"Evidence: {output.relative_to(root) if output.is_relative_to(root) else output}")
    return 0 if all(result.passed for result in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
