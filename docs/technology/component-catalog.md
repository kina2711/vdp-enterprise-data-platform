# Danh mục thành phần công nghệ

Mỗi mục phân biệt rõ `selected`, `optional`, `deferred` hoặc `rejected`. Version chỉ được pin sau POC ở Phase 4.

## 1. MySQL — selected

| Thuộc tính | Thiết kế VDP |
|---|---|
| Vai trò | Synthetic OLTP duy nhất; tạo Booking, customer, sale, payment, inventory và lifecycle changes |
| Lý do | Phù hợp yêu cầu binlog/Debezium và mô phỏng transaction source độc lập |
| Không phải | Analytical warehouse, metadata catalog hoặc nơi chứa real dataset |
| Trade-off | Dễ CDC nhưng thêm một DB engine so với all-PostgreSQL |
| Alternative | PostgreSQL logical decoding; bị loại vì A-003 đã duyệt MySQL synthetic |
| Best practice | row-based binlog, full row image, GTID nếu phù hợp, UTC storage/explicit timezone, PK bắt buộc, dedicated CDC account, binlog retention > maximum outage/recovery window |
| Test | Snapshot, insert/update/delete, transaction ordering, connector outage vượt/ngắn hơn retention |

## 2. PostgreSQL — selected cho control state

| Thuộc tính | Thiết kế VDP |
|---|---|
| Vai trò | Airflow metadata, Superset metadata, Lakekeeper backing store và application control/audit nhỏ |
| Boundary | Mỗi workload dùng database/schema/user riêng; không dùng một shared superuser |
| Trade-off | Giảm số DB engine nhưng tạo shared failure domain local; production-reference phải tách backup/restore và capacity |
| Best practice | pin major version, migration job, connection pool, PITR/backup, least privilege; không lưu analytical facts tại đây |

## 3. Apache Airflow — selected

| Thuộc tính | Thiết kế VDP |
|---|---|
| Vai trò | Orchestrate bounded batch/API ingestion, dbt build, reconciliation, publication, Iceberg maintenance và recovery workflow |
| Lý do | Strong scheduling/backfill/data interval, existing VDP evidence và ecosystem; Airflow 3 có Task SDK/asset-aware capabilities |
| Trade-off | Metadata DB, scheduler/web/API operational cost; asset semantics không tự thay data contract |
| Alternative | Dagster tốt về asset-centric DX; Prefect nhẹ hơn nhưng không đủ lý do đổi knowledge path |
| Best practice | DAG mỏng, no business SQL in Python, timezone-aware fixed start, use data intervals, idempotent task, pools/timeouts/retries, no network call at parse time, dynamic mapping bounded/stable |
| Local | LocalExecutor; không dùng Celery chỉ để giả lập distributed execution |
| Scale trigger | Celery/Kubernetes executor chỉ khi concurrent task/resource isolation vượt local executor |

## 4. Debezium + Kafka Connect — selected trong profile `cdc`

| Thuộc tính | Thiết kế VDP |
|---|---|
| Vai trò | Initial snapshot và capture MySQL row-level insert/update/delete/schema changes |
| Lý do | Log-based CDC giữ delete và source position; Kafka Connect cung cấp lifecycle/offset/status |
| Trade-off | Offset/schema history/connector upgrade là state cần backup và test; restart có thể phát duplicate |
| Alternative | Debezium Server giảm Kafka nhưng mất event-bus learning/multi-consumer; polling đơn giản nhưng delete/order yếu |
| Best practice | allowlist selected tables; dedicated account; immutable connector config; heartbeat; schema history replicated; snapshot modes tested; monitor lag and binlog headroom |
| Outcome contract | At-least-once transport + idempotent sink/model = exactly-once business outcome, không claim network exactly-once tuyệt đối |

## 5. Apache Kafka KRaft — selected có giới hạn

| Thuộc tính | Thiết kế VDP |
|---|---|
| Vai trò | Durable short/medium-retention event backbone, replay buffer và decoupling CDC consumers |
| Phạm vi | Chỉ Booking/check-in/sale/payment và events có OP-1/replay/multiple-consumer value |
| Local | Một combined broker/controller cho development; không gọi là HA |
| Production reference | Tách controller/broker, replication, rack/zone, TLS/SASL, quotas và tested restore/rebuild strategy |
| Trade-off | Stateful JVM service, partitions/retention/upgrade; không phải archive lâu dài |
| Best practice | key theo stable aggregate/business key, compacted topic cho state khi cần, retention theo replay SLA, DLQ không thay remediation, consumer lag SLI |

