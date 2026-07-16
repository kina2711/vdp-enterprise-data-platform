# Sơ đồ kiến trúc component logic

**Mã:** VDP-P2-DIA-CMP-001  
**Mục đích:** Xác định component, trách nhiệm và interface trước khi chọn vendor/product.

```mermaid
flowchart LR
    subgraph Source["Source components"]
      GEN["Synthetic Data Generator"]
      MYSQL["Synthetic OLTP Database"]
      MOCK["Synthetic API/File Services"]
      GEN --> MYSQL
      GEN --> MOCK
    end

    subgraph Ingest["Ingestion components"]
      CAP["Change Capture Adapter"]
      APIA["API/Batch/File Adapter Framework"]
      EVT["Event Transport — candidate"]
      SINK["Raw Sink / Landing Writer"]
      Q["Quarantine / DLQ"]
    end

    subgraph StoreCompute["Storage và Processing components"]
      RAW["Raw Storage"]
      SQL["SQL Transformation Runtime"]
      DIST["Distributed Processing — optional candidate"]
      ANALYTIC["Analytical Storage / Query Runtime"]
    end

    subgraph Models["Data product components"]
      STG["Standardized Models"]
      ID["Identity & Conformed Dimensions"]
      FACT["Canonical Facts"]
      MART["Domain Marts"]
      METRIC["Semantic Metric Contracts"]
      ML["AI-ready Dataset Builder"]
    end

    subgraph Consume["Consumption components"]
      SUP["Superset"]
      PBI["Power BI optional"]
      NB["Notebook / SQL Client"]
      OUT["Reverse Delivery Adapter"]
    end

    subgraph Control["Control components"]
      ORCH["Orchestrator"]
      REG["Schema/Contract Registry"]
      STATE["Run/Checkpoint/Manifest Ledger"]
      CICD["CI/CD and Artifact Registry"]
    end

    subgraph Operate["Governance và Operations components"]
      CAT["Metadata Catalog / Lineage"]
      DQ["Data Quality / Reconciliation"]
      IAM["Identity / Secret / Policy"]
      MON["Metrics / Logs / Alert / Runbook"]
      BAK["Backup / Restore"]
    end

    MYSQL --> CAP --> EVT --> SINK
    MYSQL --> CAP --> SINK
    MOCK --> APIA --> SINK
    APIA --> Q
    SINK --> RAW --> SQL
    RAW --> DIST
    SQL --> ANALYTIC
    DIST --> ANALYTIC
    ANALYTIC --> STG --> ID --> FACT --> MART --> METRIC
    FACT --> ML
    MART --> ML
    METRIC --> SUP
    METRIC --> PBI
    MART --> NB
    METRIC --> OUT

    ORCH -.-> CAP
    ORCH -.-> APIA
    ORCH -.-> SQL
    REG -.-> CAP
    REG -.-> STG
    STATE -.-> Ingest
    CICD -.-> Control
    CAT -.-> Models
    DQ -.-> Models
    IAM -.-> Source
    IAM -.-> Consume
    MON -.-> Ingest
    MON -.-> Models
    BAK -.-> RAW
    BAK -.-> ANALYTIC
```

## Interface contract

| Interface | Producer → Consumer | Contract bắt buộc |
|---|---|---|
| Source change | OLTP → Change capture | Key, operation, sequence/offset, schema, timestamps, delete |
| Event transport | Capture → Sink | Topic/stream identity, partition/order scope, compatibility, retention |
| Batch/API/file | Adapter → Raw sink | Interval/cursor/page/manifest/checksum/completeness |
| Raw object/record | Sink → Standardization | Envelope, source, run ID, ingestion time, immutable location/version |
| Standardized table | Standardization → Core | Key, semantic type, timezone, currency/sign, dedup/delete, freshness |
| Core fact/dim | Core → Mart | Grain, surrogate/business key, event date, SCD, late/refund handling |
| Mart | Mart → Metric/Analysis | Decision, dimensional compatibility, reconciliation, owner, SLA |
| Metric | Semantic → BI | Formula, unit, date role, filter/exclusion, version, access |
| Delivery | Semantic/Mart → Operational adapter | Delivery ID, idempotency, ack, retry, DLQ, consumer SLA |

## Component optionality

- `Event Transport` chỉ bắt buộc nếu ADR chứng minh multiple consumer, replay/decoupling hoặc throughput cần broker.
- `Distributed Processing` chỉ bật nếu benchmark SQL runtime không đạt.
- Catalog/DQ có thể bắt đầu bằng metadata/test-as-code rồi mở rộng thành platform riêng.
- Power BI là optional deployment; canonical metric không phụ thuộc Power BI.

