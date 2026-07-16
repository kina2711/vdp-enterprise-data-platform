# Chỉ số Hiệu quả Data Governance

## 1. Coverage metrics

| Metric | Công thức | Mục tiêu Gate |
|---|---|---|
| Published ownership coverage | published assets đủ owner+steward / published assets | 100% |
| Contract coverage | published assets active contract / published assets | 100% |
| CDE control coverage | CDE có classification+owner+DQ+lineage+access+retention / CDE | 100% |
| Lineage coverage | validated required edges / required edges | 100% published; CDE column path complete |
| Quality automation coverage | critical controls automated / critical controls | 100% trước runtime publish |
| Access policy coverage | assets có enforceable access + tests / protected/published assets | 100% |
| Retention decision coverage | assets có approved class / published assets | 100%; unknown blocks production claim |

## 2. Effectiveness metrics

- DQ/security incident MTTD, acknowledge time, MTTR và recurrence.
- % breaking changes bị CI phát hiện trước runtime.
- % incidents có lineage impact đúng và runbook hữu dụng.
- Access request lead time; expired/orphan/unused privileged grants.
- Exception count, age, overdue rate, repeat waiver.
- Metadata search/discovery time và owner response time.
- Consumer adoption, stale/deprecated asset usage.
- Quality alert precision/actionability; duplicate/no-owner alerts.

## 3. Anti-vanity metrics

Không dùng số table catalog, số DQ tests, số dashboard hoặc số policy pages như thành công nếu không có coverage/owner/remediation/adoption. 1.000 tests không giá trị nếu cash-in control thiếu.

## 4. Reporting cadence

Critical status per publish; domain scorecard weekly during build; governance review monthly; access/retention/owner recertification according to policy triggers. Portfolio report ghi cả unknown/not-measured, không biến thiếu dữ liệu thành 100%.

## 5. OpenMetadata/Soda value gate

Tool POC thành công nếu giảm measurable discovery/impact/remediation toil, tăng coverage/adoption và không vượt resource/maintenance budget. Nếu chỉ duplicate dbt/OpenLineage hoặc tạo alert không owner, không activate core.

