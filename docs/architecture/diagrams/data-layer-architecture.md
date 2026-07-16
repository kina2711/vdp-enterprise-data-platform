# Sơ đồ kiến trúc các lớp dữ liệu

**Mã:** VDP-P2-DIA-LYR-001  
**Mục đích:** Định nghĩa contract và ownership của từng layer, thay thế tình trạng `staging` trộn nhiều trách nhiệm.

```mermaid
flowchart LR
    L0["L0 Landing / Raw\nsource envelope bất biến"] --> L1["L1 Standardized\nmột source, type và change semantics"]
    L1 --> L2["L2 Core Integration\nidentity, conformed dimensions, canonical facts"]
    L2 --> L3["L3 Curated / Data Marts\nprocess và decision specific"]
    L3 --> L4["L4 Semantic / Serving\nmetric, access, BI dataset"]
    L2 --> ML["AI-ready Curated\npoint-in-time dataset"]
    L3 --> ML
```

## 1. Layer contract

| Layer | Được phép | Không được phép | Key/time/history | Retention và publish |
|---|---|---|---|---|
| L0 Landing/Raw | Source payload, operation, offset, run/file metadata, schema version | Business join, destructive correction, BI access | Source key; event/source/ingest time; append/version | Retain đủ replay/audit; immutable; restricted |
| L1 Standardized | Rename/type, timezone, sign, dedup, source delete/current projection | Cross-source identity hoặc KPI | Source business key; record version; source event time | Incremental; source-owned; freshness/DQ gate |
| L2 Core Integration | Identity crosswalk, conformed dimensions, canonical events/facts, allocation bridge | Dashboard-specific pivot hoặc arbitrary aggregate | Enterprise surrogate + source key; SCD/event history | Publish atomically sau reconciliation |
| L3 Curated/Mart | Star schema, periodic snapshot có lý do, exception/driver mart | Duplicate canonical fact hoặc hidden metric | Business-process grain; decision date/as-of | Domain SLA; owner; reconciliation; consumer catalog |
| L4 Semantic/Serving | Governed metric, dimension compatibility, access policy, dataset/API | Raw identifier vượt purpose; reusable metric chỉ nằm trong BI | Metric version/time basis/filter context | Cache/materialize theo benchmark; BI parity |
| AI-ready | Observation/label time, PIT join, feature contract | Prediction giả, leakage, unapproved sensitive feature | Entity + as-of + feature version | Isolated, purpose/retention; dataset card |

## 2. Loại fact được phép

| Loại | Ví dụ VDP | Grain | Additivity |
|---|---|---|---|
| Transaction fact | Sale line, payment, inventory movement | Một transaction/line/event | Thường additive theo dimension phù hợp |
| Event fact | Booking state change, check-in, service execution, loyalty event | Một event tại thời điểm xảy ra | Count/additive; state phải derive |
| Accumulating snapshot | Booking journey milestone | Một booking, cập nhật milestone có kiểm soát | Không cộng dồn tùy ý; cần audit/event source |
| Periodic snapshot | Inventory position hoặc AR balance as-of | Entity/location/account tại snapshot time | Semi/non-additive qua thời gian |
| Factless fact | Campaign touch/eligibility/attendance presence | Một association/event không measure | Dùng count/coverage |
| Allocation bridge | Employee revenue, cash application, attribution | Một source amount phân bổ tới nhiều target | Weight phải tổng bằng 1 trong tolerance |

## 3. Daily/full/7days disposition rule

```mermaid
flowchart TD
    A["Artifact legacy daily/full/7days"] --> B{"Cần quyết định point-in-time?"}
    B -->|Có| C["Periodic snapshot fact có grain/as-of"]
    B -->|Không| D{"Đại diện event/change?"}
    D -->|Có| E["Immutable event fact + current projection"]
    D -->|Không| F{"Chỉ để tăng tốc?"}
    F -->|Có benchmark| G["Materialized aggregate có owner/reconcile"]
    F -->|Không| H["Transient model hoặc loại bỏ"]
```

## 4. Naming logic

- `src_`/contract: metadata nguồn, không phải bảng business.
- `stg_<source>__<entity>`: chuẩn hóa một source.
- `int_<domain>__<purpose>`: integration có thể tái sử dụng.
- `dim_<entity>` / `dim_<entity>_history`: dimension current/SCD khi cần.
- `fct_<business_process>`: fact có grain được khai báo.
- `mart_<domain>__<decision>`: curated output theo decision.
- Metric dùng stable ID/version độc lập tên BI tool.

## 5. Publication gate mỗi layer

1. Contract/schema compatible.
2. Run/partition/window hoàn tất.
3. Key/duplicate/delete/late rule đạt.
4. Control total/reconciliation trong tolerance.
5. Classification/access/retention gắn đầy đủ.
6. Lineage và owner cập nhật.
7. Atomic pointer/view/version chuyển sang bản mới.

