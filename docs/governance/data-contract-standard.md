# Tiêu chuẩn Data Contract

## 1. Contract layers

| Contract | Producer/consumer boundary | Nội dung trọng tâm |
|---|---|---|
| Source contract | source owner → ingestion | object/key/schema/change/delete/freshness/authority/access |
| Event contract | producer → Kafka/consumer | key, event type/version, ordering, tombstone, compatibility |
| Table/model contract | staging/core/mart producer → downstream | grain, columns/types, key/time, semantics, SLO, DQ |
| Data product contract | domain owner → consumers | purpose, SLA, owner, access, retention, supported use |
| Semantic metric contract | metric owner → BI/analytics | formula, numerator/denominator, unit, time, filters, version |
| Reverse-delivery contract | analytics producer → operational consumer | idempotency, side effect, acknowledgment, replay, authorization |

## 2. Required fields

Mọi contract phải có:

1. Identity/version/status/owner/steward/producer/consumers.
2. Purpose/supported decisions/prohibited uses.
3. Grain, business/source keys, cardinality.
4. Schema, nullable, allowed values/units/currency/timezone.
5. Event/business/ingestion/processing time semantics.
6. Change capture, update/delete/tombstone/late/replay/backfill.
7. Freshness/availability/volume hypotheses and measurement.
8. Classification/CDE/purpose/access/masking/retention.
9. Quality rules, severity, reconciliation and quarantine.
10. Lineage, dependencies and exposed consumers.
11. Compatibility, change notice, deprecation, rollback.
12. Synthetic fixtures/scenarios and acceptance evidence.

## 3. Contract states

`draft → review → accepted → active → deprecated → retired`. Contract `accepted` về design chưa đồng nghĩa runtime `active`; active cần enforcement evidence.

## 4. Compatibility

| Change | Class | Yêu cầu |
|---|---|---|
| Add optional field có default/nullable | backward compatible candidate | schema + consumer compile/test |
| Add enum value | conditional | consumers phải handle unknown |
| Rename/remove field | breaking | major version, dual window, consumer migration |
| Type widening | conditional | engine/precision tests |
| Type narrowing/semantic/unit/timezone đổi | breaking | major version + backfill/parity |
| Grain/key/cardinality đổi | breaking nghiêm trọng | asset/major version mới, reconciliation, owner approvals |
| Freshness/retention/access yếu đi | breaking policy/SLO | owner/security/consumer approval |
| Bug fix làm restate history | material correction | impact window, before/after control, notification |

Registry compatibility (Avro) bảo vệ wire schema nhưng không phát hiện business semantic change; CI cần semantic metadata diff.

## 5. Enforcement points

```mermaid
flowchart LR
    A["PR contract diff"] --> B["Schema/semantic compatibility"]
    B --> C["Producer tests"]
    C --> D["Synthetic consumer tests"]
    D --> E["Deploy producer"]
    E --> F["Runtime freshness/schema/DQ"]
    F --> G["Publish marker"]
    G --> H["Consumer telemetry"]
```

Breaking PR thiếu consumer owner approval hoặc migration plan bị chặn. Runtime mismatch tạo incident; không tự coerce rồi bỏ cảnh báo.

## 6. VDP-specific required semantics

- Booking: state transitions, appointment/check-in/service dates, old update/cancel behavior.
- Sale/return: signed convention, original link, internal/consignment, currency.
- Payment/cash-in: posting/effective time, allocation rule, unallocated amount.
- Identity: source namespace, confidence, merge/unmerge, consent.
- Service card/voucher: entitlement/movement/expiry/transfer/token handling.
- Inventory: movement leg, owner/location/UOM, snapshot semi-additivity.
- Ads/Pancake: cursor/page completeness, platform hierarchy, attribution version.

## 7. Consumer obligations

Consumers dùng published interface, không raw private field; declare exposure/purpose; handle unknown/new enum; tôn trọng time/currency/sign; không copy metric formula; phản hồi issue; migrate trước retirement deadline.

