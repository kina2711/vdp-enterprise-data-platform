# Chính sách Retention, Deletion và Legal Hold

## 1. Nguyên tắc

Retention dựa purpose, owner, legal/policy authority, recovery/audit need và cost. Phase 6 không bịa “7 năm” khi jurisdiction/policy chưa được cung cấp. Mỗi class chưa có authority mang `OWNER_APPROVAL_REQUIRED` và không được productionize.

## 2. Retention object classes

| Class | Assets | Decision inputs | Status |
|---|---|---|---|
| `RET-STREAM` | Kafka topics/DLQ | replay outage, disk, source retention | NFR/owner approval required |
| `RET-RAW-OPS` | raw CDC/API/file | audit/replay/privacy/cost | approval required |
| `RET-PII` | contact/identity evidence | purpose/consent/deletion/legal | privacy/owner required |
| `RET-BIOMETRIC` | match evidence; templates ngoài analytics | highest sensitivity/shortest purpose | explicit privacy authority required |
| `RET-FIN` | sale/payment/receivable/cost | Finance/legal close/audit | Finance/legal required |
| `RET-HR` | employee/attendance/assignment | HR/legal/purpose | HR/privacy required |
| `RET-ANALYTICAL` | core/marts/snapshots | reporting/restate/storage | domain owner required |
| `RET-AUDIT` | access/change/incident evidence | accountability/security | Security/governance required |
| `RET-CACHE` | BI extracts/query cache/temp | rebuildability/exposure | short bounded policy |
| `RET-BACKUP` | DB/catalog/object metadata backup | RPO/RTO + deletion/legal hold | Phase 7 decision |

## 3. Lifecycle actions

Active → archive/read-only → expire/delete/anonymize/crypto-erase → verify → evidence. Partition/snapshot expiration không đủ nếu copies còn trong backups, BI imports, logs, quarantine hoặc exports.

## 4. Deletion request propagation

```mermaid
flowchart LR
    A["Authorized deletion request"] --> B["Verify scope/identity/purpose"]
    B --> C["Legal hold and policy check"]
    C --> D["Resolve source/crosswalk/assets via lineage"]
    D --> E["Delete/anonymize/token-revoke projections"]
    E --> F["Refresh snapshots/marts/BI/cache"]
    F --> G["Handle backup expiry exception"]
    G --> H["Reconcile + evidence + notify"]
```

Identity resolution phải tránh xóa nhầm khi shared phone/false merge. Request sử dụng verified source/enterprise identity và steward review khi ambiguous.

## 5. Raw and audit conflict

Immutable raw không có nghĩa giữ vô hạn. Policy có thể partition-expire/encrypt/crypto-erase. Finance/security evidence retention có thể khác PII projection; minimize/tokenize và document lawful basis. Nếu conflict chưa được authority giải quyết, block production claim.

## 6. Legal hold

Hold có hold ID, authority, scope, start/review/end, custodian và access restriction. Hold đình chỉ deletion đúng scope nhưng không mở rộng access/purpose. Release hold tái lập retention clock theo approved policy và ghi evidence.

## 7. Tests

TTL/partition expiry in test; deletion across identity/core/marts/semantic/BI cache; no orphan; backup tombstone/expiry behavior; legal hold prevents deletion; release resumes; identity ambiguity blocks unsafe delete; evidence contains no deleted direct value.

