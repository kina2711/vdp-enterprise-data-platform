# Mô hình khái niệm doanh nghiệp VDP

## 1. Bounded contexts

| Context | Aggregate/entity chính | Sự kiện quan trọng | Owner đề xuất |
|---|---|---|---|
| Customer & Identity | enterprise customer, source party, contact point, consent | identified, matched, merged, unmerged, consent changed | Customer Steward |
| Marketing & Lead | campaign, ad, touchpoint, lead, conversation | impression/click, lead created/qualified | Marketing Owner |
| Booking & Operations | booking, appointment, check-in, service execution | booked, confirmed, rescheduled, cancelled, arrived, completed | Operations Owner |
| Commerce | order, sale line, return line, promotion | ordered, fulfilled, returned, cancelled | Sales Owner |
| Payment & Finance | payment, cash-in allocation, receivable, cost | paid, refunded, allocated, due, settled | Finance Owner |
| Product & Service | commercial item, underlying product/service, voucher | mapped, activated, redeemed, expired | Product Owner |
| Service Card & Loyalty | entitlement, consumption, point account, tier | issued, consumed, transferred, locked, expired, points posted | Loyalty Owner |
| Inventory & Supply | location, stock movement, position, purchase | received, transferred, sold, adjusted, counted | Inventory Steward |
| Workforce | employee, org assignment, shift, service/revenue allocation | hired, transferred, checked-in, allocated | HR/Operations |
| Customer Support | conversation/ticket, SLA, resolution | opened, responded, resolved, reopened | CSKH Owner |

## 2. Sơ đồ quan hệ xuyên domain

```mermaid
erDiagram
    ENTERPRISE_CUSTOMER ||--o{ CUSTOMER_SOURCE_IDENTITY : "được nhận diện bởi"
    ENTERPRISE_CUSTOMER ||--o{ LEAD : "có thể tạo"
    CAMPAIGN ||--o{ MARKETING_TOUCHPOINT : "phát sinh"
    MARKETING_TOUCHPOINT }o--o| LEAD : "đóng góp"
    LEAD ||--o{ BOOKING : "chuyển đổi thành"
    ENTERPRISE_CUSTOMER ||--o{ BOOKING : "đặt"
    BOOKING ||--o{ BOOKING_EVENT : "thay đổi trạng thái"
    BOOKING ||--o{ CHECK_IN_EVENT : "có lần đến"
    BOOKING ||--o{ SERVICE_EXECUTION : "được thực hiện"
    SERVICE_EXECUTION }o--|| SERVICE : "thực hiện"
    SERVICE_EXECUTION ||--o{ EMPLOYEE_ALLOCATION : "được phục vụ bởi"
    ENTERPRISE_CUSTOMER ||--o{ SALES_ORDER : "mua"
    BOOKING }o--o{ SALES_ORDER : "có thể liên kết"
    SALES_ORDER ||--|{ SALE_LINE : "gồm"
    SALE_LINE }o--|| COMMERCIAL_ITEM : "bán"
    COMMERCIAL_ITEM }o--o{ UNDERLYING_ITEM : "quy đổi entitlement"
    SALE_LINE ||--o{ RETURN_LINE : "bị hoàn"
    SALES_ORDER ||--o{ PAYMENT_TRANSACTION : "được thanh toán"
    PAYMENT_TRANSACTION ||--o{ CASH_IN_ALLOCATION : "phân bổ"
    SALE_LINE ||--o{ REVENUE_ALLOCATION : "ghi nhận đóng góp"
    SALE_LINE ||--o{ INVENTORY_MOVEMENT : "tạo xuất kho"
    INVENTORY_LOCATION ||--o{ INVENTORY_MOVEMENT : "nhận/gửi"
    SALE_LINE ||--o{ SERVICE_CARD_ENTITLEMENT : "có thể phát hành"
    SERVICE_CARD_ENTITLEMENT ||--o{ SERVICE_CARD_CONSUMPTION : "được sử dụng"
    ENTERPRISE_CUSTOMER ||--o{ LOYALTY_POINT_TRANSACTION : "tích/tiêu điểm"
    ENTERPRISE_CUSTOMER ||--o{ CUSTOMER_TIER_HISTORY : "có hạng hiệu lực"
```

## 3. Hành trình chuẩn và các quan hệ không được ép 1–1

```mermaid
flowchart LR
    A["Ad touchpoint"] --> B["Lead"]
    B --> C["Booking"]
    C --> D["Check-in"]
    D --> E["Service execution"]
    E --> F["Sale line"]
    F --> G["Payment / cash-in"]
    F --> H["Inventory / entitlement"]
    G --> I["Loyalty / customer value"]
```

Đây là logic tree hành trình, không phải cardinality vật lý. Một lead có thể tạo nhiều booking; booking có thể reschedule/cancel; một booking có nhiều dịch vụ; một order có thể liên quan nhiều booking hoặc không có booking; một payment thanh toán nhiều order và một order nhận nhiều payment; nhiều nhân viên có thể cùng được phân bổ; return xảy ra sau và phải tham chiếu line gốc khi có thể.

## 4. Mốc thời gian bắt buộc tách

| Mốc | Ý nghĩa | Không được thay bằng |
|---|---|---|
| `lead_created_at` | lead xuất hiện ở source | ingestion time |
| `booking_created_at` | tạo booking | appointment time |
| `appointment_start_at` | thời điểm hẹn | check-in time |
| `checked_in_at` | khách thực sự đến | booking date |
| `service_started_at/completed_at` | dịch vụ được thực hiện | order time |
| `ordered_at` | chứng từ/order phát sinh | payment time |
| `paid_at` | payment transaction xảy ra | finance cash-in date nếu khác |
| `cash_in_effective_at` | ngày hiệu lực ghi nhận cash-in | order date |
| `allocated_at` | phân bổ revenue/employee | service time |
| `inventory_effective_at` | movement có hiệu lực kho | record ingestion time |

Tất cả timestamp lưu UTC và giữ `source_timezone`; business date được derive theo timezone/cut-off đã version hóa. Baseline timezone nghiệp vụ chưa được owner xác nhận nên không hard-code trong metric.

## 5. Phân biệt tổ chức và trách nhiệm

Mô hình phải giữ riêng:

- `selling_branch_sk`: nơi/đơn vị ghi nhận bán;
- `service_branch_sk`: nơi thực hiện/chăm sóc;
- `owning_branch_sk`: đơn vị sở hữu khách hàng/entitlement;
- `inventory_location_sk`: nơi giữ hàng;
- `selling_employee_sk`, `service_employee_sk`, `care_employee_sk` hoặc allocation bridge;
- `legal_entity_sk` và `brand_sk` để xử lý internal cross-brand/consignment.

Không dùng một cột `branch_id` hay `employee_id` chung khi business role khác nhau.

## 6. Conceptual decision còn mở

| ID | Câu hỏi | Tạm thiết kế | Điều kiện chốt |
|---|---|---|---|
| CD-01 | Booking ↔ sale authoritative link? | bridge có method/confidence | Source owner + mapping evidence |
| CD-02 | Cash-in khác payment thế nào? | payment fact + allocation fact | Finance định nghĩa posting/effective date |
| CD-03 | Cross-brand/internal revenue? | legal entity + counterparty + transaction type | Finance consolidation policy |
| CD-04 | Consignment ownership/recognition? | movement trước, revenue khi sell/reconcile | Supply Chain/Finance sign-off |
| CD-05 | Voucher/E-code underlying item? | effective-dated mapping bridge | Product/Finance authority |

