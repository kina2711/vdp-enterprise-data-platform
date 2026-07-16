# Đặc tả milestone triển khai

## Quy ước

Effort là khoảng `person-day` tập trung; 1 person-day kế hoạch = 6 giờ làm thực chất. Calendar đã tính capacity một người 15–20 giờ/tuần, context switching và maintenance. Danh sách file chi tiết được quản lý trong register `04`–`06`.

## MS-00 — Execution Control và Repository Foundation

**Work packages:** WP-010–WP-014 · **Window:** W01–W03 · **Complexity:** L · **Effort:** 22–32 ngày

- Mục tiêu: biến thiết kế Phase 4/6/7 thành repository có entry point, CI, config/secrets contract và evidence model thực thi được.
- Deliverables: Taskfile/Make-equivalent; Python workspace; Compose core skeleton; pre-commit; CI; policy/schema validation; release/evidence manifest.
- Thư mục: root config, `platform/`, `infrastructure/compose/`, `contracts/`, `governance/`, `scripts/`, `tests/`, `.github/workflows/`, `evidence/` placeholder ignored đúng policy.
- Code: config loader/validator; path deny/provenance scanner; manifest validator; bootstrap/readiness commands; CI impact router.
- Documents: developer quickstart, local environment runbook, contribution/change workflow, evidence guide.
- Prerequisites: G9; core component versions/ADR; resource budget; no real secrets.
- Dependencies: tuần tự WP-010→011→012/013→014; Compose và CI có thể song song sau scaffold.
- Tests/evidence: clean checkout; lint/unit; fixture chứng minh secret/real-data path bị chặn; Compose config/health; manifest schema.
- Risks: scaffold quá rộng, image incompatibility, local resource exhaustion. Mitigation: only core profile, pinned digest, smoke test từng service.
- DoD: `task validate`, `task test:unit`, `task compose:config`, `task security:scan` chạy từ checkout sạch; không generated state vào Git.

## MS-01 — Synthetic Booking Source

**Work packages:** WP-020–WP-024 · **Window:** W03–W08 · **Complexity:** XL · **Effort:** 30–45 ngày

- Mục tiêu: tạo OLTP MySQL độc lập đủ logic Booking→Service→Order→Payment để test CDC, không biến đổi dữ liệu thật.
- Deliverables: approved synthetic source contract; normalized MySQL schema; deterministic generator; temporal lifecycle; valid/invalid/CDC/scale profiles; seed manifest.
- Thư mục: `synthetic-data/src/vdp_synthetic/`, `synthetic-data/config/`, `synthetic-data/scenarios/`, `synthetic-data/sql/`, `tests/synthetic/`.
- Code: CLI `generate`, `seed`, `advance-time`, `emit-cdc`, `reset`; Faker providers riêng; scenario builders; invariant assertions.
- Documents: entity/grain/time model, distribution rationale, scenario catalog, provenance declaration, generator runbook.
- Prerequisites: owner khóa Booking state/no-show/cancel/walk-in scope tối thiểu; identity chỉ dùng synthetic identifiers.
- Dependencies: contract→base generator→lifecycle→CDC/invalid→scale; provenance scan chạy xuyên suốt.
- Tests/evidence: determinism hash; PK/FK; temporal order; state transition; skew/seasonality profile; invalid case isolation; no dependency/path tới reference dataset.
- Risks: vô tình học value thật; generator quá “đẹp”; time logic không deterministic. Mitigation: independent Faker rules, edge-case matrix, injected clock/seed.
- DoD: tái sinh được các scale profile, chạy time progression và CDC insert/update/delete/late/duplicate/out-of-order/tombstone có expected manifest.

## MS-02 — CDC/Lakehouse Walking Skeleton

**Work packages:** WP-030–WP-034 · **Window:** W07–W16 · **Complexity:** XL · **Effort:** 41–61 ngày

- Mục tiêu: chứng minh compatibility và đường đi một booking event từ MySQL binlog đến Silver queryable, replayable.
- Deliverables: lakehouse POC matrix; Kafka/Debezium/Connect/Apicurio profile; Bronze envelope; Silver canonical/current; Airflow thin orchestration.
- Thư mục: `platform/connectors/`, `platform/kafka/`, `lakehouse/iceberg/`, `transformations/dbt/models/staging|intermediate/`, `orchestration/airflow/`, `tests/integration|replay/`.
- Code/config: connector JSON templates; schema subjects/compatibility; Iceberg sink; table bootstrap/migrations; dedup/order/tombstone model; DAG factory/callback.
- Documents: CDC runbook, offset/reset policy, schema evolution matrix, POC report, failure/replay procedure.
- Prerequisites: R1 source; component versions; source contract; state semantics cho current snapshot.
- Dependencies: interoperability POC trước sink; Kafka profile trước CDC; Bronze trước Silver; orchestration chỉ wrap stable commands.
- Tests/evidence: initial snapshot plus live changes; connector restart; duplicate/out-of-order; delete; schema compatible/breaking; object loss simulation; replay equivalence; lineage/correlation.
- Risks: component version mismatch, small-file explosion, connector state loss, false ordering across tables. Mitigation: POC gate, scoped tables, checkpoint backup, explicit ordering limitations.
- DoD: cùng scenario/offset window tạo cùng canonical result; Bronze immutable; breaking schema bị chặn; end-to-end lag quan sát được.