## 6. Apicurio Registry — selected cho governed events

| Thuộc tính | Thiết kế VDP |
|---|---|
| Vai trò | Lưu Avro/JSON Schema, compatibility và artifact version cho event contract |
| Lý do | OSS và tách schema khỏi payload; phù hợp Kafka Connect/Debezium POC |
| Trade-off | Thêm stateful service; compatibility mode sai có thể block hoặc phá consumer |
| Alternative | Confluent Schema Registry; Git JSON schemas nếu event scope nhỏ |
| Best practice | backward-compatible mặc định, explicit breaking-change process, subject naming chuẩn, schema ID audit, CI compatibility test |

## 7. Apache Iceberg Sink Connector — selected qua POC

| Thuộc tính | Thiết kế VDP |
|---|---|
| Vai trò | Ghi Kafka records vào L0 Iceberg tables, commit coordination và exactly-once sink semantics |
| Lưu ý | Sink exactly-once không loại nhu cầu dedup/reconciliation ở business grain |
| Trade-off | Small files, commit frequency, schema routing và delete envelope cần tuning |
| Best practice | Static allowlist, explicit destination table, controlled schema evolution, commit interval aligned freshness, quarantine incompatible event, monitor control topic |

## 8. SeaweedFS S3 endpoint — selected cho local POC

| Thuộc tính | Thiết kế VDP |
|---|---|
| Vai trò | Local S3-compatible object store cho Parquet, Iceberg metadata và raw files |
| Lý do | Maintained, Apache-2.0, có container/binary và scale-out path; thay MinIO đã archive |
| Trade-off | S3 compatibility không đồng nghĩa 100% mọi API; operating model khác managed cloud object storage |
| Alternative | AWS S3/Azure Blob/GCS production; RustFS local; Ceph/Seaweed scale; MinIO rejected |
| Best practice | bucket tách raw/warehouse/audit, versioning/lifecycle khi hỗ trợ, no public bucket, service identity, checksum, multipart/list/delete/conditional-write POC |

## 9. Apache Iceberg v2 + Parquet — selected

| Thuộc tính | Thiết kế VDP |
|---|---|
| Vai trò | Open table contract cho L0–L4, snapshots, atomic commit, schema/partition evolution, row-level delete/update |
| Lý do | Scale ceiling, time travel/replay, multi-engine and storage-compute separation |
| Trade-off | Snapshot expiration, orphan cleanup, compaction, manifests và commit conflicts phải vận hành |
| Alternative | PostgreSQL simplest; Delta mạnh trong Spark ecosystem; Hudi ingestion-oriented nhưng tăng complexity |
| Best practice | v2 baseline; Parquet; hidden partition transforms; target file size; maintenance schedule; snapshot retention theo policy; never manually delete table files |

## 10. Lakekeeper Iceberg REST Catalog — selected qua POC

| Thuộc tính | Thiết kế VDP |
|---|---|
| Vai trò | Namespace/table metadata, REST interoperability, warehouse credentials/auth boundary |
| Lý do | Docker Compose path, PostgreSQL backend, REST standard và Trino integration; implementation có thể thay |
| Trade-off | Project maturity/support phải được đánh giá; thêm catalog DB/backup |
| Alternative | Apache Polaris, Nessie, managed Glue/Unity; JDBC catalog đơn giản nhưng kém decoupling |
| Best practice | auth bật ngoài disposable local, dedicated DB, catalog backup, unique table locations, deny direct object credential cho BI, compatibility test across Trino/Iceberg sink/Spark optional |

## 11. Trino — selected

| Thuộc tính | Thiết kế VDP |
|---|---|
| Vai trò | SQL query, Iceberg DML/MERGE, BI access, federated validation và maintenance procedures |
| Lý do | Tách compute/storage, Iceberg connector mature, JDBC/ODBC path |
| Trade-off | Coordinator memory/concurrency, write tuning và catalog security; một-node local không đại diện production |
| Alternative | DuckDB cho dev/test nhỏ; Spark SQL cho batch; warehouse managed khi budget có |
| Best practice | workload groups, query limits, TLS/auth, catalog file secrets externalized, predicate/partition pruning, EXPLAIN evidence, bounded MERGE, atomic publish |

