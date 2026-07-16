# Sổ đăng ký rủi ro Phase 1 — góc nhìn ưu tiên

Sổ đầy đủ có cấu trúc máy đọc được nằm tại [risk-register.csv](risk-register.csv). Xác suất và tác động là nhận định đánh giá, không phải số đo từ telemetry production.

## 1. Các hành động phải khống chế ngay

| Ưu tiên | Rủi ro | Vì sao không thể trì hoãn | Hành động tối thiểu trước implementation |
|---:|---|---|---|
| P0 | Credential xuất hiện trong source DAG hoặc đường fallback cấu hình | Quyền đọc repository có thể biến thành quyền truy cập source/database/API | Thu hồi và luân chuyển; quét lịch sử; chuyển sang secret/connection được quản lý; audit truy cập |
| P0 | Dữ liệu thật PII/HR/biometric/tài chính chưa có kiểm soát classification/access/retention được chứng minh | Tác động pháp lý và nghiệp vụ cao | Xác định CDE/PII; hạn chế quyền; masking; purpose/retention; audit |
| P0 | Dataset thật có thể vô tình bị dùng cho demo/test | Vi phạm trực tiếp ràng buộc dự án | CI denylist, kiểm tra provenance và synthetic-only runtime contract |
| P1 | Full delete/reload có thể để lộ bảng rỗng hoặc dang dở | Báo cáo và reverse feed có thể sai ngay giữa lần chạy | Transactional swap hoặc idempotent merge; chỉ publish run thành công |
| P1 | Luồng Pancake đang active có dấu hiệu không đầy đủ | Funnel/conversion có thể bị tính thấp nghiêm trọng | Chứng minh pagination/cursor completeness bằng đối soát |

## 2. Rủi ro kiến trúc và phân tích

- Menard monolith tạo blast radius rất rộng giữa nhiều domain.
- Các bảng rolling/full/daily nhân bản trạng thái và có thể bất đồng khi chưa có quy tắc đối soát.
- Thiếu định nghĩa source view ngăn việc tái dựng chính xác OLTP→staging.
- Business calculation vẫn nằm rải rác trong Tableau Prep, Python, Excel và source SQL.
- Identity khách hàng giữa phone, customer code, FaceID, booking và platform identifier chưa được quản trị.
- Refund, cancellation, cash-in, service card, voucher và employee allocation có thể làm thay đổi lớn kết quả KPI.
- Reverse feed vận hành đang được schedule như job phân tích nhưng thiếu delivery ledger và contract rõ ràng.
- Chọn stack rộng trước khi biết volume, freshness, concurrency, RPO/RTO và năng lực vận hành có thể tạo chi phí/toil quá mức.

## 3. Trình tự xử lý

```mermaid
flowchart LR
    A["Khống chế secret và ranh giới dữ liệu thật"] --> B["Khôi phục source authority và mapping còn thiếu"]
    B --> C["Phê duyệt grain, identity, time, refund và delete semantics"]
    C --> D["Thiết lập NFR và service ownership"]
    D --> E["Chọn kiến trúc đích thông qua ADR"]
    E --> F["Xây vertical slice bằng dữ liệu synthetic và các control"]
```

## 4. Quy ước ownership

Owner trong CSV là role hat được đề xuất vì đây hiện là dự án học tập/portfolio do một người chủ trì. Một artifact không tự động được governance chỉ vì cùng một người vừa viết vừa duyệt. Với quy tắc nghiệp vụ quan trọng, cần tách rõ vai trò tác giả, người rà soát, bằng chứng và trạng thái chấp thuận.

