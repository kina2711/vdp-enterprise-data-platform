# Đánh giá hiện trạng nền tảng dữ liệu VDP

**Mã tài liệu:** VDP-P1-CSA-001  
**Phiên bản:** 1.0  
**Ngày lập:** 16/07/2026  
**Trạng thái:** Đã được chủ dự án phê duyệt ngày 16/07/2026  
**Phạm vi:** Chỉ thuộc Phase 1  
**Vai trò chủ trì:** Principal Enterprise Data Architect  
**Các góc nhìn rà soát:** Data Engineering, Analytics Engineering, DataOps, Governance, BI, Security, Business Analysis  
**Hành động tiếp theo được phép:** Bắt đầu Phase 1.5; các mapping gap vẫn phải được theo dõi và đóng bằng bằng chứng

## 1. Kết luận điều hành

VDP hiện tại chứa một khối lượng tri thức vận hành có giá trị được mã hóa trong pipeline, bảng, Tableau Prep flow và tài liệu domain, nhưng chưa phải Enterprise Data Platform. Cách mô tả chính xác nhất là **một hệ sinh thái pipeline tổ chức theo brand và từng use case**, được mở rộng dần để đáp ứng nhu cầu báo cáo/vận hành trước mắt.

Hệ thống đã phản ánh được độ phức tạp nghiệp vụ thật: multi-brand sales, booking, thực hiện dịch vụ, customer/loyalty, inventory, finance, HR, FaceID, Pancake, voucher, service card, Vita và reverse feed. Đây là tài sản lớn nhất. Điểm yếu cốt lõi là business truth đang bị phân mảnh giữa source view, SQL/Python trong Airflow, bảng PostgreSQL staging, Excel và công thức Tableau Prep.

Không được mặc định chấp nhận kiến trúc công nghệ dự kiến. Bằng chứng hiện tại chưa đủ để biện minh cho việc đồng thời vận hành Kafka, Spark, Iceberg, Trino, Cube, OpenMetadata, Great Expectations, Prometheus, Grafana, Loki, Superset, Power BI và Airflow. Stack đó có thể thể hiện độ rộng công nghệ, nhưng nếu chưa biết volume/change rate, freshness, availability, concurrency, retention, RPO/RTO, privacy và năng lực vận hành, nó dễ biến thành portfolio hạ tầng hơn là một platform có thể bảo trì.

Thứ tự ưu tiên kiến trúc đúng là:

1. khống chế rủi ro security và dữ liệu thật;
2. khôi phục source authority, source-view mapping, grain, time, identity, delete/refund và change semantics;
3. tách business rule ra khỏi công cụ, chuẩn hóa và đối soát;
4. xác định NFR và service ownership;
5. sau đó mới chọn kiến trúc tối thiểu hợp lý thông qua ADR và vertical slice dùng dữ liệu synthetic.

### Đề xuất kết quả cổng Phase 1

**ĐẠT.** Chủ dự án đã phê duyệt ngày 16/07/2026. Độ bao phủ gồm 38/38 DAG, 83/83 DDL, 7/7 Tableau flow cùng các register về nguồn, load pattern, risk, disposition và mapping gap. Các sự thật chưa thể chứng minh từ artifact được cung cấp tiếp tục mang trạng thái chưa biết; phê duyệt cổng không nâng mức tin cậy của chúng.

## 2. Câu hỏi đánh giá và ranh giới

### 2.1 Những câu hỏi Phase 1 đã trả lời

- Hiện có những thành phần và luồng dữ liệu logic nào?
- Mỗi DAG, bảng và Tableau flow đang thực hiện trách nhiệm gì?
- Business rule và state transition trọng yếu đang nằm ở đâu?
- Pattern nào gây rủi ro correctness, scalability, operability, security hoặc governance?
- Artifact nào nên giữ, viết lại, tách, hợp nhất, thay thế hoặc loại bỏ?
- Nội dung nào là observed, inferred, assumed, unknown hoặc recommended?
- Điều gì phải được làm rõ trước khi chọn kiến trúc đích?

### 2.2 Những nội dung cố ý chưa kết luận trong Phase 1

- Kiến trúc đích cuối cùng và lựa chọn sản phẩm.
- Source-to-target mapping cuối cùng khi thiếu định nghĩa OLTP view.
- KPI definition cuối cùng hoặc business rule đã được stakeholder phê duyệt.
- Sizing capacity/cost production khi chưa có NFR và số liệu workload.
- Runtime validation bằng dữ liệu thật.
- Dashboard redesign, dbt implementation, CDC deployment hoặc synthetic generator implementation.

### 2.3 Ranh giới dữ liệu và secret

