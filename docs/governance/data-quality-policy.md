# Chính sách Data Quality

## 1. DQ dimensions

| Dimension | Câu hỏi | Ví dụ VDP |
|---|---|---|
| Completeness | Có thiếu record/field/partition không? | Pancake đủ page; payment đủ allocation/unallocated |
| Uniqueness | Một business/event key có bị nhân? | booking event, sale line, identity crosswalk |
| Validity | Giá trị có đúng domain/type/range/state? | booking transition, currency, effective interval |
| Accuracy | Có phản ánh đúng business truth được duyệt? | signed sale/refund, inventory balance |
| Consistency | Các lớp/source/BI có cùng semantics? | mart vs source control, Superset vs Power BI |
| Timeliness/Freshness | Có đến đúng SLO không? | booking operational freshness |
| Integrity | FK/cardinality/ledger có hợp lệ? | entitlement consumption, employee allocation |
| Reconciliation | Tổng/balance có khớp không? | opening+movement=closing; payment=allocated+unallocated |
| Privacy/Compliance | Có dùng/hiển thị đúng purpose không? | không clear phone ở mart/log |
| Explainability | Có truy được rule/version/lineage không? | attribution/cash-in/tier version |

## 2. Severity

| Severity | Hậu quả | Default action |
|---|---|---|
| P0 Critical security/corruption | leakage hoặc financial/identity truth nguy hiểm | contain/revoke/stop publish, incident ngay |
| P1 Critical data product | metric/action sai đáng kể, critical contract breach | block publish, last-known-good, owner page |
| P2 High | một scope bị ảnh hưởng, workaround/qualified use | quarantine/flag, remediate trong SLA |
| P3 Medium | metadata/minor anomaly | backlog + monitor |
| P4 Info | trend/diagnostic | không alert trực tiếp |

Severity dựa business impact, không chỉ số row fail. Một record biometric leak có thể P0; 1% optional description null có thể P3.

## 3. Rule anatomy

Rule ID/version, owner/steward, asset/field/grain, dimension, logic, scope/window, threshold/tolerance, severity, failure behavior, alert route, runbook, quarantine, expected invalid scenario, evidence và effective dates.

## 4. Enforcement layers

- Contract/schema at ingestion.
- dbt generic/singular tests at transformation.
- Python validation cho generator/API/file/complex state.
- Reconciliation controls cho ledger/financial/inventory.
- Semantic parity tests cho BI.
- Access/privacy scans cho published artifacts/logs.
- Soda optional chỉ khi source/raw scan tạo value không trùng baseline.

## 5. Threshold policy

Key/finance/privacy/ledger critical controls default tolerance 0, trừ owner-approved rounding/eventual timing. Distribution/volume anomaly dùng baseline và minimum sample. Threshold có version/evidence/expiry; không chọn số tùy ý để dashboard xanh.

## 6. Quarantine

Giữ record locator/token, rule, first/last seen, source offset/run, status/owner/remediation; không dump payload/direct identifier. Critical rejected data không đi published; replay sau correction và đối soát.

## 7. Quality ownership

Producer chịu source/schema/completeness; AE/DE chịu transformation/integrity; Steward chịu business validity/threshold/remediation; Data Owner chấp nhận residual risk; DataOps chịu execution/alert delivery. DQ team/tool không trở thành người sở hữu mọi lỗi.

## 8. No silent controls

Cấm drop bad rows, coerce invalid to null/zero, impute missing costs, dedupe arbitrary, ignore stale partition hoặc catch exception rồi mark success mà không có quarantine/metric/owner.

