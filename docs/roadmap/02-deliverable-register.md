# Sổ đăng ký deliverable dự kiến của VDP

**Version:** 0.1  
**Status:** Proposed file contract — chưa tạo implementation files  
**Rule:** Chỉ tạo file khi milestone đạt Definition of Ready. Nếu ADR thay đổi stack, cập nhật register trước khi scaffold.

## 1. Thư mục gốc và nền tảng kỹ thuật

| Planned path | Milestone | Purpose | Acceptance gate |
|---|---|---|---|
| `README.md` | M04/M17 | Entry point, architecture, bootstrap, project boundary và định vị greenfield | Clean-machine reader chạy được happy path; tuyên bố rõ hệ thống tự xây mới, độc lập, synthetic-only và không phải migration/rebuild/replacement của hệ thống cũ |
| `pyproject.toml` | M04 | Python dependencies, lint, type-check và test config | Locked/reproducible dependencies; CI pass |
| `.env.example` | M04 | Danh sách biến môi trường không chứa secret | Secret scan pass; từng biến có mô tả |
| `.gitignore` | M04 | Chặn credential, runtime volume, generated data và real dataset | Negative tests cho forbidden paths |
| `.pre-commit-config.yaml` | M04 | Local quality/secret/schema gates | Hooks pass trên clean checkout |
| `Makefile` hoặc `Taskfile.yml` | M04 | Interface chuẩn cho bootstrap/test/up/down/demo | Commands idempotent và documented |
| `compose.yaml` | M04 | Core local integration profile | Pinned versions, health checks, networks/volumes |
| `compose.dev.yaml` | M04 | Dev overrides | Không làm thay đổi production-like defaults âm thầm |
| `compose.observability.yaml` | M15 | Optional monitoring/log profile | Resource budget và health checks |
| `config/default.yaml` | M04 | Non-secret defaults | Config precedence tests |
| `.github/workflows/ci.yaml` | M04 | Lint/unit/contract/dbt/security/integration gates | Required checks xanh |
| `tests/README.md` | M04 | Test pyramid và conventions | Mỗi test layer có owner/entry command |

## 2. Tài liệu chương trình, yêu cầu và kiến trúc

