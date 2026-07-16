# Đánh giá đọc sâu các artifact trọng yếu

**Mục đích:** Ghi lại phát hiện ở mức source mà không thể suy luận an toàn chỉ từ số lượng inventory.  
**Trạng thái drift:** Các hash dưới đây khớp file được đánh giá ngày 16/07/2026.  
**An toàn:** Cố ý không ghi giá trị credential và giá trị dữ liệu thật.

## 1. Phương pháp lựa chọn

Artifact được ưu tiên đọc sâu khi đáp ứng ít nhất một tiêu chí:

- blast radius xuyên nhiều domain;
- tần suất cao hoặc tải lại toàn lịch sử;
- nhạy cảm về customer, employee, biometric, finance hoặc identity;
- trọng yếu với lineage booking→service→sale→payment;
- trùng lặp trạng thái rolling/full;
- có rủi ro completeness từ API/file;
- thực hiện operational reverse delivery;
- có số node/rule Tableau lớn;
- tác động tới inventory, revenue, margin, customer hoặc loyalty.

Register vẫn bao phủ đủ 38 DAG, 83 DDL và 7 Tableau flow. Tài liệu này giải thích sâu nhóm có ảnh hưởng lớn nhất.

## 2. Kết quả đọc sâu Airflow

### 2.1 `stg_menard_pipeline.py`

| Trường | Đánh giá |
|---|---|
| Đường dẫn | `VDP_Base/dags/stg_menard_pipeline.py` |
| SHA-256 | `c518e892cd090f9761688d6d8c705a7c719d8630d06863d5e445cd345279d5c4` |
| Schedule quan sát được | Phút 10/25/40/55 trong phần lớn các giờ; có retry và timeout DAG một giờ |
| Trách nhiệm đã xác nhận | Điều phối sales, stock, booking, revenue, cash, thu/chi, service card, voucher, stock item/transaction, dimension, grade/CRM và fact-building |
| Nguồn/đích chính | Nhiều object Menard/F3 đi vào PostgreSQL staging hoặc object mang tính DWH; một số target được dựng động |
| Load behavior | Trộn rolling window, quét lịch sử dài, gộp daily→full, backup/pre-join workspace, truncate/delete và insert |
| Mức tin cậy | Đã quan sát đối với code/schedule; suy luận đối với business authority; unknown đối với source-view definition bị thiếu |

Phát hiện:

- Đây là monolith 1.192 dòng, chứa nhiều domain. Một thay đổi ở một khu vực nghiệp vụ dùng chung scheduling, deployment và failure context với nhiều khu vực khác.
- Booking selection dựa trên record được tạo trong cửa sổ hiện tại và loại cancelled record. Booking cũ được update/cancel muộn có thể không xuất hiện trong kết quả refresh.
- Xử lý service card quét horizon lịch sử dài theo từng chunk và chỉ giữ remaining quantity dương. Cách này tốn kém, đồng thời mô hình hóa eligibility hiện tại chứ không phải toàn bộ card lifecycle.
- Revenue/cash rescan các kỳ gần. Đây có thể là correction window hợp lý, nhưng chưa có closed-period/reconciliation contract.
- Wall-clock/current-date làm replay và backfill không deterministic.
- Daily/full/backup/before-join mã hóa trạng thái workflow trong tên bảng persistent.
- Đã quan sát thấy credential fallback. Không ghi giá trị; bắt buộc luân chuyển.
- Có direct alert nhưng chưa thấy SLO, error budget, runbook hoặc assertion về business-data completeness.

Hướng xử lý: **tách và viết lại** theo source contract/domain boundary. Giữ business rule đã kiểm chứng, nhưng dùng deterministic interval, key/change semantics rõ, atomic publication, reconciliation và backfill độc lập.

### 2.2 Bộ ba Chando order và sales

| Artifact | SHA-256 | Schedule/load | Phát hiện | Hướng xử lý |
|---|---|---|---|---|
| `chando_ingestion_sale_order.py` | `57c2e065b870d12fbacdad3db8ea107a6974663efd2fe78d71b3b802f5e7cd80` | Mỗi 20 phút; xóa hai target order/return; phân trang OFFSET trên toàn lịch sử | Source load và runtime tăng theo lịch sử; source write đồng thời có thể làm lệch page; nguy cơ publish bảng rỗng/dang dở | Viết lại thành order/return event fact incremental bằng keyset hoặc CDC |
| `chando_ingestion_sale_trans_7days.py` | `85da4b01d997ac192fe90cec98f0c24fa0ff2218a166ab08c1451ead23d1f055` | Mỗi giờ; destructive rebuild cửa sổ 7 ngày | Correction window có ích nhưng nhân bản canonical state, dùng wall-clock/OFFSET | Hợp nhất vào signed line fact duy nhất với correction policy rõ |
| `chando_ingestion_sale_trans_full.py` | `bd4a15f6706e7ec754f358ebcc3c6d803b789b62f232f26db5a659a2bce17a3f` | Hằng ngày; tải lại toàn lịch sử tới hôm qua | Gần trùng code 7-day; bảo trì hai nơi và tạo bảng bất đồng | Hợp nhất; full rebuild chỉ là recovery/backfill procedure có kiểm soát |

