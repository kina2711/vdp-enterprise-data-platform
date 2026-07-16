# Danh mục Conformed Dimensions

## 1. Key strategy

- Source business key luôn có namespace: `(source_system_code, source_object_code, source_record_id)`.
- `*_sk` là enterprise surrogate, không lộ phone/email/source ID. Baseline dùng UUID 128-bit deterministic cho entity ổn định; identity master dùng ID được cấp từ resolution ledger để hỗ trợ merge/unmerge.
- Fact source-derived có `event_id` deterministic từ source namespace + source record/version/line. Full hash được giữ trong audit để phát hiện collision.
- Các hàng đặc biệt dùng ID cố định: `UNKNOWN`, `NOT_APPLICABLE`, `NOT_YET_KNOWN`, không dùng null tùy tiện ở foreign key bắt buộc.
- Không dùng sequence cục bộ làm business contract xuyên environment vì replay có thể tạo ID khác.

## 2. Dimension catalog

| Dimension | Grain | Business key/crosswalk | History | Thuộc tính chính | Phân loại |
|---|---|---|---|---|---|
| `dim_date` | một ngày lịch | `calendar_date` | bất biến | ngày/tuần/tháng/quý/fiscal/holiday | Public |
| `dim_time` | một giây hoặc phút chuẩn | `time_key` | bất biến | hour/minute/daypart | Public |
| `dim_customer` | một enterprise customer current view | `enterprise_customer_id` | current + history riêng | status, lifecycle flags, non-PII geography, first/last valid purchase | Confidential |
| `dim_customer_history` | một phiên bản effective của customer | customer + valid interval | SCD2 | governed segment/ownership/consent summary | Confidential |
| `bridge_customer_identity` | một source identity ↔ enterprise customer trong effective interval | source namespace + ID | bitemporal ledger | match method/confidence/status/steward decision | Restricted |
| `dim_product` | một canonical sellable/stock item | enterprise product ID | SCD2 chọn lọc | SKU, type, category, brand, UOM, active | Internal |
| `dim_service` | một service definition | enterprise service ID | SCD2 chọn lọc | service family, duration, delivery type | Internal |
| `bridge_commercial_underlying_item` | một commercial item ↔ underlying item theo hiệu lực | item pair + interval | effective-dated | conversion quantity, mapping type, rule version | Internal |
| `dim_branch` | một branch/location nghiệp vụ | enterprise branch ID | SCD2 chọn lọc | brand, region, branch type, timezone | Internal |
| `dim_inventory_location` | một vị trí kho | enterprise location ID | SCD2 | warehouse/store/bin level, ownership | Internal |
| `dim_legal_entity` | một pháp nhân | legal entity ID | SCD2 | entity, country, consolidation group | Confidential |
| `dim_employee` | một enterprise employee current view | enterprise employee ID | current + history riêng | role group, active status; không đưa payroll PII vào mart | Confidential |
| `dim_employee_history` | một phiên bản employee/assignment | employee + valid interval | SCD2 | job, branch, department, employment status | Confidential |
| `bridge_employee_organization` | employee ↔ org role theo hiệu lực | employee+org+role+interval | effective-dated | allocation eligibility, primary flag | Confidential |
| `dim_organization` | một node cây tổ chức | org ID | SCD2 | business unit, department, parent | Internal |
| `bridge_organization_hierarchy` | ancestor ↔ descendant theo hiệu lực | node pair+depth+interval | SCD2 | depth/path type | Internal |
| `dim_channel` | một acquisition/sales channel chuẩn | channel code | SCD1/versioned taxonomy | platform, paid/owned/partner, online/offline | Internal |
| `dim_campaign` | một campaign chuẩn theo platform/source | source+campaign ID | SCD2 taxonomy | objective, channel, owner, budget currency | Internal |
| `dim_promotion` | một promotion/voucher program | promotion ID | SCD2 | validity, funding party, mechanic | Confidential |
| `dim_loyalty_tier` | một tier definition version | program+tier+version | versioned | threshold, benefits, rank | Internal |
| `dim_payment_method` | một payment method | method code | SCD1 | cash/card/bank/e-wallet, provider | Internal |
| `dim_currency` | một ISO currency | ISO code | SCD1 | decimals, reporting-currency metadata | Public |
| `dim_supplier_partner` | một supplier/partner/counterparty | enterprise party ID | SCD2 | party type, consignment flag, internal flag | Confidential |
| `dim_reason` | một reason chuẩn | reason domain+code | versioned | cancel/return/adjust/churn/exception category | Internal |
| `dim_status` | status chuẩn theo lifecycle | lifecycle+status code | versioned | terminal/success/failure ordering | Internal |
| `dim_data_source` | một source platform/object | source code | SCD1 | authority rank, owner, ingestion type | Internal |

## 3. SCD disposition theo thuộc tính

Không áp một SCD type cho cả bảng. Ví dụ `dim_customer`:

- tên/địa chỉ liên hệ nhạy cảm: PII vault/restricted current, audit riêng theo retention;
- lifecycle/segment/owning branch cần phân tích as-of: SCD2;
- sửa lỗi chính tả không có giá trị quyết định: SCD1;
- first valid purchase: derived từ signed fact, không nhập tay vào dimension;
- loyalty tier: effective-dated history riêng, không overwrite.

## 4. Role-playing dimensions

Một `dim_date` được alias thành booking date, appointment date, check-in date, service date, order date, payment date, cash-in date, allocation date, snapshot date. Tương tự `dim_branch`/`dim_employee` được dùng theo role rõ tên. Semantic layer không cho filter mơ hồ bằng `date` hoặc `branch` chung.

## 5. Mini-dimension và junk dimension

Chỉ tạo khi benchmark/volatility chứng minh cần. Các flag trạng thái ít cardinality có thể gom thành `dim_booking_profile`/junk dimension, nhưng baseline ưu tiên cột rõ nghĩa trong fact hoặc status dimension để giảm abstraction. Demographic nhạy cảm không được gom chỉ vì tiện BI.

## 6. Conformance tests

- source crosswalk không overlap effective interval;
- mỗi source identity active ánh xạ tối đa một enterprise entity, trừ trạng thái review;
- product/branch/employee key không tái sử dụng cho entity khác;
- SCD interval `valid_from < valid_to`, không overlap;
- role key hợp lệ và unknown rate trong SLO;
- hierarchy không cycle;
- PII không xuất hiện ở mart/semantic ngoài allowlist.

