# Luồng dữ liệu hiện trạng

**Trạng thái:** Đường cơ sở dựa trên quan sát và suy luận  
**Phạm vi:** Chỉ mô tả artifact VDP hiện có  
**Lưu ý:** Mũi tên chỉ dựa trên tên hoặc SQL tĩnh vẫn là giả thuyết cho tới khi có định nghĩa source object và business owner xác nhận.

## 1. Bối cảnh hệ thống

```mermaid
flowchart LR
    subgraph SRC["Nguồn vận hành và nguồn bên ngoài"]
      M["Cơ sở dữ liệu vận hành Menard / F3"]
      C["Chando Odoo / POS / ERP"]
      V["Hệ thống Vita và VMT"]
      H["Dữ liệu nhân viên HRM / Odoo"]
      P["Pancake CRM API"]
      F["Master data từ FTP / Excel"]
      X["Nguồn FaceID / chấm công"]
    end

    subgraph ORC["Airflow — đang trộn nhiều trách nhiệm"]
      I["Extract và load"]
      T["Transform bằng Python / SQL"]
      R["Refresh, dựng mart và reverse feed"]
    end

    subgraph PG["PostgreSQL — trộn nhiều layer logic"]
      S["staging: raw + chuẩn hóa + history + workspace"]
      D["dwh / bảng serving"]
    end

    subgraph BI["Phân tích và tiêu thụ vận hành"]
      TP["Join và calculation trong Tableau Prep"]
      TE["Tableau extract / dataset đầu ra"]
      OP["Reverse feed tới Vita / N8N / hệ vận hành"]
    end

    SRC --> I --> S
    S --> T --> S
    S --> R --> D
    S --> TP
    D --> TP
    TP --> TE
    R --> OP
```

Đây là một tập hợp pipeline, chưa phải nền tảng doanh nghiệp có governance. Cùng một môi trường Airflow đang thực hiện ingestion, integration, analytical transformation, destructive rebuild, dựng mart và reverse ETL. Tương tự, schema `staging` hiện là vị trí vật lý chứ chưa phải data-layer contract được cưỡng chế.

## 2. Các luồng dữ liệu chủ đạo

### 2.1 Hành trình phục vụ khách hàng Menard

```mermaid
flowchart LR
    Lead["Lead / campaign / Pancake"] --> Booking["Booking"]
    Booking --> CheckIn["FaceID / check-in"]
    CheckIn --> Service["Thực hiện dịch vụ và phân bổ nhân viên"]
    Service --> Order["Sale order và line"]
    Order --> Payment["Revenue / payment / cash-in"]
    Payment --> Card["Vòng đời service card / voucher"]
    Order --> Customer["Lịch sử mua / grade / loyalty của khách hàng"]
    Booking -. "join tĩnh và heuristic" .-> Stage["PostgreSQL staging"]
    CheckIn -.-> Stage
    Service -.-> Stage
    Order -.-> Stage
    Payment -.-> Stage
    Card -.-> Stage
    Customer -.-> Stage
    Stage --> Tableau["Quy tắc Tableau Prep"]
    Tableau --> Ops["Góc nhìn vận hành và KPI"]
```

Ý định nghiệp vụ quan sát được là liên kết hành trình từ booking qua thực hiện dịch vụ, sale, thanh toán, phân bổ, lịch sử khách hàng và loyalty. Cách triển khai hiện tại chưa cung cấp canonical event model hoặc identity xuyên hệ thống ổn định. Một số join nằm trong source view hoặc Python, nhưng không có định nghĩa source view có thẩm quyền.

### 2.2 Sales và inventory của Chando

```mermaid
flowchart TB
    Odoo["Bảng nguồn Odoo / ECS / POS"] --> SO["Order và return — mỗi 20 phút"]
    Odoo --> S7["Sales rolling 7 ngày — mỗi giờ"]
    Odoo --> SF["Sales full history — hằng ngày"]
    SO --> STG["Bảng staging Chando"]
    S7 --> STG
    SF --> STG
    STG --> FIFO["Tính stock aging FIFO bằng Python"]
    FIFO --> Pivot["Bảng serving pivot Shopee / stock"]
    Pivot --> BI["BI tiêu thụ"]
```

Pipeline rolling và full bị trùng lặp phần lớn logic. Full deletion, OFFSET pagination, cửa sổ dựa trên wall-clock và nhiều bảng vật lý tạo rủi ro bất đồng. FIFO và pivot là nhu cầu phân tích hợp lệ, nhưng hiện được triển khai thành output vật lý bị refresh phá-hủy mà chưa có metric/snapshot contract được governance.

### 2.3 Batch/API/file và reverse feed