| Planned path | Milestone | Purpose | Acceptance gate |
|---|---|---|---|
| `docs/00-program/project-charter.md` | M00 | Scope, outcomes, out-of-scope, governance | Owner approval |
| `docs/00-program/raci.md` | M00 | Accountability theo role | Không có critical activity thiếu A/R |
| `docs/00-program/raid-register.csv` | M00 | Risks, assumptions, issues, dependencies | Owner/trigger/review date đầy đủ |
| `docs/00-program/document-register.yaml` | M00 | Version/status/owner cho artifacts | Validation schema pass |
| `docs/governance/policies/real-data-boundary.md` | M00 | Cấm real data runtime/demo/test | CI path/provenance checks pass |
| `docs/01-current-state/current-state-assessment.md` | M01 | Evidence-backed architecture assessment | Architecture review |
| `docs/01-current-state/source-system-register.yaml` | M01 | Authority, access, change/freshness per source | Required fields complete or explicit unknown |
| `docs/01-current-state/dag-disposition.csv` | M01 | Retain/rewrite/split/merge/replace/retire 38 DAGs | 38/38 rows plus evidence/confidence |
| `docs/01-current-state/ddl-table-disposition.csv` | M01 | Target disposition 83 staging tables | 83/83 rows plus layer/grain |
| `docs/01-current-state/tableau-rule-migration-register.csv` | M01 | Disposition calculation/join/filter/output | 7/7 package coverage; rule status tracked |
| `docs/01-current-state/mapping-gap-register.csv` | M01 | Missing view/join/source mappings | Owner/impact/closure evidence |
| `docs/business-analysis/brd-vdp-platform.md` | M02 | Enterprise business requirements | Business outcome and KPI approval |
| `docs/requirements/srs-booking-operations-mvp.md` | M02 | Functional/NFR/interfaces/acceptance cho MVP | Requirements traceability pass |
| `docs/business-analysis/bpmn-customer-service-journey.md` | M02 | Lead→booking→service→sale→payment process | Events/exceptions/data objects validated |
| `docs/business-analysis/use-cases-booking-operations.md` | M02 | Actor flows và exception paths | Acceptance cases executable |
| `docs/business-analysis/crud-matrix.csv` | M02 | Process×entity ownership | No orphan critical entity |
| `docs/domain/business-glossary.csv` | M02 | Governed terms và synonyms | Owner/steward and conflict status |
| `docs/domain/business-rules.csv` | M02 | Versioned rules, trigger, exceptions | Rule-to-test links |
| `docs/requirements/nfr-catalog.yaml` | M02 | Freshness/scale/availability/RPO/RTO/security/cost | Owner approval and measurable targets |
| `docs/mappings/source-authority-matrix.csv` | M02 | System-of-record per concept | Conflicts explicitly resolved/open |
| `docs/mappings/requirements-traceability.csv` | M02 | Requirement→rule→source→model→test→KPI | MVP vertical slice complete |
| `docs/architecture/target-architecture.md` | M03 | Business/information/data/app/technology/deployment views | Architecture gate pass |
| `docs/architecture/deployment-environments.md` | M03 | Local vs test vs production-like boundaries | Trust/failure/recovery paths explicit |
| `docs/architecture/data-layer-contract.md` | M03 | Landing/raw/stg/int/mart/semantic responsibilities | No mixed-layer ambiguity |
| `docs/decisions/adr/ADR-001-orchestration.md` | M03 | Airflow vs alternatives | Decision/reversal conditions approved |
| `docs/decisions/adr/ADR-002-cdc-event-bus.md` | M03 | Kafka/Debezium scope | Consumer/replay/freshness value demonstrated |
| `docs/decisions/adr/ADR-003-storage-table-format.md` | M03 | PostgreSQL/warehouse vs Iceberg | Cost/scale/ops POC evidence |
| `docs/decisions/adr/ADR-004-transform-query-engine.md` | M03 | dbt/SQL/Spark/Trino role | Workload-based decision |
| `docs/decisions/adr/ADR-005-data-quality-catalog.md` | M03 | dbt/Soda/GX/OpenMetadata phasing | Owner/remediation model established |
| `docs/decisions/adr/ADR-006-semantic-bi.md` | M03 | Superset vs Power BI vs dual BI; shared semantic service khi cần | Metric parity, license, gateway, CI/CD, security và concurrency evidence |
| `docs/decisions/adr/ADR-007-observability.md` | M03 | Metrics/logging/tracing stack | Incident/use-case-based choice |

## 3. Synthetic data files

