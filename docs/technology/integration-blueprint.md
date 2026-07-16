# Blueprint tích hợp giữa các thành phần

## 1. Interface contracts

| Producer | Consumer | Interface | Contract bắt buộc | Failure owner |
|---|---|---|---|---|
| Synthetic generator | MySQL | SQL transaction/API | seed, scenario, PK/FK, transaction/event time | Synthetic Data Owner |
| MySQL | Debezium | row-based binlog | table allowlist, PK, binlog retention, source position | DE |
| Debezium | Kafka | Kafka Connect records | key, before/after, op, source position, timestamps | DE |
| Apicurio | Producer/consumer | Registry API | subject/artifact naming, compatibility, version | Data Contract Owner |
| Kafka | Iceberg sink | Consumer group/control topic | commit interval, routing, schema evolution, DLQ | DE/DataOps |
| API/file/batch | L0 | S3/Iceberg + manifest | request/checkpoint/file hash/schema/provenance | Source Owner/DE |
| L0 | dbt/Trino | Iceberg REST/SQL | immutable envelope, partition, watermark | AE |
| dbt models | Published mart | Atomic Iceberg snapshot | grain/key/tests/reconciliation/publication status | AE/Business Owner |
| Published mart | Superset/Power BI | Trino SQL/JDBC/ODBC | metric version, freshness, RLS/CLS | BI Architect |
| Jobs/services | Observability | metrics/logs/OpenLineage | no payload/PII; run/dataset IDs; SLI labels | DataOps |

## 2. CDC envelope tối thiểu

| Field | Mục đích |
|---|---|
| `event_id` | Deterministic identity từ source/transaction/table/key/position |
| `source_system` / `source_table` | Provenance |
| `aggregate_key` | Kafka partitioning và business dedup |
| `operation` | `r/c/u/d/tombstone` |
| `source_position` | binlog file/position hoặc GTID |
| `transaction_id` / `event_sequence` | Ordering trong transaction |
| `source_event_time` | Thời điểm source commit/event |
| `ingested_at` | Debezium/Kafka time |
| `landed_at` | Iceberg commit/landing time |
| `schema_version` | Contract compatibility |
| `before` / `after` | Source change; restricted columns protected |
| `trace_id` | Correlation với pipeline/reverse delivery |

Không dùng Kafka offset đơn lẻ làm enterprise business key. Các table không có PK không được CDC production-reference trước khi có key policy.

## 3. State và replay ownership

| State | Authority | Backup/recovery |
|---|---|---|
| MySQL transaction/binlog | MySQL | DB backup + binlog retention; regeneration chỉ cho DEV |
| Connect offsets/config/status | Kafka Connect internal topics | Replication + config-as-code + recovery test |
| Schema history | Debezium internal history topic | Compacted/replicated; recovery mode có runbook |
| Event contract | Apicurio + Git source | Registry backup + schema files/tags |
| Kafka events | Kafka | Retention theo replay window; không là long-term archive |
| L0 event archive | Iceberg/object store | Snapshot/object/catalog backup; immutable |
| Batch cursor/checkpoint | Control DB | Transactional state + audit manifest |
| dbt run/publication | Airflow/dbt artifacts/control DB | Rebuild from L0; last-known-good mart pointer |

## 4. Publication protocol

1. Ingest ghi vào L0 với run/event provenance.
2. Standardization tạo candidate snapshot.
3. Contract, key, temporal và reconciliation tests chạy trên candidate.
4. Nếu fail: quarantine/evidence; published snapshot không đổi.
5. Nếu pass: atomic commit/publish; cập nhật dataset version/freshness.
6. BI cache/refresh chỉ kích hoạt sau publish event.

## 5. Delete, late data và schema evolution

- Source delete luôn tồn tại trong L0 envelope; current-state table áp dụng delete, event fact giữ audit theo retention.
- Late/out-of-order events so sánh source position/version, không dùng ingestion time để ghi đè mù.
- Additive nullable field có thể backward-compatible; rename/drop/type narrowing là breaking change và phải dual-read/dual-write hoặc version topic/table.
- Raw schema evolution không tự động publish sang mart. Contract owner phê duyệt target semantic impact.

## 6. Security path

BI identity → Trino access control → Lakekeeper/catalog policy → vended/technical object credential. Người dùng BI không nhận S3 key. Airflow, Kafka Connect, dbt và BI có workload identity riêng. Local insecure mode chỉ được dùng trên isolated network và không trở thành production config.

## 7. Anti-coupling rules

- Airflow không chở DataFrame lớn qua XCom.
- Kafka không chứa canonical metrics.
- Iceberg catalog không thay metadata discovery catalog.
- OpenMetadata không là source of truth cho schema contract.
- Superset/Power BI không viết ngược vào canonical tables.
- Reverse delivery dùng outbox/delivery ledger riêng, không query ngẫu nhiên trực tiếp từ dashboard mart.
