# Configuration và Secrets Runtime

## 1. Configuration hierarchy

Precedence: typed defaults → `config/default.yml` → environment overlay → deploy variables → secret-file/manager reference → explicit ephemeral CLI override. Unknown key/wrong type/missing required reference fail fast. Không fallback sang password mẫu.

## 2. Separation

| Loại | Repo | Runtime | Audit |
|---|---|---|---|
| Non-secret default/schema | có | mounted/baked config | version/hash |
| Environment-specific non-secret | có nếu vô hại | overlay | diff/change |
| Secret logical name/reference | có | resolved | actor/use/rotation metadata |
| Secret value/private key/token | không | external store/file/identity | value không log |
| Runtime state/offset/DB/object | không | volumes/control stores | backup/health |

## 3. Workload identities/secrets

Separate identities cho Airflow, Debezium, Connect sink, Trino, Lakekeeper, dbt, Superset, Prometheus/exporters, backup job. Không shared superuser. Local dùng ignored secret files/OS credential store; CI dùng GitHub secrets/OIDC; production-reference cần external manager/workload identity sau provider ADR.

## 4. Secret lifecycle

Create → approve/distribute → consume by file/identity → monitor → rotate → revoke → verify → evidence. Rotation matrix phải cover DB, object, Kafka/registry, BI, API tokens, encryption/HMAC keys and CI credentials.

Dual-secret rotation khi service không hỗ trợ zero-downtime: add new → update consumers → verify → revoke old. HMAC token key rotation cần version/dual-token/reconciliation, không rotate mù làm mất identity linkage.

## 5. Secret scanning

Pre-commit/CI scan repository/history diff, Compose/config, image layers/SBOM context, logs, notebooks, BI artifacts and generated evidence. Finding critical blocks release. Nếu secret có thể đã commit, remove không đủ: revoke/rotate và investigate access.

## 6. Logging/redaction

Không dump environment, connection URI, headers, payload hoặc exception repr chứa token. Structured logger biết sensitive keys. Alert/evidence chỉ hiện logical secret ID và rotation age/status.

## 7. Break-glass

Named actor, incident/change ticket, time-bound credential, minimal role, expanded audit, post-use revoke/review. Local convenience admin password không được dùng làm production-reference pattern.

## 8. Config validation matrix

Validate JSON Schema/Pydantic, Compose render, service syntax, endpoint reachability without printing secret, environment isolation, forbidden hard-coded host/path, secret reference existence/permissions and no semantic config drift. Business timezone/currency/rule nằm contract, không đổi per environment tùy tiện.