| Planned path | Milestone | Purpose | Acceptance gate |
|---|---|---|---|
| `synthetic-data/src/vdp_generator/cli.py` | M05 | Generate/simulate command interface | Seed/scale/domain/date options tested |
| `synthetic-data/src/vdp_generator/config.py` | M05 | Typed configuration and validation | Invalid config fails clearly |
| `synthetic-data/src/vdp_generator/identity.py` | M05 | Synthetic identifiers, cross-source linkage and collision scenarios | No real identifiers; collision tests |
| `synthetic-data/src/vdp_generator/customers.py` | M05 | Customer lifecycle/consent/source records | PK/rules/distribution tests |
| `synthetic-data/src/vdp_generator/bookings.py` | M05 | Booking states, SLA, cancel/no-show | State/temporal tests |
| `synthetic-data/src/vdp_generator/services.py` | M05 | Check-in/service execution/card consumption | Event order tests |
| `synthetic-data/src/vdp_generator/sales.py` | M05 | Orders/lines/returns/discounts | Signed return/reconciliation tests |
| `synthetic-data/src/vdp_generator/payments.py` | M05 | Payment, receivable and cash-in allocation | Allocation/control total tests |
| `synthetic-data/src/vdp_generator/employees.py` | M05 | Employee/org/transfer/allocation | Effective-date tests |
| `synthetic-data/src/vdp_generator/products.py` | M05 | Product/category/E-code/voucher/service-card | Mapping/effective-date tests |
| `synthetic-data/src/vdp_generator/inventory.py` | M05 | Movement/position/consignment/purchase | Stock equation tests |
| `synthetic-data/src/vdp_generator/loyalty.py` | M05 | Tier/points/redemption/renewal | Ledger/non-negative policy tests |
| `synthetic-data/src/vdp_generator/marketing.py` | M05 | Campaign/touchpoint/lead/cost | Funnel and taxonomy tests |
| `synthetic-data/src/vdp_generator/mutations.py` | M05 | CDC update/delete/late/duplicate/schema change | Event scenario tests |
| `synthetic-data/sql/schema.sql` | M05 | Synthetic OLTP schema | Migration and PK/FK validation |
| `synthetic-data/scenarios/valid_baseline.yaml` | M05 | Default valid scenario | All domain integrity tests pass |
| `synthetic-data/scenarios/late_delete_schema_change.yaml` | M05 | Reliability/replay scenarios | Expected CDC outcomes asserted |
| `synthetic-data/scenarios/invalid_quality_cases.yaml` | M05 | Controlled DQ failures | Isolated from default and detected |
| `synthetic-data/tests/test_no_real_data_dependency.py` | M05 | Enforce provenance boundary | Fails any forbidden path/read/import |

## 4. Ingestion, contracts và orchestration

| Planned path | Milestone | Purpose | Acceptance gate |
|---|---|---|---|
| `ingestion/debezium/mysql-connector.json` | M06 | Versioned CDC connector config without secrets | Snapshot/update/delete/restart pass |
| `contracts/events/booking-event.schema.json` | M06 | Booking event contract | Compatibility and semantic review |
| `contracts/events/sale-event.schema.json` | M06 | Sale/return event contract | Key/sign/time/delete semantics |
| `contracts/events/payment-event.schema.json` | M06 | Payment/cash-in event contract | Allocation and PII classification |
| `contracts/events/compatibility-policy.md` | M06 | Breaking/non-breaking change policy | Contract test gate |
| `tests/integration/cdc/test_initial_snapshot.py` | M06 | Initial snapshot evidence | Expected row/key/control totals |
| `tests/integration/cdc/test_update_delete_tombstone.py` | M06 | Change/delete evidence | State matches contract |
| `tests/integration/cdc/test_restart_idempotency.py` | M06 | Offset/restart safety | No lost/duplicated logical state |
| `tests/integration/cdc/test_replay.py` | M06 | Bounded replay/backfill | Deterministic output/control totals |
| `ingestion/api/base_api_client.py` | M07 | Timeout/retry/backoff/rate-limit base | Fault injection tests |
| `ingestion/api/checkpoint_store.py` | M07 | Incremental state/checkpoint | Resume/idempotency tests |
| `ingestion/api/pancake_adapter.py` | M07 | Contract-first Pancake adapter | Mock API and schema version tests |
| `ingestion/api/ads_adapter.py` | M07 | Ads-platform adapter interface | Platform-specific contract tests |
| `ingestion/files/file_manifest.py` | M07 | Governed manual/file ingestion | Duplicate/hash/quarantine tests |
| `orchestration/dags/ingestion/ingest_cdc_health.py` | M06 | Observe connector/source lag, not transform business data | Retry/timeout/SLO/alert tests |
| `orchestration/dags/ingestion/ingest_api_incremental.py` | M07 | Schedule bounded API increments | Data-interval/backfill tests |
| `runbooks/cdc-recovery.md` | M06 | Connector offset/replay recovery | Game-day walkthrough |
| `runbooks/batch-backfill.md` | M07 | Safe date-range backfill | Synthetic backfill evidence |