Dataset được cung cấp là dữ liệu thật, chỉ dùng tham chiếu. Đánh giá này dựa trên catalog cấu trúc đã làm sạch và việc đọc trực tiếp source code/metadata. Không sao chép giá trị dòng, không import, không tạo fixture từ dữ liệu thật và không mở embedded data của Tableau. Giá trị credential tìm thấy trong legacy source không được ghi lại; chỉ riêng sự tồn tại đã đủ để phân loại là exposed và yêu cầu luân chuyển.

## 3. Mô hình bằng chứng

| Thuật ngữ | Ý nghĩa trong assessment |
|---|---|
| **Đã quan sát / đã xác nhận** | Xuất hiện trực tiếp trong file, catalog khớp hash, static SQL, DDL, schedule hoặc Tableau metadata |
| **Suy luận** | Cách hiểu có cơ sở mạnh từ tên, join, formula và domain document nhưng chưa được owner phê duyệt |
| **Giả định** | Tiền đề tạm thời cần để đi tiếp; phải có owner và hành động kiểm chứng |
| **Chưa biết** | Không thể xác lập từ bằng chứng hiện có |
| **Khuyến nghị** | Hướng đích theo đánh giá kiến trúc; không phải fact hiện tại hoặc quyết định đã duyệt |

Fingerprint workspace là `MATCH` tại thời điểm đánh giá. Số lượng artifact khớp baseline của project skill. Static extraction vẫn có giới hạn với dynamic SQL, target sinh lúc runtime, source view không được cung cấp và dependency chỉ tồn tại trên production.

## 4. Tổng hợp độ bao phủ

| Nhóm bằng chứng | Độ bao phủ | Quan sát chính |
|---|---:|---|
| Airflow DAG | 38/38 | Orchestration đang trộn ingestion, transformation, mart build, destructive refresh, API/file và reverse ETL |
| PostgreSQL staging DDL | 83/83 | Mọi staging extract đều có DDL khớp tên; constraint, type và indexing nhìn chung yếu |
| OLTP structural profile | 887 file | Estate vận hành rộng, không đồng nhất, có nhiều artifact legacy/temp/import/log |
| Staging structural profile | 83 file | Hữu ích làm bằng chứng cấu trúc nhưng không chứng minh production cardinality/key |
| Tableau Prep package | 7/7 | Parse được 1.193 node; nhiều analytical rule quan trọng vẫn nằm downstream |
| Quan hệ ứng viên | 166 | Chỉ là giả thuyết cần xác nhận, không phải FK đã chứng minh |
| Prompt/domain document | 13 tài liệu được catalog | Có business intent hữu ích nhưng definition và ownership chưa đầy đủ |

Chi tiết nằm trong [evidence-coverage.md](evidence-coverage.md).

## 5. Mô hình vận hành nghiệp vụ được tái dựng

Hành trình chính được suy luận từ domain document và code:

```mermaid
flowchart LR
    A["Campaign / lead"] --> B["Booking"]
    B --> C["Check-in / FaceID"]
    C --> D["Thực hiện dịch vụ"]
    D --> E["Sale order / line"]
    E --> F["Payment / revenue / cash-in"]
    F --> G["Phân bổ nhân viên / lương dịch vụ"]
    E --> H["Lịch sử khách hàng / grade / loyalty"]
    E --> I["Stock / COGS / margin"]
    H --> J["Repeat / retention / churn"]
```

Các khái niệm đã quan sát gồm brand/system, shop/channel, employee, customer, customer grade, booking, service, product, E-code/underlying item, order, line, payment/cash-in, refund, service card, voucher, inventory transaction, campaign, FaceID, HR record và hành vi partner/consignment.

Tài liệu domain cũng cho thấy các quy tắc ảnh hưởng trực tiếp đến analytics:

- cash-in và booked revenue không mặc nhiên là cùng một khái niệm;
- refund có thể làm sai phép tính first purchase đơn giản;
- E-code là cấu trúc dịch vụ/sản phẩm có underlying item;
- consignment và internal cross-sell có thể cần loại trừ hoặc attribution riêng;
- service card và voucher có lifecycle và trạng thái reconciliation;
- employee revenue/wage allocation không đồng nhất với order ownership;
- online lead/booking có thể tạo indirect revenue;
- loyalty/customer grade phụ thuộc thời gian;
- Labhair renewal có date rule và eligibility riêng.

Đây là quan sát domain, chưa phải enterprise definition đã phê duyệt.

## 6. Kiến trúc hiện tại

### 6.1 Góc nhìn logic

