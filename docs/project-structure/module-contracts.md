# Module contracts và ownership boundaries

## 1. Contract matrix

| Module | Owner chính | Public interface | Được phụ thuộc | Không được phụ thuộc | Test bắt buộc |
|---|---|---|---|---|---|
| `contracts` | Data Architect/Governance | JSON Schema/Avro/YAML contracts | schema standards | runtime service, BI | syntax, compatibility, ownership, classification |
| `synthetic-data` | DE/BA | `vdp-generator` CLI + MySQL schema | contracts, config | real dataset, ingestion, Airflow | determinism, PK/FK, temporal, provenance |
| `ingestion` | DE | `vdp-ingest` CLI/library | contracts, config, telemetry | Airflow, dbt, BI | state/retry/replay/manifest/quarantine |
| `orchestration` | DataOps/DE | Airflow DAG/asset events | public CLIs, contracts | domain transformation SQL, secrets | import, interval, retry, timeout, backfill |
| `transform/dbt` | AE | dbt models/tests/docs/artifacts | contracts, published sources | Airflow metadata, BI calculations | compile, schema, model, reconciliation |
| `processing/spark` | DE | bounded job CLI | contracts, Iceberg catalog | dashboard, duplicate dbt marts | unit/integration/scale correctness |
| `semantic` | AE/BI | metric/dimension/access definitions | published dbt model IDs | raw/staging, dashboard-local formula | formula/unit/grain/parity/access |
| `bi` | BI Architect | source-format dashboard assets | semantic serving only | raw, control DB, embedded secret | import/export, parity, RLS, drill/action |
| `delivery` | Integration Owner | outbox/delivery CLI/client | contracts, semantic/curated outputs | dashboard state, unrestricted raw | idempotency, retry, ack, DLQ/replay |
| `infrastructure` | DataOps | Compose/config/bootstrap/migration | version lock, secrets references | business rules/data | config validation, health, restore |
| `observability` | DataOps | SLI/alerts/dashboards | telemetry contracts | business payload/PII | rule syntax, alert routing, failure injection |
| `governance` | Governance Lead | policies/owner/DQ/lineage registry | all metadata | runtime credentials/data rows | coverage, policy, no sample leakage |
| `security` | Security/DataOps | access/masking/threat/secret policy | identity/classification | embedded credentials | negative access, secret scan, audit |
| `tests` | Quality Owner | pytest/SQL/harness entry points | public interfaces | production credentials/real rows | test isolation and deterministic fixtures |
| `docs/runbooks` | Artifact owner | Markdown/Mermaid | approved evidence | secret/row sample | link/lint/claim review |

## 2. Module lifecycle

Mỗi module phải có:

1. `README.md`: scope, owner, public commands/interface, dependency, config, tests, failure/recovery.
2. Machine-readable configuration schema hoặc typed config nếu có runtime config.
3. Unit/contract tests gần source; cross-module tests ở root `tests/`.
4. Changelog/release note nếu interface được published.
5. CODEOWNERS route.

## 3. Python workspace design

Root `pyproject.toml` quản lý tool configuration và workspace development dependencies. Runtime package có `pyproject.toml` riêng:

- `synthetic-data` → distribution/import `vdp-generator` / `vdp_generator`;
- `ingestion` → `vdp-ingestion` / `vdp_ingestion`;
- `delivery` → `vdp-delivery` / `vdp_delivery`;
- `processing/spark` → optional `vdp-spark` / `vdp_spark`.

Các package dùng `src/` layout để test không vô tình import code từ working directory. Shared code không đưa vào một `common` package vô hạn; khi hai package cần cùng schema, dùng `contracts`; khi cần telemetry, dùng protocol/SDK nhỏ có owner hoặc duplicate tối thiểu có chủ đích.

## 4. Orchestration contract

DAG được nhóm theo outcome:

- `source_ingestion/`: schedule bounded source pull/CDC health;
- `data_products/`: coordinate dbt build, tests, reconciliation và publish;
- `maintenance/`: Iceberg optimize/expire, metadata housekeeping;
- `recovery/`: manual/controlled replay/backfill, không schedule bình thường.

DAG file không chứa custom SQL dài, Pandas transformation, API pagination loop hoặc connection credential. DAG gọi CLI/operator có version, truyền `data_interval_start/end`, run ID và config reference.

## 5. dbt contract

| Layer | Path | Materialization intent | Access |
|---|---|---|---|
| Sources | `models/sources` | metadata/source freshness | AE/DE |
| Staging | `models/staging/<source>` | one-source rename/cast/dedup | Internal |
| Intermediate | `models/intermediate/<process>` | reusable joins/business steps | Internal |
| Core | `models/core/{dimensions,facts,bridges}` | conformed enterprise model | Controlled |
| Marts | `models/marts/<domain>` | decision-oriented star/aggregate | Published candidate |
| Semantic serving | `models/semantic_serving` | BI-safe access/performance views | BI published |
| ML | `models/ml` | point-in-time curated feature-ready | Restricted curated |

Không có folder `daily`, `full` hoặc `backup`. Snapshot chỉ dùng dbt snapshot cho SCD requirement đã duyệt, không phải tên chung cho mọi history.

## 6. Contract ownership versus implementation ownership

Business/Data Owner phê duyệt semantics, Data Architect phê duyệt grain/key/time, DE sở hữu ingestion, AE sở hữu transformation/metric, BI sở hữu presentation, DataOps sở hữu runtime. Một PR thay KPI không được merge chỉ bằng approval của người viết SQL.

## 7. Cross-module change examples

### Thêm field Booking backward-compatible

`contracts/events/booking` → synthetic mutation scenario → ingestion/CDC compatibility → dbt staging/core → semantic impact review → BI parity tests → docs/lineage.

### Đổi định nghĩa Net Margin

business rule/KPI contract → dbt mart/model tests → reconciliation → semantic version → Superset/Power BI parity → release note. Không sửa trực tiếp hai dashboard.

### Thêm source Ads

source contract → synthetic API fixture → ingestion adapter → raw manifest → dbt staging/mart → DQ/lineage → metric/dashboard. Credentials chỉ được cấu hình ngoài repo.