## 5. dbt core, identity và marts

| Planned path | Milestone | Purpose | Acceptance gate |
|---|---|---|---|
| `transform/dbt/dbt_project.yml` | M08 | dbt project contract | Parse/compile/docs/test pass |
| `transform/dbt/models/sources/sources.yml` | M08 | Source schema/freshness/ownership | Freshness/contract checks |
| `transform/dbt/models/staging/stg_erp__booking.sql` | M08 | One-source booking standardization | Explicit columns/types/timezone |
| `transform/dbt/models/staging/stg_erp__sale_line.sql` | M08 | Sale line/return standardization | Grain/sign/key tests |
| `transform/dbt/models/staging/stg_erp__payment.sql` | M08 | Payment/cash-in standardization | Currency/time/amount tests |
| `transform/dbt/models/staging/stg_crm__customer.sql` | M08 | Customer source record standardization | PII classification/masking |
| `transform/dbt/models/integration/identity/int_customer_identity_candidates.sql` | M09 | Candidate matching evidence | No automatic unsafe merge |
| `transform/dbt/models/integration/identity/int_customer_identity_resolution.sql` | M09 | Governed resolution/crosswalk | Collision/merge/unmerge tests |
| `transform/dbt/models/core/dimensions/dim_customer.sql` | M09 | Current governed customer dimension | Key/PII/access tests |
| `transform/dbt/models/core/dimensions/dim_customer_history.sql` | M09 | Decision-relevant SCD history | Effective interval/no-overlap tests |
| `transform/dbt/models/core/dimensions/dim_product.sql` | M09 | Conformed product/E-code attributes | Mapping/hierarchy tests |
| `transform/dbt/models/core/dimensions/dim_shop.sql` | M09 | Conformed branch/shop hierarchy | Code/crosswalk tests |
| `transform/dbt/models/core/dimensions/dim_employee.sql` | M09 | Conformed employee/organization | Effective-date/access tests |
| `transform/dbt/models/marts/operations/fct_booking_event.sql` | M10 | Immutable booking state events | Event key/order tests |
| `transform/dbt/models/marts/operations/fct_checkin.sql` | M10 | Arrival/Face ID event fact | Identity/time tests |
| `transform/dbt/models/marts/operations/fct_service_execution.sql` | M10 | Service execution grain | Booking/service relation tests |
| `transform/dbt/models/marts/operations/fct_sale.sql` | M10 | Order line/return fact | Signed measures/control totals |
| `transform/dbt/models/marts/operations/fct_payment.sql` | M10 | Payment/cash-in fact | Allocation/control totals |
| `transform/dbt/models/marts/operations/fct_employee_revenue_allocation.sql` | M10 | Employee allocation event | Ratio/amount reconciliation |
| `transform/dbt/models/marts/operations/mart_booking_operations.sql` | M10 | SLA/bottleneck/exception serving mart | KPI/UAT reconciliation |
| `transform/dbt/models/marts/customer/mart_customer_rfm.sql` | M11 | Versioned RFM segmentation | As-of/refund/identity tests |
| `transform/dbt/models/marts/customer/mart_customer_cohort.sql` | M11 | Retention cohort analysis | Anchor/period/censoring tests |
| `transform/dbt/models/marts/loyalty/fct_loyalty_point_ledger.sql` | M11 | Point earn/burn/expiry ledger | Balance reconciliation |
| `transform/dbt/models/marts/loyalty/fct_service_card_event.sql` | M11 | Entitlement/consumption/transfer history | Quantity/status/expiry tests |
| `transform/dbt/models/marts/finance/mart_ar_aging.sql` | M12 | Receivable aging and priority | Ledger/bucket/as-of tests |
| `transform/dbt/models/marts/finance/mart_margin_analysis.sql` | M12 | Revenue→gross/net margin bridge | COGS/cost/refund reconciliation |
| `transform/dbt/models/marts/inventory/fct_inventory_movement.sql` | M12 | Immutable stock movement | Stock equation tests |
| `transform/dbt/models/marts/inventory/fct_inventory_snapshot.sql` | M12 | Legitimate periodic position snapshot | Non-additive usage/snapshot tests |
| `transform/dbt/models/marts/inventory/mart_inventory_exception.sql` | M12 | OOS/overstock/slow/reorder queue | Threshold/action owner UAT |
| `transform/dbt/models/marts/marketing/mart_campaign_profitability.sql` | M13 | Reconciled campaign funnel/margin | Attribution/cost completeness tests |

