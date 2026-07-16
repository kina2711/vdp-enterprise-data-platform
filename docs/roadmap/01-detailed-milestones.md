# Các milestone triển khai chi tiết của VDP

> **Bản chi tiết thực thi:** Phase 9 phân rã roadmap này thành work packages, file/code/docs/test/evidence và release gates tại [`docs/implementation-plan/`](../implementation-plan/README.md). Tài liệu hiện tại giữ vai trò baseline cấp chương trình; Phase 9 đã duyệt sẽ là nguồn chuẩn cho execution detail sau G9.

**Version:** 0.1  
**Status:** Proposed  
**Estimation scale:** S ≤ 1 tuần; M = 2–3 tuần; L = 4–6 tuần; XL = 7–10 tuần với capacity 15–20 giờ/tuần. Estimation là planning range, không phải commitment.

## Quy tắc thực thi

- Chỉ bắt đầu milestone khi prerequisite đạt và upstream decision không còn `Open-critical`.
- Mỗi milestone tạo code, documentation, automated validation và acceptance evidence cùng lúc.
- Không đưa dataset thật vào target repo/runtime; chỉ structural findings được dùng cho thiết kế.
- Mỗi pull request chỉ nên phục vụ một capability hoặc một vertical slice có thể test/revert.
- Tên file dưới đây là **planned contract**; thay đổi phải cập nhật register và ADR liên quan.

## Tổng hợp milestone

| ID | Milestone | Target window | Độ phức tạp | Depends on | Outcome |
|---|---|---:|---:|---|---|
| M00 | Program controls & document baseline | W01 | S | — | Có governance cho quyết định, risk và dữ liệu thật |
| M01 | Current-state assessment & disposition | W01–W05 | L | M00 | Có evidence/gap map cho 38 DAG, 83 DDL, 7 flows |
| M02 | BA, NFR & source authority baseline | W02–W08 | L | M00 | Chốt decisions, SLA, grain và source ownership cho MVP |
| M03 | Target architecture & ADR suite | W05–W10 | L | M01, M02 | Chọn minimum justified stack và reversal conditions |
| M04 | Target repository & CI foundation | W08–W12 | L | M03 core ADR | Clean checkout reproducible và quality gates chạy được |
| M05 | Synthetic OLTP & scenario generator | W09–W17 | XL | M02, M03, M04 | Synthetic-only source có lifecycle, PK/FK và CDC scenarios |
| M06 | Event/CDC ingestion vertical slice | W13–W20 | XL | M05, ADR CDC | Initial snapshot + insert/update/delete/replay hoạt động |
| M07 | Batch/API ingestion framework | W15–W22 | L | M04, source contracts | Framework idempotent cho Pancake/file/API/batch sources |
| M08 | Raw/standardized data foundation | W17–W24 | XL | M06/M07 | Contracts, bronze/raw, stg models, quality/quarantine |
| M09 | Identity & conformed dimensions | W20–W28 | XL | M02, M08 | Customer/product/shop/employee identity có governance |
| M10 | Booking/Operations vertical slice | W22–W32 | XL | M08, M09 | Mart + semantic + decision dashboard end-to-end |
| M11 | Customer/Loyalty analytics | W28–W38 | XL | M09, M10 | Lifecycle, cohort, RFM, loyalty economics và action queue |
| M12 | Finance & Inventory analytics | W33–W43 | XL | M09, M10 | Margin/debt/cash-in và stock exceptions reconcile |
| M13 | Marketing attribution analytics | W38–W46 | XL | M11, M12, external contracts | Ads→lead→booking→sale→margin có versioned attribution |
| M14 | Governance, metadata & lineage rollout | W18–W46 | XL/continuous | Stable contracts/models | Published assets discoverable và controls enforceable |
| M15 | Observability, security, performance & DR | W08–W49 | XL/continuous | M04 onward | Platform có SLO, alerts, audit, restore và hardening evidence |
| M16 | AI/ML-ready curated zone | W43–W48 | L | M11–M13 | Feature-ready point-in-time datasets, không build model |
| M17 | Executive layer & final release | W47–W50 | L | M10–M16 | Cross-domain decision layer và portfolio release reproducible |

