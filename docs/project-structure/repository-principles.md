# Nguyên tắc cấu trúc repository

## 1. Repository style

Chọn **modular monorepo**. VDP cần thay đổi xuyên suốt nhiều lớp trong cùng một pull request: event schema, ingestion adapter, dbt model, metric contract, BI artifact và tests. Tách nhiều repository ở giai đoạn một người vận hành sẽ tăng version coordination, CI và release toil mà chưa tạo ownership autonomy thật.

Monorepo không có nghĩa mọi module được import tùy ý. Dependency direction và public interface được kiểm soát như một modular system.

## 2. Top-level capability boundaries

| Capability | Top-level path | Source of truth |
|---|---|---|
| Synthetic source | `synthetic-data/` | Synthetic schema, generator, scenarios và mutation ledger |
| Source/event contracts | `contracts/` | Machine-readable source/event/data-product interface |
| Batch/API/file ingestion | `ingestion/` | Extraction state, raw envelope, manifest và adapter |
| CDC infrastructure/config | `infrastructure/kafka/`, `infrastructure/connect/`, `contracts/events/` | Connector/runtime config + versioned event contract |
| Orchestration | `orchestration/` | Schedule/dependency/retry/backfill only |
| Analytics transformation | `transform/dbt/` | Standardized/core/mart models và model tests |
| Optional distributed jobs | `processing/spark/` | Only activated Spark jobs, never duplicate dbt logic |
| Semantic definitions | `semantic/` | KPI/metric/dimension/access contracts independent of BI |
| BI assets | `bi/` | Presentation, interaction, drill/action và deployment assets |
| Reverse delivery | `delivery/` | Outbox/delivery ledger/client adapters; idempotent operational serving |
| Governance | `governance/` | Ownership, classification, quality, lineage/catalog policy |
| Security | `security/` | Access/masking/secrets/threat controls |
| Runtime infrastructure | `infrastructure/` | Compose/images/bootstrap/service configs/backup templates |
| Observability | `observability/` | SLI, dashboard, alert và telemetry config |
| Cross-layer tests | `tests/` | Integration, E2E, recovery, security, performance |
| Documentation | `docs/`, `runbooks/` | Design/decision/user/operation knowledge |

## 3. Dependency direction

```mermaid
flowchart LR
    C["contracts"] --> S["synthetic-data"]
    C --> I["ingestion"]
    C --> T["transform/dbt"]
    C --> D["delivery"]
    S --> I
    I --> O["orchestration"]
    T --> O
    D --> O
    T --> M["semantic"]
    M --> B["bi"]
    G["governance/security"] -. "policy and tests" .-> C
    G -.-> I
    G -.-> T
    G -.-> M
    INF["infrastructure"] -. "runtime wiring only" .-> O
    OBS["observability"] -. "telemetry only" .-> I
    OBS -.-> O
    OBS -.-> T
```

### Quy tắc import

- `contracts/` không import application module.
- `synthetic-data/` không import `ingestion/`, dbt hoặc BI.
- `ingestion/` không import Airflow; adapter phải chạy được bằng CLI/test độc lập.
- `orchestration/` được gọi public CLI/operator wrapper nhưng không chứa business transform.
- dbt không đọc Airflow metadata để quyết định logic.
- `semantic/` chỉ tham chiếu published dbt model/metric IDs, không query raw.
- `bi/` không được trở thành dependency của dbt/semantic.
- `infrastructure/` không chứa domain SQL/Python.

## 4. Repository invariants

1. Không có dependency tới `VDP_Base/dataset/**` trong source, config, test, notebook hoặc CI.
2. Không commit real data, generated synthetic rows, database volume, Kafka log hoặc BI extract/cache.
3. English `snake_case` cho code/schema/path machine-readable; tài liệu diễn giải bằng tiếng Việt.
4. Một file có một owner chính; shared ownership không đồng nghĩa không ai chịu trách nhiệm.
5. Business rules có ID/version và được thực thi trong model/contract, không copy vào nhiều dashboard.
6. Config non-secret versioned; secret chỉ được tham chiếu bằng logical key/environment/secret file ignored.
7. Generated output không được sửa bằng tay.
8. Optional component không được trở thành import/dependency của core profile.
9. Mọi published data product có contract, model, test, owner, security class, freshness và runbook.
10. Root README cuối phải nói rõ project greenfield độc lập và synthetic-only.

## 5. Granularity rules

- Tách package khi có owner/interface/test/release behavior riêng, không tách vì file dài đơn thuần.
- Tách DAG theo data product/source contract và failure boundary; không tạo một DAG mỗi table nếu cùng transaction/batch contract.
- Tách dbt model theo grain/reuse/publication, không copy source table 1:1 vô điều kiện.
- Tách domain mart theo decision product: Operations, Customer/Loyalty, Sales/Marketing, Finance, Inventory, HR/Workforce.
- Cross-domain conformed dimensions thuộc `core`, không thuộc mart đầu tiên sử dụng nó.

## 6. Những thứ không được dùng làm cấu trúc top-level

- Tên brand/source cũ như Menard/Chando/F3 làm architectural layer.
- Hậu tố `daily`, `full`, `7days`, `backup`, `tmp`, `pre_join` làm persistence strategy.
- Tên công cụ như `kafka-data/` hoặc `spark-business-logic/` nếu che business ownership.
- `utils/` vô hạn. Shared code phải có bounded purpose như `observability`, `state`, `contracts`, `io`.
