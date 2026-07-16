# Data Quality Scorecard và SLO

## 1. Không dùng điểm trung bình để che lỗi critical

Một asset có score 99% nhưng leak PII hoặc sai cash-in vẫn không healthy. Scorecard luôn hiển thị critical gate trước weighted coverage.

## 2. Health model

| Status | Điều kiện |
|---|---|
| `RED/BLOCKED` | có P0/P1 active hoặc critical contract/reconciliation fail |
| `AMBER/QUALIFIED` | P2 hoặc approved time-bound exception; consumer thấy caveat |
| `GREEN` | critical pass, SLO trong target, no overdue exception |
| `UNKNOWN` | thiếu measurement/owner; không được hiểu là green |

## 3. Scorecard dimensions

Contract coverage, metadata completeness, freshness, volume/completeness, uniqueness/integrity, business validity, reconciliation, privacy/access, lineage completeness và incident debt. Mỗi dimension tính pass/eligible controls; `not measured` tách khỏi pass.

## 4. SLI/SLO catalog logic

| SLI | Cách đo | Target status Phase 6 |
|---|---|---|
| Freshness | now/publish time - max valid event/source cutoff | Theo NFR/domain owner; chưa hard-code |
| Completeness | received/expected or ledger control | exact cho critical, API eventual theo contract |
| Validity | passing eligible rows/events | owner-approved threshold |
| Reconciliation | balanced controls/critical controls | 100% critical |
| Lineage coverage | validated required edges/required edges | 100% published CDE |
| Metadata coverage | complete required fields/assets | 100% published |
| DQ response | acknowledge/remediate durations | Phase 7 SLO/owner |

## 5. Error budget

Chỉ áp dụng cho availability/freshness sau NFR. Không dùng error budget để cho phép sai finance, privacy hoặc identity merge. Burn-rate alert thuộc Phase 7; Phase 6 định nghĩa owner và consequence.

## 6. Dashboard

Governance dashboard drill: portfolio → domain → data product → control → failed partition/key token → incident/runbook/owner. Không xếp hạng cá nhân; mục tiêu là giảm risk và MTTR.

## 7. Publication integration

Publish marker chứa contract/model version, quality status, reconciled window, freshness, unresolved exceptions và evidence URI. Superset/Power BI hiển thị last successful publish/data-as-of; không refresh cache khi RED.

