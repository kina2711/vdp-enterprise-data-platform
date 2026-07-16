# Chính sách generated artifact và dữ liệu trong Git

## 1. Classification

| Artifact | Ví dụ | Git policy |
|---|---|---|
| Hand-authored source | Python, SQL, YAML contract, dashboard source definition | Commit |
| Deterministic lock | `uv.lock`, `versions.lock.yml` | Commit |
| Generated code required for consumer | Chỉ khi tool bắt buộc và diff reviewable | Case-by-case + generator/version |
| Build output | `dist/`, wheel, dbt `target/` | Ignore; release artifact store |
| Runtime state | DB volume, Kafka logs, object store, Airflow logs | Ignore |
| Synthetic row data | CSV/Parquet/DB dump/message payload | Ignore, kể cả dữ liệu giả |
| Synthetic scenario config | seed/scale/rules YAML | Commit |
| Test fixture | schema/config/small inline non-sensitive constants | Commit sau review |
| POC raw logs/results | full logs/query result/data | Ignore |
| POC redacted summary | aggregate latency/resource/control totals | Commit |
| Superset export | YAML/JSON source artifact đã sanitize | Commit |
| Superset metadata DB | SQLite/Postgres dump | Ignore |
| Power BI source project | PBIP/PBIR/TMDL text nếu không cache/credential | Commit |
| Power BI binary/cache | PBIX, local cache, extract | Ignore hoặc release asset riêng sau review |
| Notebook | source cells, outputs cleared | Commit |

## 2. Mandatory ignore classes

- `.env*` trừ `.env.example`;
- `.secrets/`, `*.pem`, private keys, credential JSON;
- `VDP_Base/dataset/**` và mọi copied/symlinked equivalent;
- `data/`, `runtime/`, `volumes/`, `logs/`, Kafka/SeaweedFS/PostgreSQL/MySQL state;
- `target/`, `dbt_packages/`, `.pytest_cache/`, `__pycache__/`, coverage, build/dist;
- notebook checkpoints và outputs theo policy;
- Superset DB/export containing connection password;
- Power BI cache/temp/binary data;
- POC raw results và performance row outputs.

## 3. Synthetic data rationale

Dữ liệu giả vẫn không nên commit vì volume, churn, accidental sensitive-like values và reproducibility. Commit generator + config + seed + schema + expected aggregate assertions; CI/local tái sinh rows.

## 4. Evidence sanitization

Evidence được phép chứa:

- record count/control totals;
- latency percentile/resource utilization;
- schema/column names đã được duyệt;
- test pass/fail và non-sensitive error code;
- configuration key names/digests.

Evidence không được chứa row sample, direct identifier, token, endpoint nội bộ nhạy cảm, full SQL có credential hoặc screenshot chứa restricted-like synthetic profile.

## 5. Pre-commit/CI controls

- secret scan và high-entropy scan;
- forbidden path/name/extension scan;
- large-file threshold;
- notebook output/metadata sanitizer;
- BI artifact validator;
- dataset provenance scan;
- symlink resolution check để tránh trỏ ra `VDP_Base/dataset`.

## 6. Existing hygiene issue

Target repository hiện có `scripts/assessment/__pycache__/build_phase1_registers...pyc`; đây là generated cache và phải bị loại khỏi versioned tree khi scaffold `.gitignore`. Việc xóa thực tế không thực hiện trong Phase 4 design nếu chưa có Git baseline/approval cho cleanup.