```mermaid
flowchart TB
    subgraph Sources["Nguồn"]
      S1["Menard / F3 DB"]
      S2["Chando Odoo / POS / ERP"]
      S3["Vita / VMT / HRM"]
      S4["Pancake API"]
      S5["FTP / Excel"]
      S6["FaceID"]
    end
    subgraph Airflow
      A1["Extract"]
      A2["Join / transform"]
      A3["Refresh / mart"]
      A4["Reverse feed"]
    end
    subgraph PostgreSQL
      P1["staging — trộn nhiều layer"]
      P2["dwh / serving"]
    end
    subgraph Analytics
      T1["Tableau Prep"]
      T2["Extract / dashboard"]
    end
    Sources --> A1 --> P1
    P1 --> A2 --> P1
    P1 --> A3 --> P2
    P1 --> T1
    P2 --> T1 --> T2
    P1 --> A4
    P2 --> A4
```

### 6.2 Đặc trưng kiến trúc

Kiến trúc hiện tại là tích hợp batch/near-batch xoay quanh PostgreSQL. Airflow chứa business logic thay vì chỉ làm orchestration. Tên staging gồm `full`, `daily`, `7days`, `history`, `raw`, `pivot`, `before_join` và `dwh`, cho thấy bảng vật lý đang thay thế cho data contract và model layer rõ ràng.

Chưa quan sát thấy immutable raw change log, source-offset ledger, schema registry/contract enforcement, canonical event model, run-control model chuẩn hóa, governed semantic layer hoặc reconciliation framework end-to-end. Đây là gap; chúng không tự động đồng nghĩa phải dùng Kafka, Iceberg hay một catalog product cụ thể.

## 7. Đánh giá source system

[source-system-register.yaml](source-system-register.yaml) mô tả 12 nhóm nguồn logic. Source authority hiện chưa đầy đủ: tên hệ thống và kết nối vật lý tồn tại, nhưng business ownership, authoritative entity, update/delete behavior, freshness, retention và quyền truy cập theo contract chưa được lập tài liệu nhất quán.

| Nhóm nguồn | Vai trò quan sát được | Vấn đề chính |
|---|---|---|
| Menard/F3 operational DB | Sales, booking, service, customer, card, voucher, revenue, stock | Surface extract monolith lớn; thiếu source-view definition và change semantics |
| Chando Odoo/POS/ECS | Order, return, line, partner, product, stock | Pipeline rolling/full trùng lặp; OFFSET và full refresh |
| Pancake | Lead/CRM/funnel enrichment | Luồng active có dấu hiệu chỉ lấy trang đầu; completeness và secret |
| FaceID | Check-in và identity linkage | Nhạy cảm/biometric; matching dựa trên heuristic |
| VMT/Vita/HRM/Odoo HR | Employee và operational target | PII, cross-system identity, destructive refresh, reverse-feed coupling |
| FTP/Excel | Mapping/master quan trọng | Latest-file replacement; thiếu version/effective-date contract |
| Marketing platform | Campaign performance tương lai | Chưa có access và grain; attribution chưa định nghĩa |
| ERP cost/finance | COGS, operating cost, margin | Chưa rõ cost authority/allocation và posting/reconciliation |

## 8. Đánh giá Airflow và Data Engineering

### 8.1 Phát hiện trên toàn estate

| Pattern | Số file | Hệ quả |
|---|---:|---|
| Phụ thuộc file config/secret | 38 | Coupling khi deploy và vòng đời secret/config yếu |
| Dùng wall-clock | 17 | Rerun/backfill có thể cho dữ liệu khác |
| Destructive full refresh | 16 | Bảng rỗng/dang dở, tải source/target cao, khó scale |
| Hard-coded credential fallback | 8 | Rủi ro security nghiêm trọng |
| `SELECT *` | 7 | Rủi ro schema drift và positional insert |
| Positional insert | 6 | Coupling với thứ tự cột và lệch dữ liệu âm thầm |
| Gọi external API | 4 | Cần rate-limit, cursor, retry và completeness control |
| OFFSET pagination | 3 | Chậm theo lịch sử và không nhất quán khi source đang ghi |
| Hard-coded IP | 1 | Coupling môi trường và vấn đề security |

Đây là chỉ báo tĩnh, không phải số lượng incident runtime.

### 8.2 Trộn trách nhiệm

Airflow hiện thực hiện source extraction/pagination, SQL join/filter, Python business transformation, target delete/truncate/insert, history maintenance, dimension/mart construction, FIFO inventory, presentation pivot, API/FTP ingestion, operational reverse feed và direct alert. Một thay đổi scheduler task vì thế có thể đồng thời thay đổi extraction, business semantics, cách publish và trạng thái vận hành downstream.

