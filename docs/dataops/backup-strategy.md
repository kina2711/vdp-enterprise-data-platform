# Chiến lược Backup

## 1. Backup ≠ bảng `*_backup`

Backup là bản sao độc lập, versioned, có catalog, encryption/access, retention và restore test. Copy table trong cùng database/object failure domain không phải backup và không thay rollback/replay.

## 2. Recovery sources

| State | Primary recovery source |
|---|---|
| Code/config/contracts/dashboards | Git + immutable release artifacts |
| Synthetic source | generator config/seed/event scenario + optional MySQL backup/binlog |
| Raw immutable events/files | object store backup/replication + source replay window |
| Kafka buffer | rebuild/replay from MySQL/raw; config/topic manifests |
| Analytical tables | Iceberg object data+metadata + catalog DB; derived models rebuildable |
| Control metadata | PostgreSQL logical databases backup |
| BI metadata | Superset DB + source exports; Power BI governed source artifacts/service backup constraints |
| Observability | dashboards/rules code; selected audit/metrics evidence, not all ephemeral metrics |

## 3. Backup types

Full/base + incremental/WAL/binlog where supported; object versioning/snapshot/replication; logical export for portability; application exports; configuration/release manifests. Tool choice must match consistent restore, not chỉ file copy.

## 4. Consistency groups

Iceberg warehouse files và Lakekeeper/catalog database cần consistent recovery point; orphan/missing metadata làm table unusable. Superset app version/migrations phải compatible DB backup. Connect/registry/Kafka state recovery aligned source retention/replay. Record backup start/end and component checkpoint.

## 5. 3-2-1 adaptation

Production-reference target: ≥3 copies, 2 media/failure mechanisms, 1 off-host/failure-domain. Local portfolio may only simulate with second local path, nhưng không gọi đó là disaster-resilient; test-reference should use independent target when available.

## 6. Security

Encrypt transit/at rest, backup identity write-only/read restricted, key separate, no credential in archive, catalog/checksum, immutability/object lock when supported and proven. Synthetic restricted-like data retains classification.

## 7. Scheduling/retention

Frequency derives service-class RPO and change rate. Retention derives governance policy; currently owner/legal approval gaps remain. Backup job success alone insufficient—verify checksum/catalog and regular restore.

## 8. Verification

Automated existence/age/size/checksum/encryption/catalog; restore smoke into isolated environment; application migration compatibility; business reconciliation; RPO/RTO measurement; delete/legal hold behavior.

## 9. Exclusions

Cache/temp/dbt target, rebuildable package cache, local logs and ephemeral Prometheus data generally not backed up unless evidence purpose. Exclusion documented with rebuild path and impact.