## 6. Semantic, BI và analytics specification

| Planned path | Milestone | Purpose | Acceptance gate |
|---|---|---|---|
| `semantic/operations/operations_metrics.yml` | M10 | Booking/SLA governed metrics | Owner/formula/grain/time/version approved |
| `docs/analytics/operations/booking-driver-tree.md` | M10 | MECE root-cause structure | Drivers interpretable/actionable |
| `docs/analytics/operations/booking-dashboard-spec.md` | M10 | Executive→diagnostic→exception→detail design | UAT questions and actions pass |
| `semantic/customer/customer_metrics.yml` | M11 | Retention/RFM/CLV/loyalty definitions | Effective-date and margin basis approved |
| `docs/analytics/customer-loyalty/customer-loyalty-dashboard-spec.md` | M11 | Lifecycle/cohort/RFM/action dashboard | Priority/action workflow UAT |
| `semantic/finance/finance_metrics.yml` | M12 | Revenue/cash-in/AR/margin definitions | Finance control-total approval |
| `semantic/inventory/inventory_metrics.yml` | M12 | Position/turnover/OOS/reorder definitions | Stock owner approval |
| `semantic/marketing/marketing_metrics.yml` | M13 | CTR/CPL/CAC/ROAS/ROI/margin definitions | Attribution/cost version visible |
| `semantic/executive/executive_metrics.yml` | M17 | Only approved cross-domain metrics | All domain reconciliations pass |
| `bi/superset/operations/` | M10 | Operations dashboard assets | No business transform in BI |
| `bi/superset/customer/` | M11 | Customer/Loyalty dashboard assets | RLS/PII/drill tests |
| `bi/superset/finance/` | M12 | Finance dashboard assets | Finance access/reconciliation |
| `bi/superset/inventory/` | M12 | Inventory dashboard assets | Exception/action UAT |
| `bi/superset/marketing/` | M13 | Marketing dashboard assets | Platform vs reconciled labels |
| `bi/superset/executive/` | M17 | Executive overview and domain drill | No unreconciled metric published |
| `bi/power-bi/README.md` | M10 | Power BI authoring, license, gateway, environment và deployment contract | ADR-006 approved; không chứa credential/cache |
| `bi/power-bi/operations/` | M10 | Optional Operations PBIP/PBIR/TMDL project | Canonical metric parity, RLS and refresh tests |
| `bi/power-bi/customer-loyalty/` | M11 | Optional Customer/Loyalty Power BI project | PII/RLS, cohort/RFM and parity tests |
| `bi/power-bi/finance/` | M12 | Optional Finance Power BI project | Finance reconciliation and access approval |
| `bi/power-bi/inventory/` | M12 | Optional Inventory Power BI project | Stock metric parity and action UAT |
| `bi/power-bi/marketing/` | M13 | Optional Marketing Power BI project | Attribution version/cost completeness visible |
| `bi/power-bi/executive/` | M17 | Optional Executive Power BI project | All domain metrics approved and reconciled |
| `tests/e2e/bi/test_bi_metric_parity.py` | M10–M17 | Compare canonical mart metrics with each BI implementation | Zero unexplained variance outside approved tolerance |