### 8.3 Load semantics trọng yếu

- Chando order/return tải lại toàn bộ lịch sử mỗi 20 phút bằng OFFSET.
- Full-history và rolling seven-day sales trùng logic và trạng thái vật lý.
- Menard booking dựa trên điều kiện current-time; update/cancel cũ có thể bị bỏ sót.
- Service-card quét lại horizon dài và lọc remaining quantity, làm mất ngữ cảnh lifecycle.
- Revenue/cash quét lại kỳ gần đây nhưng chưa có late-arrival/closed-period contract.
- Một số flow gọi là “history” thực chất là periodic overwrite, không phải change capture.
- Reverse feed thay thế trạng thái downstream mà chưa thấy outbox/delivery ledger.

Chi tiết từng file tại [dag-disposition.csv](dag-disposition.csv) và [load-semantics-matrix.csv](load-semantics-matrix.csv).

### 8.4 Nguyên tắc disposition

- **Tách** monolith theo source contract/data product/failure boundary.
- **Hợp nhất** rolling/full duplicate thành canonical incremental fact và snapshot/aggregate rõ ràng khi thực sự cần.
- **Viết lại** ingestion theo data interval xác định, key, watermark/offset, delete handling và idempotent publication.
- **Thay thế** pivot vật lý hoặc transformation chỉ nằm ở Tableau bằng governed model/semantic definition nếu dùng lại.
- **Loại bỏ** pass-through hoặc legacy daily chỉ sau khi chứng minh consumer và parity.
- **Giữ lại** business intent đã kiểm chứng, không giữ accidental implementation shape.

## 9. Đánh giá PostgreSQL DDL và staging

### 9.1 Kết quả cấu trúc

| Phát hiện | Kết quả | Diễn giải |
|---|---:|---|
| File DDL | 83 | Đã bao phủ toàn bộ inventory |
| Staging extract có DDL khớp tên | 83/83 | Độ bao phủ artifact theo tên tốt |
| DDL không có PK/table constraint được parser quan sát | 79/83 | Grain và uniqueness phần lớn không được cưỡng chế |
| DDL có chỉ báo dữ liệu nhạy cảm | 54/83 | Governance/access control là yêu cầu trọng yếu |
| DDL không có index quan sát được | 67/83 | Incremental merge và BI query có thể suy giảm |
| Mismatch cột giữa DDL và staging | 5 | Đã có schema-contract drift |

Bốn file có constraint được parser quan sát là `facial_checking_data.sql`, `n_api_faceid.sql`, `n_menard_service_booking_7days_di_v_to_dwh.sql` và `n_menard_service_booking_di_v_to_dwh.sql`. Điều này chỉ chứng minh có cú pháp constraint, không chứng minh key đúng về nghiệp vụ.

### 9.2 Điểm yếu contract

- generic/oversized text và numeric type làm giảm validation/compression;
- tên bảng mã hóa refresh pattern thay vì business semantics ổn định;
- phần lớn thiếu PK/FK/unique/check constraint;
- indexing không nhất quán;
- ownership, grant, masking, retention và audit chưa tạo thành policy thống nhất;
- daily/full/7days/raw/pivot/before-join/workspace cùng tồn tại trong `staging`;
- sample uniqueness từ top-100 không thể chứng minh key production.

### 9.3 Column drift đã quan sát

Năm mismatch staging–DDL cần được giải quyết rõ ràng:

1. `staging_excel_dinhbien_kvp_top100.csv` — header tiếng Việt bị phân mảnh/không khớp;
2. `staging_facial_checking_data_top100.csv` — extract dư cột `checking`;
3. `staging_n_api_faceid_top100.csv` — extract dư cột `checking`;
4. `staging_n_menard_service_booking_7days_di_v_to_dwh_top100.csv` — extract dư `check_in_at`;
5. `staging_n_menard_service_booking_di_v_to_dwh_top100.csv` — extract dư `check_in_at`.

Đây là lỗi schema contract, không phải quyền sửa dữ liệu thật được cung cấp.

### 9.4 Quan điểm redesign bảng daily

Không mang bảng daily/7-day/full sang kiến trúc mới theo mặc định. Mục đích legacy thường là giảm tải, tạo correction window, tiện cho report hoặc workaround khi thiếu CDC/history. Mỗi bảng phải được ánh xạ sang một trong các dạng:

- canonical event/change history;
- incremental current-state table;
- SCD dimension;
- periodic snapshot fact với business grain rõ ràng;
- derived aggregate/materialization;
- workspace/presentation artifact bị loại bỏ.

Khuyến nghị từng bảng nằm tại [ddl-table-disposition.csv](ddl-table-disposition.csv).