## MS-03 — Booking/Operations Decision Product

**Work packages:** WP-040–WP-044 · **Window:** W10–W24 · **Complexity:** XL · **Effort:** 37–58 ngày

- Mục tiêu: release vertical slice đầu tiên có mart, metric, dashboard root-cause/action và operational evidence.
- Deliverables: signed booking rule pack; dbt fact/dim/bridge/mart; semantic metrics; Superset dashboard; Power BI optional parity; UAT/sign-off.
- Thư mục: `transformations/dbt/models/marts/operations/`, `semantic/metrics/operations/`, `bi/superset/operations/`, `bi/powerbi/operations/` optional, `tests/acceptance/booking/`.
- Code: incremental event/snapshot models; reconciliation; SLA/driver calculations only when approved; RLS dataset; action export/log.
- Documents: KPI/driver tree, dashboard wireframe, metric contract, model spec, operator runbook, release note.
- Prerequisites: Booking MUST blockers closed; Silver stable; conformed branch/employee scope; security policy.
- Dependencies: rule→models→metrics→dashboard→UAT. Wireframe may chạy song song after metric questions, không code formula trước approval.
- Tests/evidence: dbt unit/schema/custom; source-to-mart totals; late event restatement; semantic parity; dashboard RLS/drill/freshness; UAT-001..008/017..020 relevant.
- Risks: owner không khóa threshold; KPI double-count; BI logic drift. Mitigation: contract state prevents publish; one semantic definition; grain assertions.
- DoD: operator hoàn tất scenario what→anomaly→driver→booking/employee→action; 0 Sev-1/2; replay/reconcile/security pass.

## MS-04 — Customer Identity và Conformed Core

**Work packages:** WP-050–WP-051 · **Window:** W20–W31 · **Complexity:** XL · **Effort:** 19–29 ngày

- Mục tiêu: tạo identity ledger có stewardship và conformed dimensions dùng lại xuyên domain.
- Deliverables: identity policy/SOP; source party/identity evidence; candidate/conflict/decision ledger; merge/unmerge audit; customer/product/branch/employee SCD/bridges.
- Code: deterministic safe match; candidate queue; survivorship function theo owner; effective-dated models; conformance tests.
- Documents: identity decision table, steward runbook, PII handling, merge/unmerge UAT, conformed dimension contract.
- Prerequisites: owner/steward; key authority; retention/access; role semantics.
- Dependencies: policy trước code; ledger trước golden dimension; domain facts chỉ link enterprise key sau conformance.
- Tests/evidence: shared phone không auto-merge; multiple identities; conflict; merge/unmerge reversible; SCD no-overlap; RLS/tokenization.
- Risks: false merge là high severity. Mitigation: conservative policy, queue, immutable audit, no phone-only rule.
- DoD: identity decisions reproducible/reversible; no unresolved high-risk merge enters certified marts.

## MS-05 — Customer/Loyalty Decision Products

**Work packages:** WP-052–WP-053 · **Window:** W29–W38 · **Complexity:** XL · **Effort:** 24–36 ngày

- Mục tiêu: cohort/RFM/retention và loyalty ledger/tier analysis dẫn tới care action.
- Deliverables: customer lifecycle marts; versioned cohort/RFM/retention/churn/CLV-actual metrics; loyalty ledger/balance/tier; dashboards/action queues.
- Code: point-in-time cohort; RFM cutoff; repeat purchase; earn/burn/expire; effective tier; segment action export idempotent.
- Documents: metric/decision contracts, loyalty economics scope, dashboard spec, UAT, limitations (không predictive churn/CLV nếu chưa model).
- Prerequisites: identity proven; order/payment basis; loyalty policy and owner approval.
- Tests/evidence: cohort membership, time travel, tier boundary, balance roll-forward, promotion scope, action dedup/security.
- Risks: churn/CLV ambiguity, loyalty ROI causal overclaim. Mitigation: label actual vs predicted, version horizon, descriptive/incremental claim boundary.
- DoD: owners phê duyệt metric và action; source-to-semantic reconciliation; customer-level access tests pass.

## MS-06 — Finance/Inventory Decision Products

**Work packages:** WP-060–WP-063 · **Window:** W24–W43 · **Complexity:** XL · **Effort:** 49–74 ngày

