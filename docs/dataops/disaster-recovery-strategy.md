# Chiến lược Disaster Recovery

## 1. DR scope

DR covers loss/corruption/unavailability of a failure domain, not ordinary task retry. Local Compose can validate procedure but cannot prove geographic/zone resilience.

## 2. Recovery tiers

| Tier | Products | Proposed RPO/RTO | Strategy |
|---|---|---|---|
| DR-1 | OP-1 Booking selected path | ≤15m / ≤4h | source/binlog/raw replay, protected metadata/object backup, prioritized rebuild |
| DR-2 | OP-2 operational products | ≤2h / ≤8h | backup + incremental replay/rebuild |
| DR-3 | AN-1 analytical | ≤24h / ≤24h unless Finance stricter | deterministic rebuild from raw/ledger + metadata restore |

Targets từ NFR đã duyệt ở mức proposed; chỉ claim khi repeated drill đạt.

## 3. Failure domains

Host/laptop, container process, volume/disk, PostgreSQL shared instance, object store, catalog metadata, Kafka cluster/source retention, network/DNS, credential/key, CI/artifact registry, code/config corruption, BI workspace và operator error.

## 4. Production-reference patterns

Independent backup location; separate credentials; infrastructure-as-code after provider ADR; multi-zone/HA only where service class and budget justify; documented warm/cold recovery choice; DNS/endpoint switch; dependency order; audit/communication. Active-active bị loại khỏi baseline do cost/complexity và unknown production demand.

## 5. DR declaration

Incident commander with DataOps/Domain/Security declares based on impact/estimated restore path, not merely service restart. Freeze changes, preserve evidence, select recovery point, communicate data-as-of and expected update cadence.

## 6. Exercises

Quarterly-like cadence is a design suggestion, not staffing commitment. Minimum before production-ready claim: clean restore for PostgreSQL/catalog+objects; Kafka/Connect rebuild/replay; full Booking vertical recovery; BI/semantic restore; secret/key loss scenario; operator-error rollback. Repeat after major stateful upgrade.

## 7. Success

Target service/data available, RPO/RTO measured, critical reconciliation/security/access pass, alerts operate, owner/consumer validates, gaps/actions tracked. “Container started” is not DR success.

