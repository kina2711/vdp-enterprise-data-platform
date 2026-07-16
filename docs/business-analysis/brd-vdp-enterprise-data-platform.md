# BRD — VDP Enterprise Data Platform

## 1. Background và business problem

Reference evidence cho thấy domain phức tạp trải qua ERP/POS/CRM/booking/FaceID/HR/API/Excel/Tableau, trong đó business truth bị phân tán giữa source views, Airflow Python/SQL, staging tables, Tableau Prep và manual files. Dự án mới cần mô phỏng enterprise platform độc lập, dùng dữ liệu giả, để học tập/nghiên cứu/portfolio và hỗ trợ quyết định thay vì chỉ hiển thị số.

## 2. Objectives

1. Tạo platform modular, scalable, maintainable, observable, testable, governed, documented.
2. Mô phỏng batch + selected CDC/replay end-to-end bằng synthetic data.
3. Xây canonical identity/event/fact/dimension/marts và semantic metrics.
4. Cung cấp operational, diagnostic, decision-support analytics với root cause/action.
5. Chuẩn bị point-in-time AI-ready datasets, không build ML model.
6. Chứng minh correctness qua contracts, DQ, reconciliation, security và restore evidence.

## 3. Business outcomes

| Outcome | Measure |
|---|---|
| Faster operational diagnosis | time từ anomaly tới root-cause/action owner trên synthetic UAT |
| Trusted numbers | critical source→mart→semantic reconciliation pass |
| Safer customer view | identity collision/merge-unmerge scenarios handled without phone-only key |
| Explainable profitability | revenue/refund/cost completeness và rule versions visible |
| Reproducible platform | clean-machine synthetic source→dashboard run |
| Maintainable operation | profile/toil/change/recovery evidence within solo capacity |

## 4. In scope

- Synthetic MySQL OLTP, selected CDC Kafka path, batch/API mocks, raw/Iceberg lakehouse, Airflow, dbt, Trino.
- Operations, Customer/Loyalty, Sales/Marketing, Finance, Inventory, CSKH, Workforce data products.
- Superset baseline, Power BI optional, shared semantic contract.
- Governance, DataOps, security, tests, documentation, observability, backup/DR design.
- Business Analytics Phase 10 and AI-ready data preparation.

## 5. Out of scope

- Real dataset runtime/demo/test/benchmark/training.
- Migration, replacement, cutover hoặc rebuild reference systems.
- ML model training/inference/feature store.
- Operational ERP/CRM/POS application implementation.
- Guaranteed production HA/compliance/cloud deployment before provider/evidence.
- Unapproved financial/identity/loyalty/attribution formulas.

## 6. Stakeholders

Project Owner/Architect; Operations, Customer, Loyalty, Sales, Marketing, Finance, Inventory, HR, CSKH Owners/Stewards; DE/AE/DataOps/Governance/Security/BI/BA; governed consumers. Chi tiết ở stakeholder register.

## 7. Functional capability requirements

- Ingest snapshot/incremental/selected CDC/API/file with replay/delete/late data.
- Resolve source-specific customer/employee/product/branch identities under governed policy.
- Model booking→check-in→service→sale→payment/cash-in→allocation→loyalty as distinct events/facts/time roles.
- Produce domain marts/semantic metrics, exception queues and diagnostic drill.
- Enforce contracts, lineage, quality, access, retention and audit.
- Support Superset and optional Power BI metric/security parity.
- Generate deterministic synthetic scenarios including failures/invalid cases.

## 8. Non-functional requirements

Approved NFR catalog remains authoritative: synthetic-only, solo operating capacity, proposed OP-1/OP-2/AN-1 freshness/availability/recovery, idempotency/reconciliation, temporal separation, scale design ceiling, least privilege, no secrets, privacy, DQ, observability, reproducibility, BI parity and AI PIT correctness. Proposed targets require implementation evidence.

## 9. Core business rules requiring owner approval

Booking state/SLA; identity match/survivorship/consent; refund-original matching; cash-in/employee allocation; COGS/operating-cost allocation; cross-brand/internal/consignment; service-card lifecycle; tier/churn/6C/renewal; marketing attribution; timezone/currency/close. Until approved, affected products remain protected/candidate.

## 10. Constraints

Windows host/Linux containers; unknown production hardware/cloud/license/concurrency/legal retention; missing Oracle view definitions/source authority; one-person delivery; reference artifacts may contain real/sensitive data and secrets but are not reused.

## 11. Assumptions

Booking is first vertical slice; MySQL synthetic source; Superset baseline/Power BI optional; selective CDC; open lakehouse stack; part-time capacity. Assumptions are versioned and can be re-baselined with impact analysis.

## 12. Risks

Scope breadth, false business-rule certainty, identity merge error, finance/date/double-count errors, optional stack toil, incomplete source mappings, unproven SLO/DR/security, and dashboard adoption. Mitigations are gates, owner blockers, profiles, synthetic truth sets, reconciliation and evidence labels.

## 13. Success criteria

- One Booking journey traceable requirement→rule→source→event/model→DQ→metric→dashboard/action.
- 100% published MVP assets have owner/contract/classification/lineage/DQ/access/retention.
- Critical replay/late/delete/identity/finance scenarios pass.
- Superset/Power BI optional parity where enabled.
- Clean-machine reproducibility and restore drill meet approved targets before claim.
- Documentation positions project as greenfield independent system.

## 14. Approval

BRD is proposed at G8. Approval establishes program intent/scope, not owner approval for every domain rule or runtime production-readiness.

