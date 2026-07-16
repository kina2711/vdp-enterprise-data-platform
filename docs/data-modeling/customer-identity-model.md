# Mô hình Enterprise Customer Identity

## 1. Vấn đề cần giải

VDP có customer code theo source/brand, phone, Pancake contact, booking identity, FaceID và ERP/POS identity. Dùng phone làm enterprise key gây:

- một số dùng chung cho gia đình hoặc bị tái cấp → false merge;
- một người đổi số/có nhiều số → false split;
- formatting/country code không nhất quán;
- consent/PII leakage khi key xuất hiện khắp mart;
- merge không thể đảo ngược an toàn.

## 2. Mô hình ledger-based identity

```mermaid
flowchart LR
    A["Source party records"] --> B["Normalized evidence — restricted"]
    B --> C["Candidate pairs"]
    C --> D{"Match policy"}
    D -->|deterministic high confidence| E["Resolution decision"]
    D -->|ambiguous/conflict| F["Steward review queue"]
    F --> E
    E --> G["Enterprise customer"]
    E --> H["Effective-dated crosswalk"]
    E --> I["Merge/unmerge ledger"]
    H --> J["dim_customer / facts"]
```

## 3. Các bảng logic

| Asset | Grain | Nội dung |
|---|---|---|
| `customer_source_record` | một source party version | namespace key, source attributes, event/load metadata |
| `customer_identity_evidence` | một evidence item/version | normalized token, type, verification status, consent, source quality; restricted |
| `customer_match_candidate` | một candidate pair + policy version | feature/evidence agreement, conflict flags, score; không tự merge |
| `customer_resolution_decision` | một quyết định match/non-match/review | method, policy version, reason, actor, timestamp |
| `enterprise_customer` | một enterprise person/party | opaque enterprise ID, lifecycle status |
| `bridge_customer_identity` | source identity ↔ enterprise customer + interval | confidence, decision, `valid_from/to`, `recorded_from/to` |
| `customer_merge_ledger` | một merge/unmerge action | from/to IDs, reason, approved by, impact/replay status |
| `identity_exception_queue` | một unresolved collision | severity, evidence summary, owner, SLA, disposition |

## 4. Match policy

### Deterministic có thể tự động

Chỉ merge khi có identifier mạnh đã verify và không conflict, ví dụ source-provided stable master mapping hoặc verified membership ID theo rule owner phê duyệt. Phone/email đơn lẻ không đủ trong baseline.

### Probabilistic/candidate

Tên + phone token + date/branch/journey có thể tạo candidate score, nhưng score không phải truth. Threshold, feature và bias phải version hóa; ambiguous pairs vào review. Portfolio có thể dùng rules trước, chưa cần ML.

### Hard negative/conflict

Hai verified identity khác nhau, shared household phone, consent conflict hoặc source record reuse phải chặn auto-merge. Không dùng “gần nhất theo ngày” để quyết định người.

## 5. Survivorship

Survivorship định nghĩa theo từng attribute, không “source ưu tiên cho cả customer”:

| Attribute class | Rule đề xuất |
|---|---|
| Legal/verified membership | verified source + most recent valid |
| Contact | consented + verified + active; không publish raw vào mart |
| Name/display | trusted source, non-empty, most recent; giữ provenance |
| Owning/caring branch | effective-dated business rule, không last-write-wins |
| First/last purchase | derive từ valid signed transactions |
| Tier/segment | rule-versioned as-of event/model |

Mọi field current giữ `winning_source`, `decision_rule_version` và `decided_at`.

## 6. Merge/unmerge

Merge không rewrite raw. Crosswalk chuyển sang enterprise ID survivor theo recorded-time version; downstream impacted partitions được restate. Unmerge tạo IDs/crosswalk mới, xác định các fact cần phân bổ lại và lưu impact ledger. Dashboard phải hiển thị thời điểm dữ liệu được restate, không âm thầm đổi lịch sử.

## 7. Privacy boundary

- Raw phone/email/FaceID ở vùng restricted, mã hóa và access audit.
- Standardized evidence dùng token keyed/HMAC để chống dictionary attack; không dùng SHA thuần cho phone.
- Mart chỉ có `customer_sk`, coarse geography/segment được phép.
- Right-to-delete/retention phải tác động identity graph, raw evidence, cache và BI export theo policy Phase 6.
- Biometric template không thuộc analytical mart; chỉ giữ match result/confidence đã giảm nhạy cảm nếu có lawful basis.

## 8. Tests và success measures

- crosswalk active không overlap;
- một source identity không map đồng thời nhiều customer ngoài trạng thái conflict;
- merge/unmerge replay idempotent;
- synthetic household/shared-phone/changed-phone/collision scenario pass;
- false merge/split rate đo trên synthetic truth set;
- unresolved queue có owner/SLA;
- không có raw phone/email/biometric trong published assets.

## 9. Nội dung cần Customer Steward duyệt

Identifier strength, auto-merge threshold, consent precedence, survivorship từng thuộc tính, household model, merge/unmerge authorization và exception SLA. Trước khi duyệt, `dim_customer` chỉ là `published_candidate`.

