"""Kiểm tra tính đầy đủ và nhất quán của bộ quản trị thực thi WP-010."""

from __future__ import annotations

import argparse
import csv
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


DEFAULT_ROOT = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class CheckResult:
    name: str
    passed: bool
    detail: str


REQUIRED_FILES = (
    "docs/program/README.md",
    "docs/program/execution-handbook.md",
    "docs/program/templates/work-package-status.md",
    "docs/program/templates/waiver-request.md",
    "docs/program/templates/gate-review.md",
    "docs/program/status/WP-010.md",
    "docs/program/gates/R0-G1.md",
    "docs/implementation-plan/02-work-package-register.csv",
    "docs/implementation-plan/05-document-register.csv",
)

HANDBOOK_TOKENS = (
    "## 6. State machine",
    "## 7. Definition of Ready",
    "## 8. Definition of Done",
    "## 9. WIP và dependency control",
    "## 10. Evidence và mức độ tuyên bố",
    "## 11. Waiver và exception",
    "## 12. Escalation",
    "## 13. Change control",
    "## 17. Truy vết WP-010",
    "DRAFT --> READY",
    "READY --> IN_PROGRESS",
    "IN_PROGRESS --> VALIDATING",
    "VALIDATING --> REVIEW",
    "REVIEW --> DONE",
    "BLOCKED --> READY",
)

NON_WAIVABLE_TOKENS = (
    "Dùng dữ liệu thật cho runtime/test/demo",
    "Commit secret hoặc credential",
    "critical security/privacy control",
    "metric owner-blocked",
    "test pass khi test chưa chạy hoặc fail",
)

STATUS_TEMPLATE_TOKENS = (
    "## 6. Definition of Ready",
    "## 7. Test strategy",
    "## 9. Validation và evidence",
    "## 10. Definition of Done",
    "## 13. Gate review",
    "DOR-01",
    "DOD-09",
)

WAIVER_TEMPLATE_TOKENS = (
    "## 5. Đánh giá tác động",
    "## 6. Compensating controls",
    "## 7. Điều kiện đóng",
    "## 9. Xác nhận control không thể waiver",
    "Expiry date",
)

GATE_TEMPLATE_TOKENS = (
    "## 3. Deliverable review",
    "## 4. DoR/DoD assessment",
    "## 5. Quality assessment",
    "## 7. Quyết định",
)