## 10. Đánh giá cấu trúc dataset

Dataset thật chỉ được sử dụng thông qua structural profile đã làm sạch:

| Khu vực | File | Dòng được profile | Column profile | File ragged | Encoding quan sát được |
|---|---:|---:|---:|---:|---|
| OLTP | 887 | 38.447 | 13.610 | 0 | UTF-8-SIG trong catalog |
| Staging | 83 | 7.806 | 1.489 | 0 | UTF-8-SIG trong catalog |

OLTP inventory có nhiều pattern legacy/workspace: temp, import, log, materialized-view-like, backup, test và daily. Vì vậy tái sử dụng nguyên trạng sẽ tái tạo lịch sử ngẫu nhiên của source thay vì xây synthetic OLTP sạch.

Profile hỗ trợ giả thuyết về column/type/nullability/relationship, nhưng không chứng minh volume/velocity production, PK/FK ổn định, full distribution, late arrival/deletion, source authority, legal basis/retention hoặc business correctness. Synthetic generator sau này phải dựa trên schema và scenario, không clone dòng thật hay mô phỏng lại dữ liệu định danh.

## 11. Đánh giá Tableau Prep, BI và Analytics

### 11.1 Độ bao phủ

Bảy flow có tổng cộng 1.193 node đã parse. `Backup_DWH.tfl` lớn nhất với 337 node, 33 input, 30 output và 218 transformation. `Emp Revenue, LuongDV, FaceID.tflx` cùng `Daily Sale and Customer.tflx` chứa business rule giá trị cao; `Union_stock.tfl` chứa inventory logic/custom SQL. Hai loan flow gần như pass-through.

### 11.2 Nơi tập trung business rule

- first/last purchase và customer lifecycle date;
- birthday, promotion, grade, app/customer flag;
- booking, source, rank và FaceID join;
- employee revenue, cash allocation, renewal và service wage;
- fixed-level expression, date difference và current-date calculation;
- stock aging, cost/value, E-code mapping và stock filter;
- percentage, ratio và date heuristic hard-coded nhưng chưa đủ tài liệu giải thích.

Hai embedded Excel asset cố ý không được mở vì data boundary chỉ cho phép xem metadata.

### 11.3 Rủi ro analytical correctness

- First purchase đơn giản có thể sai sau refund/cancellation.
- `TODAY()`/`CURRENT_DATE` làm historical rerun không tái lập được.
- Metric logic nằm ở Tableau, DAG SQL, Python và Excel có thể drift.
- Division/percentage rule chưa giải thích cần bằng chứng business owner.
- Classification branch/product/channel hard-coded thiếu effective-date model.
- Dashboard hiển thị số không tự động giải thích root cause hoặc hành động đề xuất.

### 11.4 Nguyên tắc di chuyển logic

| Loại quy tắc | Vị trí ưu tiên |
|---|---|
| Source normalization, parsing, deduplication | Standardized transformation model |
| Business entity/fact logic tái sử dụng | Warehouse/lakehouse model có version |
| KPI và dimensional decomposition được governance | Semantic/metrics layer |
| Calculation chỉ phục vụ visual/format/interaction | BI tool |
| Operational writeback đặc thù source | Reverse-ETL service/contract rõ ràng |

Superset và Power BI là lựa chọn consumption, không phải hai định nghĩa sự thật cạnh tranh. Nếu sau này hỗ trợ cả hai, metric parity test phải chứng minh giống nhau về filter, time, currency, refund, identity và aggregation semantics.

Register chi tiết nằm tại [tableau-rule-migration-register.csv](tableau-rule-migration-register.csv).

## 12. Đánh giá Governance, Security và Privacy

### 12.1 Điểm mạnh hiện có

- Domain knowledge đã ghi lại nhiều exception vận hành quan trọng.
- DDL và extract tạo nền cho data dictionary và contract recovery.
- File hash và catalog hỗ trợ truy vết bằng chứng.
- Chủ dự án đã quy định rõ cấm tái sử dụng dữ liệu thật và yêu cầu synthetic data.

### 12.2 Khoảng trống trọng yếu

- chưa có data owner/steward matrix được chứng minh cho entity/metric quan trọng;
- chưa có classification chung cho customer, employee, phone, financial, HR và biometric attributes;
- chưa chứng minh least privilege, masking, retention và audit;
- credential nằm trong source/config fallback;
- chưa có data-contract lifecycle có version;
- chưa có business glossary và rule approval workflow có thẩm quyền;
- static lineage còn thiếu và source-view logic vắng mặt;
- chưa có governed identity-resolution policy;
- chưa có hành vi truyền deletion/data-subject request được tài liệu hóa.

