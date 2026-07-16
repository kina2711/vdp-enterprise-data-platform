# Architecture Decision Records — Phase 3

| ADR | Quyết định | Trạng thái G3 |
|---|---|---|
| [ADR-001](ADR-001-source-and-control-databases.md) | MySQL synthetic source; PostgreSQL control metadata | Accepted 16/07/2026 |
| [ADR-002](ADR-002-orchestration.md) | Apache Airflow 3.x | Accepted 16/07/2026 |
| [ADR-003](ADR-003-selective-cdc-event-backbone.md) | Selective Debezium/Kafka/Connect/Apicurio | Accepted 16/07/2026 |
| [ADR-004](ADR-004-object-storage-table-format-catalog.md) | SeaweedFS + Iceberg v2 + Lakekeeper; reject MinIO | Accepted 16/07/2026 |
| [ADR-005](ADR-005-query-transform-processing.md) | Trino + dbt Core; Spark optional | Accepted 16/07/2026 |
| [ADR-006](ADR-006-batch-api-ingestion.md) | Thin Python framework; dlt POC | Accepted 16/07/2026 |
| [ADR-007](ADR-007-data-quality-metadata-lineage.md) | dbt/Python/OpenLineage core; Soda/OpenMetadata deferred | Accepted 16/07/2026 |
| [ADR-008](ADR-008-semantic-and-bi.md) | Governed marts + Superset; Power BI optional; Cube deferred | Accepted 16/07/2026 |
| [ADR-009](ADR-009-observability.md) | Prometheus/Grafana core; Loki conditional | Accepted 16/07/2026 |
| [ADR-010](ADR-010-deployment-and-infrastructure.md) | Compose local; production-reference neutral | Accepted 16/07/2026 |

Chủ dự án đã xác nhận G3 ngày 16/07/2026. Mọi ADR vẫn phải được xem lại sau POC hoặc khi NFR unknown được chốt.
