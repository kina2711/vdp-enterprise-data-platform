"""Unit test cho validator quản trị thực thi WP-010."""

from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
SCRIPT_DIR = ROOT / "scripts" / "governance"
sys.path.insert(0, str(SCRIPT_DIR))

from validate_execution_governance import validate_repository  # noqa: E402


class ExecutionGovernanceValidationTests(unittest.TestCase):
    def assert_has_failure(self, results, name: str) -> None:
        matching = [result for result in results if result.name == name]
        self.assertEqual(1, len(matching), f"Không tìm thấy check {name}")
        self.assertFalse(matching[0].passed, matching[0].detail)

    def copy_validation_fixture(self, target: Path) -> None:
        paths = (
            "docs/program",
            "docs/implementation-plan/02-work-package-register.csv",
            "docs/implementation-plan/05-document-register.csv",
            "scripts/governance/validate_execution_governance.py",
            "tests/unit/governance/test_validate_execution_governance.py",
        )
        for relative in paths:
            source = ROOT / relative
            destination = target / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            if source.is_dir():
                shutil.copytree(source, destination)
            else:
                shutil.copy2(source, destination)

    def test_current_repository_passes(self) -> None:
        results = validate_repository(ROOT)
        failures = [result.detail for result in results if not result.passed]
        self.assertEqual([], failures)

    def test_missing_required_file_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            fixture = Path(temp_dir)
            self.copy_validation_fixture(fixture)
            (fixture / "docs/program/templates/gate-review.md").unlink()
            results = validate_repository(fixture)
            self.assert_has_failure(results, "required_files")
            self.assert_has_failure(results, "gate_template")

    def test_missing_state_transition_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            fixture = Path(temp_dir)
            self.copy_validation_fixture(fixture)
            handbook_path = fixture / "docs/program/execution-handbook.md"
            content = handbook_path.read_text(encoding="utf-8")
            handbook_path.write_text(
                content.replace("READY --> IN_PROGRESS", "READY --> BUILDING"),
                encoding="utf-8",
            )
            results = validate_repository(fixture)
            self.assert_has_failure(results, "handbook_completeness")

    def test_invalid_register_status_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            fixture = Path(temp_dir)
            self.copy_validation_fixture(fixture)
            register_path = fixture / "docs/implementation-plan/02-work-package-register.csv"
            content = register_path.read_text(encoding="utf-8")
            register_path.write_text(
                content.replace(
                    'WP-010,R0,Execution governance',
                    'WP-010,R0,Execution governance',
                ).replace(
                    ',W01,DONE,R0-G1,',
                    ',W01,REVIEW,R0-G1,',
                    1,
                ),
                encoding="utf-8",
            )
            results = validate_repository(fixture)
            self.assert_has_failure(results, "work_package_register")

    def test_gate_must_preserve_owner_approval_and_dor_boundary(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            fixture = Path(temp_dir)
            self.copy_validation_fixture(fixture)
            gate_path = fixture / "docs/program/gates/R0-G1.md"
            content = gate_path.read_text(encoding="utf-8")
            gate_path.write_text(
                content.replace(
                    "Gate decision: `APPROVED`",
                    "Gate decision: `PENDING_OWNER_APPROVAL`",
                ),
                encoding="utf-8",
            )
            results = validate_repository(fixture)
            self.assert_has_failure(results, "gate_owner_control")


if __name__ == "__main__":
    unittest.main()