---

## M00 — Kiểm soát chương trình và đường cơ sở tài liệu

| Field | Detail |
|---|---|
| Mục tiêu | Khóa scope, ownership, dữ liệu thật, version/status và cách phê duyệt để tránh “xây trước, giải thích sau”. |
| Sản phẩm bàn giao | Project charter; RACI; decision log; RAID register; document register; real-data boundary; Definition of Ready/Done. |
| Thư mục | `docs/00-program/`, `docs/governance/policies/`, `docs/decisions/`, `docs/roadmap/`. |
| File dự kiến | `project-charter.md`, `raci.md`, `raid-register.csv`, `decision-log.md`, `document-register.yaml`, `real-data-boundary.md`, `definition-of-ready.md`, `definition-of-done.md`. |
| Điều kiện tiên quyết | Workspace fingerprint `MATCH`; project owner identified. |
| Phụ thuộc | None. Blocks all runtime work. |
| Main roles | Architect A/R; Governance R; Project Owner A for scope. |
| Rủi ro chính | Một người tự giữ mọi vai trò dẫn đến approval hình thức. Mitigation: ghi rõ “role hat”, acceptance evidence và open assumptions. |
| DoD | Boundary cấm dữ liệu thật được machine-checkable; owner/status/version có cho mọi roadmap artifact; risk/decision có ID và review date. |
| Bằng chứng thành công | Policy review; repository scan baseline không chứa copied dataset/secret; approved or conditional charter. |

## M01 — Current-state assessment & disposition

| Field | Detail |
|---|---|
| Mục tiêu | Chuyển inventory hiện có thành assessment có disposition và gap backlog, không tuyên bố lineage hoàn chỉnh khi thiếu view definition. |
| Sản phẩm bàn giao | Architecture assessment; source-system register; DAG/DDL/Tableau disposition; load-pattern matrix; technical-debt and security findings; missing OLTP→staging mappings. |
| Thư mục | `docs/01-current-state/`, `docs/lineage/current/`, `docs/risks/`. |
| File dự kiến | `current-state-assessment.md`, `source-system-register.yaml`, `dag-disposition.csv`, `ddl-table-disposition.csv`, `tableau-rule-migration-register.csv`, `load-semantics-matrix.csv`, `mapping-gap-register.csv`, `current-state-data-flow.md`, `risk-register.md`. |
| Điều kiện tiên quyết | M00; skill catalogs current. |
| Phụ thuộc | Enables M02/M03/M08. |
| Độ phức tạp | L — cần deep-read critical DAGs/flows dù catalog đã có. |
| Rủi ro chính | Static extraction bỏ sót dynamic SQL/target. Mitigation: inspect source, mark confidence, validate target at runtime only with synthetic setup. |
| DoD | 38 DAG, 83 DDL và 7 Tableau flows có owner/domain/current role/risks/disposition/confidence; critical paths có exact evidence; unknowns assigned owner/date. |
| Bằng chứng thành công | Architecture review checklist; inventory coverage report; no row sample/value in outputs. |

## M02 — BA, NFR & source authority baseline

| Field | Detail |
|---|---|
| Mục tiêu | Xác định quyết định nghiệp vụ, process, source authority, grain, freshness và acceptance cho Booking MVP trước khi chọn công nghệ. |
| Sản phẩm bàn giao | BRD/SRS MVP; BPMN lead→booking→check-in→service→sale→payment→allocation; glossary/rules; use cases; CRUD; NFR matrix; source authority/RACI; requirements traceability. |
| Thư mục | `docs/business-analysis/`, `docs/requirements/`, `docs/domain/`, `docs/mappings/`. |
| File dự kiến | `brd-vdp-platform.md`, `srs-booking-operations-mvp.md`, `bpmn-customer-service-journey.md`, `use-cases-booking-operations.md`, `crud-matrix.csv`, `business-glossary.csv`, `business-rules.csv`, `nfr-catalog.yaml`, `source-authority-matrix.csv`, `requirements-traceability.csv`. |
| Điều kiện tiên quyết | M00; evidence from M01 can evolve in parallel. |
| Phụ thuộc | Blocks M03 architecture decisions, M05 generator semantics, M09 identity and M10 KPI. |
| Rủi ro chính | Domain document không đủ hoặc rule xung đột với code/Tableau. Mitigation: evidence priority, confidence tags, unresolved rule queue. |
| DoD | MVP decisions, timestamps, state transitions, refund/cancel/cash-in/allocation semantics, SLA/freshness, RPO/RTO và security classification có owner/approval status. |
| Bằng chứng thành công | Requirement→rule→source→target→test trace for at least one Booking use case. |

