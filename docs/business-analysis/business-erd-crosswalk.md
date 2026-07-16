# ERD nghiệp vụ và đối chiếu mô hình dữ liệu

## Mục đích

Tài liệu này trình bày ngôn ngữ thực thể để Business Owner xác nhận và nối chúng với mô hình dữ liệu Phase 5. Đây không phải ERD vật lý mới và không thay thế DDL. Quan hệ chưa được chủ sở hữu nghiệp vụ xác nhận giữ trạng thái `PROPOSED`.

```mermaid
erDiagram
    CUSTOMER ||--o{ LEAD : "được nhận diện từ"
    CUSTOMER ||--o{ BOOKING : "đặt lịch"
    LEAD o|--o{ BOOKING : "chuyển đổi thành"
    CAMPAIGN o|--o{ LEAD : "tạo ra"
    BRANCH ||--o{ BOOKING : "tiếp nhận"
    EMPLOYEE o|--o{ BOOKING : "được phân công"
    BOOKING ||--o{ SERVICE_SESSION : "được thực hiện qua"
    SERVICE ||--o{ SERVICE_SESSION : "là loại dịch vụ"
    BOOKING o|--o{ SALES_ORDER : "có thể tạo"
    SALES_ORDER ||--|{ ORDER_LINE : "gồm"
    PRODUCT o|--o{ ORDER_LINE : "được bán"
    SERVICE o|--o{ ORDER_LINE : "được bán"
    SALES_ORDER ||--o{ PAYMENT : "được thanh toán bởi"
    SALES_ORDER ||--o{ REFUND : "có thể hoàn tiền"
    CUSTOMER ||--o{ LOYALTY_TRANSACTION : "phát sinh"
    CUSTOMER o|--o{ SUPPORT_TICKET : "gửi yêu cầu"
    PRODUCT ||--o{ INVENTORY_MOVEMENT : "thay đổi tồn"
    BRANCH ||--o{ INVENTORY_MOVEMENT : "xảy ra tại"
```

## Grain bắt buộc phân biệt

| Khái niệm | Grain nghiệp vụ | Không được đồng nhất với |
|---|---|---|
| Lead | Một lead tại một thời điểm tiếp nhận từ một nguồn | Customer đã định danh |
| Booking | Một lần hẹn được tạo | Lần thực hiện dịch vụ hoặc đơn hàng |
| Service session | Một lần thực hiện một dịch vụ trong hành trình booking | Booking tổng hoặc order line |
| Sales order | Một giao dịch bán hàng | Tiền thực thu |
| Payment | Một lần thu tiền gắn với giao dịch | Doanh thu ghi nhận |
| Refund | Một lần hoàn tiền | Payment âm khi chưa có quy tắc xác nhận |
| Inventory movement | Một biến động SKU tại địa điểm và thời điểm | Số dư tồn snapshot |
| Loyalty transaction | Một lần cộng/trừ/hết hạn/điều chỉnh điểm | Số dư điểm hiện tại |

## Đối chiếu Phase 5

| Thực thể | Đối tượng phân tích dự kiến | Loại | Trạng thái | Kiểm soát |
|---|---|---|---|---|
| Customer | `dim_customer` | Dimension SCD2 chọn lọc | PROPOSED | Matching/merge cần Steward duyệt |
| Lead | `fct_lead_event` | Event fact | PROPOSED | Cần contract Pancake/CRM |
| Booking | `fct_booking_event`, `fct_booking_snapshot` | Event + accumulating snapshot | PROPOSED | Không tái tạo bảng daily hệ cũ |
| Service session | `fct_service_session` | Event fact | PROPOSED | Cần xác nhận start/end và performer |
| Sales order/line | `fct_sales_order`, `fct_sales_order_line` | Transaction facts | PROPOSED | Header và line tách grain |
| Payment/refund | `fct_payment`, `fct_refund` | Transaction facts | PROPOSED | Cash-in khác revenue |
| Inventory movement | `fct_inventory_movement` | Event fact | PROPOSED | Balance từ movement + checkpoint |
| Loyalty transaction | `fct_loyalty_transaction` | Ledger fact | PROPOSED | Tier/expiry owner-blocked |
| Support ticket | `fct_support_ticket` | Accumulating snapshot | PROPOSED | SLA calendar cần CSKH xác nhận |
| Campaign | `dim_campaign` | Conformed dimension | PROPOSED | Cần ID mapping đa nền tảng |

## Ràng buộc

- Khóa nghiệp vụ nguồn và surrogate key phân tích phải cùng tồn tại.
- Mọi fact phải khai báo grain bằng một câu không mơ hồ trước khi viết model.
- Quan hệ many-to-many dùng bridge; không ép vào một cột tùy tiện.
- Event time, source update time và ingestion time phải tách biệt.
- PII không nằm trong khóa mart công khai; customer-level access theo vai trò.
- Cardinality/nullability cuối cùng chỉ khóa sau source contract và profiling cấu trúc an toàn.

Chi tiết logic/vật lý nằm tại `docs/data-modeling/`. Nếu xung đột, Phase 5 là nguồn chuẩn kỹ thuật; tài liệu này là nguồn chuẩn nghĩa nghiệp vụ và phải đồng bộ qua decision log.