Hai artifact 7-day/full gần như trùng nhau. Consumer không nên lựa chọn “sự thật đúng” bằng hậu tố tên file. Một fact có thẩm quyền cần grain ổn định, signed return/refund semantics, event/business timestamp và correction history; aggregate phục vụ performance phải được derive từ đó.

### 2.3 `stg_menard_update_his.py`

| Trường | Đánh giá |
|---|---|
| SHA-256 | `1c67d46053bb4b2a3cd322d724a3f11195910259f88d46ff2936105a96e9c781` |
| Schedule | Hằng ngày khoảng 01:15 |
| Hành vi quan sát được | Chọn T-1/current-time rồi overwrite, dùng broad column selection |
| Rủi ro | Mang tên “history” nhưng không chứng minh immutable insert/update/delete hoặc as-of behavior có thể tái lập |
| Hướng xử lý | Thay bằng event/change hoặc SCD/snapshot contract rõ sau khi biết source semantics |

### 2.4 `staging_dim_customer.py`

| Trường | Đánh giá |
|---|---|
| SHA-256 | `e7db95e45c9339dfc0c9f91a09d6efdfef6ede0bfcc3b5adee87f153f3357ce2` |
| Schedule | Hằng ngày khoảng 01:00 |
| Logic | Join customer, grade, branch, employee; có grade rule theo current-date/kỳ trước; truncate và reload |
| Rủi ro | PII, identity mơ hồ, grade không tái lập, thiếu SCD/conflict policy |
| Hướng xử lý | Viết lại thành canonical customer identity và customer/loyalty dimension có effective date |

Không thể tạo Customer 360 chỉ bằng join mọi identifier. Policy sau này phải định nghĩa survivorship, match strength, collision handling, consent/purpose, golden record, merge/split audit và effective date.

### 2.5 Pancake ingestion và transformation

| Artifact | SHA-256 | Phát hiện | Hướng xử lý |
|---|---|---|---|
| `pancake_ingest_crm_api.py` | `17bd1044591c445897cc87a3ffe48154ddb96ff64dfaa478b6292151d2c97a18` | Active code có dấu hiệu chỉ lấy page đầu; cursor/full-sync logic bị comment; có credential material | Viết lại với pagination/cursor được governance, checkpoint, rate limit, completeness reconciliation và managed secret |
| `pancake_data_transform.py` | `5cac38966366ad423ae2ef5f894ec609b058313afca759c30a4328db208232fe` | Đọc API row đã lưu rồi upsert CRM/phone/booking field | Tách raw API envelope khỏi lead/conversation/booking linkage đã chuẩn hóa; governance phone identity |

Đây là rủi ro analytics trọng yếu: job thành công vẫn có thể thiếu lead, làm sai lead→booking conversion, CAC, channel quality và campaign profitability.

### 2.6 Output inventory Chando

| Artifact | SHA-256 | Vai trò | Phát hiện | Hướng xử lý |
|---|---|---|---|---|
| `chando_stock_aging_fifo.py` | `a6b123ca1174e48c203633ec8c9871dcc8a56918dd52b0246aeeeec5f76e91b3` | Tính stock aging FIFO bằng Python | Logic accounting/operations hợp lệ nhưng publish serving table theo destructive refresh | Xây inventory movement fact có test và FIFO snapshot/model tái lập được |
| `chando_stock_shopee_pivot.py` | `f23c8c58a6fac2638e2da12a1961ae0ca3b3eb9793a64b7d0d9873fbb9aa85fd` | Presentation pivot vật lý | Data model bị coupling với một presentation shape | Chuyển pivot lên semantic/BI trừ khi benchmark chứng minh cần materialization |

FIFO cần quy tắc rõ cho opening balance, transfer, return, negative inventory, late transaction, cost adjustment, currency, warehouse/location và as-of date. Không được âm thầm suy luận từ output hiện tại.

### 2.7 Pipeline nhạy cảm và reverse delivery

| Artifact | SHA-256 | Phát hiện đọc sâu | Hướng xử lý |
|---|---|---|---|
| `facial_sales_to_vita.py` | `9ee821b129d4fb3bd11bf84d875a2580eaee6320f3416778ddcc8393075e9c19` | FaceID lookback bốn ngày, match phone/customer/sale, special date rule, replace theo tháng vào dynamic target | Tách identity linkage khỏi delivery; phân loại biometric/PII; match confidence rõ; idempotent reverse-delivery ledger |
| `vmt_hrm_employee_to_dwh.py` | `439bf24cfdbd3bac885ef6699fd62e12779938aa5e2ba487594ea2d9af5c7208` | Join HR Odoo/ERP theo employee code; định nghĩa function trùng; drop/recreate/truncate; nhiều operational target | Canonical effective-dated employee dimension, conflict policy, restricted access; tách delivery contract |
| `stg_excel_ingestion_itemecode.py` | `5cb693d2c85b93881fc69553da9e951f42589e1ae6931eda4a5ca6acea4f2c4a` | Xóa local landing, tải latest FTP Excel, truncate target | File manifest/checksum có version, effective dating, quarantine, approval và replay |
| `vmt_card_trans_for_vita.py` | `d0a4969ce3b4e25594a6ca8be8c28fe9b84ff97fa6c34e3cf68c086d65afa9c7` | Aggregate card/customer history và rebuild downstream state | Mô hình hóa card lifecycle bằng event/snapshot được governance; outbox/delivery acknowledgement |

