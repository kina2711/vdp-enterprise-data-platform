# Runbook Incident Management

## 1. Severity

| Severity | Ví dụ VDP | Response |
|---|---|---|
| P0 | secret/PII leak, unsafe identity merge, corrupted finance truth broadly published | contain immediately, Security/Owner, preserve evidence |
| P1 | OP-1 outage/freshness, critical DQ, data loss risk, backup unavailable | stop/hold publish, restore/replay, domain notification |
| P2 | partial/stale noncritical scope, capacity warning | qualified state, planned remediation |
| P3 | metadata/toil/minor issue | backlog/trend |

## 2. Lifecycle

Detect → declare/severity → assign incident commander/technical/domain roles → contain → diagnose via dependency/lineage → communicate → repair/restore/replay → reconcile/security validate → republish → close → PIR.

## 3. First 15-minute checklist for P0/P1 simulation

Record time/alert/release/environment; acknowledge; stop unsafe publish/reverse feed/exports; keep last-known-good if safe; preserve redacted logs/metrics/audit; identify affected asset/CDE/window/consumer/action; assign owner; open timeline; avoid destructive reset.

## 4. Diagnosis order

Recent change/config/secret → dependency health/disk → source/offset/cursor → pipeline task/log → schema/contract → model/DQ/reconciliation → BI/cache/access. Follow lineage; do not restart everything before evidence.

## 5. Recovery decision

Restart idempotent service/task, rollback artifact/config, forward-fix migration, restore metadata/state, replay source events, rebuild derived models or unpublish. Choose smallest safe scope. Code rollback cannot undo corrupt data; data restore cannot restore missing external source change without replay.

## 6. Communication

Status includes known/unknown, impact/decision products, data-as-of, containment, next update, owner. Không dự đoán ETA thiếu evidence. Resolution states validated controls and any qualified residual.

## 7. Closure/PIR

Reconcile and security/consumer validation pass; SLO measured; evidence stored; alerts reset; temporary access revoked; root cause/5-whys or causal tree; why control failed; preventive action/test/owner/date; repeat issue search; runbook update.

## 8. Local incident rule

Local destructive `reset` is not incident recovery proof. A valid drill restores from declared backup/rebuild sources into clean state, replays and verifies business controls.

