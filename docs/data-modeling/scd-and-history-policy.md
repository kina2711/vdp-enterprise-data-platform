# Chính sách SCD và lịch sử

## 1. Cây quyết định

```mermaid
flowchart TD
    A["Thuộc tính/sự kiện thay đổi"] --> B{"Cần audit từng thay đổi?"}
    B -->|Có| C["Immutable event/ledger"]
    B -->|Không| D{"Cần hỏi as-of?"}
    D -->|Có| E["SCD2/effective interval"]
    D -->|Không| F{"Chỉ là sửa lỗi không có ý nghĩa phân tích?"}
    F -->|Có| G["SCD1"]
    F -->|Không| H{"Cần trạng thái tại cadence?"}
    H -->|Có| I["Periodic snapshot"]
    H -->|Không| J["Current view derive từ history"]
```

## 2. Disposition

| Entity/attribute | Pattern | Lý do |
|---|---|---|
| Booking lifecycle | event + accumulating view | Cần audit cancel/reschedule và SLA nhanh |
| Customer ownership/segment/lifecycle | SCD2 chọn lọc | Cần phân tích as-of; identity ledger độc lập |
| Raw customer contact | restricted history/retention policy | Nhạy cảm; không nhân bản SCD2 ở mart |
| Loyalty tier | effective-dated event/history | Tier phải tái lập theo rule version |
| Employee assignment/branch/job | SCD2 + assignment bridge | Historical accountability |
| Product category/type/brand | SCD2 nếu thay đổi ảnh hưởng báo cáo | Báo cáo theo classification tại thời điểm giao dịch |
| Product display correction | SCD1 | Không có giá trị quyết định lịch sử |
| Branch/org hierarchy | SCD2/closure bridge | Reorg không được rewrite lịch sử |
| Campaign taxonomy | SCD2 chọn lọc | Platform metadata có thể đổi; cần attribution as-of |
| Service-card/voucher/loyalty points | immutable ledger/event | Balance derive từ movement |
| Inventory/công nợ | transaction ledger + periodic snapshot | Cần cả change và as-of balance |

## 3. SCD2 columns

`valid_from`, `valid_to`, `is_current`, `version_no`, `change_hash`, `recorded_at`, `source_system`, `source_record_id`, `model_run_id`, `change_reason`. `valid_to` dùng exclusive upper bound; active row kết thúc ở sentinel chuẩn. Không dùng `CURRENT_DATE` trong logic snapshot; dùng `as_of_at` truyền từ run.

## 4. Bitemporal có chọn lọc

Full bitemporal cho mọi dimension bị loại vì complexity. Chỉ identity resolution, finance correction trọng yếu và rule version cần cả:

- **valid time:** khi điều đó đúng trong nghiệp vụ;
- **recorded/system time:** khi nền tảng biết/ghi nhận điều đó.

Nhờ vậy có thể trả lời “hệ thống đã biết gì vào ngày X?” khi merge hoặc late correction xảy ra. Các dimension khác giữ effective time + audit ingestion.

## 5. Restatement policy

- Late event trong open correction window: cập nhật partition/snapshot liên quan, ghi delta/reconciliation.
- Ngoài window: tạo exception và owner quyết định restate; không bỏ im lặng.
- Metric period đã đóng: restatement phải gắn version, reason và downstream notification.
- Full rebuild chỉ là recovery procedure có controlled input/as-of, không là bảng `*_full` thường trực.

## 6. SCD tests

Unique current row; no interval overlap; interval valid; hash changes khi tracked attributes đổi; unchanged row không tạo version; late effective date chèn đúng timeline; delete đóng interval; replay không tạo version mới; hierarchy không cycle; rule version luôn tồn tại.