Security là foundational gate, không phải phần monitoring bổ sung về sau.

## 13. Đánh giá Data Quality và Testing

Chưa có bằng chứng cho thấy test pyramid nhất quán xuyên ingestion, transformation, business metric và delivery. Nền tảng production-ready cần phân biệt:

- source contract/schema test;
- uniqueness, referential integrity, accepted value và temporal test;
- completeness và control-total reconciliation;
- initial snapshot/CDC insert-update-delete-replay test;
- late arrival, duplicate, cancellation, refund và backfill test;
- metric parity test so với legacy behavior đã được duyệt;
- API pagination và file completeness check;
- reverse-delivery idempotency/reconciliation;
- recovery/restore và failure-injection evidence.

Great Expectations, Soda, dbt test hay custom check là quyết định ADR ở phase sau. Control objective tồn tại độc lập với product.

## 14. Đánh giá DataOps và khả năng vận hành

### 14.1 Điểm yếu quan sát được

- file-based config và secret coupling trên toàn bộ DAG;
- direct alert nhưng chưa có SLO/runbook/ownership model;
- destructive publication chưa có atomic swap hoặc run ledger;
- chưa chứng minh environment promotion/config contract chuẩn;
- chưa có end-to-end freshness/completeness telemetry;
- chưa có backup/restore hoặc DR acceptance evidence;
- source query/target gắn với tên/IP triển khai cụ thể;
- Airflow task success không đồng nghĩa business data success.

### 14.2 Hệ quả production

DAG màu xanh vẫn có thể publish dữ liệu thiếu, bỏ sót update cũ, bất đồng với bảng rolling/full khác hoặc tính KPI khác Tableau. Observability phải bao phủ data outcome, không chỉ job status và infrastructure.

Signal cần có sau này: watermark lag, source/target count và control total, duplicate/delete handling, quarantine volume, schema drift, model freshness, metric parity, delivery acknowledgement, cost/capacity và SLO burn.

## 15. Scalability, Performance và Cost

### 15.1 Bottleneck hiện tại

- full-history reload ở tần suất dưới một giờ;
- OFFSET pagination trên dataset tăng trưởng và còn thay đổi;
- quét lại nhiều năm hoặc kỳ trước lặp đi lặp lại;
- full/rolling transformation trùng nhau;
- generic/wide type và index yếu;
- Python dataframe transformation cho business logic tái sử dụng;
- Tableau Prep làm join lớn và reusable calculation;
- một monolithic DAG điều phối nhiều domain.

### 15.2 Kết luận về scale

Thiết kế không scale tuyến tính khi dữ liệu tiến tới hàng trăm triệu bản ghi. Source load, transfer volume, target write amplification, lock/publication duration và duplicated compute tăng theo toàn bộ lịch sử giữ lại, thay vì theo lượng thay đổi hằng ngày.

### 15.3 Kết luận về cost

Cost hiện tại bị ẩn trong engineering toil, tải source/database, compute lặp và công sức incident/reconciliation. Full lakehouse/event stack có thể giảm một số bottleneck nhưng tăng yêu cầu phần cứng local, memory, integration, upgrade, security và on-call. Không thể so sánh cost hợp lệ trước khi có workload và SLO.

## 16. Maintainability và Modularity

Tài sản có thể tái sử dụng:

- tri thức extraction/transformation theo domain;
- ví dụ cụ thể về operational output;
- schedule và refresh expectation hiện tại làm manh mối discovery;
- DDL/table inventory và Tableau rule inventory;
- ví dụ thật về cross-system join và exception logic.

Vấn đề maintainability:

- code Chando sales bị trùng;
- Menard DAG rất lớn và đa domain;
- HR pipeline có duplicate function definition;
- API sync cũ bị comment trong khi active path không đầy đủ;
- business date/threshold nằm hard-coded trong code/formula;
- transformation không tách khỏi orchestration;
- naming phản ánh cơ chế refresh/source thay vì canonical semantics;
- test, contract và ownership không được đặt cạnh logic.

Kiến trúc đích phải giữ business intent đã kiểm chứng nhưng loại bỏ accidental coupling.

## 17. Đánh giá mức sẵn sàng production

Đây là đánh giá định tính dựa trên bằng chứng, không phải vendor score.

