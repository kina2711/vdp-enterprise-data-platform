# Nguyên tắc và Operating Model DataOps

## 1. Invariants

| ID | Invariant | Enforcement |
|---|---|---|
| OPS-01 | Build once, promote same artifact | digest/checksum manifest; không rebuild ở environment đích |
| OPS-02 | Config externalized, secret never embedded | schema validation, secret scan, `_FILE`/secret manager |
| OPS-03 | Retry/restart/replay idempotent | failure injection + reconciliation |
| OPS-04 | Environment tách state/identity/config | isolated networks/volumes/credentials; no shared production state |
| OPS-05 | Health ≠ readiness ≠ data correctness | probes + data publish marker + SLO |
| OPS-06 | Alert actionable | severity/impact/owner/runbook/dedup |
| OPS-07 | Backup chỉ có giá trị khi restore được | scheduled restore drills, checksum/reconciliation |
| OPS-08 | Schema/data/code rollback tách biệt | expand-contract, last-known-good, replay/restatement runbook |
| OPS-09 | Stateful service có owner/capacity/maintenance/recovery | service operations registry |
| OPS-10 | Optional capability theo trigger | profile off by default, resource/toil budget |
| OPS-11 | Synthetic-only runtime | provenance/path guard in local/CI/release |
| OPS-12 | Không overclaim | designed/implemented/proven labels trong evidence |

## 2. Operating loop

```mermaid
flowchart LR
    P["Plan contract/SLO/change"] --> B["Build + static/unit tests"]
    B --> V["Validate integration/security/reconciliation"]
    V --> R["Release immutable artifact"]
    R --> O["Observe service/pipeline/data outcome"]
    O --> I{"Incident or budget burn?"}
    I -->|No| M["Maintain/capacity/patch"]
    I -->|Yes| C["Contain/restore/replay"]
    C --> L["PIR + preventive test"]
    M --> P
    L --> P
```

## 3. Service criticality

| Tier | VDP services/products | Operating expectation |
|---|---|---|
| S0 Security/control | secrets, CI provenance, catalog metadata, audit | deny-by-default, evidence, recovery priority |
| S1 OP-1 path | MySQL selected changes, Debezium/Kafka/Connect/sink, object/catalog, Trino, Airflow, booking mart | proposed 15m freshness; recovery drill |
| S2 OP-2 | customer/inventory/employee/sales operational | proposed 2h freshness |
| S3 AN-1 | finance/loyalty/marketing/executive/AI-ready | daily schedule, deterministic rebuild |
| S4 Optional/dev | Spark, Power BI path, Soda, OpenMetadata, Loki | no core dependency; enable by trigger |

## 4. Ownership model

DataOps owns platform availability, release mechanism, telemetry delivery, backup execution và recovery coordination. DE/AE owns job/model correctness/replay. Governance/Security owns policy/secrets/access requirements. Domain owner owns SLO/value/qualified use. Không đẩy mọi alert cho DataOps nếu root cause thuộc data contract/business rule.

## 5. Toil budget

Baseline solo không vượt khả năng 15–20 giờ/tuần. Theo dõi thời gian bootstrap, patch, alert triage, failed pipeline, backup/restore, catalog/DQ maintenance. Optional service bị tắt/loại nếu không tạo measurable value hoặc toil vượt budget đã duyệt.

## 6. Operating evidence

Mỗi release/drill có commit, artifact digest, config hash, environment, scenario/seed, start/end, SLO/test results, reconciliation, incidents/exceptions và reviewer. Không upload rows/raw payload/dumps vào CI artifacts.

