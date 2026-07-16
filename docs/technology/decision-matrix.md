# Ma trận quyết định công nghệ

**Phương pháp:** Weighted evidence; thang 1–5, trong đó 5 tốt nhất.  
**Lưu ý:** Điểm là công cụ ra quyết định, không phải độ chính xác thống kê. NFR `unknown` được xử lý bằng sensitivity/POC, không được giả định thành fact.

## 1. Trọng số kiến trúc tổng thể

| Tiêu chí | Trọng số | Lý do VDP |
|---|---:|---|
| Correctness, replay, delete, late data | 18 | Current-state có destructive load, window và mapping gaps |
| Business/NFR fit | 15 | OP-1/OP-2/AN-1 và Booking MVP |
| Solo operability/toil | 15 | 15–20 giờ/tuần đã xác nhận |
| Maintainability/testability | 12 | Loại business logic khỏi DAG/Tableau |
| Scale ceiling/performance | 10 | Thiết kế tới 1B, benchmark có giới hạn |
| Security/governance | 10 | PII/HR/finance/biometric-like controls |
| Observability/recovery | 8 | RPO/RTO và restore evidence |
| Cost/license | 7 | Budget còn unknown; ưu tiên OSS/reversible |
| Portability/reversibility | 5 | Portfolio và production-reference đa môi trường |

## 2. Architecture option score

| Option | Correctness 18 | Fit 15 | Toil 15 | Maintain 12 | Scale 10 | Sec/Gov 10 | Obs/DR 8 | Cost 7 | Exit 5 | Tổng /500 | Kết luận |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| A PostgreSQL-centered | 72 | 45 | 75 | 48 | 20 | 40 | 32 | 35 | 20 | 387 | Fallback tốt, thiếu lakehouse ceiling |
| B Selective Open Lakehouse | 90 | 75 | 45 | 60 | 50 | 50 | 40 | 28 | 25 | **463** | Đề xuất, phải qua POC/toil gate |
| C Full stack always-on | 90 | 75 | 15 | 24 | 50 | 40 | 24 | 14 | 15 | 347 | Loại vì complexity/toil |

## 3. Capability decisions

| Capability | Candidates | Chọn | Vì sao | Điều kiện đảo |
|---|---|---|---|---|
| Orchestration | Airflow, Dagster, Prefect | Airflow | Existing knowledge, batch/backfill/data interval, ecosystem; không tái dùng DAG xấu | Dagster POC thắng rõ asset observability/dev UX và migration cost thấp |
| CDC | Debezium+Kafka, Debezium Server, polling | Debezium+Kafka selective | Delete/replay/multi-consumer/learning value cho OP-1 | Chỉ một consumer và Kafka toil >4h/tháng sau ổn định |
| Event registry | Apicurio, Confluent SR, JSON Schema Git | Apicurio | OSS, registry API, Avro/JSON compatibility | Converter/interoperability POC fail; Git schema đủ cho scope |
| Object store local | SeaweedFS, RustFS, MinIO, cloud S3 | SeaweedFS POC | Maintained, Apache-2.0, S3-compatible | S3 compatibility/durability/backup fail → cloud S3/RustFS |
| Table format | Iceberg, Delta, Hudi, PostgreSQL | Iceberg v2 | Multi-engine, snapshots, schema/partition evolution, row-level DML | Maintenance/toil không đạt; single-engine path đủ |
| Iceberg catalog | Lakekeeper, Polaris, Nessie, JDBC | Lakekeeper REST | Lightweight Compose, REST standard, auth path | Maturity/security fail → Polaris/managed catalog |
| Query | Trino, Spark SQL, DuckDB, PostgreSQL | Trino | Interactive federation, Iceberg DML/maintenance, Superset/Power BI access | Local resource/query SLA fail → DuckDB dev/Postgres MVP/Spark jobs |
| Transform | dbt Core, Python/Spark SQL, SQLMesh | dbt Core + dbt-trino | Versioned SQL models/tests/docs/exposures | Adapter blocking defects hoặc incremental semantics fail |
| Distributed compute | Spark, Flink, none | None core; Spark optional | Chưa có measured need | Bật khi 100M/compaction/skew vượt Trino thresholds |
| Batch/API | Thin Python, dlt, Airbyte | Thin Python; dlt POC | Explicit state and VDP-specific completeness | dlt chứng minh state/replay/contracts rõ, giảm code ≥30% |
| DQ | dbt tests, Soda, GX | dbt + Python; Soda optional | Tránh hai DSL ở MVP, giữ reconciliation gần model | Soda POC tạo contract reuse/raw boundary value |
| Metadata | dbt/OpenLineage, OpenMetadata, DataHub | dbt/OpenLineage core | Đủ cho asset nhỏ và solo operation | ≥100 published assets/≥3 personas hoặc discovery lineage toil >2h/tuần |
| Semantic | Governed marts, Cube, MetricFlow | Governed metric contracts; Cube deferred | Tránh third metric DSL trước nhu cầu API/cache | ≥2 BI + API consumers hoặc measured concurrency/cache need |
| BI | Superset, Power BI | Superset baseline; Power BI optional | OSS reproducibility + enterprise showcase | Không đảo canonical model; từng front-end có thể thay |
| Observability | Prom/Grafana/Loki, OTel backend, ELK | Prometheus+Grafana; Loki optional | Minimum infra/pipeline SLI; logs first remain container/stdout | Log search/retention incident evidence bật Loki |
| Deployment | Compose, Kubernetes, managed | Compose local; platform-neutral production reference | Không giả lập HA trên laptop | K8s chỉ khi multi-node/release isolation/HA đã có environment |

## 4. Sensitivity với NFR chưa biết

| Unknown thay đổi | Tác động quyết định |
|---|---|
| BI concurrency ≤5 | Một Trino coordinator/worker local đủ POC; Cube không cần |
| BI concurrency 20–50 | Trino scale-out, workload groups/cache và Power BI import/direct query test |
| BI concurrency >50 | Cần sizing, autoscaling/managed query và semantic cache ADR mới |
| Budget gần 0 | Core profiles local; không claim HA; SeaweedFS/Lakekeeper POC |
| Có cloud allowance | Ưu tiên managed S3 + managed secrets/monitoring; vẫn giữ Iceberg REST |
| Retention raw 30 ngày | Storage/maintenance nhẹ; Kafka retention ngắn + Iceberg replay |
| Retention 7 năm | Tiering, legal hold, object lifecycle, snapshot/audit policy và cost model mới |

## 5. Decision confidence

- `confirmed`: greenfield, synthetic-only, Airflow-orchestrated roadmap, Superset baseline/Power BI optional, selective CDC, service classes.
- `recommended`: SeaweedFS, Lakekeeper, Apicurio, Iceberg sink, Trino/dbt implementation pattern.
- `unknown`: production concurrency, hardware budget, retention và licensed Power BI capacity.
- `POC-required`: S3 compatibility, CDC end-to-end correctness, Iceberg merge/maintenance, dual-BI parity và resource/toil budget.