| Năng lực | Mức hiện tại | Lý do |
|---|---|---|
| Business/domain coverage | Đang hình thành đến khá | Use case rộng và tài liệu có giá trị, nhưng rule approval chưa đủ |
| Ingestion correctness | Đang hình thành | Nhiều cơ chế chạy được nhưng completeness/change/delete/replay control không nhất quán |
| Data modeling | Khởi đầu | Physical staging chi phối; grain, key, history và conformed identity hầu hết chưa cưỡng chế |
| Analytics engineering | Đang hình thành | Calculation phong phú nhưng phân mảnh và thiếu test |
| Orchestration | Đang hình thành | Schedule/retry hữu ích nhưng trộn trách nhiệm và dùng wall-clock |
| Data quality/testing | Khởi đầu | Chưa có systematic automated control framework được chứng minh |
| Governance/metadata | Khởi đầu | Có inventory; ownership, classification, contract, lineage, retention chưa đủ |
| Security | Chưa đạt cổng production | Credential exposure và sensitive-data control phải xử lý ngay |
| Observability/SRE | Khởi đầu | Có job alert; thiếu business-data SLO, runbook và restore evidence |
| BI/decision support | Đang hình thành | Có operational output; chưa có semantic/root-cause/action framework được governance |
| Reproducibility | Khởi đầu | Current-date/full-refresh/file dependency ngăn deterministic replay |

Kết luận tổng thể: **chưa production-ready theo tiêu chuẩn enterprise được yêu cầu**, nhưng là điểm xuất phát rất tốt cho reverse engineering và modernization.

## 18. Điểm mạnh cần bảo tồn

1. Độ rộng domain sâu trên các quy trình vận hành và phân tích.
2. Pipeline cụ thể thể hiện integration complexity thật, không phải demo trừu tượng.
3. DDL và structural dataset hỗ trợ khôi phục schema/relationship.
4. Tableau flow chứa tri thức calculation từ business user.
5. Window/schedule hiện tại hé lộ freshness expectation.
6. Yêu cầu synthetic-only rõ ràng, phù hợp để xây portfolio an toàn.
7. Mục tiêu analytics rõ: operational, diagnostic, decision support, customer/loyalty, campaign-to-margin, finance, booking và inventory.

## 19. Điểm yếu và năng lực còn thiếu

### 19.1 Correctness

- source-view SQL và source-to-target mapping chưa đầy đủ;
- authoritative grain, key, event time, delete, refund và correction policy bị thiếu;
- pagination/window logic có thể bỏ sót hoặc nhân đôi âm thầm;
- các đại diện daily/full/rolling thiếu reconciliation.

### 19.2 Architecture

- chưa tách ingestion, storage, transformation, semantic, BI và reverse delivery;
- chưa có immutable/replay boundary rõ;
- staging bị overload;
- ý tưởng ban đầu chọn platform trước khi đo NFR.

### 19.3 Governance và Analytics

- thiếu governed identity, glossary, metric catalog, contract ownership và sensitivity policy;
- Tableau/Excel rule chưa được version/test tập trung;
- root-cause và recommended-action mới là objective, chưa là capability hiện có.

### 19.4 Operations

- chưa chứng minh CI/CD, test, backup/DR, secret và observability operating model;
- thiếu service ownership, SLO, runbook và error-budget evidence;
- monolith/destructive refresh làm tăng blast radius.

## 20. Phản biện kiến trúc dự kiến ban đầu

Luồng MySQL binlog → Debezium → Kafka → raw landing → MinIO/Iceberg Bronze → Airflow/Spark → Iceberg Silver → dbt Gold → Cube → Trino → Superset/Power BI có những ưu điểm hợp lệ: CDC có replay, tách storage/compute, open table, SQL scale-out, semantic reuse và độ rộng portfolio.

Phase 1 chưa phê duyệt vì:

- chưa chứng minh mọi hệ vận hành đều là MySQL và có binlog phù hợp;
- event volume/change rate/freshness chưa biết;
- Kafka Connect, Schema Registry, Spark, Iceberg catalog, Trino, Cube, hai BI tool, metadata, DQ và observability tạo rất nhiều stateful service;
- một người làm 15–20 giờ/tuần có thể tốn phần lớn thời gian bảo trì infrastructure thay vì kiểm chứng business correctness;
- dbt trên Iceberg cần adapter/engine execution model được support rõ ràng;
- Docker Compose phù hợp local development nhưng không tự động là production deployment model;
- ownership của semantic layer giữa Cube, Superset, Power BI và dbt metrics phải duy nhất và có parity test;
- CDC không giải quyết được source semantics, identity, refund logic hoặc KPI governance còn thiếu.

Phase 2/3 phải so sánh tối thiểu:

1. modular ELT xoay quanh PostgreSQL cho vertical slice đầu tiên;
2. selective CDC/event streaming kết hợp analytical store đơn giản hơn;
3. open lakehouse cho workload thực sự cần;
4. hybrid architecture, chỉ dùng CDC cho high-change source và batch/API/file cho phần còn lại.

