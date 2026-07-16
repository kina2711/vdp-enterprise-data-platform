# Runbook Restore và Replay

## 1. Preconditions

Authorized incident/drill/change; defined environment/scope/recovery point; backups/inventory/checksums/keys available; target isolated; artifact/version compatibility known; owner and success controls assigned. Không restore đè live state trước evidence/approval.

## 2. Recovery order

1. Repository/release/config/secrets/IAM/network.
2. Synthetic generator/source schema; MySQL base/binlog or deterministic regenerate.
3. Object store raw/warehouse checkpoint.
4. Lakekeeper catalog DB consistent with warehouse.
5. PostgreSQL control/audit/reconciliation.
6. Kafka/registry/Connect config and replay position.
7. Trino/catalog connectivity.
8. Airflow metadata/migrations; pause schedules initially.
9. dbt rebuild/reconcile/publish LKG.
10. Superset/Power BI metadata and refresh.
11. Observability/alerts and final readiness.

Exact order adjusts by scenario but catalog-object consistency precedes analytical query; scheduler remains paused until dependencies and offsets verified.

## 3. Restore procedure

Declare drill/incident; record start/RPO target; provision clean compatible runtime; restore credentials securely; verify backup checksum/catalog; restore component; run technical integrity; restore next dependency; no consumer traffic until critical data/control validation.

## 4. CDC replay

Determine last validated offset/watermark and source/raw availability. Choose connector recovery mode deliberately; prevent accidental full snapshot duplicate. Replay to isolated/new target or idempotent sink; monitor duplicate/ordering/lag; reconcile event counts/keys/deletes; promote only after catch-up.

## 5. Derived data rebuild

Use bounded `as_of` and model versions; rebuild raw→staging→core→marts; recompute impacted snapshots; run identity/SCD/sale/payment/inventory/service-card controls; create publish marker. Do not use current wall clock to produce different history.

## 6. Validation

Technical: service/readiness/schema/metadata/file counts. Data: source/raw offsets, counts, keys, DQ, reconciliation, late/delete. Security: access/masking/audit/secrets. Consumer: semantic/BI smoke and data-as-of. Measure actual data loss and declaration-to-reconciled-publish.

## 7. Abort/rollback

Abort if backup inconsistent, wrong key/version, restore would overwrite newer valid state, reconciliation fails or unauthorized data exposure. Preserve failed environment/evidence; return to LKG; revise plan.

## 8. Evidence

Scenario, recovery point, backups/digests/configs, timeline, commands via approved task interface, actors, measured RPO/RTO, before/after controls, gaps, exceptions and preventive actions. No raw dump/payload.

