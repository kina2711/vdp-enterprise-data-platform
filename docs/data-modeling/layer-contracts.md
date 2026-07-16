# Hợp đồng các lớp dữ liệu

## 1. Kiến trúc lớp được chốt

```mermaid
flowchart LR
    S["Synthetic OLTP / API / file"] --> R["raw — Bronze"]
    R --> STG["staging — standardized Silver"]
    STG --> INT["intermediate — private integration"]
    INT --> CORE["core — conformed Silver"]
    CORE --> MART["marts — Gold data products"]
    MART --> SEM["semantic_serving — governed metrics"]
    MART --> ML["ml — curated/feature-ready"]
    SEM --> BI["Superset / Power BI"]
```

`core + marts` tạo thành analytical warehouse logic trên lakehouse. Không dựng thêm một PostgreSQL DWH song song chỉ để có nhãn “warehouse”. PostgreSQL baseline giữ control metadata; Trino truy vấn Iceberg.

## 2. Contract từng lớp

| Lớp | Mục đích | Grain | Xử lý được phép | Không được phép | Materialization baseline |
|---|---|---|---|---|---|
| `raw` | Bảo toàn envelope/source change để replay/audit | Một CDC message/API page/file record | Metadata ingestion, schema ID, source offset, payload, tombstone | Join nghiệp vụ, chuẩn hóa làm mất raw value, PII mở rộng | Iceberg append; restricted |
| `staging` | Một source object thành record có kiểu/tên/metadata chuẩn | Grain của source object | cast, rename, timezone normalization, technical dedupe, soft-delete flag, PII tokenize/hash | Join nhiều source, KPI, identity merge | dbt incremental/view tùy volume |
| `intermediate` | Logic tích hợp riêng tư có thể tái dùng | Khai báo theo model | join, dedupe semantic, mapping, session/funnel candidate, allocation candidate | BI đọc trực tiếp, published KPI | ephemeral/view/table theo cost |
| `core` | Canonical enterprise event/entity/conformed dimension | Grain chuẩn được duyệt | identity crosswalk, event standardization, SCD, signed measures | Dashboard-specific pivot, current-date heuristic | Iceberg incremental/table |
| `marts` | Data product theo quyết định/domain | Star-schema grain | facts/dim views, safe aggregates, snapshots có căn cứ | Raw PII, source-specific logic lặp lại | table/incremental; aggregate khi benchmark |
| `semantic_serving` | Metric/dimension/filter/access contract | Metric query grain | governed metric, role-playing date, currency/filter policy | Copy business logic khác mart; tool-only truth | YAML + thin serving views |
| `ml` | Dataset point-in-time đúng cho nghiên cứu AI/ML | Entity-observation time | feature snapshot, label, provenance, split metadata | Training model, online inference, future leakage | Versioned curated Iceberg tables |

## 3. Raw envelope tối thiểu

Mọi record raw cần có: `source_system`, `source_object`, `source_partition`, `source_offset`, `source_operation`, `source_event_at`, `ingested_at`, `schema_version`, `ingestion_run_id`, `record_key`, `payload`, `is_tombstone`. API/file thêm `request_or_file_id`, `page_or_row_locator`, checksum và extraction window.

Raw giữ tính bất biến. GDPR/retention delete nếu áp dụng phải dùng quy trình governance/crypto-erasure được audit, không phải `DELETE` tùy ý trong pipeline.

## 4. ODS decision

Không có ODS vật lý riêng trong baseline. Operational dashboard đọc mart được cập nhật theo SLO; trường hợp cần current-state nhanh có thể dùng core current view từ event. Chỉ thêm ODS nếu có yêu cầu được đo lường về sub-minute serving, operational write-back hoặc workload isolation mà Trino/Iceberg không đáp ứng. Khi đó phải có ADR, owner, consistency model và reconciliation riêng.

## 5. Dependency rules

- Model chỉ `ref()` cùng lớp hoặc lớp ngay trước theo hướng đi xuống; mart có thể dùng core và shared mart base đã công bố.
- Không dùng tên database/schema vật lý trong business SQL ngoài source/config macro.
- Không cho dashboard truy cập `raw`, `staging`, `intermediate`.
- Không để `ml` trở thành upstream của metric production.
- Reverse ETL là integration product riêng; không ghi ngược vào analytical fact.

## 6. Publication contract

Một asset chỉ được đánh dấu `published` khi có: description tiếng Việt, owner/steward, grain, unique key, data classification, freshness, tests, lineage, change policy, retention, access policy, reconciliation và consumer. Asset còn thử nghiệm mang `private` hoặc `protected`, không được BI tự kết nối.