## 12. dbt Core + dbt-trino — selected

| Thuộc tính | Thiết kế VDP |
|---|---|
| Vai trò | `stg_`, `int_`, `dim_`, `fct_`, marts, tests, docs, exposures và model lineage |
| Lý do | Chuyển business logic khỏi DAG/Tableau thành SQL versioned/testable |
| Trade-off | Adapter compatibility với Trino/Iceberg phải pin; incremental MERGE cần correctness test |
| Alternative | SQLMesh có virtual environments; raw SQL nhẹ nhưng thiếu governance/test conventions |
| Best practice | explicit columns/types, model contracts, unique/not-null/relationship/reconciliation, incremental predicate, full-refresh safety, no canonical metric inside BI |

## 13. Spark — optional, không core

| Thuộc tính | Thiết kế VDP |
|---|---|
| Chỉ dùng khi | 100M profile, compaction/backfill hoặc transformation vượt Trino resource/time threshold |
| Không dùng cho | Mọi DAG hoặc chỉ để ghi “big data” vào portfolio |
| Trade-off | JVM memory, image size, catalog compatibility, tuning, duplicate engine logic |
| Exit | Nếu Trino maintenance/merge đạt POC thì Spark profile tắt mặc định |

## 14. Python ingestion và dlt — thin framework selected, dlt deferred

Python framework chịu trách nhiệm cursor/checkpoint, rate limit, retry with jitter, manifest, checksum, raw envelope, quarantine và audit. Airflow chỉ điều phối.

`dlt` chỉ được nhận sau POC nếu giữ được explicit state, idempotent replay, schema contract, delete semantics và giảm đáng kể custom code. Airbyte không được chọn cho baseline vì service footprint và connector behavior khó minh bạch hơn yêu cầu portfolio này.

## 15. Data Quality — dbt/Python selected; Soda optional; GX rejected khỏi baseline

- dbt tests: model-level keys, relationships, accepted values và custom SQL.
- Python/SQL reconciliation: source ledger → L0 → core → mart, temporal và monetary control totals.
- Soda Core: POC cho source/raw data contract và operational scan nếu không trùng dbt.
- Great Expectations: không chọn baseline vì tạo thêm suite/checkpoint/store abstraction trong khi dbt + contract tests đã đủ MVP; có thể ADR lại nếu DataFrame validation trở thành nhu cầu chính.
- Failed rows chứa synthetic sensitive-like data vẫn phải bị redact/retention control.

## 16. Metadata/lineage — dbt + OpenLineage selected; OpenMetadata deferred

Phase đầu publish dbt artifacts, model owners, exposures, source contracts, Airflow/OpenLineage events và static lineage registry. OpenMetadata chỉ bật khi asset/persona/discovery trigger đạt; metadata catalog không được dùng thay owner/steward/approval.

## 17. Superset và Power BI

| Tool | Vai trò | Mode |
|---|---|---|
| Superset | OSS baseline, reproducible dashboards và SQL access qua Trino | Core BI |
| Power BI | Enterprise showcase; import/DirectQuery được benchmark; RLS/metric parity | Optional |
| Tableau | Chỉ là evidence để migrate rule; không nằm trong target runtime | Retired target |
| Cube | Headless semantic/cache/API nếu trigger | Deferred |

Semantic logic nằm ở governed marts/metric contract. Dashboard chỉ có formatting, visual calculation không làm thay đổi business definition và drill/action configuration.

## 18. Prometheus, Grafana, Loki và OpenLineage

- Prometheus: scrape service/pipeline exporters và SLI.
- Grafana: dashboard vận hành, alert routing và runbook link.
- Loki: chỉ bật khi log search/correlation có evidence; local baseline dùng structured stdout + bounded retention.
- OpenLineage: job/run/dataset event; không chứa PII payload.
- Alert phải có owner, severity, business impact, dedup và remediation; “service up” không thay data freshness/reconciliation.

## 19. Docker Compose, Kubernetes và Terraform

Docker Compose là local development/integration, dùng profiles, healthcheck, resource limits, volumes, networks và pinned digests. Kubernetes/Terraform không nằm trong Phase 3 baseline vì chưa có cloud/environment authority. Production-reference mô tả control cần có nhưng không giả vờ triển khai HA. Khi environment được chọn, hạ tầng-as-code sẽ được ADR riêng ở Phase 7.
