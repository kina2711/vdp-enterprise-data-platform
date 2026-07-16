# Runbook Incident và Remediation Data Quality

## 1. Trigger

Alert critical rule, reconciliation failure, schema incompatibility, stale/missing partition, identity collision, privacy/access violation, consumer report hoặc lineage impact mismatch.

## 2. Incident flow

```mermaid
flowchart LR
    A["Detect"] --> B["Acknowledge + classify"]
    B --> C["Contain publication/access"]
    C --> D["Assess asset/CDE/consumer/window"]
    D --> E["Root cause + correction plan"]
    E --> F["Fix + bounded replay/restatement"]
    F --> G["Reconcile + consumer validation"]
    G --> H["Republish / close"]
    H --> I["PIR + preventive control"]
```

## 3. Triage record

Incident ID, detected/acknowledged time, rule/asset/contract version, severity, impacted CDE/period/consumers/decisions, freshness/correctness/privacy scope, owner/commander, containment, evidence link và status.

Không paste raw record/PII/secret vào ticket/log. Dùng tokenized locator và restricted evidence store.

## 4. Containment choices

- Stop publish/BI refresh/reverse ETL.
- Serve last-known-good với `data_as_of` và warning.
- Revoke secure view/export/service credential khi leakage.
- Isolate affected partition/customer identity/payment scope.
- Mark metric qualified/unavailable; không thay missing bằng zero.

## 5. Root-cause categories

Source omission/change, connector cursor/offset, schema contract, duplicate/out-of-order/late, join cardinality, identity resolution, business rule/version, timezone/currency/UOM, allocation/reconciliation, access/masking, BI-local formula, manual master approval hoặc platform failure.

## 6. Correction and replay

Patch contract/code/config; create synthetic regression; determine impacted key/window via lineage; snapshot before-state controls; replay isolated/bounded; compare before/after; rerun critical tests; owner validates; atomic republish; notify consumers.

Never update target rows manually without correction ledger unless emergency containment; manual correction still needs actor/reason/expiry/replay plan.

## 7. Closure criteria

Root cause known or explicitly unknown with mitigation; critical controls pass; reconciliation complete; consumer/owner validation; access restored safely; incident timeline/evidence retained; preventive action owner/date; exception closed; PIR for P0/P1.

## 8. PIR questions

Tại sao control không ngăn/phát hiện sớm? Alert tới đúng owner không? Lineage/impact chính xác không? Last-known-good hoạt động không? Replay deterministic không? Có lặp lại ở domain khác? Policy/test/runbook nào cần đổi?

