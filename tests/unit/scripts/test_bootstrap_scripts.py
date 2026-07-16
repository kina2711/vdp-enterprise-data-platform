from __future__ import annotations

import subprocess

import pytest

from scripts.bootstrap import deferred_task, doctor


def test_deferred_task_fails_with_owned_work_package() -> None:
    assert deferred_task.main(["up", "WP-012"]) == 3


def test_deferred_task_rejects_invalid_arguments() -> None:
    assert deferred_task.main(["up"]) == 2


def test_doctor_command_check_reports_missing_tool(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("scripts.bootstrap.doctor.shutil.which", lambda _: None)

    result = doctor._command_check("missing", ["missing", "--version"], required=True)

    assert result.passed is False
    assert result.required is True
    assert result.detail == "not found"


def test_doctor_command_check_reports_command_version(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("scripts.bootstrap.doctor.shutil.which", lambda _: "tool")
    completed = subprocess.CompletedProcess(["tool"], 0, "tool 1.2.3\n", "")
    monkeypatch.setattr(
        "scripts.bootstrap.doctor.subprocess.run", lambda *args, **kwargs: completed
    )

    result = doctor._command_check("tool", ["tool", "--version"], required=True)

    assert result.passed is True
    assert result.detail == "tool 1.2.3"


def test_doctor_main_passes_when_required_checks_pass(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    checks = [
        doctor.Check("python", True, True, "3.12"),
        doctor.Check("docker", False, False, "not found"),
    ]
    monkeypatch.setattr(doctor, "collect_checks", lambda: checks)

    assert doctor.main() == 0


def test_doctor_main_fails_when_required_check_fails(monkeypatch: pytest.MonkeyPatch) -> None:
    checks = [doctor.Check("task", True, False, "not found")]
    monkeypatch.setattr(doctor, "collect_checks", lambda: checks)

    assert doctor.main() == 1