Các flow này không chỉ là analytics. Chúng tác động operational state và identity nhạy cảm, nên yêu cầu về failure, duplicate, authorization, retention và replay cao hơn dashboard extract.

## 3. Kết quả đọc sâu Tableau Prep

| Flow | SHA-256 | Node | Vai trò xác nhận | Quy tắc/rủi ro chính | Hướng xử lý đề xuất |
|---|---|---:|---|---|---|
| `Backup_DWH.tfl` | `9893aa28a604758182cf972fb95c09108db003274d6beb3752beecbe110a38c7` | 337 | Hub transformation gồm 33 input/30 output | Nhân bản ETL/serving logic downstream; blast radius rất lớn | Tách theo data product; di chuyển reusable logic vào governed model |
| `Daily Sale and Customer.tflx` | `234ab7c2bf7c7bd4fa62513195657ee21292a1d9ac8b2c1947ddb45fa268c914` | 279 | Customer và sales/lifecycle output | First/last purchase, promotion, birthday, service card, app/grade, current-date và fixed-level; refund làm đổi first purchase | Customer/sales mart và metric layer; kiểm chứng từng lifecycle rule |
| `Emp Revenue, LuongDV, FaceID.tflx` | `3c916582e3b4d2c81eb9d4065679cfcd14e2aeeef78a3c616bf22924e2a521f5` | 344 | Employee revenue, service wage, booking, FaceID, cash/renewal | Allocation ratio, divisor chưa giải thích, percentage/date heuristic | Governed allocation fact/KPI; business sign-off và parity test |
| `KPI.tfl` | `c6a5a0d374119732b105c2b46c6563f4115a9b37dec70f6d46c9b582db81de99` | 48 | KPI output | Metric ownership/filter/time semantics chưa tập trung | Semantic metric và BI-tool parity test |
| `Union_stock.tfl` | `de0af996dbad2535e78dae12488c3037ae8f75474c30c7d38814d8616ec9b694` | 175 | Inventory union/aging/value | Custom SQL, ma trận current-date 30 ngày, hard-coded filter và E-code heuristic | Inventory mart/snapshot và governed dimension; visualization ở BI |
| `fast_dmku_loan flow.tfl` | `23f7d496d216854e6785d958ea7fa1696992e1d2ae157c2c27ca488098b33811` | Ít/pass-through | FAST loan delivery | Ít transformation value; chưa biết consumer dependency | Chỉ retire/replace sau khi chứng minh consumer |
| `vmt_loan.tfl` | `8318393fdb6f1e0cf9563bfd4fdbb8b34aad935d4fe49c564e35f0e2b472e233` | Ít/pass-through | VMT loan delivery | Ít transformation value; chưa biết consumer dependency | Chỉ retire/replace sau khi chứng minh consumer |

“Di chuyển” không có nghĩa dịch cơ học mọi formula Tableau sang SQL. Trước hết phải phân loại formula thành source cleaning, entity logic, metric logic, presentation logic hoặc obsolete workaround; sau đó gắn owner, test case, time/filter semantics và parity evidence.

## 4. Kết luận đọc sâu DDL

DDL booking/FaceID trọng yếu có một số constraint rõ, nhưng toàn estate không cưỡng chế các grain được suy luận. Sales/service output thường dùng type quá rộng và index hạn chế. Năm mismatch DDL/extract là contract drift cần sửa trong schema tương lai, không được sửa dataset thật được cung cấp.

Nhóm bảng daily, full, seven-day, backup, raw, pivot và pre-join phải được disposition theo business grain và consumer need. Hậu tố không phải data model.

## 5. Kết luận xuyên artifact

1. Rủi ro lớn nhất không phải thiếu công cụ, mà là thiếu source/change/business semantics được governance.
2. Airflow và Tableau đang chứa business truth phải reverse-engineer trước khi thay thế.
3. Join customer/employee/FaceID tạo privacy và false-match risk, không chỉ là bài toán kỹ thuật.
4. Full/rolling/daily table là triệu chứng của việc thiếu canonical history, correction và snapshot policy.
5. Reverse feed cần transactional delivery control vượt xa job scheduling phân tích.
6. Operational dashboard và campaign/customer analytics phụ thuộc cùng canonical identity, time, funnel, cost và margin semantics.

