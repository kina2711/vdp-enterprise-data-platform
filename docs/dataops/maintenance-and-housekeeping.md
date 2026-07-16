# Maintenance và Housekeeping

## 1. Principle

Maintenance là scheduled workload có owner, SLO, resource budget, safety checks và evidence. Không chạy cleanup xóa file trực tiếp hoặc cùng lúc critical writes mà thiếu isolation.

## 2. Catalog

| Component | Tasks | Trigger/cadence basis | Safety |
|---|---|---|---|
| MySQL | backup, binlog retention, stats/index, account/patch | RPO/change/storage | retention > outage/replay; restore test |
| PostgreSQL | backup/WAL, vacuum/analyze, bloat, connections, migration/patch | DB growth/upgrade | per logical DB; migration compatibility |
| Kafka | retention, segment/disk, topic/config/ACL audit, partition balance | lag/replay/disk | do not delete beyond source recovery gap |
| Connect/Debezium | connector config/status, offset/schema history, version upgrade | change/lag/errors | pause/resume/restart/re-snapshot drill |
| Apicurio | schema export/backup, compatibility/config audit | schema change | consumer decode tests |
| SeaweedFS | capacity, object integrity, volume maintenance, backup | growth/errors | no manual Iceberg file deletion |
| Lakekeeper | DB backup, catalog/table/namespace audit, upgrade | catalog changes | consistent object/catalog recovery |
| Iceberg | compact data/delete files, rewrite manifests, expire snapshots, remove orphans, stats | file/manifest/query thresholds | retention/LKG/active commit safety, dry-run/inventory |
| Trino | stats/catalog/workload groups, query history, patch | query/SLO/version | compatibility/security/load test |
| Airflow | metadata cleanup, DAG parse, provider upgrade, zombie/task audit | DB/toil/version | retain required audit; pause/backup migrations |
| dbt | dependencies/docs/artifacts, full-refresh justification | release/change | lock packages; no uncontrolled full refresh |
| Superset | metadata/export/DB backup, cache cleanup, dependency patch | report/change/storage | RLS/dataset/dashboard smoke |
| Prometheus/Grafana | retention/cardinality, rule/dashboard review, patch | TSDB/alert quality | preserve required evidence separately |
| CI/artifacts | cache/artifact cleanup, action/dependency update | retention/security | keep release/audit manifest; no mutable action |
| Secrets/access | rotate, recertify, revoke expired, break-glass review | age/role/incident | test consumers; no value in evidence |

## 3. Iceberg safe maintenance

Identify tables/snapshots/readers/writers; ensure no active commit; protect LKG/recovery snapshots; run bounded compaction/manifest; validate counts/DQ/query; expire only policy-eligible; orphan removal with age/safety horizon; record before/after files/size/query/controls. Never delete object paths manually.

## 4. Patch/upgrade calendar

Security critical expedited; regular dependency review; stateful major upgrade scheduled with backup/restore, compatibility and rollback. Avoid upgrading multiple tightly coupled Kafka/Connect/Registry/Iceberg/catalog components in same change unless matrix requires.

## 5. Housekeeping evidence

Task/component/version, trigger, actor, start/end, before/after metrics, affected assets, safety checks, result, exception and next due. Alert if critical maintenance/backup/restore verification overdue.

