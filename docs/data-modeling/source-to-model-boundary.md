# Ranh giới Source-to-Model Mapping trong Phase 5

## 1. Điều Phase 5 có thể chốt

Phase 5 chốt canonical target model và mapping class. Nó không bịa column-level SQL join từ OLTP khi 25 mapping gap, đặc biệt định nghĩa Oracle view, authoritative key/type và source authority, còn mở.

| Source concept quan sát | Canonical target | Mapping status |
|---|---|---|
| Booking source/view | booking event + accumulating | Target chốt; CDC/change source chưa chốt (MAP-003) |
| FaceID/check-in | check-in event + restricted identity evidence | Target chốt; privacy/match authority chưa chốt |
| Sale full/7days | sale line + return line | Target chốt; source join/return key chưa chốt |
| Cash/revenue output | payment + cash-in/revenue allocation | Target chốt; formula blocked by Finance |
| Partner/customer daily | source party → identity crosswalk → customer history | Target chốt; survivorship blocked by Steward |
| Service card remaining | entitlement + consumption ledger | Target chốt; lifecycle source completeness mở |
| Stock daily/full/pivot/FIFO | movement + position snapshot + reconciliation | Target chốt; opening/cost/ownership policy mở |
| Tableau customer/sales rules | marts + semantic contracts | Rewrite; formula phải validate từng rule |
| Pancake CRM/messages | lead/support events | Target chốt; pagination/completeness/key mở |
| Ads platform | touchpoint/ad spend daily | Contract placeholder; access/grain chưa được cung cấp |
| ERP costs | sale cost/allocated operating cost | Contract placeholder; cost authority mở |

## 2. Mapping status vocabulary

- `CONFIRMED`: có source owner/evidence và test.
- `PROPOSED`: thiết kế hợp lý nhưng cần owner/test.
- `INFERRED_FROM_REFERENCE`: chỉ dùng để tạo question/scenario, không code production.
- `BLOCKED_BY_OWNER`: business rule không thể tự quyết.
- `NOT_IN_SCOPE`: không cần target product.

## 3. Column-level STM template cho Phase 8

Mỗi row cần: source system/object/column/type; source authority/status; target model/column/type; transformation/join/filter; key/cardinality; null/default; timezone/currency/UOM; PII class; CDC operation/delete; rule ID/version/owner; DQ/reconciliation; synthetic scenario; approval/evidence.

## 4. Join safety gate

Một join chỉ được triển khai khi biết grain hai phía, uniqueness, expected cardinality, unmatched policy, temporal condition và control total. Join phone/date/rank heuristic chỉ tạo candidate bridge có confidence; không được flatten thành fact authoritative.

## 5. Quan hệ với dữ liệu thật

Dataset thật chỉ từng được dùng ở Phase 1 để profile cấu trúc. Phase 5 dùng các tài liệu structural đã sanitize; không mở row, không sao chép sample value, không dùng làm seed/test. Synthetic schema/scenario ở milestone M05 sẽ hiện thực contract này độc lập.

