# Kiến trúc Observability

## 1. Sáu lớp quan sát

| Lớp | Signals | Câu hỏi |
|---|---|---|
| Infrastructure | CPU/memory/disk/network/process/container | Hạ tầng có đủ tài nguyên/đang sống? |
| Service | request/query/error/latency/connection/queue | Service có phục vụ đúng? |
| Pipeline | DAG/task/run/retry/duration/watermark/backfill | Pipeline có chạy/tiến triển? |
| Data outcome | freshness/volume/schema/DQ/reconciliation/publish | Dữ liệu có đúng và usable? |
| Lineage/contract | declared-vs-observed, schema version, consumer impact | Change/failure ảnh hưởng gì? |
| Security/cost | deny/grant/export/secret age, storage/query/resource trend | Dùng an toàn và trong budget? |

Prometheus/Grafana baseline; structured logs qua stdout; Loki chỉ bật khi search/correlation benefit vượt toil. OpenLineage cho job/dataset events, không payload.

## 2. Golden signals theo component

- MySQL/PostgreSQL: connections, transactions, replication/binlog/WAL headroom, disk, backup age.
- Kafka: under-replicated/local single-node caveat, partition/bytes, consumer lag, disk, controller health.
- Connect/Debezium/sink: connector/task state, error/retry/DLQ, source lag, offset age, commit duration.
- Object/Iceberg/Lakekeeper: request errors/latency, capacity, commit conflict, snapshot/file/manifest counts, maintenance age.
- Trino: query success/queued/running/p95, scan bytes, memory/spill, workload group rejection.
- Airflow: scheduler heartbeat, DAG/task failure/retry/duration/queue, SLA, zombie, metadata DB.
- dbt/data: run/model/test/reconciliation/freshness/publish status.
- Superset/Power BI: query/refresh success/latency/cache, RLS/metric parity.

## 3. End-to-end correlation

Use `correlation_id`, `run_id`, `event_id` (not direct business identifier), source offset/watermark, contract/model/release version and publish ID. Trace: source commit → raw ingest → model build → quality/reconcile → publish → BI refresh.

## 4. SLI computation

Freshness from source event/commit to published data, not Airflow end time. Availability from successful decision-product read/query, not container uptime. Correctness from critical DQ/reconciliation. Recovery from incident declaration to validated service/data publish.

## 5. Cardinality/privacy

Metrics labels cannot use customer/order/booking/employee IDs, query text or file path. Logs redact. High-cardinality details go bounded incident evidence with tokenized locator.

## 6. Dashboards

Platform overview → service dependency → pipeline/data product → DQ/reconciliation → capacity/cost → security/audit. Dashboard has owner, audience, SLO panels, data-as-of and runbook links; không tạo dashboard cho mọi exporter metric.

## 7. Failure injection

Kill service/task, pause connector, inject duplicate/late/schema break, exhaust disk threshold, fail BI refresh, corrupt test metadata, remove credential and simulate stale data. Verify detect → route → contain → recover → evidence.

