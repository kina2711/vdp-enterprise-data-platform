# Nguyên tắc Data Modeling

## 1. Mô hình phục vụ quyết định, không phục vụ tên bảng cũ

Mỗi asset phải bắt đầu từ câu hỏi nghiệp vụ, grain và owner. Một bảng chỉ được tồn tại nếu có contract và consumer rõ; “vì hệ thống cũ có bảng này” không phải lý do hợp lệ.

## 2. Mười hai invariant bắt buộc

| ID | Invariant | Kiểm soát thiết kế |
|---|---|---|
| DM-01 | Một model chỉ có một grain | Grain ghi ở đầu spec/YAML; uniqueness test bám đúng tổ hợp khóa |
| DM-02 | Event bất biến; correction là event/version mới | Không overwrite lịch sử để làm cho số “đẹp” |
| DM-03 | Measure có additivity và sign convention | Sale dương, return/refund âm; snapshot không cộng qua thời gian |
| DM-04 | Business time tách processing time | `*_at`, `business_date`, `ingested_at`, `processed_at` có nghĩa riêng |
| DM-05 | Source identity tách enterprise identity | Mọi source key được namespace; phone/email chỉ là evidence |
| DM-06 | Raw không đi thẳng mart | Dependency guard: raw → staging → core → marts → semantic |
| DM-07 | Current-state không thay thế history | Current view được derive từ event/SCD, không xóa dấu vết thay đổi |
| DM-08 | Snapshot chỉ cho câu hỏi as-of | Phải khai báo snapshot cadence, semi-additivity và restatement policy |
| DM-09 | Null/unknown có ngữ nghĩa | Unknown, not-applicable, not-yet-known được phân biệt bằng key/status |
| DM-10 | Reconciliation là một phần model | Mỗi published fact có source control, duplicate, balance/sign test |
| DM-11 | PII tối thiểu và tách vùng | Mart dùng enterprise key/thuộc tính đã giảm nhạy cảm; raw PII bị hạn chế |
| DM-12 | Metric không nằm trong dashboard | Formula/unit/grain/time/filter/version nằm ở semantic contract |

## 3. Lựa chọn phương pháp mô hình

### Kimball/conformed star là mặc định cho mart

Phù hợp với operational/diagnostic dashboard vì dễ slice-and-dice, dễ giải thích và tương thích Superset/Power BI. Fact giữ keys + measures; dimension giữ ngữ cảnh mô tả.

### Canonical event + conformed core trước mart

VDP có nhiều hệ thống/brand và nhiều mốc thời gian. Nếu dựng star trực tiếp từ từng source sẽ tái tạo silo. Core vì vậy giữ event/transaction chuẩn hóa và identity crosswalk trước khi publish star.

### Snowflake chỉ dùng có chủ đích

Chỉ normalize hierarchy hoặc quan hệ thay đổi độc lập như organization hierarchy, product-entitlement, customer identity evidence. Không snowflake toàn bộ dimension vì tăng join/toil cho BI.

### Data Vault không phải baseline

Data Vault có lợi khi nguồn rất nhiều, audit/history tuyệt đối và đội ngũ lớn. Với portfolio một người, source contracts chưa ổn định và mục tiêu cần vertical slice dễ hiểu, hub-link-satellite sẽ tăng số model/test/lineage đáng kể. Có thể xem xét lại khi số source/domain tăng mạnh và yêu cầu audit bitemporal trở thành NFR chính thức.

### OBT không phải source of truth

One Big Table chỉ là serving optimization có TTL/version, tạo sau khi benchmark chứng minh BI tool cần. OBT không sở hữu business logic và phải reconcile với canonical mart.

## 4. Loại fact

- **Transaction fact:** một giao dịch/line, ví dụ sale line, payment transaction.
- **Event fact:** một chuyển trạng thái/hành vi bất biến, ví dụ booking event, check-in event.
- **Accumulating snapshot:** một quy trình có các milestone được cập nhật, chỉ dùng cho tốc độ funnel/SLA; event fact vẫn là audit truth.
- **Periodic snapshot:** trạng thái tại một thời điểm đều đặn, ví dụ công nợ cuối ngày, tồn kho cuối ngày.
- **Factless fact:** ghi nhận quan hệ/sự kiện không có amount, ví dụ campaign exposure hoặc employee assignment nếu không có measure.

## 5. Tính cộng được của measure

| Loại | Ví dụ | Quy tắc |
|---|---|---|
| Additive | signed quantity, signed gross amount | Cộng được qua mọi dimension phù hợp |
| Semi-additive | closing balance, on-hand quantity | Cộng qua branch/product nhưng không cộng qua snapshot date |
| Non-additive | conversion rate, margin %, inventory turnover | Tính từ numerator/denominator gốc ở semantic layer; không cộng/trung bình tỷ lệ |
| Allocated | employee revenue credit, operating cost | Luôn kèm allocation method/version và kiểm tra tổng tỷ lệ = 1 theo scope |

## 6. Definition of Ready cho một model

Một model chưa được code nếu thiếu một trong các mục: owner, business question, grain, source authority/status, key, event/business time, update/delete semantics, PII classification, late-data policy, reconciliation rule và consumer. Unknown phải được ghi rõ, không được che bằng SQL heuristic.

