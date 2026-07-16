# Thiết kế Docker Compose Profiles

## 1. Profiles

| Profile | Services logic | Default | Trigger |
|---|---|---|---|
| `source` | MySQL synthetic OLTP/generator runner | dependency của core tests | source/schema/generator work |
| `storage` | PostgreSQL control, SeaweedFS, Lakekeeper, Trino | core | analytical path |
| `orchestration` | Airflow API/scheduler/triggerer/worker as selected local topology | core | scheduled path |
| `transform` | dbt runner | on-demand | model build/test |
| `bi` | Superset metadata/app/worker if needed | optional within core demo | dashboard work |
| `cdc` | Kafka KRaft, Kafka Connect/Debezium, Apicurio, Iceberg sink | off | OP-1/replay tests |
| `observability` | Prometheus, Grafana, exporters/alerting | off for light dev; required release test | SLO/alert work |
| `governance` | optional Soda/OpenMetadata pilot | off | approved trigger/POC only |
| `scale-test` | tuned resource overlays/load generator | manual | benchmark only |

Power BI Desktop/Service không chạy trong Compose; nó là external optional consumer.

## 2. Dependency/readiness order

```mermaid
flowchart LR
    PG["PostgreSQL control"] --> LK["Lakekeeper"]
    OBJ["SeaweedFS S3"] --> LK
    LK --> TR["Trino"]
    PG --> AF["Airflow"]
    MYSQL["MySQL synthetic"] --> DBZ["Debezium/Connect"]
    K["Kafka KRaft"] --> DBZ
    REG["Apicurio"] --> DBZ
    DBZ --> SINK["Iceberg sink"]
    LK --> SINK
    OBJ --> SINK
    TR --> DBT["dbt build"]
    DBT --> SUP["Superset"]
    AF --> DBT
```

Compose `depends_on` không đủ; bootstrap phải chờ readiness API/query/migration, không chỉ process running.

## 3. Network zones

- `edge`: loopback-bound UIs only.
- `app`: Airflow/dbt/connectors/Superset.
- `data`: DB/object/catalog/Kafka/Trino; không public host exposure mặc định.
- `observability`: scrape/alert endpoints, no data payload.

Service chỉ join network cần thiết. Host port allowlist document; database/Kafka/object admin ports không bind `0.0.0.0` mặc định.

## 4. Volumes

Named volumes theo project prefix; stateful service riêng. Runtime data bị Git-ignore. `task reset` resolve exact project volumes, preview, require confirmation/CI flag và không chạm path ngoài workspace. Backups không đặt chung failure domain với source volume trong test-reference.

## 5. Resource posture

Mỗi service có CPU/memory limit/reservation hypothesis, JVM heap explicit và disk alert. Core có thể chạy không CDC/observability để giảm laptop load. Scale overlay không dùng làm normal dev.

## 6. Bootstrap and teardown

`task up PROFILE=...` → validate config/secrets/ports/disk → compose config → start dependencies → migrations/bootstrap idempotent → readiness smoke. `task down` giữ volume. `task reset` destructive explicit. No automatic data generation on `up`.

## 7. Failure tests

Restart individual service, kill during write, disk pressure, dependency unavailable, stale health, wrong credential, migration mismatch, duplicate CDC delivery và Compose partial start. Expected behavior: fail fast/degraded rõ, no silent data publish.