## M03 — Kiến trúc đích và bộ ADR

| Field | Detail |
|---|---|
| Mục tiêu | Chọn kiến trúc tối thiểu đáp ứng business/NFR và vẫn thể hiện CDC/lakehouse learning có chủ đích. |
| Sản phẩm bàn giao | Context/capability/data-flow/component/deployment/trust-boundary diagrams; decision matrices; POC plans; ADR suite. |
| Thư mục | `docs/architecture/`, `docs/architecture/diagrams/`, `docs/decisions/adr/`, `poc/`. |
| File dự kiến | `target-architecture.md`, `deployment-environments.md`, `data-layer-contract.md`, `ADR-001-orchestration.md`, `ADR-002-cdc-event-bus.md`, `ADR-003-storage-table-format.md`, `ADR-004-transform-query-engine.md`, `ADR-005-data-quality-catalog.md`, `ADR-006-semantic-bi.md`, `ADR-007-observability.md`, `poc-acceptance-plan.md`. |
| Candidate minimum | So sánh PostgreSQL-centered, selective Kafka/lakehouse, và full proposed stack. Không score khi volume/concurrency/cost inputs vẫn unknown. |
| Điều kiện tiên quyết | M01 current state, M02 NFR/source authority draft. |
| Phụ thuộc | Blocks M04 technology-specific scaffold và M06 CDC. |
| Rủi ro chính | Chọn stack theo portfolio trend. Mitigation: operational toil/cost/reversal condition là tiêu chí bắt buộc. |
| DoD | Mỗi ADR có decision, alternatives, consequences, owner, review date, exit/supersede criteria; logical design và trust boundary pass review. |

## M04 — Repository đích và nền tảng CI

| Field | Detail |
|---|---|
| Mục tiêu | Tạo repository modular, reproducible, không secret và có quality gate từ commit đầu tiên. |
| Sản phẩm bàn giao | Folder contract; Python/tooling baseline; Compose profiles; config hierarchy; pre-commit; CI workflow; test taxonomy; Make/task entry points. |
| Thư mục | `orchestration/`, `ingestion/`, `contracts/`, `transform/`, `semantic/`, `bi/`, `synthetic-data/`, `infrastructure/`, `observability/`, `governance/`, `tests/`, `scripts/`, `docs/`, `.github/workflows/`. |
| File dự kiến | `README.md`, `pyproject.toml`, `.env.example`, `.gitignore`, `.pre-commit-config.yaml`, `Makefile` or `Taskfile.yml`, `compose.yaml`, `compose.dev.yaml`, `compose.observability.yaml`, `config/default.yaml`, `.github/workflows/ci.yaml`, `tests/README.md`. |
| Điều kiện tiên quyết | Core ADRs from M03 accepted. |
| Phụ thuộc | Enables all implementation milestones. |
| Rủi ro chính | Monorepo quá nhiều service khó chạy trên laptop. Mitigation: Compose profiles, resource budgets, optional services, pinned versions. |
| DoD | Clean machine bootstrap command works; lint/unit/schema/secret scan pass; health checks and teardown documented; no production credentials. |
| Bằng chứng thành công | CI run, dependency lock, software bill/version inventory, bootstrap log. |

## M05 — Synthetic OLTP & scenario generator

