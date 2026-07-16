# SRS — Booking/Operations MVP

## 1. Purpose

Đặc tả vertical slice đầu tiên từ synthetic booking source đến operational decision product. Hệ thống phải capture đầy đủ lifecycle, phân biệt appointment/check-in/service, hỗ trợ late/cancel/replay, root cause và action, không giả định booking đồng nghĩa sale.

## 2. Actors

Customer/lead simulator; booking application/source; Operations user/owner/steward; synthetic OLTP; Debezium/Kafka/Connect/Iceberg; Airflow/dbt/Trino; governance/DQ; Superset/Power BI optional; DataOps; downstream sale/payment sources.

## 3. System context

```mermaid
flowchart LR
    SRC["Synthetic Booking OLTP"] --> CDC["CDC / incremental capture"]
    CDC --> RAW["Raw immutable changes"]
    RAW --> CORE["Booking event + accumulating state"]
    CORE --> MART["Operations mart + semantic metrics"]
    MART --> BI["Superset / Power BI optional"]
    BI --> ACT["Exception / action owner"]
    GOV["Contract, DQ, lineage, access, audit"] -.-> CDC
    GOV -.-> MART
```

## 4. Functional requirements

| ID | Requirement | Priority | Status |
|---|---|---|---|
| SRS-FR-001 | Capture create/update/reschedule/cancel for any booking, not only created today | Must | proposed |
| SRS-FR-002 | Preserve immutable booking events with source version/offset/time | Must | proposed |
| SRS-FR-003 | Build one accumulating record per canonical booking from valid events | Must | proposed |
| SRS-FR-004 | Keep booking-created, appointment, confirmation, check-in, service start/end and cancel times separate | Must | proposed |
| SRS-FR-005 | Represent source/canonical status mapping by approved version | Must | blocked_by_operations_owner |
| SRS-FR-006 | Capture old booking cancellation and late/out-of-order events | Must | proposed |
| SRS-FR-007 | Deduplicate at-least-once delivery without losing legitimate state changes | Must | proposed |
| SRS-FR-008 | Link source customer identity to governed enterprise customer or unresolved status | Must | blocked_by_customer_steward |
| SRS-FR-009 | Model booking branch/owner/caring employee separately from service branch/provider | Must | blocked_by_operations_owner |
| SRS-FR-010 | Capture check-in attempts independent of service completion | Must | proposed |
| SRS-FR-011 | Link service execution to booking when evidence exists; retain unmatched/ambiguous | Must | proposed |
| SRS-FR-012 | Link booking to sale through bridge with method/confidence, never row-multiplying heuristic | Should | blocked_by_operations_marketing |
| SRS-FR-013 | Calculate volume, status, confirmation, show-up, completion, cancellation, no-show and SLA from approved semantics | Must | partially_blocked |
| SRS-FR-014 | Publish outcome→driver→exception→detail/action views | Must | proposed |
| SRS-FR-015 | Support filters by role-playing date, branch, service, channel, employee role and customer segment | Should | proposed |
| SRS-FR-016 | Display data-as-of/freshness/quality/unresolved status | Must | proposed |
| SRS-FR-017 | Produce exception queue with priority/reason/owner/SLA/next action | Must | blocked_by_operations_owner |
| SRS-FR-018 | Support deterministic bounded replay/backfill and affected snapshot restatement | Must | proposed |
| SRS-FR-019 | Prevent publication when critical DQ/reconciliation fails; retain safe LKG | Must | confirmed_design |
| SRS-FR-020 | Emit lineage from source change to metric/dashboard exposure | Must | confirmed_design |
| SRS-FR-021 | Enforce RLS/CLS/masking; no direct contact/biometric in general mart/BI | Must | confirmed_design |
| SRS-FR-022 | Generate valid/invalid synthetic booking scenarios by seed/scale/date/event rate | Must | confirmed |
| SRS-FR-023 | Support Superset baseline and optional Power BI parity | Should | confirmed_design |
| SRS-FR-024 | Audit contract/rule/identity/publication/access changes | Must | confirmed_design |

## 5. Booking state model candidate

`created → confirmed → arrived/check-in → service_started → completed`, với alternate `rescheduled`, `cancelled`, `no_show`. Đây là candidate; exact source mapping, allowed transitions, terminal state và reopening phải do Operations Owner duyệt. Event history remains truth; accumulating status is projection.

## 6. Data requirements

Booking business/source key; source version/operation; source/commit/ingest/process times; appointment interval/timezone; status/reason; channel/source; customer source identity token; branch/employee roles; service candidate; confirmation/reminder/check-in/service milestones; cancellation/reschedule; contract/rule/run IDs; classification and DQ status. No real examples/direct identifier.

## 7. External interfaces

- MySQL row-level binlog/CDC for selected booking tables.
- Optional incremental/API source contract where source not CDC.
- Kafka/registry event envelope under CDC profile.
- Iceberg/Trino/dbt model interfaces.
- Superset semantic dataset; Power BI optional endpoint.
- Alert/action handoff via governed exception product; no automatic operational write-back in MVP.

## 8. NFRs

Proposed OP-1 freshness P95 ≤15m; proposed availability/RPO/RTO only production-reference; idempotent replay; critical reconciliation 100%; synthetic-only; least privilege; no secret; PII minimized; observable/actionable alerts; clean-machine reproducibility; five concurrent local BI queries candidate. Measurement required before claim.

## 9. Error and exception behavior

Invalid schema/status → quarantine; unknown customer → unresolved key, no phone merge; duplicate → technical dedupe/audit; late cancel → append/restatement; missing check-in/service → explicit missing, not inferred; ambiguous booking-sale → bridge unresolved; source outage beyond retention → gap incident/backfill; DQ fail → no publish/LKG; privacy breach → revoke/contain.

## 10. Acceptance criteria

1. Synthetic booking created yesterday then cancelled today appears as cancel event and current cancelled state.
2. Duplicate/out-of-order CDC replay yields one logical history and correct state.
3. Appointment, check-in, service and order dates remain distinguishable.
4. Shared phone identities do not auto-merge.
5. Metrics reconcile to eligible synthetic event ledger and expose denominator/exclusions.
6. Dashboard drills from anomaly to exception/action without raw PII.
7. Critical DQ blocks refresh and shows LKG/data-as-of.
8. Replay twice is idempotent; lineage and audit complete.
9. Optional Power BI returns same approved metrics/RLS as Superset fixture.

## 11. Dependencies/blockers

MAP-003 change capture; Operations state/SLA/reason/role policy; customer identity policy; booking-sale attribution; source key/type/timezone; runtime versions/POC. Blockers do not prevent target SRS approval but prevent affected implementation/publication.

## 12. Out of scope MVP

Customer-facing booking UI, messaging automation, automatic staffing/rebooking, production FaceID processing, causal attribution, predictive no-show/ML, operational write-back and enterprise HA.