Không chấm điểm phương án trước khi Phase 1.5/2 hoàn tất NFR và capacity input.

## 21. Hành động ưu tiên sau khi Phase 1 được duyệt

| Thứ tự | Hành động | Lý do |
|---:|---|---|
| 1 | Thu hồi/luân chuyển credential bị lộ và cưỡng chế real-data boundary | Khống chế ngay rủi ro |
| 2 | Thu thập/tái dựng source-view SQL và dynamic target definition | Đang chặn lineage/mapping trung thực |
| 3 | Kiểm chứng một vertical journey: booking → check-in → service → sale → payment/cash-in → allocation | Thiết lập sự thật end-to-end |
| 4 | Duyệt grain, timestamp, cancellation/refund/delete, late arrival và identity rule | Tiền đề cho model/CDC |
| 5 | Định nghĩa NFR và operating capacity | Tiền đề cho technology decision |
| 6 | Externalize và test Tableau/Excel metric trọng yếu | Ngăn metric drift |
| 7 | Xây synthetic source contract và scenario generator | Cho phép runtime validation an toàn |
| 8 | Chọn minimum architecture thông qua ADR/POC | Tránh overbuild theo công nghệ |

Đây là khuyến nghị cho phase tiếp theo, chưa được thực thi trong Phase 1.

## 22. Quyết định mở và evidence gap

Danh sách đầy đủ tại [mapping-gap-register.csv](mapping-gap-register.csv). Các gap ảnh hưởng lớn nhất:

- định nghĩa OLTP view được DAG hiện tại sử dụng;
- source authority và grain cho booking, sale, payment/cash-in, customer, product/service, employee, stock, service card và voucher;
- policy event-time/processing-time/business-date/timezone;
- cancellation, return, refund, deletion và closed-period correction;
- identity resolution khách hàng/nhân viên giữa các hệ;
- cơ sở của ratio, percentage, fixed-level và current-date rule trong Tableau;
- marketing attribution và lead→booking linkage;
- COGS/operating-cost allocation để tính net margin;
- source volume/change rate, retention, freshness, availability, concurrency và RPO/RTO;
- consumer của daily/full/7-day/pivot/pass-through legacy table.

## 23. Definition of Done Phase 1

| Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|
| Fingerprint workspace còn hiệu lực | ĐẠT | Skill fingerprint trả về `MATCH` |
| Mọi artifact được cung cấp có trong catalog | ĐẠT | 1.111 artifact được lập chỉ mục |
| 38 DAG được disposition | ĐẠT | `dag-disposition.csv` |
| 83 DDL được disposition | ĐẠT | `ddl-table-disposition.csv` |
| 7 Tableau flow được disposition | ĐẠT | `tableau-rule-migration-register.csv` |
| Artifact trọng yếu được đọc sâu | ĐẠT | `critical-artifact-assessment.md` |
| Load behavior và failure risk được ghi nhận | ĐẠT | `load-semantics-matrix.csv`, assessment này |
| Mapping chưa biết không bị biến thành sự thật đã xác nhận | ĐẠT | `mapping-gap-register.csv`, từ vựng bằng chứng |
| Không sao chép real row/embedded Tableau data | ĐẠT theo kiểm tra deliverable | Cam kết data safety và repository scan |
| Rủi ro nghiêm trọng được ưu tiên | ĐẠT | `risk-register.csv` và `.md` |
| Stakeholder xác nhận cách hiểu nghiệp vụ | ĐANG CHỜ | Chủ dự án phải rà soát |
| Hoàn tất khống chế security | HÀNH ĐỘNG NGOÀI CÒN MỞ | Không thể chứng minh credential rotation bằng repository analysis |

## 24. Quyết định cần từ chủ dự án

Vui lòng rà soát [phase-1-quality-gate.md](phase-1-quality-gate.md) và chọn một kết quả:

- **PHÊ DUYỆT:** Phase 1 phản ánh đúng hệ thống hiện tại và có thể bắt đầu Phase 1.5.
- **PHÊ DUYỆT CÓ ĐIỀU KIỆN:** Chấp nhận assessment nhưng giao owner/ngày/bằng chứng cho các gap cụ thể.
- **TRẢ LẠI ĐỂ SỬA:** Nêu cách diễn giải sai hoặc artifact còn thiếu; Phase 1 tiếp tục mở.

Chủ dự án đã chọn `PHÊ DUYỆT` ngày 16/07/2026. Phase 1 đóng; Phase 1.5 được phép bắt đầu. Mọi gap chưa có bằng chứng vẫn phải giữ nguyên trạng thái trong register.