| Field | Detail |
|---|---|
| Mục tiêu | Xây source giả độc lập phản ánh lifecycle và relationships VDP mà không biến đổi/copy real rows. |
| Sản phẩm bàn giao | Domain schema; deterministic generator; config; valid/invalid scenarios; initial snapshot; time progression; CDC mutation runner; generator tests. |
| Thư mục | `synthetic-data/src/vdp_generator/`, `synthetic-data/config/`, `synthetic-data/scenarios/`, `synthetic-data/sql/`, `synthetic-data/tests/`. |
| File dự kiến | `cli.py`, `config.py`, `identity.py`, `customers.py`, `bookings.py`, `services.py`, `sales.py`, `payments.py`, `employees.py`, `products.py`, `inventory.py`, `loyalty.py`, `marketing.py`, `mutations.py`, `schema.sql`, `valid_baseline.yaml`, `late_delete_schema_change.yaml`, `invalid_quality_cases.yaml`, `test_referential_integrity.py`, `test_temporal_rules.py`, `test_determinism.py`, `test_no_real_data_dependency.py`. |
| Điều kiện tiên quyết | M02 business rules; M03 source/CDC architecture; M04 skeleton. |
| Phụ thuộc | Blocks functional ingestion and E2E tests. |
| Rủi ro chính | “Realistic” generator vô tình học/copy row values. Mitigation: independent vocab/distributions, provenance assertion, path deny-list, code review. |
| DoD | Configurable seed/scale/date/event-rate; PK/FK and temporal ordering pass; skew/seasonality/returns/cancel/late/duplicate/delete/SCD supported; default scenario valid, invalid cases isolated. |
| Bằng chứng thành công | Two runs same seed produce same hashes; scale profiles pass; no reads under `VDP_Base/dataset`. |

## M06 — Event/CDC ingestion vertical slice

| Field | Detail |
|---|---|
| Mục tiêu | Chứng minh CDC đúng semantics trên selected Booking/Sale events, không equate CDC với end-to-end real time. |
| Sản phẩm bàn giao | Source binlog setup; connector; schema/contract strategy; topic naming; raw sink; offset/restart; DLQ; replay; schema evolution tests. |
| Thư mục | `ingestion/debezium/`, `ingestion/connect/`, `contracts/events/`, `infrastructure/kafka/`, `tests/integration/cdc/`, `runbooks/`. |
| File dự kiến | `mysql-connector.json`, `topic-naming.md`, `booking-event.schema.json`, `sale-event.schema.json`, `payment-event.schema.json`, `compatibility-policy.md`, `test_initial_snapshot.py`, `test_update_delete_tombstone.py`, `test_restart_idempotency.py`, `test_replay.py`, `test_schema_evolution.py`, `cdc-recovery.md`. |
| Điều kiện tiên quyết | M05 running source; ADR-002 accepted; contract owners named. |
| Phụ thuộc | Feeds M08/M10. |
| Rủi ro chính | Duplicate/out-of-order/delete làm sai fact. Mitigation: immutable envelope, event/source/ingest time, key/version, idempotent consumer and reconciliation. |
| DoD | Snapshot + insert/update/delete/tombstone pass; restart không mất/nhân logical record; replay bounded; lag/DLQ metrics and runbook exist. |

## M07 — Batch/API ingestion framework

| Field | Detail |
|---|---|
| Mục tiêu | Xử lý nguồn không phù hợp CDC như Pancake/Ads/file/manual master bằng reusable idempotent ingestion. |
| Sản phẩm bàn giao | Base client, pagination/checkpoint, retry/backoff/rate limit, raw landing contract, file manifest, quarantine, audit log, synthetic adapters. |
| Thư mục | `ingestion/batch/`, `ingestion/api/`, `ingestion/files/`, `orchestration/dags/ingestion/`, `tests/integration/ingestion/`. |
| File dự kiến | `base_api_client.py`, `checkpoint_store.py`, `file_manifest.py`, `pancake_adapter.py`, `ads_adapter.py`, `erp_batch_adapter.py`, `ingest_api_incremental.py`, `ingest_file_manifest.py`, `test_retry_rate_limit.py`, `test_checkpoint_resume.py`, `batch-backfill.md`. |
| Điều kiện tiên quyết | M04; source contracts; synthetic API/file fixtures. |
| Phụ thuộc | Feeds M08, later M13. |
| Rủi ro chính | API access chưa có và schema thay đổi. Mitigation: contract-first mock server, raw immutable payload metadata, versioned adapters. |
| DoD | Incremental resume, timeout/retry/rate limit, duplicate file/API page, quarantine and backfill tests pass; secrets only from approved store. |

