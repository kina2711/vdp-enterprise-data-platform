# CI entry points và test taxonomy

## 1. Public task interface

Chọn `Taskfile.yml` làm cross-platform entry point vì workspace chạy Windows nhưng runtime container/Linux. Không yêu cầu contributor nhớ lệnh uv/dbt/docker compose dài.

| Task | Mục đích | Side effect |
|---|---|---|
| `task setup` | Kiểm tra toolchain, tạo local config từ example, install locked dev deps | Local only, không start service |
| `task validate` | Config/schema/docs/contract/static guards | Read-only |
| `task lint` | Python/YAML/SQL/Markdown/Compose lint | Read-only/fix task tách riêng |
| `task typecheck` | Python static type | Read-only |
| `task test:unit` | Unit tests mọi active package | Synthetic/in-memory |
| `task test:contract` | Event/source/config/schema compatibility | Synthetic/schema-only |
| `task test:dbt` | dbt parse/compile/unit tests với safe profile | Không publish production |
| `task test:core` | Core integration | Start/stop bounded services |
| `task test:cdc` | CDC snapshot/change/replay suite | Requires `cdc` profile |
| `task test:security` | secret/path/RBAC negative tests | Không emit secret |
| `task test:e2e` | source→mart→BI contract smoke | Explicit, không PR mặc định nếu nặng |
| `task up PROFILE=core` | Start profile + bootstrap idempotent | Persistent local volumes |
| `task down PROFILE=core` | Stop profile, giữ volumes | Reversible |
| `task reset PROFILE=core` | Xóa đúng project volumes sau confirm/target check | Destructive local only |
| `task generate ...` | Sinh synthetic source theo seed/config | Synthetic only |
| `task backfill ...` | Bounded interval workflow | Requires explicit dates |
| `task evidence` | Tạo redacted summary/test manifest | Generated summary |

## 2. CI workflows

| Workflow | Trigger | Jobs chính | Blocking |
|---|---|---|---|
| `ci.yml` | PR/push | validate, lint, type, unit, contracts, dbt compile | Có |
| `security.yml` | PR/push/schedule | secret, dependency, image/IaC/config, forbidden path | Có cho critical |
| `docs.yml` | docs changes | link, Markdown, Mermaid structural, claim/metadata | Có |
| `integration.yml` | label/manual/main/nightly | core, cdc, BI smoke matrix | Có trước release; PR selective |
| `release.yml` | version tag/manual | full tests, SBOM, sign, evidence, release artifacts | Có |

`paths-filter` chỉ tối ưu runtime, không được bỏ test contract downstream khi upstream schema thay đổi.

## 3. Change impact matrix

| Path thay đổi | Bắt buộc chạy thêm |
|---|---|
| `contracts/**` | contract + synthetic + ingestion + dbt compile + semantic/BI parity affected |
| `synthetic-data/**` | generator unit/integrity/provenance + CDC fixture smoke |
| `ingestion/**` | ingestion unit + contract + core integration |
| `orchestration/**` | DAG import/interval/backfill + relevant integration |
| `transform/dbt/**` | dbt build affected selection + reconciliation + semantic impact |
| `semantic/**` | metric validation + Superset/Power BI parity |
| `bi/**` | artifact validation + parity + RLS/drill tests |
| `infrastructure/**` | compose config + health/bootstrap + security/image scan |
| `governance/security/**` | policy coverage + negative tests |
| `observability/**` | rule syntax + alert unit/failure simulation |

## 4. Test pyramid

| Layer | Location | Scope | Frequency |
|---|---|---|---|
| Static | module/root tooling | lint/type/schema/secret/path | Mọi PR |
| Unit | `<module>/tests` | pure function/config/state logic | Mọi PR |
| Contract | `tests/contract` | producer/consumer/schema compatibility | Mọi PR |
| dbt/model | `transform/dbt` | compile/unit/data tests | Mọi PR/affected |
| Integration | `tests/integration/<profile>` | real local services/interfaces | Selective/nightly |
| Reconciliation | `tests/reconciliation` | ledger/control totals/currency/time | Vertical slice/release |
| Security | `tests/security` | deny access/masking/no secret/no real path | PR/release |
| Recovery | `tests/recovery` | restart/restore/replay/last-known-good | Nightly/game day |
| E2E | `tests/end_to_end` | synthetic source→decision product | Release |
| Performance | `tests/performance` | 1M/10M/100M profile | Manual/versioned hardware |

## 5. CI data policy

CI chỉ tạo tiny deterministic synthetic data trong ephemeral workspace/volumes. Artifact upload giới hạn report, aggregate metrics, schema và redacted logs; không upload raw rows, DB dump, Kafka payload hoặc object-store content.

## 6. Failure behavior

- Lint auto-fix không chạy âm thầm trong CI; developer chạy task fix riêng.
- Flaky retry tối đa có reason; pass-after-retry vẫn được ghi và owner xử lý.
- Optional service failure không block core PR nếu path không liên quan, nhưng block release profile của chính service.
- Test skipped phải có issue/expiry; không dùng skip để vượt quality gate.

## 7. Required status checks đề xuất

`validate`, `lint`, `typecheck`, `unit`, `contracts`, `dbt-compile`, `security-guard`, `docs` (khi affected). Integration/release checks bật sau khi scaffold và runtime ổn định.