## 7. Governance, operations và AI-ready artifacts

| Planned path | Milestone | Purpose | Acceptance gate |
|---|---|---|---|
| `governance/catalog/asset-register.yaml` | M14 | Published asset owner/domain/classification | 100% MVP assets registered |
| `governance/catalog/critical-data-elements.yaml` | M14 | Fields requiring stronger control | Owner/rule/access/retention complete |
| `governance/quality/quality-rules.yaml` | M14 | Machine-readable DQ controls | Rule severity/threshold/remediation tested |
| `governance/access/access-control-matrix.csv` | M14 | RBAC/RLS/column masking | Least-privilege review |
| `docs/governance/retention-policy.md` | M14 | Retention/delete/legal assumptions | Owner/exception/review date |
| `observability/slo-catalog.yaml` | M15 | Pipeline/data/platform SLI/SLO | Alerts linked to SLO and owner |
| `observability/prometheus/prometheus.yml` | M15 | Metrics scraping config | Targets healthy and versioned |
| `observability/alerts/alert-rules.yml` | M15 | Severity/materiality alerts | Fault injection and dedup tests |
| `security/rbac-matrix.csv` | M15 | Service/user permissions | Least privilege and separation review |
| `security/secrets-policy.md` | M15 | Secret lifecycle and allowed stores | Secret scan + rotation scenario |
| `security/masking-policy.md` | M15 | PII masking/tokenization/RLS | Access tests per role |
| `infrastructure/backup/backup-plan.md` | M15 | Backup scope/order/retention | Backup job evidence |
| `infrastructure/backup/dr-plan.md` | M15 | Dependency recovery and RPO/RTO | Approved DR exercise |
| `runbooks/restore-platform.md` | M15 | Restore procedure | Clean restore meets RPO/RTO |
| `transform/dbt/models/ml/customer_churn_features.sql` | M16 | Point-in-time descriptive feature set | PIT/leakage/access tests |
| `transform/dbt/models/ml/customer_value_features.sql` | M16 | Customer value features | As-of/margin basis tests |
| `contracts/ml/feature_contract.yaml` | M16 | Producer/consumer/schema/observation/label contract | Compatibility and governance review |
| `docs/ml/dataset-card-customer-churn.md` | M16 | Intended use, limitations, lineage, risks | Owner and responsible-use review |
| `docs/release/clean-machine-runbook.md` | M17 | Reproduce entire synthetic demo | Independent execution pass |
| `docs/release/architecture-review.md` | M17 | Final business/tech/security/governance review | Pass/conditional with exceptions |
| `docs/portfolio/portfolio-case-study.md` | M17 | Câu chuyện kiến trúc, trade-off và bằng chứng của một hệ thống greenfield tự xây | Khớp release tag; không real data/secret; không tuyên bố migration, cutover, thay thế hoặc xây lại hệ thống cũ |

## 8. Metadata nghiệm thu cấp file

Mỗi planned artifact khi được tạo phải có hoặc liên kết tới:

- `owner`, `reviewer`, `status`, `version`, `last_reviewed`;
- requirement/ADR/milestone IDs;
- inputs/outputs, dependencies và downstream consumers;
- security classification và real-data boundary;
- test/validation evidence;
- known limitations, open assumptions và review/expiry date;
- changelog hoặc version-control history.

## 9. Cổng chất lượng của register

- [ ] Không có planned runtime file nào đọc `VDP_Base/dataset/**`.
- [ ] Mỗi milestone có ít nhất một code/config artifact, một test/evidence artifact và một documentation artifact nếu có implementation.
- [ ] Các file technology-specific chỉ được tạo sau ADR tương ứng.
- [ ] Các KPI/dashboard files chỉ được tạo sau metric owner, grain, time basis và reconciliation design.
- [ ] Mọi path đổi tên/xóa được cập nhật đồng thời trong milestone backlog và master roadmap.