## M08 — Raw/standardized data foundation

| Field | Detail |
|---|---|
| Mục tiêu | Tách landing/raw, one-source standardization, quarantine và audit thay vì tái tạo mixed PostgreSQL staging hiện tại. |
| Sản phẩm bàn giao | Layer contracts; explicit schemas/types; dbt sources/staging; ingestion audit; dedup/delete/late handling; source freshness; reconciliation baseline. |
| Thư mục | `transform/dbt/models/sources/`, `transform/dbt/models/staging/`, `transform/dbt/tests/`, `contracts/tables/`, `governance/quality/`. |
| File dự kiến | `sources.yml`, `stg_erp__booking.sql`, `stg_erp__sale_line.sql`, `stg_erp__payment.sql`, `stg_crm__customer.sql`, `stg_hr__employee.sql`, `stg_inventory__movement.sql`, schema YAML per source, `reconciliation.sql`, `raw-standardized-contract.md`. |
| Điều kiện tiên quyết | M06/M07 streams; M03 storage/query ADR. |
| Phụ thuộc | Blocks M09–M13. |
| Rủi ro chính | Carry over `varchar(8192)`, `double precision`, `select *`. Mitigation: declared columns, semantic types, contract tests and compatibility policy. |
| DoD | Source freshness/schema/uniqueness where applicable; explicit timezones/currency/signs; duplicate/delete/late handling documented and tested; control totals available. |

## M09 — Identity & conformed dimensions

| Field | Detail |
|---|---|
| Mục tiêu | Xây enterprise identity có stewardship và dimensions dùng chung trước Customer 360/attribution. |
| Sản phẩm bàn giao | Identity policy; crosswalk; collision/manual-review queue; survivorship; consent/contact rules; product/shop/employee conformance; SCD decisions. |
| Thư mục | `transform/dbt/models/integration/identity/`, `transform/dbt/models/core/dimensions/`, `governance/identity/`, `tests/data/identity/`. |
| File dự kiến | `int_customer_identity_candidates.sql`, `int_customer_identity_resolution.sql`, `customer_source_crosswalk.sql`, `dim_customer.sql`, `dim_customer_history.sql`, `dim_product.sql`, `dim_shop.sql`, `dim_employee.sql`, `dim_date.sql`, `identity-policy.md`, `identity-exception-runbook.md`. |
| Điều kiện tiên quyết | M02 identity rules; M08 standardized records. |
| Phụ thuộc | Blocks reliable M10–M13. |
| Rủi ro chính | Phone-only dedupe gây false merge/split và PII exposure. Mitigation: source keys, weighted evidence, collision policy, masking and stewardship workflow. |
| DoD | Stable enterprise surrogate; source crosswalk effective dates; merge/unmerge/collision tests; SCD only for decision-relevant attributes; row/column security rules. |

## M10 — Booking/Operations vertical slice

| Field | Detail |
|---|---|
| Mục tiêu | Tạo sản phẩm end-to-end đầu tiên giúp vận hành thấy bất thường, root cause và next action đến từng booking. |
| Sản phẩm bàn giao | Facts/dimensions; SLA/state model; KPI catalog; canonical semantic metrics; Superset dashboard mặc định; Power BI report/semantic model tùy ADR; exception queue; UAT and reconciliation. |
| Thư mục | `transform/dbt/models/marts/operations/`, `semantic/operations/`, `bi/superset/operations/`, `bi/power-bi/operations/` (optional), `docs/analytics/operations/`, `tests/e2e/operations/`. |
| File dự kiến | `fct_booking_event.sql`, `fct_checkin.sql`, `fct_service_execution.sql`, `fct_sale.sql`, `fct_payment.sql`, `fct_employee_revenue_allocation.sql`, `mart_booking_operations.sql`, `operations_metrics.yml`, `booking-dashboard-spec.md`, `booking-driver-tree.md`, `test_booking_journey.sql`, `test_sla_reconciliation.py`, optional PBIP/PBIR/TMDL artifacts và `test_bi_metric_parity.py`. |
| Điều kiện tiên quyết | M08, M09; approved booking KPI/date/state rules. |
| Phụ thuộc | Proves platform; supplies M11/M12. |
| Rủi ro chính | Collapse booking/show-up/service/order/payment/allocation dates. Mitigation: role-playing dates and distinct immutable events. |
| DoD | Overview→driver→exception→booking drill works; SLA/bottleneck/action owner visible; cancel/no-show/late/refund test; source-to-mart reconciliation within approved tolerance; nếu dual BI thì Superset/Power BI metric parity và security behavior pass. |