def read_utf8(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def check_required_files(root: Path) -> CheckResult:
    missing = [relative for relative in REQUIRED_FILES if not (root / relative).is_file()]
    if missing:
        return CheckResult("required_files", False, f"Thiếu file: {', '.join(missing)}")
    return CheckResult("required_files", True, f"Đủ {len(REQUIRED_FILES)} artifact bắt buộc")


def check_tokens(root: Path, relative: str, tokens: Iterable[str], name: str) -> CheckResult:
    path = root / relative
    if not path.is_file():
        return CheckResult(name, False, f"Không tìm thấy {relative}")
    content = read_utf8(path)
    missing = [token for token in tokens if token not in content]
    if missing:
        return CheckResult(name, False, f"{relative} thiếu: {missing}")
    return CheckResult(name, True, f"{relative} có đủ {len(tuple(tokens))} control")


def load_csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def check_register_status(
    root: Path,
    relative: str,
    id_column: str,
    item_id: str,
    expected_status: str,
    name: str,
) -> CheckResult:
    path = root / relative
    if not path.is_file():
        return CheckResult(name, False, f"Không tìm thấy {relative}")
    rows = load_csv_rows(path)
    matches = [row for row in rows if row.get(id_column) == item_id]
    if len(matches) != 1:
        return CheckResult(name, False, f"{item_id} xuất hiện {len(matches)} lần trong {relative}")
    actual = matches[0].get("status", "")
    if actual != expected_status:
        return CheckResult(
            name,
            False,
            f"{item_id} có status={actual!r}, kỳ vọng {expected_status!r}",
        )
    return CheckResult(name, True, f"{item_id} có status={expected_status}")


def check_gate_approved(root: Path) -> CheckResult:
    relative = "docs/program/gates/R0-G1.md"
    path = root / relative
    if not path.is_file():
        return CheckResult("gate_owner_control", False, f"Không tìm thấy {relative}")
    content = read_utf8(path)
    required = (
        "Gate decision: `APPROVED`",
        "Approval evidence: Project Owner xác nhận `CONFIRM R0-G1`",
        "Next authorized package: `WP-011 — DoR review only`",
        "WP-011 chỉ được vào `IN_PROGRESS` sau khi DoR",
        "Project Owner",
    )
    missing = [token for token in required if token not in content]
    if missing:
        return CheckResult("gate_owner_control", False, f"Gate thiếu approval control: {missing}")
    return CheckResult(
        "gate_owner_control",
        True,
        "R0-G1 đã được Project Owner phê duyệt; WP-011 chỉ được đánh giá DoR",
    )


def check_public_links(root: Path) -> CheckResult:
    expected_links = (
        "docs/implementation-plan/02-work-package-register.csv",
        "docs/implementation-plan/05-document-register.csv",
        "docs/program/status/WP-010.md",
        "docs/program/gates/R0-G1.md",
        "docs/program/templates/",
        "scripts/governance/validate_execution_governance.py",
        "tests/unit/governance/test_validate_execution_governance.py",
    )
    handbook = read_utf8(root / "docs/program/execution-handbook.md")
    missing_links = [link for link in expected_links if link not in handbook]
    missing_targets = [
        link
        for link in expected_links
        if not link.endswith("/") and not (root / link).exists()
    ]
    if missing_links or missing_targets:
        return CheckResult(
            "traceability",
            False,
            f"Thiếu link={missing_links}; thiếu target={missing_targets}",
        )
    return CheckResult("traceability", True, "WP-010 truy vết đủ register, status, gate, code và test")


def validate_repository(root: Path) -> list[CheckResult]:
    root = root.resolve()
    return [
        check_required_files(root),
        check_tokens(
            root,
            "docs/program/execution-handbook.md",
            HANDBOOK_TOKENS,
            "handbook_completeness",
        ),
        check_tokens(
            root,
            "docs/program/execution-handbook.md",
            NON_WAIVABLE_TOKENS,
            "non_waivable_controls",
        ),
        check_tokens(
            root,
            "docs/program/templates/work-package-status.md",
            STATUS_TEMPLATE_TOKENS,
            "status_template",
        ),
        check_tokens(
            root,
            "docs/program/templates/waiver-request.md",
            WAIVER_TEMPLATE_TOKENS,
            "waiver_template",
        ),
        check_tokens(
            root,
            "docs/program/templates/gate-review.md",
            GATE_TEMPLATE_TOKENS,
            "gate_template",
        ),
        check_register_status(
            root,
            "docs/implementation-plan/02-work-package-register.csv",
            "wp_id",
            "WP-010",
            "DONE",
            "work_package_register",
        ),
        check_register_status(
            root,
            "docs/implementation-plan/05-document-register.csv",
            "doc_id",
            "DOC-001",
            "COMPLETED",
            "document_register",
        ),
        check_gate_approved(root),
        check_public_links(root),
    ]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Kiểm tra bộ quản trị thực thi WP-010 của VDP."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=DEFAULT_ROOT,
        help="Root của repository vdp-data-pipeline.",
    )
    return parser.parse_args()


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    args = parse_args()
    results = validate_repository(args.root)
    for result in results:
        marker = "PASS" if result.passed else "FAIL"
        print(f"[{marker}] {result.name}: {result.detail}")
    failures = [result for result in results if not result.passed]
    if failures:
        print(f"\nWP-010 validation thất bại: {len(failures)} lỗi.")
        return 1
    print(f"\nWP-010 validation thành công: {len(results)} kiểm tra đạt.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
