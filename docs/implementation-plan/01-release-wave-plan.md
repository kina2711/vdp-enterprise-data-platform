# Kế hoạch release wave

## Tổng quan

| Wave | Target tuần | Release outcome | Entry gate | Exit evidence |
|---|---:|---|---|---|
| R0 — Execution Control | W01–W02 | Repo execution-ready, policy và task interface chạy | G9 | Clean checkout, CI policy, evidence skeleton |
| R1 — Synthetic Source | W03–W08 | Synthetic MySQL Booking source có lifecycle/CDC edge cases | R0 | Generator tests, PK/FK/time invariants, provenance |
| R2 — Walking Skeleton | W07–W14 | Một booking event end-to-end đến queryable Iceberg Silver | R1 partial + CDC POC | Snapshot/CDC/replay/schema evolution evidence |
| R3 — Booking MVP | W13–W24 | Booking/Operations mart + semantic + decision dashboard | Booking DoR | Reconciliation, UAT, RLS, freshness/action flow |
| R4 — Customer Foundation | W21–W31 | Governed customer identity + conformed customer/product/branch/employee | Identity DoR | Merge conflict queue, SCD, conformance tests |
| R5 — Customer/Loyalty | W29–W38 | Lifecycle/cohort/RFM + loyalty ledger/tier khi rule approved | R4 + loyalty owner | Metric contracts, cohort/tier UAT, action queue |
| R6 — Finance/Inventory | W32–W43 | Cash/AR/margin và movement/balance exception products | Finance/Inventory DoR | Ledger reconciliation, as-of/transfer/cost UAT |
| R7 — Marketing Funnel | W39–W47 | Ads→lead→booking→order→margin, versioned attribution | APIs + cost/attribution DoR | Cross-source reconciliation, unmapped controls |
| R8 — Enterprise Decision & AI-ready | W44–W49 | Executive governed view + point-in-time curated datasets | Certified domain marts | Metric parity, no-leakage, decision UAT |
| R9 — Release Hardening | W48–W50 | Reproducible portfolio release có recovery/security/performance evidence | R3–R8 scoped | Restore/replay drill, capacity profile, SBOM, README |

## Release policy

- R0–R3 là **MVP critical path**; không chờ tất cả enterprise domains.
- R4 có thể bắt đầu discovery từ R2 nhưng chỉ build sau identity DoR.
- R5–R7 là independent branches chỉ ở discovery; build vẫn WIP=1 với solo capacity.
- R8 chỉ dùng metric đã certified. Không tạo Executive KPI bằng cách tự ghép metric draft.
- R9 không biến local Compose thành production claim; chỉ chứng minh production-ready engineering controls trong môi trường mô phỏng.

## Component activation

| Component | Baseline activation | Hoãn/bật khi |
|---|---|---|
| MySQL, Airflow, dbt, PostgreSQL control plane, SeaweedFS, Iceberg/Lakekeeper, Trino, Superset | R0–R3 theo profile | Core baseline đã duyệt |
| Kafka/Debezium/Connect/Apicurio | R2 | Bật riêng CDC profile; phải chứng minh replay/multi-consumer value |
| Power BI | R3 hoặc R8 optional | Có license/connectivity và parity test với semantic contract |
| Great Expectations | R2/R3 cho cross-layer checks | Chỉ dùng nơi dbt/Python constraint không đủ |
| OpenMetadata | Sau R3 | Khi asset/consumer/lineage volume vượt registry-as-code trigger |
| Cube | Sau R3 | Khi concurrency/caching/metric reuse chứng minh cần semantic service riêng |
| Spark | Sau benchmark | Chỉ khi Trino/dbt/Python không đạt volume/latency/cost SLO |
| Loki | Sau log-volume evaluation | Khi structured logs cần backend tập trung ngoài local baseline |

## MVP success

Booking MVP được coi thành công khi một operator có thể thấy backlog/SLA bất thường, drill tới booking/session/employee được phép, hiểu driver, tạo action; đồng thời engineer có thể replay cùng synthetic history mà không nhân/mất dữ liệu và chứng minh lineage/source/metric version.