## M11 — Customer/Loyalty analytics

| Field | Detail |
|---|---|
| Mục tiêu | Hỗ trợ acquisition, conversion, retention, RFM, tier, service card, renewal và loyalty economics. |
| Sản phẩm bàn giao | Customer lifecycle/cohort facts; RFM/CLV descriptive mart; tier/point/redemption/card entitlement; churn-rule segment; diagnostic/action dashboard. |
| Thư mục | `transform/dbt/models/marts/customer/`, `transform/dbt/models/marts/loyalty/`, `semantic/customer/`, `bi/superset/customer/`, `docs/analytics/customer-loyalty/`. |
| File dự kiến | `fct_customer_lifecycle_event.sql`, `fct_loyalty_point_ledger.sql`, `fct_reward_redemption.sql`, `fct_service_card_event.sql`, `dim_loyalty_tier_history.sql`, `mart_customer_rfm.sql`, `mart_customer_cohort.sql`, `mart_customer_value.sql`, `customer_metrics.yml`, `customer-loyalty-dashboard-spec.md`. |
| Điều kiện tiên quyết | M09 identity; M10 sale/payment/booking facts; approved active/churn/renewal/tier rules. |
| Rủi ro chính | Predictive claims hoặc CLV leakage/margin sai. Mitigation: descriptive horizon/version, effective dates, point liability/reward cost, label “rule-based risk”. |
| DoD | Cohort anchor and period explicit; return/refund handling; tier effective date; service-card entitlement/consumption; action priority owner; identity exception exposure controlled. |

## M12 — Finance & Inventory analytics

| Field | Detail |
|---|---|
| Mục tiêu | Hỗ trợ cash-in, margin/debt và inventory exception bằng facts đúng grain, không giữ daily workaround không cần thiết. |
| Sản phẩm bàn giao | Signed sale/return; payment/cash-in allocation; AR aging; COGS/cost allocation; stock movement and periodic snapshot; aging/reorder; dashboards. |
| Thư mục | `transform/dbt/models/marts/finance/`, `transform/dbt/models/marts/inventory/`, `semantic/finance/`, `semantic/inventory/`, `docs/analytics/finance-inventory/`. |
| File dự kiến | `fct_receivable_transaction.sql`, `fct_cash_application.sql`, `fct_cost_allocation.sql`, `fct_inventory_movement.sql`, `fct_inventory_snapshot.sql`, `mart_ar_aging.sql`, `mart_margin_analysis.sql`, `mart_inventory_exception.sql`, `finance_metrics.yml`, `inventory_metrics.yml`, dashboard specs. |
| Điều kiện tiên quyết | M09 dimensions; M10 sale/payment; approved COGS/operating cost/cash-in/consignment rules. |
| Rủi ro chính | Revenue date vs cash-in date, internal cross-brand, consignment, return sign và snapshot double-count. Mitigation: separate facts/date roles, explicit ownership/status and reconciliation. |
| DoD | AR buckets tie to synthetic ledger; gross/net margin bridge explains variance; movement reconciles position; snapshot existence justified; exception queue includes owner/action. |

## M13 — Marketing attribution analytics