- Mục tiêu: tách order/payment/refund/revenue/cost; xây AR as-of và inventory movement/balance action products.
- Deliverables: authoritative rule pack/control totals; ledgers/facts; AR aging; gross/net margin khi đủ; stock movement/checkpoint; exception dashboards.
- Code: partial/overpayment/refund/reversal; accounting/cash dates; cost link; as-of; transfer pairing; balance roll-forward; reorder only with approved inputs.
- Documents: finance/inventory reconciliation specification, metric contracts, close/restatement policy, runbooks và UAT.
- Prerequisites: Finance/Inventory owner; source authority; UOM/currency/timezone; cost allocation; product conformance.
- Dependencies: rule→ledger facts→reconciliation→marts→semantic/action. Net margin không chạy trước cost scope; balance không chạy trước opening checkpoint.
- Tests/evidence: ledger totals; partial/refund cases; AR boundary; cost/unallocated bucket; transfer one-sided; late movement restatement; negative stock policy.
- Risks: sai tiền, period mismatch, legitimate negative stock, cost allocation giả. Mitigation: publication block, explicit unknown/unallocated, owner tolerance/sign-off.
- DoD: financial/stock totals reconcile theo tolerance; as-of reproducible; exceptions có owner/action; no silent exclusions.

## MS-07 — Marketing Attribution và Profitability

**Work packages:** WP-070–WP-072 · **Window:** W32–W47 · **Complexity:** XL · **Effort:** 33–50 ngày

- Mục tiêu: nối Ads/Pancake/ERP từ spend đến lead/booking/order/margin với attribution có version.
- Deliverables: API contracts/mocks; incremental ingestion; campaign/touchpoint crosswalk; funnel/attribution/margin marts; budget decision dashboard.
- Code: API state/rate-limit/backoff; late-window restatement; currency/timezone; ID mapping; unmapped bucket; attribution model interface; ROI/ROAS semantics.
- Documents: API/source assessment, attribution ADR/contract, reconciliation and limitation, dashboard/analysis spec, UAT.
- Prerequisites: permitted API access or synthetic mock; campaign taxonomy; customer/order/margin foundations; owner model/window.
- Tests/evidence: API retries/state; platform totals; unmapped completeness; attribution credit constraints; multi-touch/version; ROAS vs ROI vs net-margin cases.
- Risks: access/rate limit, tracking gaps, cross-device identity, causal overclaim. Mitigation: mocks, completeness indicators, versioned descriptive attribution, no budget automation without approval.
- DoD: funnel reconciles within known gaps; user sees channel creating profit vs only revenue; recommendations show assumptions/limitations.

## MS-08 — Enterprise, AI-ready và Cross-cutting Controls

**Work packages:** WP-080–WP-090 · **Window:** W03–W49 · **Complexity:** XL/continuous · **Effort:** 68–111 ngày phân bổ xuyên release

- Mục tiêu: controls được chứng minh cùng từng data product; cuối kỳ tạo executive view và curated point-in-time datasets.
- Deliverables: registry/contracts/lineage, DQ/quarantine, observability/alerts, security/access, backup/DR, capacity/cost, executive semantics, AI-ready contracts.
- Code/config: policy validators, OpenLineage, test routing, metrics/alerts, backup/restore scripts, benchmark harness, point-in-time joins/no-leakage tests.
- Prerequisites: core runtime; owner/legal/RPO/RTO decisions theo capability.
- Tests/evidence: metadata completeness; forced DQ failure; incident game-day; RLS negative; restore/replay; performance/load; feature time-travel/no-leakage; dual-BI parity.
- Risks: optional-stack overload, vanity governance, alert noise, unproven DR. Mitigation: activation triggers, outcome measures, drill evidence, scope by criticality.
- DoD: mỗi certified product có contract/lineage/DQ/SLO/runbook/access/evidence; executive chỉ dùng certified metrics; AI-ready không bị gọi là feature store.

## MS-09 — Final Hardening và Portfolio Release

**Work packages:** WP-100 · **Window:** W48–W50 · **Complexity:** XL · **Effort:** 10–15 ngày

- Mục tiêu: tạo release tái lập với tuyên bố trung thực về mức bằng chứng.
- Deliverables: full regression; defect closure; restore/replay/security/performance evidence; SBOM/provenance; README; architecture/lineage diagrams; synthetic demo; release notes.
- Prerequisites: ít nhất R3 proven; các R4–R8 chỉ đưa vào release nếu đạt gate riêng.
- Tests/evidence: clean-machine bootstrap, seeded demo, cross-layer reconciliation, dashboard UAT, backup restore, dependency scan, link/doc check.
- Risks: ép scope cuối kỳ, “production-ready” overclaim, tài liệu lệch runtime. Mitigation: scope manifest, evidence labels, automated doc/config validation.
- DoD: người khác có thể clone, bootstrap, sinh data, chạy pipeline, xem dashboard và verify evidence theo runbook; README nêu rõ hệ thống greenfield tự xây và synthetic-only.
