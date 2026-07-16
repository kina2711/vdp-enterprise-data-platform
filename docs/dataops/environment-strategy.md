# Chiến lược Môi trường

## 1. Environments

| Environment | Mục đích | State/data | Deployment | Claim |
|---|---|---|---|---|
| `local` | development/debug/integration | persistent local volumes; synthetic | Compose profiles | không HA/production |
| `ci` | deterministic automated validation | ephemeral tiny synthetic | isolated runner Compose/services | evidence cho change |
| `test-reference` | full vertical slice/failure/restore/performance | synthetic versioned scale profiles | dedicated machine/runner when available | pre-release evidence |
| `production-reference` | logical target controls | synthetic-only project scope | provider/runtime chưa quyết định | architecture reference, không deployed claim |

Không tạo `prod` giả chỉ bằng đổi file `.env` trên laptop.

## 2. Isolation

Mỗi environment có riêng credentials, database/schema/catalog warehouse prefix, buckets/volumes, Kafka cluster/topic prefix, Airflow/Superset metadata, audit và BI workspaces. Không dùng local/CI identity truy cập production-reference.

## 3. Configuration promotion

Code/artifact giống nhau; config overlay khác nhưng phải qua schema/denylist. Environment override không được đổi business semantics (grain, metric, timezone, sign) mà không đổi contract/version. Secret value không đi cùng artifact.

## 4. Data rules

- Local/CI/test-reference chỉ generate synthetic từ code/config/seed.
- CI seed tiny; test-reference 1M/10M/100M profile tùy resources.
- No path/reference/import tới `VDP_Base/dataset` hoặc Tableau embedded data.
- Reset local/CI bounded; test-reference reset có evidence; production-reference delete theo change/retention.

## 5. Readiness gates

| Transition | Required evidence |
|---|---|
| local → PR | affected static/unit/contract/dbt/security pass |
| PR → main | CI blocking + review/contract impact |
| main → release candidate | integration/reconciliation/e2e/restore scope pass |
| release candidate → test-reference | immutable artifacts + SBOM/provenance/config validation |
| test-reference → production-reference design approval | load/security/recovery evidence + environment ADR/IaC |

## 6. Production provider decision

Cloud/on-prem/VM/Kubernetes/managed services chưa có authority. Khi quyết định, tạo ADR cho provider, topology, HA, IAM/network, IaC state, cost, residency, backup và support. Terraform/Kubernetes chỉ scaffold sau ADR; không tạo module rỗng để “trông enterprise”.

