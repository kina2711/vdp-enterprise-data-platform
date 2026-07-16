# Chiến lược công nghệ VDP

**Status:** Proposed  
**Decision horizon:** Local portfolio runtime và production-reference design  
**Dependencies:** G2, `nfr-catalog.yaml`, DEC-POS-001

## 1. Bài toán cần giải

VDP cần đồng thời chứng minh ba năng lực có tension khác nhau:

1. Correctness và replay cho Booking/selected business events với OP-1 ≤15 phút.
2. Modeling, metric governance và BI ổn định cho nhiều domain.
3. Lakehouse scale ceiling mà một người vẫn có thể vận hành trong 15–20 giờ/tuần.

Một full stack luôn bật tối ưu cho mục tiêu học breadth nhưng làm xấu maintainability, recovery và cost. PostgreSQL-only dễ vận hành nhưng không chứng minh được open-table-format, multi-engine và design ceiling. Selective Open Lakehouse giữ đường CDC chỉ cho event có business value, còn batch/API/file dùng framework đơn giản.

## 2. Ba architecture option

### Option A — PostgreSQL-centered

`MySQL → Debezium Server/polling → PostgreSQL → dbt-postgres → Superset/Power BI`

- Tốt nhất về simplicity và local resource.
- Không đủ bằng chứng cho open lakehouse, object-storage separation và 1B design ceiling.
- Được giữ làm fallback nếu POC lakehouse không đạt correctness/toil.

### Option B — Selective Open Lakehouse — đề xuất

`MySQL → Debezium/Kafka Connect → Kafka → Iceberg sink → Iceberg/SeaweedFS/Lakekeeper → Trino/dbt → Semantic marts → BI`

API/file đi thẳng vào immutable raw objects/Iceberg thông qua batch ingestion, không đi qua Kafka nếu không có event requirement.

- Chứng minh CDC, replay, schema contract, lakehouse, multi-engine và BI.
- Stateful services được đóng gói theo Compose profile; Spark, metadata catalog UI, Loki và Cube không nằm trong core.
- Có đường thoát nhờ Kafka protocol, S3 API, Iceberg REST và SQL/dbt contracts.

### Option C — Full proposed stack

Kafka + Connect + Registry + Spark always-on + Airflow + Iceberg + object store + Trino + Cube + OpenMetadata + GX + Prometheus/Grafana/Loki.

- Coverage công nghệ rộng.
- Vượt operating capacity solo, nhiều metadata/control DB, khó backup/upgrade và failure domain lớn.
- Bị loại khỏi baseline; từng capability chỉ được bật khi trigger/POC chứng minh giá trị.

## 3. Luồng dữ liệu được chọn

```mermaid
flowchart LR
    GEN["Deterministic synthetic generator"] --> MYSQL["MySQL synthetic OLTP"]
    MYSQL -->|"selected binlog CDC"| DBZ["Debezium on Kafka Connect"]
    DBZ --> KAFKA["Apache Kafka KRaft"]
    REG["Apicurio Registry"] --- DBZ
    REG --- KAFKA
    KAFKA --> SINK["Apache Iceberg Sink Connector"]
    SINK --> RAW["L0 immutable CDC Iceberg tables"]

    API["Synthetic/contracted API"] --> BATCH["Python batch/API framework"]
    FILE["Governed synthetic files"] --> BATCH
    MYSQL -->|"non-CDC incremental"| BATCH
    BATCH --> RAW

    RAW --> TRINO["Trino"]
    TRINO --> DBT["dbt Core + dbt-trino"]
    DBT --> STD["L1 standardized"]
    STD --> CORE["L2 conformed core"]
    CORE --> MART["L3 diagnostic marts"]
    MART --> SEM["L4 governed serving contract"]
    SEM --> SUP["Superset baseline"]
    SEM --> PBI["Power BI optional"]
    SEM --> ML["Point-in-time-correct AI-ready datasets"]

    SEA["SeaweedFS S3 endpoint"] --- RAW
    CAT["Lakekeeper Iceberg REST Catalog"] --- RAW
    AIR["Airflow"] -. "orchestrates bounded jobs" .-> BATCH
    AIR -.-> DBT
    AIR -.-> MAINT["Iceberg maintenance"]
```

## 4. Quyết định phản biện nổi bật

### Không chọn MinIO

Repository MinIO Community chính thức bị archive ngày 25/04/2026, distribution chuyển sang source-only và support best-effort. Một greenfield baseline không nên bắt đầu bằng server đã read-only. SeaweedFS được chọn làm local S3 endpoint để POC vì còn được duy trì và Apache-2.0; cloud path vẫn là S3/Blob/GCS managed object storage. POC phải xác nhận đúng các S3 operations mà Iceberg, Trino và Lakekeeper sử dụng.

### Không bật Spark mặc định

Trino hỗ trợ Iceberg `MERGE`, row-level DML và maintenance procedures. Spark chỉ được bật nếu benchmark 100M, compaction, skew hoặc transformation vượt ngưỡng Trino/dbt. Việc này loại một cluster, một dependency graph và một nhóm tuning khỏi daily operation.

### Không đặt Cube ở critical path

Canonical metrics trước hết nằm trong versioned marts/metric contracts. Superset và Power BI cùng tiêu thụ các model này. Cube chỉ được thêm khi có API semantic reuse, caching/concurrency hoặc headless analytics đã đo được; nếu không, nó tạo thêm một model DSL và một stateful service.

### Không triển khai OpenMetadata ngay

Phase đầu dùng dbt manifest/catalog/exposures, OpenLineage và ownership files. OpenMetadata chỉ bật sau khi số asset, source hoặc người dùng làm discovery thủ công trở thành bottleneck; việc crawl metadata không tự tạo governance.

### Không dùng dlt làm abstraction bắt buộc

VDP có pagination, checkpoint, completeness, rate-limit và business contract đặc thù. Python framework mỏng giữ state rõ và dễ failure-test. `dlt` được POC cho REST sources; chỉ nhận nếu không che watermark, delete, provenance và raw contract.

## 5. Invariant triển khai

- Không service nào đọc `VDP_Base/dataset/**`.
- Event giữ `source_event_time`, `ingested_at`, `processed_at`, business date, source position và operation.
- CDC consumer chấp nhận at-least-once transport nhưng tạo exactly-once business outcome bằng idempotent key/version và reconciliation.
- Iceberg tables dùng format v2 ở baseline; v3 chỉ sau compatibility POC.
- L0 immutable; delete biểu diễn bằng operation/tombstone, không xóa audit event.
- BI chỉ đọc L3/L4 được publish; restricted data áp dụng RLS/CLS/masking.
- Mỗi stateful component có backup/restore owner trước khi được bật trong `core`.

## 6. Reversal strategy

| Nếu quyết định thất bại | Đường thoát |
|---|---|
| Kafka toil vượt budget | Debezium Server/direct sink hoặc bounded incremental; giữ event envelope |
| SeaweedFS không đạt S3 compatibility | Đổi endpoint sang AWS S3/Azure/GCS/RustFS; giữ Iceberg catalog/table contract |
| Lakekeeper không đạt maturity/security | Đổi REST implementation sang Apache Polaris/Nessie/managed catalog |
| Trino/dbt merge không đạt | Spark profile xử lý merge; hoặc PostgreSQL-centered fallback cho MVP |
| Superset không đáp ứng UX | Power BI consume cùng governed marts; metric parity gate vẫn giữ |
| Soda/OpenMetadata không tạo value | Giữ dbt tests/OpenLineage/file-based registry; loại optional services |
