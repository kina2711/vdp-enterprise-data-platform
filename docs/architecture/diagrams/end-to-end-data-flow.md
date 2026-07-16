# Sơ đồ luồng dữ liệu end-to-end

**Mã:** VDP-P2-DIA-FLOW-001  
**Mục đích:** Mô tả hai ingestion path hội tụ, layer transformation, semantic/BI, AI-ready và reverse delivery.  
**Chú giải:** Đường liền là data flow; đường chấm là control/metadata/quality.

```mermaid
flowchart TB
    subgraph SourceZone["Source Zone — greenfield"]
      DB["Synthetic MySQL OLTP\nbooking, sale, payment, customer, inventory"]
      APIS["Synthetic/contracted APIs\nPancake, Ads, attendance-like"]
      FILES["Governed synthetic files\ntarget, hierarchy, E-code-like master"]
    end

    subgraph Ingestion["Ingestion Boundary"]
      CDC["Change capture\nsnapshot + insert/update/delete"]
      BATCH["Batch/API/file adapters\nwatermark + cursor + manifest"]
      VALID["Contract/schema validation"]
      QUAR["Quarantine / DLQ"]
    end

    subgraph DataLayers["Analytical Data Plane"]
      RAW["L0 Landing / Raw immutable\npayload + operation + source/event/ingest time"]
      STD["L1 Source-standardized\ntype + rename + dedup + delete projection"]
      CORE["L2 Core integration\nidentity crosswalk + conformed dimensions + canonical facts"]
      MART["L3 Curated marts\nOperations, Customer, Finance, Inventory, Marketing"]
      SEM["L4 Semantic metrics\nformula + filter + time + access + version"]
      AIR["L4 AI-ready curated\npoint-in-time datasets + contracts"]
    end

    subgraph Serving["Consumption và Action"]
      QUERY["Governed query/dataset interface"]
      SUPER["Apache Superset"]
      PBI["Power BI — tùy ADR"]
      NOTE["Notebook / analytical study"]
      REV["Contracted reverse delivery"]
      ACT["Decision / exception / action owner"]
    end

    DB --> CDC --> VALID
    APIS --> BATCH --> VALID
    FILES --> BATCH
    VALID --> RAW
    VALID -->|invalid/breaking| QUAR
    RAW --> STD --> CORE --> MART --> SEM --> QUERY
    CORE --> AIR
    MART --> AIR
    QUERY --> SUPER --> ACT
    QUERY --> PBI --> ACT
    MART --> NOTE --> ACT
    SEM --> REV --> ACT

    CTRL["Orchestration + run/offset/checkpoint/manifest/delivery ledger"] -.-> CDC
    CTRL -.-> BATCH
    CTRL -.-> DataLayers
    GOV["Catalog + lineage + DQ + security + SLO"] -.-> RAW
    GOV -.-> STD
    GOV -.-> CORE
    GOV -.-> MART
    GOV -.-> SEM
```

## Happy path

1. Source mutation hoặc batch interval tạo một đơn vị ingestion có ID.
2. Contract/schema validation kiểm tra compatibility trước landing.
3. Raw lưu source envelope và metadata bất biến.
4. Standardized model tạo record đúng type/timezone/sign/delete semantics cho một source.
5. Core model giải quyết identity và tích hợp business event theo key/grain.
6. Mart phục vụ business decision và reconciliation.
7. Semantic layer cung cấp metric thống nhất.
8. BI hiển thị diagnostic/action; reverse delivery dùng delivery contract riêng.

## Error path

- Schema breaking → quarantine, alert owner, không publish downstream.
- Duplicate/retry → idempotency key loại logical duplicate nhưng giữ audit.
- Late/out-of-order → version/event-time rule và bounded reprocessing.
- DQ reconciliation fail → run/model bị giữ ở trạng thái chưa publish.
- BI refresh fail → giữ bản semantic snapshot cuối đã đạt, hiển thị freshness.
- Reverse delivery fail → retry/DLQ, không rollback canonical analytical truth.

## Booking vertical slice

```mermaid
sequenceDiagram
    participant S as Synthetic OLTP
    participant I as Ingestion
    participant R as Raw
    participant C as Core facts
    participant M as Operations mart
    participant B as BI/Action
    S->>I: booking created/updated/cancelled
    I->>R: change envelope + offset + timestamps
    R->>C: booking_event projection
    S->>I: check-in / service / sale / payment changes
    I->>R: immutable change envelopes
    R->>C: distinct event facts and correlation keys
    C->>M: SLA/state/driver/exception computation
    M->>B: governed metric + exception queue
    B-->>M: action outcome / resolution contract
```

