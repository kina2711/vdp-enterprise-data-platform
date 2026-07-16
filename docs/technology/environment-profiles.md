# Environment và service profiles

## 1. Nguyên tắc

Không yêu cầu laptop chạy toàn bộ platform cùng lúc. Mỗi profile chứng minh một outcome và có resource budget/teardown riêng.

| Profile | Thành phần | Outcome | Chạy mặc định |
|---|---|---|---|
| `core` | MySQL, PostgreSQL, SeaweedFS, Lakekeeper, Trino, Airflow LocalExecutor, dbt CLI | Batch source → Iceberg → mart | Có |
| `cdc` | Kafka KRaft, Kafka Connect/Debezium, Apicurio, Iceberg sink | Snapshot + I/U/D/tombstone/replay | Theo milestone |
| `bi` | Superset; Power BI chạy ngoài Compose | Published mart → governed dashboard | Theo nhu cầu |
| `observability` | Prometheus, Grafana, exporters; Loki optional overlay | Infra/pipeline/data SLI và alert | Theo test |
| `quality` | Soda Core optional runner | Contract scan ngoài dbt | Theo POC |
| `metadata` | OpenMetadata stack | Catalog/discovery POC | Không mặc định |
| `scale-test` | Trino workers tăng thêm, Spark optional, load generator | 10M/100M benchmark | Thủ công |

## 2. Local resource guard đề xuất

Các con số là budget khởi điểm, không phải capacity claim.

| Profile | RAM budget gợi ý | CPU behavior | Disk behavior |
|---|---:|---|---|
| `core` | 10–14 GB | 4–6 logical cores | 30–80 GB synthetic |
| `core+cdc` | 16–22 GB | 6–8 cores | Kafka retention + Iceberg small files |
| `core+bi` | 14–18 GB | query bursts | BI cache/extract bounded |
| `observability` overlay | +2–4 GB | low/steady | metric/log retention capped |
| `scale-test` | machine-specific | exclusive run | separate benchmark volume |

Nếu máy không đủ, CI dùng contract/unit tests và một smoke profile nhỏ; integration/scale tests chạy tuần tự. Không swap-thrashing để tạo benchmark giả.

## 3. Environment matrix

| Control | DEV local | CI | Production-reference |
|---|---|---|---|
| Data | Synthetic seed nhỏ | Deterministic fixtures | Synthetic-only project; external contracts nếu được ủy quyền sau này là scope mới |
| Availability | Best effort | Ephemeral | Theo OP-1/OP-2/AN-1 |
| Kafka | 1 combined KRaft | Ephemeral 1 node | Separate controller/broker, replicated |
| Trino | Single node | Single node smoke | Coordinator/worker separation |
| Object store | Single local SeaweedFS | Ephemeral | Managed S3/HA S3-compatible after ADR |
| Secrets | `.env` ignored/dev secret files | CI secret store | External secrets manager |
| TLS/auth | May be relaxed only on isolated loopback | Service tokens | Mandatory TLS/workload identity |
| Backup | Rebuildable + selected volumes | None | Backup, restore drill, RPO/RTO evidence |
| Observability | Optional overlay | Test artifacts | Persistent SLI/alert/audit |

## 4. Startup dependency order

```mermaid
flowchart LR
    NET["Networks/volumes"] --> PG["PostgreSQL"]
    NET --> MYSQL["MySQL"]
    NET --> S3["SeaweedFS S3"]
    PG --> CAT["Lakekeeper"]
    S3 --> CAT
    CAT --> TRINO["Trino"]
    PG --> AIR["Airflow"]
    MYSQL --> CDC["Kafka/Connect CDC profile"]
    CDC --> CAT
    TRINO --> DBT["dbt bootstrap/build"]
    TRINO --> BI["Superset"]
```

Readiness phải kiểm tra API/query thật, không chỉ process alive. Bootstrap bucket/catalog/schema/topic là idempotent job, không nhét vào application startup một cách không kiểm soát.

## 5. Stop/restore

- `down` không xóa volume mặc định.
- `reset` là lệnh riêng, hiển thị target tuyệt đối và chỉ xóa volume trong target project.
- Restore test dựng catalog/object/control DB theo dependency order rồi reconcile snapshot/table/control totals.
- Synthetic source có thể tái sinh nhưng CDC offset, catalog metadata và evidence không được coi là có thể bỏ nếu đang kiểm thử recovery.
