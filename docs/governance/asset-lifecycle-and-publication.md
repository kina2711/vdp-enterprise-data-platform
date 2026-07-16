# Vòng đời Data Asset và Publication Gate

## 1. States

`proposed → private → protected → published → deprecated → retired`

| State | Có thể dùng bởi | Điều kiện |
|---|---|---|
| `proposed` | designer | purpose/owner candidate, chưa implementation |
| `private` | producing team | schema/grain draft, no external dependency |
| `protected` | approved internal testers | contract/tests/classification/lineage tối thiểu |
| `published` | declared consumers | full governance gate + SLO/reconciliation |
| `deprecated` | existing consumers trong window | replacement/migration date/support rõ |
| `retired` | không consumer | access revoked, lineage/catalog tombstone, retention executed |

## 2. Publication checklist

- Business purpose, decision và consumers.
- Owner, steward, technical owner, escalation.
- Grain, keys, event/processing time, currency/UOM/sign.
- Classification, CDE, purpose, access, masking.
- Schema/semantic contract và version.
- Source/runtime/semantic lineage.
- Freshness/availability/completeness/accuracy/reconciliation controls.
- Retention/deletion/archive/backup implications.
- Incident/runbook and last-known-good behavior.
- Change/deprecation policy.
- Synthetic scenario UAT và no-real-data assertion.

Thiếu item critical thì không published. Không dùng waiver vô thời hạn.

## 3. State transition

```mermaid
stateDiagram-v2
    [*] --> Proposed
    Proposed --> Private: design accepted
    Private --> Protected: contract + classification + tests
    Protected --> Published: owner + DQ + lineage + access + retention
    Published --> Protected: critical control failure
    Published --> Deprecated: replacement approved
    Deprecated --> Retired: consumers migrated + retention action
    Retired --> [*]
```

## 4. Incident publication behavior

- Critical correctness/privacy breach: revoke/deny or mark unpublished, stop BI refresh/reverse feed; retain last-known-good where safe.
- Freshness breach: keep last-known-good with visible staleness if business owner allows.
- Partial cost/identity quality: metric may remain qualified/protected, not silently show missing cost as zero or unresolved identity as matched.

## 5. Deprecation

Breaking published asset phải có replacement, consumer list, dual-run/parity, announcement, minimum support window được owner chốt, telemetry và final revoke. Tên `v2` chỉ dùng khi contract major version thay đổi, không làm suffix tùy tiện trong table sprawl.

## 6. Registry synchronization

Git registry là desired state. dbt/OpenLineage/runtime catalog là observed state. CI/monitor so sánh orphan desired, orphan observed, owner missing, stale lineage, contract-version mismatch và unregistered BI exposure.