| Field | Detail |
|---|---|
| Mục tiêu | Nối Ads → Lead/Pancake → Booking → Order → Revenue → Cost → Net Margin với attribution có version. |
| Sản phẩm bàn giao | Source contracts; campaign taxonomy; touchpoint/lead/funnel facts; identity stitching; attribution model; cost/margin allocation; budget decision dashboard. |
| Thư mục | `contracts/external/ads/`, `transform/dbt/models/marts/marketing/`, `semantic/marketing/`, `bi/superset/marketing/`, `docs/analytics/marketing/`. |
| File dự kiến | `google_ads_contract.yaml`, `meta_ads_contract.yaml`, `tiktok_ads_contract.yaml`, `pancake_contract.yaml`, `campaign-taxonomy.md`, `fct_marketing_touchpoint.sql`, `fct_lead_funnel.sql`, `bridge_attribution.sql`, `mart_campaign_profitability.sql`, `marketing_metrics.yml`, `marketing-effectiveness-dashboard-spec.md`. |
| Điều kiện tiên quyết | External access/contracts; M11 identity/funnel; M12 COGS/net margin. |
| Rủi ro chính | ROAS cao nhưng net margin thấp bị che bởi platform conversion, view-through, returns hoặc cost allocation. Mitigation: separate reported/reconciled metrics; show attribution version/window and margin bridge. |
| DoD | Deduplication/taxonomy/timezone/currency tests; lead→booking→sale reconciliation; model sensitivity view; no ROI/net margin publish khi cost completeness fail. |

## M14 — Governance, metadata & lineage rollout

| Field | Detail |
|---|---|
| Mục tiêu | Bảo đảm mỗi published asset discoverable, owned, classified, versioned và có remediation path; tool theo sau control. |
| Sản phẩm bàn giao | Catalog onboarding; lineage; glossary links; contracts; critical data elements; DQ scorecards; retention/access; change workflow. |
| Thư mục | `governance/catalog/`, `governance/contracts/`, `governance/quality/`, `governance/access/`, `metadata/`, `docs/governance/`. |
| File dự kiến | `asset-register.yaml`, `critical-data-elements.yaml`, `classification-policy.md`, `retention-policy.md`, `access-control-matrix.csv`, `quality-rules.yaml`, `contract-compatibility.md`, `lineage-validation.md`, `dq-remediation-runbook.md`. |
| Điều kiện tiên quyết | Stable contracts/models from M08 onward; ADR DQ/catalog. |
| Rủi ro chính | Deploy OpenMetadata/GX nhưng không có owner/remediation. Mitigation: onboard one domain after controls and owners exist; measure adoption/MTTR. |
| DoD | 100% MVP published assets have metadata/owner/lineage/DQ/access/retention; breaking change blocked or approved; DQ alert routes to owner/runbook. |

## M15 — Observability, security, performance & DR

| Field | Detail |
|---|---|
| Mục tiêu | Làm platform vận hành được: biết failure, impact, owner, recovery và cost; không gắn nhãn production chỉ vì Compose chạy. |
| Sản phẩm bàn giao | SLI/SLO; metrics/logging/alerts; pipeline/data dashboards; RBAC/secrets/audit/masking; performance baseline; backup/restore/DR exercise; runbooks. |
| Thư mục | `observability/prometheus/`, `observability/grafana/`, `observability/alerts/`, `security/`, `infrastructure/backup/`, `runbooks/`, `tests/performance/`, `tests/security/`. |
| File dự kiến | `slo-catalog.yaml`, `prometheus.yml`, dashboard JSON/provisioning, `alert-rules.yml`, `alert-routing.md`, `rbac-matrix.csv`, `secrets-policy.md`, `masking-policy.md`, `backup-plan.md`, `dr-plan.md`, `restore-test.ps1`, `load-test-plan.md`, incident runbooks. |
| Điều kiện tiên quyết | Starts with M04; evolves per component. |
| Rủi ro chính | Alert storm, untested restore, embedded secrets, laptop resource exhaustion. Mitigation: severity/dedup, restore drill, scanning, Compose profiles/resource limits. |
| DoD | Critical SLO and owner; alert includes context/runbook; no high secret vulnerability; restore meets approved RPO/RTO; measured performance baseline and capacity limit. |

## M16 — AI/ML-ready curated zone

