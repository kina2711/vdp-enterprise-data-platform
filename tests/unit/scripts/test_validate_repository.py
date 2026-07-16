from __future__ import annotations

import json
from pathlib import Path

import pytest

from scripts.ci import validate_repository


def test_required_paths_reports_missing_file(tmp_path: Path) -> None:
    result = validate_repository.check_required_paths(tmp_path)

    assert result.passed is False
    assert "missing:" in result.detail


def test_forbidden_reference_scan_is_allowlisted(tmp_path: Path) -> None:
    source_dir = tmp_path / "src"
    source_dir.mkdir()
    forbidden = "VDP_" + "Base/" + "dataset/file.csv"
    (source_dir / "leak.py").write_text(f'PATH = "{forbidden}"\n', encoding="utf-8")

    result = validate_repository.check_forbidden_runtime_references(tmp_path)

    assert result.passed is False
    assert "src/leak.py" in result.detail


def test_module_boundary_rejects_unbounded_common_module(tmp_path: Path) -> None:
    package = tmp_path / "src" / "vdp_common"
    package.mkdir(parents=True)
    (package / "config.py").write_text("", encoding="utf-8")
    (package / "business.py").write_text("", encoding="utf-8")

    result = validate_repository.check_module_boundary(tmp_path)

    assert result.passed is False
    assert "business.py" in result.detail


def test_current_repository_checks_pass() -> None:
    root = Path(__file__).resolve().parents[3]

    results = validate_repository.run_checks(root)

    assert results
    assert all(result.passed for result in results), results


def test_invalid_json_schema_and_logging_config_fail(tmp_path: Path) -> None:
    schema_dir = tmp_path / "config" / "schemas"
    schema_dir.mkdir(parents=True)
    (schema_dir / "platform-config.schema.json").write_text("not-json", encoding="utf-8")

    schema_result = validate_repository.check_json_schema(tmp_path)
    logging_result = validate_repository.check_logging_config(tmp_path)

    assert schema_result.passed is False
    assert logging_result.passed is False


def test_write_report_emits_machine_readable_attestation(tmp_path: Path) -> None:
    output = tmp_path / "test-report.json"
    results = [validate_repository.CheckResult("example", True, "passed")]

    validate_repository.write_report(output, results)
    report = json.loads(output.read_text(encoding="utf-8"))

    assert report["work_package"] == "WP-011"
    assert report["test_id"] == "TST-001"
    assert report["passed"] is True
    assert "reference dataset not accessed" in report["data_attestation"]


def test_main_writes_report_for_current_repository(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root = Path(__file__).resolve().parents[3]
    output = tmp_path / "report.json"
    monkeypatch.setattr(validate_repository, "_repository_root", lambda: root)

    exit_code = validate_repository.main(["--output", str(output)])

    assert exit_code == 0
    assert output.is_file()