```mermaid
sequenceDiagram
    participant API as Pancake / API bên ngoài
    participant AF as Airflow
    participant PG as PostgreSQL
    participant RT as Vita / N8N / hệ vận hành
    API->>AF: Phản hồi page/cursor
    AF->>PG: Insert hoặc upsert
    Note over AF,PG: Luồng Pancake active có dấu hiệu chỉ lấy trang đầu
    PG->>AF: Đọc bản ghi đã join hoặc aggregate
    AF->>RT: Replace/reload trạng thái vận hành
    Note over AF,RT: Chưa quan sát thấy outbox, delivery contract, idempotency key hoặc replay ledger
```

## 3. Layer logic hiện tại so với schema vật lý

| Mối quan tâm logic | Vị trí hiện tại | Đánh giá |
|---|---|---|
| Source landing | Chủ yếu đi thẳng vào PostgreSQL `staging` | Chưa thấy raw envelope bất biến, source-offset ledger hoặc ranh giới replay |
| Chuẩn hóa | SQL nằm trong source view, DAG và Python | Ownership và testability của logic bị phân mảnh |
| Tích hợp/history | `staging`, `dwh`, bảng full/daily/7days | Ý nghĩa layer nằm trong tên chứ không được cưỡng chế bằng contract |
| Business metric | DAG SQL, Python và Tableau Prep | Nhiều execution engine có thể triển khai cùng KPI theo cách khác nhau |
| Presentation | Tableau output và pivot vật lý | Có giá trị vận hành nhưng semantic governance yếu |
| Reverse ETL | Airflow ghi vào Vita/N8N/target động | Bị gắn với lịch phân tích và thiếu delivery control |

## 4. Ngữ nghĩa thời gian và thay đổi

Các cơ chế sau đang cùng tồn tại:

- destructive full refresh;
- refresh cửa sổ bảy ngày;
- quét lại tháng trước hoặc nhiều năm lịch sử;
- upsert theo một số key được chọn;
- lấy API theo page/cursor;
- thay thế theo file mới nhất trên FTP;
- thay target reverse một cách động;
- ghi đè “history” theo T-1 thay vì lưu change event bất biến.

Wall-clock và `CURRENT_DATE` xuất hiện trong các luồng trọng yếu. Vì vậy cùng một lần chạy logic có thể cho kết quả khác khi rerun vào ngày khác. Repository chưa chứng minh có policy thống nhất về event time, processing time, business date, timezone, late arrival, deletion, refund, cancellation, replay hoặc backfill.

## 5. Ranh giới lỗi và kiểm soát

| Ranh giới | Tình huống lỗi | Hệ quả hiện tại | Kiểm soát cần có ở phase sau |
|---|---|---|---|
| Source → Airflow | Source unavailable hoặc schema thay đổi | DAG lỗi hoặc positional mapping lệch âm thầm | Contract, schema validation, phân loại retry, source watermark |
| Airflow → staging | Delete thành công nhưng insert thất bại | Consumer nhìn thấy bảng rỗng/dở dang | Transactional swap, idempotent merge, run ledger |
| Rolling/full chồng lấn | Các cửa sổ hoàn tất sai thứ tự | Các bảng đại diện cùng sự thật nhưng không nhất quán | Một canonical fact và snapshot/aggregate rõ ràng |
| API pagination | Chỉ lấy trang đầu hoặc cursor hết hạn | Thiếu dữ liệu âm thầm | Pagination contract và completeness reconciliation |
| Staging → Tableau Prep | Calculation hoặc join thay đổi | Metric drift mà không có test trung tâm | Semantic definition có version và parity test |
| Analytics → hệ vận hành | Giao thiếu hoặc giao trùng | Trạng thái hạ nguồn sai | Outbox/delivery ledger, idempotency, ownership và replay |
| Biên dữ liệu nhạy cảm | Quyền truy cập bảng/file quá rộng | Rò rỉ quyền riêng tư hoặc credential | Classification, least privilege, masking, audit, retention |

## 6. Mức tin cậy lineage

- **Đã xác nhận:** Tham chiếu nguồn/đích parse trực tiếp từ DAG, DDL hoặc metadata Tableau được cung cấp.
- **Suy luận:** Ý nghĩa nghiệp vụ của join, tên bảng và mục đích tiêu thụ hạ nguồn.
- **Chưa biết:** SQL ẩn trong OLTP view không có định nghĩa, target sinh lúc runtime, nội dung Excel nhúng và dependency chỉ có trên production.

Vì vậy graph lineage hiện tại phải được xem là lineage tĩnh chưa đầy đủ, không phải hệ thống lineage end-to-end có thẩm quyền.