| Field | Detail |
|---|---|
| Mục tiêu | Chuẩn bị datasets cho future ML mà không sinh prediction giả hoặc rò rỉ tương lai. |
| Sản phẩm bàn giao | Feature-ready contracts; observation/label time; point-in-time joins; training/serving schema; retention/security; leakage tests; dataset cards. |
| Thư mục | `transform/dbt/models/ml/`, `contracts/ml/`, `docs/ml/`, `tests/data/ml/`. |
| File dự kiến | `customer_churn_features.sql`, `customer_value_features.sql`, `campaign_response_features.sql`, `feature_contract.yaml`, `dataset-card-customer-churn.md`, `test_point_in_time.py`, `test_label_leakage.py`. |
| Điều kiện tiên quyết | Governed M11–M13 marts; identity and effective dates. |
| Rủi ro chính | Feature contains post-outcome data hoặc sensitive fields thiếu purpose. Mitigation: PIT tests, feature review, purpose limitation and access isolation. |
| DoD | Observation/label windows explicit; reproducible as-of build; no leakage in test scenarios; owner/consumer/retention/access documented; no model training in scope. |

## M17 — Lớp điều hành và phát hành cuối

| Field | Detail |
|---|---|
| Mục tiêu | Tổng hợp domain outcomes thành decision layer có drill, đồng thời chứng minh clean-machine reproducibility và production-readiness controls. |
| Sản phẩm bàn giao | Executive semantic view/dashboard; cross-domain metric reconciliation; demo scenarios; architecture/security/governance review; root README hoàn chỉnh; release notes; portfolio case study. |
| Thư mục | `semantic/executive/`, `bi/superset/executive/`, `bi/power-bi/executive/` (optional), `docs/release/`, `docs/portfolio/`, `tests/e2e/release/`. |
| File dự kiến | `README.md`, `executive_metrics.yml`, `executive-dashboard-spec.md`, `cross-domain-reconciliation.sql`, optional Power BI project artifacts, `test_bi_metric_parity.py`, `release-checklist.md`, `release-notes.md`, `clean-machine-runbook.md`, `architecture-review.md`, `portfolio-case-study.md`. |
| Điều kiện tiên quyết | Domain metrics approved; M14/M15 controls; M16 optional data products. |
| Rủi ro chính | Executive KPI wall hoặc claims vượt evidence. Mitigation: outcome→driver→domain drill, confidence/freshness/context and action ownership. |
| DoD | Clean machine builds synthetic source→pipelines→marts→dashboards; domain totals reconcile; restore/security review passes; docs match release tag; open exceptions have owner/expiry; README/portfolio positioning pass DEC-POS-001 và không tạo ấn tượng đây là dự án thay thế hệ thống cũ. |

## Trình tự nghiệm thu trên đường găng

```mermaid
flowchart TD
    R["Requirement and NFR approved"] --> A["Architecture and ADR approved"]
    A --> F["Repository and CI foundation"]
    F --> S["Synthetic source accepted"]
    S --> C["CDC/batch replay accepted"]
    C --> I["Identity and conformed dimensions accepted"]
    I --> B["Booking mart reconciled"]
    B --> K["KPI and semantic metrics approved"]
    K --> D["Decision dashboard UAT"]
    D --> H["Security, restore and DR evidence"]
    H --> P["Release approved"]
```

## Điều kiện sẵn sàng của một milestone

- Business outcome và decision owner đã rõ.
- Upstream contracts/grains/NFR/ADR cần thiết đã approved hoặc conditional không chặn.
- Source access hoặc synthetic substitute có contract.
- Acceptance evidence và test scenarios đã được viết trước implementation.
- Capacity, dependency và risk owner đã được gán.
- Không yêu cầu sử dụng dữ liệu thật ngoài structural analysis được phép.

## Tiêu chí hoàn thành chung

- Code, test, docs, lineage, owner và version đồng bộ.
- Unit/integration/contract/data/E2E tests theo scope pass.
- Security, privacy, quality, performance, cost và operability được review.
- Retry, replay, backfill, delete, late-data và failure path được xử lý theo contract.
- Dashboard/mart có reconciliation và business acceptance, không chỉ “query chạy”.
- Evidence được lưu trong release/validation artifact; open risk có owner/date.
