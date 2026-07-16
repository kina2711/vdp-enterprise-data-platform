# Môi trường, promotion và release

## 1. Environment classes

| Environment | Mục đích | Dữ liệu | Promotion authority |
|---|---|---|---|
| `dev-local` | Phát triển nhanh theo profile | Synthetic small/invalid riêng | Developer role |
| `ci-ephemeral` | Unit/contract/integration deterministic | Synthetic fixtures/seed | CI policy |
| `test-shared` | End-to-end/UAT/performance nhỏ | Synthetic medium, resettable | Work package owner |
| `prod-like` | Release/recovery/security/capacity evidence | Synthetic medium/stress | Platform + Data/Metric Owner theo scope |

Không có environment nào được nhập dữ liệu thật. `prod-like` mô phỏng control/topology trong giới hạn local/lab; không đồng nghĩa production provider hoặc HA.

## 2. Promotion chain

```mermaid
flowchart LR
    C["Commit/PR"] --> U["Lint + Unit + Contract + Security"]
    U --> I["Ephemeral Integration"]
    I --> A["Artifact/Image bất biến"]
    A --> T["Test Shared: E2E + DQ + Reconciliation"]
    T --> P["Prod-like: UAT + Recovery + Performance"]
    P --> R["Release manifest + LKG"]
```

## 3. Promotion criteria

- Cùng artifact digest được promote; không rebuild giữa môi trường.
- Config/secrets tách khỏi artifact và validate typed schema.
- Contract compatibility và migration được chạy trước consumer.
- Critical test/evidence trong RTM pass; waiver có expiry không che Sev-1.
- Data product state chuyển `DRAFT→VALIDATED→CERTIFIED` theo governance policy.
- Dashboard chỉ promote sau semantic model; cached results invalidated có kiểm soát.

## 4. Database/table/schema change

- Expand→migrate/backfill→dual-read/validate→contract→deprecate.
- Breaking changes cần major version và consumer migration window.
- Iceberg schema/partition evolution phải qua POC và rollback/rebuild plan.
- Không rollback dữ liệu bằng cách xóa history; sửa bằng forward correction/rebuild từ raw.

## 5. Rollback classes

| Lớp | Hành động |
|---|---|
| Code/DAG/config | Quay về LKG artifact/config và pause schedule mới |
| dbt/semantic | Trỏ consumer về certified view/version trước; rebuild affected partitions |
| Connector/schema | Pause connector; restore compatible config/schema; replay từ offset/bronze |
| Dashboard | Revert export/dataset mapping; giữ metric version trước |
| Corrupted derived data | Quarantine publication; rebuild từ immutable Bronze và reconcile |
| Stateful loss | Restore dependency order; validate; replay; reopen publication |

## 6. Release checklist

Scope manifest; owner sign-off; test/evidence; DQ/reconcile; security/privacy; SLO/alerts/runbook; backup/restore applicability; capacity/cost; known risks; consumer/change note; rollback; SBOM/provenance; greenfield/synthetic claim review.

## 7. Release cadence

- Work package integration: theo completion, không theo ngày cố định.
- MVP/domain release: sau gate tương ứng.
- Dependency/security patch: monthly review hoặc emergency policy.
- Restore/game-day: trước R3, trước R9 và sau thay đổi stateful lớn.
