# Test Strategy và Quality Gates

## 1. Test pyramid

| Layer | Scope | Frequency | Failure consequence |
|---|---|---|---|
| Static | format/lint/type/schema/docs/secret/path | every PR | block |
| Unit | pure functions/config/state/rules/macros | every PR | block affected |
| Contract | source/event/table/metric/config compatibility | every affected PR | block |
| dbt | parse/compile/unit/generic/singular | every affected PR | block |
| Integration | real local services/interfaces | selective/nightly | block release/affected critical PR |
| Reconciliation | ledger/count/amount/identity/snapshot | vertical/release | block publish |
| Security | deny/mask/RLS/secret/image/network | PR/release/schedule | critical block |
| Failure/recovery | kill/restart/lag/disk/restore/replay | nightly/game day | block proven claim |
| E2E | synthetic source→decision product | release | block release |
| Performance | 1M/10M/100M + concurrency | manual/versioned | block performance claim, not every PR |

## 2. Critical scenario suite

Booking happy/cancel old/reschedule; duplicate/out-of-order/late/tombstone; source/connector/sink restart; identity shared phone/merge-unmerge; sale/return/payment allocation; inventory late adjustment; service-card reverse/expiry; API pagination/rate-limit; schema compatible/breaking; BI metric/RLS parity; backup restore and deterministic replay.

## 3. Test data

Named scenario/version/seed/scale/date range. Valid baseline separate invalid cases. No real dataset path/value. Test failure stores locator/aggregate only. Performance report includes hardware, image/config/digest and generated data manifest.

## 4. Flaky tests

Flaky test remains failure debt: owner, issue, first/last seen, retry evidence, quarantine expiry. Cannot quarantine security/contract/reconciliation critical indefinitely. Retry hides transient, not correctness.

## 5. Test selection safety

Paths filter computes affected graph; upstream contract changes always trigger downstream consumer checks. Uncertain impact chooses broader suite. Manual label cannot suppress required security/contract tests.

## 6. Acceptance gates

- PR: fast deterministic blocking suite.
- Main: integration trend and full compiled graph.
- Release: E2E/reconciliation/security/artifact provenance.
- Production-ready claim: load, restore/DR, security review and repeated SLO evidence.

## 7. Test evidence integrity

Evidence includes test ID/version, artifact digest, environment, seed, inputs config hash, result/duration, exception/waiver and timestamp. Do not edit report manually to pass; rerun linked to prior failure.

